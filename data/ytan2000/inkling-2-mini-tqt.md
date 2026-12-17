# YTan2000/Inkling-2-Mini-TQT

## Resumen

Inkling-2-Mini-TQT es una cuantización en formato TQT (trellis-coded quantization) de los expertos enrutados del modelo thinkingmachines/Inkling-2-Mini, un modelo de arquitectura MoE (mixture of experts) de 25.838.258.688 parámetros totales según los metadatos del Hub. La cuantización la ha realizado el autor Scoobylolo y la publica el usuario YTan2000 en Hugging Face bajo licencia Apache-2.0.

El objetivo es permitir la ejecución del modelo en GPUs de 16 GB y 24 GB, así como en DGX Spark, mediante overlays que sustituyen únicamente los expertos enrutados por versiones TQT de 4 y 3 bits, mientras que el resto de pesos (embeddings, LM head y proyecciones de atención, en 8 bits Q8_0) se leen del checkpoint oficial. El modelo requiere el runtime tqLLM 1.8.0 o superior, ya que otros motores no pueden leer los tipos de tensor TQT (tipos GGUF 306 y 308).

Su relevancia radica en que reduce el tamaño de los expertos a entre 12,81 GB y 14,08 GB con una degradación de calidad medida (KLD de 0,0064 a 0,0113 frente a BF16, con un 96,2 %-96,9 % de coincidencia en el token top-1), lo que habilita la inferencia local en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), modelo base thinkingmachines/Inkling-2-Mini |
| Parámetros totales | 25.838.258.688 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en la model card) |
| Tipos de cuantización | TQT 4-bit y 3-bit para expertos enrutados; Q8_0 para embeddings, LM head y proyecciones de atención; variante con atención en TQT |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos TQT 306 y 308), como overlay sobre el checkpoint oficial |

## Arquitectura y entrenamiento

El modelo base es un MoE de 25.838.258.688 parámetros totales. Esta publicación no entrena el modelo: es una cuantización del checkpoint oficial thinkingmachines/Inkling-2-Mini. Cada archivo del repositorio es un overlay que contiene los expertos enrutados en formato TQT más copias Q8_0 de los embeddings, el LM head y las proyecciones de atención; en la variante `tqt-16gb-dense`, las proyecciones de atención (q, k, v, o) también están en TQT. El resto de pesos se lee del checkpoint oficial.

TQT es un formato de cuantización con codificación trellis (trellis-coded quantization) de 4 y 3 bits. La calidad se evalúa con KLD sobre vocabulario completo y acuerdo en el token top-1 frente a las salidas BF16 del modelo oficial, sobre 16 textos reservados y 8.768 posiciones. Como referencia, las propias salidas BF16 del modelo oficial frente a atención en F32 difieren en KLD 0,0024 y top-1 del 98,2 %. No se dispone de información sobre datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto mediante el modelo base Inkling-2-Mini (capacidades detalladas del base no disponibles en esta ficha).
- Servido mediante API compatible con OpenAI a través de tqserve.
- Soporte de plantilla de chat con `--jinja`.
- Decodificación especulativa con el drafter DFlash2 (incoai/Inkling-2-Mini-DFlash2), cuya salida coincide con la salida sin drafter según la model card.
- Modo de atención y LM head en 8 bits (`--exact off`) para mayor velocidad.
- Capacidades multilingües: no disponibles.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de 16 GB: con `tqt-16gb` o `tqt-16gb-dense` el modelo cabe en tarjetas como la RTX 5060 Ti 16 GB, manteniendo más expertos residentes en GPU, lo que se traduce en mayor velocidad (hasta 71,3 tok/s a contexto 1K con `tqt-16gb-dense`).
- Despliegue en DGX Spark (GB10): la variante `tqt-4bit` está pensada para este hardware, con 38,0 tok/s a contexto 1K en modo exacto y 44,9 tok/s con `--exact off`.
- Servicio de chat compatible con OpenAI: tqserve expone una API compatible con OpenAI con plantilla Jinja, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Generación de código asistida: la model card reporta 117,2 tok/s en tareas de código con el drafter DFlash2 en RTX 5060 Ti 16 GB, adecuado para autocompletado y generación en local.
- Traducción automática: 100,6 tok/s medidos en tareas de traducción con el drafter DFlash2, útil para pipelines de traducción en local.
- Evaluación e investigación de cuantización: el repositorio publica métricas de KLD y acuerdo top-1 frente a BF16, lo que permite comparar variantes de cuantización (4-bit frente a 3-bit, atención en TQT frente a Q8_0) en condiciones controladas.
- Razonamiento con contexto largo: la configuración de ejemplo usa 32.768 tokens de contexto, adecuada para tareas que requieren ventanas amplias en hardware de consumo.

## Benchmarks y rendimiento

Calidad de cuantización (KLD y acuerdo top-1 frente a BF16 del modelo oficial, 16 textos reservados, 8.768 posiciones):

