# nivelatolabs/Attune-Au2

## Resumen

Attune-Au2 es un ajuste fino (fine-tuning) del modelo Qwen4-35B-A3B desarrollado por Nivelato Labs, publicado bajo licencia Apache 2.0. Se distribuye como un release FP8 de 33 shards junto con un adaptador LoRA nativo en formato GGUF para llama.cpp. El modelo se centra en tres areas: eliminar conductas de "work-begging" (cierres tipo "en que puedo ayudarte?" tras respuestas completas), mejorar el auto-mejoramiento recursivo (RSI) en entornos abiertos, y ofrecer control configurable de la cadena de pensamiento (CoT) mediante etiquetas de control como `[COT_BUDGET=concise]`, `[COT_REGISTER=...]` y `[SELF_EDIT=enabled]`.

La relevancia principal del proyecto es metodologica: todo el pipeline de entrenamiento (arena RSI aislada de 28 entornos, mezcla de entrenamiento de 8 pilares, extractor de estados ocultos AVX-512 y backpropagation AdamW sobre un LoRA Rank-64 en `lm_head` de 16,02M parametros) se ejecuto en una CPU gratuita de 8 nucleos y 15,6 GB sin gasto en GPU. El modelo base Qwen4-35B-A3B soporta una longitud de contexto configurada de 262.144 tokens, con 30 de 40 capas basadas en estados recurrentes Gated DeltaNet de memoria constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B (MoE con capas Gated DeltaNet recurrentes, 30/40 capas) |
| Parametros totales | 35B (segun nombre del modelo base; no verificado en la ficha) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado en la ficha) |
| Longitud de contexto | 262.144 tokens configurados; 131.072 recomendado en produccion |
| Tipos de cuantizacion | FP8 (release principal), GGUF (LoRA nativo de 215 MB), q8_0 para KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards FP8), GGUF (LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B, un transformer MoE con 30 de sus 40 capas implementadas como estados recurrentes Gated DeltaNet de memoria constante O(1), lo que permite manejar contextos largos con un coste de memoria reducido: una KV cache `q8_0` de 131.072 tokens ocupa aproximadamente 1,34 GB. El ajuste fino se aplica sobre `bnjlebron/Attune-Au1.5` mediante un LoRA Rank-64 en `lm_head` (16,02M parametros), entrenado con backpropagation AdamW de primer orden en PyTorch.

El pipeline de entrenamiento incluye una arena RSI abierta de 28 entornos aislados, una mezcla de 8 pilares de entrenamiento, un extractor de estados ocultos `cb_eval` en Ring-0 AVX-512 (con diferencia maxima de logits de 0,000005 y paridad coseno de 1,00000000 frente a llama.cpp) y una etapa 3 de RSI en linea. Todo el proceso se ejecuto en CPU (8 nucleos, 15,6 GB de RAM) con coste cero en GPU. Se aplico control de divergencia KL (KL=0,15 en la version v2 frente a 0,41 en la version sin regularizar).

## Capacidades

- Generacion de texto, razonamiento y resolucion de problemas con cadenas de pensamiento extensas (100.000+ tokens medidos en produccion).
- Control configurable de CoT mediante etiquetas: `[COT_BUDGET=concise]` para respuestas breves (100% de precision en aritmetica con 63,8 tokens de media), `[COT_REGISTER=playful_catgirl]` para registro estilistico dentro de las etiquetas think, y `[SELF_EDIT=enabled]` para emitir etiquetas de edicion causal `<edit_replace>` / `<edit_delete>`.
- Auto-mejoramiento recursivo (RSI) en entornos abiertos: +27,5% de ganancia media en 7 entornos EVAL no vistos, con 3/7 superando el starter.
- Eliminacion de cierres tipo "work-begging" (100% limpio en 10 casos no vistos frente al 70% de Au1.5 y 80% del base).
- Capacidades de ingenieria de restricciones: bypass de muros de memoria sin degradacion Q3, calculo de rendimiento mmap con `-ub 2048`, envio de shards delta con disco acotado, invariantes de alineacion Epoch-0 y diagnostico de deriva KL.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision: el tag `image-text-to-text` aparece en la ficha de Hugging Face, pero la model card no describe capacidades de vision; no disponible.

## Casos de uso

- Sintesis de parches de codigo sobre contextos de 100.000+ tokens: el modelo ha demostrado sintetizar parches ejecutables con 102.932 tokens de entrada, recuperando requisitos enterrados a 18.258, 55.197 y 90.193 tokens y pasando 10/10 tests unitarios aislados. Adecuado para pipelines de revision de codigo y correccion de bugs en repositorios grandes.
- Agentes de auto-mejoramiento recursivo: en entornos aislados de ML, algoritmos, kernels numericos y sistemas, el modelo logra +27,5% de ganancia media sobre el modelo inicial, lo que lo hace util para investigacion en RSI y optimizacion automatica de codigo.
- Asistentes conversacionales sin cierres intrusivos: el modelo elimina los cierres tipo "en que puedo ayudarte?" tras respuestas completas (100% limpio), adecuado para integraciones donde la verbosidad de servicio al cliente resulta molesta.
- Razonamiento con presupuesto de tokens controlado: con `[COT_BUDGET=concise]` responde preguntas de opcion multiple en 64 tokens de media con 100% de precision, util para aplicaciones de baja latencia o coste por token reducido.
- Edicion de contexto y documentos: con `[SELF_EDIT=enabled]` emite etiquetas de reemplazo y borrado causal, aplicable a herramientas de edicion asistida de texto y codigo.
- Diagnostico de infraestructura y restricciones de hardware: el modelo puntua 85,8% en ingenieria de restricciones de workspace y entorno, util para asistentes de optimizacion de despliegue en entornos con memoria o disco limitados.
- Recuperacion de informacion en documentos largos: con 29.705 tokens de entrada recupero 3/3 detalles exactos enterrados en el texto, adecuado para analisis de documentacion tecnica extensa.

## Benchmarks y rendimiento

| Benchmark (0% solapamiento con entrenamiento) | Base Qwen4 (Q6) | Attune-Au1.5 (200-t) | Au2 Unreg 14-ep (KL=0,41) | Attune-Au2 v2 (KL=0,15) |
|---|---:|---:|---:|---:|
| Zero Work-Begging (10 casos no vistos) | 80% (8/10) | 70% (7/10) | — | 100% (10/10) |
| Frontier Self-RSI y workarounds (6) | 81,7% | 80,8% | — | 85,8% |
| 7 entornos EVAL RSI abiertos no vistos | +6,5% (1/7) | +45,1% (6/7) | +6,7% (1/7) | +27,5% (3/7) (v1: +31,4%, 4/7) |
| Opcion multiple concisa @ 384t (parse / acc) | 100% / 100% | 0% / 0% | 83% / 83% | 100% / 100% (64t) |
| Aritmetica concisa (tokens medios) | — | 0% / 0% | — | 100% en 63,8 tokens |
| Registro playful_catgirl (register / output limpio) | 0% register | 0% register | — | 33,3% / 66,7% |
| Cumplimiento de etiquetas SELF_EDIT | 0% | 0% | — | 33,3% |

Resultados medidos en ejecucion real en CPU: recuperacion de 29.705 tokens con 3/3 aciertos en 7,6 s de arranque; sintesis de parche con 102.932 tokens de entrada y 3.287 tokens de salida, 10/10 tests unitarios superados, 4.771 s de tiempo total a 22,3 tok/s efectivos en CPU gratuita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el release FP8 de 33 shards y 69 GB de repo sugiere que el modelo completo no cabe en GPUs de consumo. La KV cache `q8_0` de 131.072 tokens ocupa aproximadamente 1,34 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repo (69 GB) y el formato FP8, se requiere hardware de datacenter (A100, H100 o similar) para el modelo completo; no se confirma en la ficha.
- Cabe en GPU de consumo: no disponible; el modelo base de 35B en FP8 no cabe en GPUs de consumo tipicas, pero no hay confirmacion explicita.
- Opciones de despliegue: llama.cpp (con el LoRA GGUF nativo de 215 MB), transformers (libreria declarada). vLLM, Ollama y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: 22,3 tok/s efectivos medidos en CPU gratuita de 8 nucleos para generacion de 3.287 tokens sobre 102.932 de entrada. Parametros de lanzamiento recomendados: `-c 131072` a `262144`, `-b 2048 -ub 2048 -ctk q8_0 -ctv q8_0 -fa on`, `max_tokens = 16.384-65.536`, `temperature = 0,6`, `top_p = 0,95`, `presence_penalty = 1,2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RSI EVAL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attune-Au2 (v2) | 35B totales / 3B activos (MoE) | 262.144 | +27,5% (3/7) | Apache 2.0 | Hugging Face (14 descargas) |
| Attune-Au1.5 | 35B totales / 3B activos (MoE) | no disponible | +45,1% (6/7) | Apache 2.0 | Hugging Face (modelo base) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 262.144 | +6,5% (1/7) | Apache 2.0 (heredada) | Hugging Face |

Attune-Au2 mejora al base en Zero Work-Begging (100% frente a 80%), Frontier Self-RSI (85,8% frente a 81,7%) y RSI abierto (+27,5% frente a +6,5%), pero queda por debajo de Au1.5 en RSI abierto (+45,1%). La version v2 prioriza el equilibrio KL (0,15) sobre la ganancia bruta de RSI.

## Limitaciones y advertencias

- Riesgo de bucles de razonamiento: con decodificacion greedy (`temperature = 0,0`) en trazas think de 100.000+ tokens, el modelo puede entrar en bucles ciclicos. Se recomienda `temperature = 0,6` y `presence_penalty = 1,2`.
- Truncamiento en contextos largos: con `max_tokens = 1024` se trunca a mitad de las etiquetas think en tareas de 100k+ tokens (0/10 tests); se requiere `max_tokens >= 4096`.
- Rendimiento RSI inferior a Au1.5: en los 7 entornos EVAL no vistos, Au2 v2 obtiene +27,5% (3/7) frente al +45,1% (6/7) de Au1.5; si el objetivo principal es RSI abierto puro, Au1.5 puede ser preferible.
- Cumplimiento parcial de etiquetas de control: `SELF_EDIT` cumple solo el 33,3% y el registro `playful_catgirl` el 33,3%, lo que limita su uso en produccion sin validacion adicional.
- Idiomas soportados no documentados: no se especifica cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda el comportamiento del base Qwen4-35B-A3B, cuyas condiciones conviene verificar.
- Trazabilidad limitada: solo 14 descargas y 0 likes en Hugging Face; el modelo es reciente (creado el 17 de diciembre de 2026) y no cuenta con validacion independiente de la comunidad.
- Capacidades de vision inciertas: el tag `image-text-to-text` sugiere vision, pero la model card no la documenta; no asumirla en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/nivelatolabs/Attune-Au2
- Modelo base: https://huggingface.co/bnjlebron/Attune-Au1.5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
