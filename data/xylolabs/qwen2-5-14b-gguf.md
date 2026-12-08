# Xylolabs/Qwen2.5-14B-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen2.5-14B, publicada por Xylolabs. El repositorio contiene un único fichero de pesos (Qwen2.5-14B-Q4_K_M.gguf, 8,988 GB) pensado para ejecutarse con llama.cpp. El modelo subyacente es un transformer denso de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones) desarrollado por Alibaba Qwen, sin fine-tuning de instrucciones: se trata del checkpoint base, no del modelo instruct.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 14B en hardware de consumo con una pérdida de calidad medida y documentada frente a BF16: divergencia KL media de 0,055209 en WikiText-2 con un top-1 del 91,363 %, y KL de 0,016457 con top-1 del 94,147 % en el conjunto held-out. Es, por tanto, una opción orientada a continuación de texto (completion) más que a conversación con formato de chat.

La licencia Apache 2.0 del modelo original se mantiene, lo que facilita el uso comercial. El repo declara idiomas inglés y coreano, aunque el modelo base Qwen2.5 original es multilingüe; la model card de esta cuantización no documenta el resto de idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B) |
| Parámetros totales | 14.770.033.664 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 128K tokens según la tabla de hardware de la model card (32K en GPU de 24 GB) |
| Tipos de cuantización | Q4_K_M (único fichero publicado) |
| Idiomas soportados | en, ko (según la model card de la cuantización) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen2.5, con 14.770.033.664 parámetros. Esta publicación no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card original de Qwen/Qwen2.5-14B, que no forma parte de la documentación proporcionada. Al ser el checkpoint base, no se ha aplicado alineamiento conversacional.

La contribución técnica de esta publicación es la conversión a GGUF y la cuantización a Q4_K_M, con una evaluación de precisión frente a BF16 documentada mediante divergencia KL y top-1 accuracy sobre WikiText-2 y un conjunto held-out. La model card enlaza una build concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8) y recomienda usar esa versión o posterior. No se documentan innovaciones de arquitectura adicionales propias de esta publicación.

## Capacidades

- Generación y continuación de texto en modo completion; el ejemplo de la model card usa `llama-completion` con `-no-cnv` y un prefijo en `prompt.txt`.
- Modelo base sin ajuste de instrucciones: no está entrenado para seguir instrucciones ni para formato de chat de forma nativa.
- Razonamiento, código y matemáticas: capacidades heredadas del checkpoint base Qwen2.5-14B; esta publicación no las evalúa ni las documenta con benchmarks de tareas.
- Soporte de tool calling / function calling: no documentado en esta publicación; al ser un modelo base, no se garantiza.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la model card declara en y ko; el resto de idiomas del modelo original no se detalla.
- Capacidad especial: ninguna declarada (sin modo thinking, sin visión, sin audio).

## Casos de uso

- Continuación de texto y autocompletado en local: el modelo se carga con `llama-completion` y un prefijo, lo que encaja en herramientas de escritura asistida o generación de borradores que no requieren formato de chat.
- Generación de texto por lotes en hardware de consumo: con el fichero Q4_K_M de 8,988 GB cabe en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, lo que permite ejecutar pipelines de generación sin GPU de datacenter.
- Base para fine-tuning posterior: al ser un checkpoint base con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio antes o después de la cuantización.
- Experimentación e investigación en cuantización: la model card publica métricas de KL y top-1 frente a BF16, útiles para estudiar el impacto de Q4_K_M en la calidad de salida.
- Despliegue en estaciones de trabajo con memoria unificada: la tabla de hardware contempla Mac Studio y DGX Spark con hasta 128K de contexto, adecuado para procesar documentos largos en local.
- Prototipado de aplicaciones de texto en entornos con restricciones de red: al ejecutarse con llama.cpp de forma local, permite iterar sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio enlaza un BENCHMARKS.md con comparaciones frente a otras cuantizaciones, útil para seleccionar el fichero según el equilibrio tamaño/calidad.

## Benchmarks y rendimiento

Métricas de precisión de la cuantización frente a BF16 publicadas en la model card:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 8,988 GB | 0,055209 | 91,363 % | 0,016457 | 94,147 % |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 8,988 GB; el consumo adicional depende del contexto y de las capas descargadas a CPU.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB) con 32K de contexto; RTX 5090 (32 GB) con 64K; RTX 6000 Ada o 2 x 24 GB (48 GB) con 128K; H100 (80 GB) con 128K; RTX PRO 6000 Blackwell (96 GB) con 128K.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090, con contextos de 32K y 64K respectivamente según la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con hasta 128K de contexto.
- Otras opciones de despliegue: llama.cpp (build recomendada o posterior). No se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen2.5-14B-GGUF (Q4_K_M) | 14,77B | hasta 128K según hardware | GGUF | Apache 2.0 | Cuantización Q4_K_M con KL y top-1 medidos frente a BF16 |
| Qwen/Qwen2.5-14B (original) | 14,77B | no disponible en la información | safetensors (BF16) | Apache 2.0 | Checkpoint base de referencia; requiere más VRAM |
| Otras cuantizaciones del mismo base | 14,77B | según implementación | GGUF | Apache 2.0 | La model card enlaza BENCHMARKS.md con comparaciones frente a rivales, pero los datos no están incluidos en la información proporcionada |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento funcional con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base, no un modelo instruct: no sigue instrucciones de forma fiable ni mantiene formato de conversación sin un ajuste previo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta publicación.
- Idiomas declarados limitados a en y ko en la model card de la cuantización; el comportamiento en castellano no está documentado.
- La cuantización Q4_K_M introduce una pérdida medible frente a BF16 (KL de 0,055209 en WikiText-2), relevante en tareas sensibles a la precisión.
- Solo se publica un fichero Q4_K_M; no hay variantes Q5, Q6, Q8 ni de menor tamaño en la información disponible.
- El contexto máximo práctico depende del hardware: 32K en GPU de 24 GB, 64K en 32 GB y 128K en 48 GB o más, según la tabla del autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos y avisos del modelo original Qwen2.5-14B.
- La build de llama.cpp recomendada es concreta (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8); versiones anteriores podrían no ser compatibles.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF/blob/main/LICENSE
- Benchmarks comparativos: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (build recomendada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