| Archivo | Tamaño | Expertos | KLD vs BF16 | Mismo token top-1 |
|---|---|---|---|---|
| `tqt-4bit/tqt_experts.gguf` | 14,08 GB | todas las capas 4-bit | 0,0064 | 96,9 % |
| `tqt-16gb/tqt_experts.gguf` | 13,06 GB | capas 4-bit y 3-bit | 0,0093 | 96,2 % |
| `tqt-16gb-dense/tqt_experts.gguf` | 12,81 GB | como `tqt-16gb`, atención q/k/v/o en TQT | 0,0113 | 96,2 % |
| Referencia: BF16 vs F32-attention del oficial | — | — | 0,0024 | 98,2 % |

Velocidad de decodificación (tok/s, una petición, greedy, sin drafter, tqLLM 1.8.0; contexto 1K / 8K / 32K):

| GPU | Archivo | exact | `--exact off` |
|---|---|---|---|
| RTX 5060 Ti 16 GB | `tqt-16gb-dense` | 71,3 / 56,4 / 43,3 | 73,2 / 69,4 / 55,0 |
| RTX 5060 Ti 16 GB | `tqt-16gb` | 58,9 / 38,4 / 31,0 | 71,0 / 63,4 / 50,1 |
| RTX 5060 Ti 16 GB | `tqt-4bit` | 54,0 / 27,2 / 24,6 | 68,9 / 48,3 / 38,0 |
| DGX Spark (GB10) | `tqt-4bit` | 38,0 / 36,6 / 32,1 | 44,9 / 42,7 / 36,6 |

Con el drafter DFlash2, RTX 5060 Ti 16 GB, `tqt-16gb-dense`, `--exact off`, 300 tokens: chat 121,9 tok/s, código 117,2 tok/s, traducción 100,6 tok/s.

## Requisitos de hardware

- VRAM: los overlays ocupan entre 12,81 GB (`tqt-16gb-dense`) y 14,08 GB (`tqt-4bit`), más los pesos densos leídos del checkpoint oficial (embeddings, LM head y atención en Q8_0 o TQT).
- GPUs objetivo: tarjetas de 16 GB (por ejemplo RTX 5060 Ti 16 GB), de 24 GB y DGX Spark (GB10). Cabe en GPU de consumo de 16 GB con las variantes `tqt-16gb` y `tqt-16gb-dense`.
- Despliegue: exclusivamente mediante tqLLM 1.8.0 o superior (imagen Docker `ytan2000/tqllm:latest`), con el servidor `tqserve` y API compatible con OpenAI. La versión 1.9.0 mantiene más expertos residentes en tarjetas de 16 GB. Otros motores (llama.cpp, vLLM, Ollama, TGI) no pueden leer los tipos TQT 306/308.
- Latencia y throughput: ver tabla de velocidad; hasta 73,2 tok/s a contexto 1K en RTX 5060 Ti 16 GB con `tqt-16gb-dense` y `--exact off`, y hasta 121,9 tok/s con drafter DFlash2 en chat.
- Nota de rendimiento: en una tarjeta de 16 GB, el archivo más pequeño mantiene más expertos en GPU, lo que explica su mayor velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TQT (esta ficha) | 25.838.258.688 (MoE) | 32.768 (configuración de ejemplo) | GGUF TQT (overlay) | Apache-2.0 | Hugging Face, runtime tqLLM |
| thinkingmachines/Inkling-2-Mini (modelo base) | 25.838.258.688 (MoE) | no disponible | checkpoint oficial | Apache-2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime: solo tqLLM 1.8.0 o superior puede leer los tipos TQT (GGUF 306/308); no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Requiere descargar el checkpoint oficial completo además del overlay, ya que este solo contiene los expertos y algunos tensores densos.
- Pérdida de calidad medible: KLD de 0,0064 a 0,0113 frente a BF16 y acuerdo top-1 del 96,2 %-96,9 %, inferior a la referencia BF16 vs F32-attention (KLD 0,0024, 98,2 %).
- La variante `tqt-16gb-dense` es la más rápida pero también la de mayor degradación (KLD 0,0113).
- El modo `--exact off` usa atención y LM head en 8 bits, lo que puede afectar ligeramente la fidelidad de la salida.
- Idiomas soportados, sesgos, riesgo de alucinación y limitaciones del modelo base: no disponibles en la información proporcionada.
- Licencia Apache-2.0, igual que el modelo base y el runtime, por lo que el uso comercial está permitido según la licencia, sin datos adicionales sobre restricciones específicas.
- El repositorio tiene un tamaño de 39,9 GB, lo que implica un coste de almacenamiento y descarga considerable.
- El modelo fue creado en noviembre de 2026 y actualizado en diciembre de 2026; la información de la model card corresponde a tqLLM 1.8.0.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Inkling-2-Mini-TQT
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime tqLLM: https://github.com/turbo-tan/tqllm
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
