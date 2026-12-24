# Renesas/Qwen3.5-9B-GGUF

## Resumen

Renesas/Qwen3.5-9B-GGUF es una conversión a GGUF del modelo Qwen3.5-9B de Qwen, empaquetada por Renesas para su ejecución en la NPU NPX6 del SoC R-Car X5H mediante el SDK NPX_Toolkit (una variante de llama.cpp con backend de NPU). El repositorio incluye el modelo de lenguaje en FP16, el codificador de visión (mmproj) y las instrucciones para generar una cuantización W8A8 con escalado por fila, que es la que Renesas ha medido en hardware.

El interés de esta ficha no reside en el modelo base en sí, sino en que documenta un caso real de despliegue de un VLM de 9.197 millones de parámetros sobre una NPU embebida de 12 núcleos a 1066 MHz, con cifras concretas de rendimiento (3,80 tok/s en decodificación y 32,9 tok/s en prefill con W8A8) y de divergencia respecto a la referencia en CPU (KL de 0,034). Es un punto de referencia útil para quien evalúe inferencia en el borde (edge) con hardware Renesas.

La licencia es Apache 2.0, heredada del modelo upstream Qwen/Qwen3.5-9B, y el pipeline declarado es image-text-to-text, por lo que cubre tanto generación de texto como comprensión de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; pesos en formato GGUF) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecución usan `-c 4096` |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 con Q8_0 y escalado por fila (`--q8-0-row-scale`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16) y GGUF Q8_0 row-scale generado con `llama-quantize` |
| Tamano del repo | 19,3 GB |
| Pipeline | image-text-to-text (VLM) |
| Codificador de vision | mmproj-Qwen3.5-9B-F16.gguf (F16) |
| Hardware objetivo | NPU NPX6 del Renesas R-Car X5H (12 nucleos, 1066 MHz) |
| SDK | NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: se limita a indicar que el GGUF FP16 se obtuvo a partir de los pesos upstream de Qwen/Qwen3.5-9B con el script `convert_hf_to_gguf.py` de llama.cpp, sin modificaciones adicionales. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF, DPO u otras).

Lo que sí documenta el repositorio es la parte de despliegue: el modelo se ejecuta con llama.cpp adaptado a la NPU NPX6, con soporte de decodificación multimodal mediante `llama-mtmd-cli` y el fichero mmproj. La cuantización W8A8 se construye con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, pesos en Q8_0 con escalado por fila y las capas `ffn_down` mantenidas en F16. En la NPU no se ofrece FP16 para este modelo porque sus pesos no caben en la memoria NPX; el modo de ejecución medido es W8A8 con `NPX_MEMORY_MB=18432`, `-fa on`, `-t 4` y `-nkvo`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text, con codificador de visión mmproj en F16).
- Ejecución en NPU embebida mediante NPX_Toolkit, con `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench` y `llama-mtmd-cli`.
- Razonamiento, código, matemáticas y tool calling: no disponible en la información proporcionada; dependen del modelo base Qwen3.5-9B, cuyas capacidades no se detallan en esta model card.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia de visión en el borde: el modelo, junto con el mmproj, permite describir imágenes directamente en la placa R-Car X5H con `llama-mtmd-cli --image photo.jpg -p "Describe the image in one sentence."`, sin depender de un servidor externo. Es adecuado para escenarios de automoción o industrial donde la imagen no debe salir del vehículo o de la planta.
- Asistente conversacional embebido: `llama-server` expone una API compatible con OpenAI sobre la NPU, lo que permite integrar el modelo en una aplicación local con el mismo contrato que un endpoint remoto, útil para prototipos y para sistemas con conectividad limitada.
- Validación de precisión antes de desplegar: el repositorio publica la divergencia KL frente a CPU en F32 (0,034) y el porcentaje de coincidencia en el token top (92,7 %), de modo que un equipo puede decidir si la pérdida de calidad de W8A8 es aceptable para su tarea antes de comprometerse con el hardware.
- Benchmarking de plataformas: con `llama-bench` se reproducen las cifras de prefill (32,9 tok/s con prompt de 512 tokens) y decodificación (3,80 tok/s con batch 1), lo que sirve para comparar el R-Car X5H con otras alternativas en el dashboard de Renesas.
- Procesamiento de documentos con imagen en dispositivos de bajo consumo: al ser un VLM de 9B ejecutable en una NPU de 12 núcleos con 18 GB de memoria NPX, encaja en tareas de lectura de etiquetas, inspección visual o extracción de información de capturas en equipos embebidos.
- Evaluación de cuantizaciones en producción: el flujo documentado (generar Q8_0 row-scale, verificar el SHA-256 y medir con `llama-bench`) es replicable para decidir entre FP16 en CPU y W8A8 en NPU según los requisitos de latencia y memoria.

## Benchmarks y rendimiento

Rendimiento medido por Renesas en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 3,80 | 32,9 | 0,034 | 92,7 % |

Con 2048 tokens ya en caché, W8A8 obtiene 31,6 tok/s en prefill y 2,92 tok/s en decodificación. Las mediciones corresponden a `llama-bench` con `pp512` y `tg64`, y la precisión se evaluó con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 × 256 tokens.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del Renesas R-Car X5H, con 12 núcleos a 1066 MHz y 18.432 MB de memoria NPX configurados (`NPX_MEMORY_MB=18432`).
- FP16 no es viable en la NPU para este modelo: sus pesos no caben en la memoria NPX. El modo medido es W8A8.
- El repositorio ocupa 19,3 GB e incluye el GGUF F16 y el mmproj F16; la cuantización W8A8 se genera localmente con `llama-quantize`.
- Despliegue: NPX_Toolkit 1.0-rc5 (llama.cpp con backend NPU), distribuido como `npx-llm-b001-1.0-rc5.tgz` a través del portal seguro de Renesas (requiere login myRenesas). Se probó con xOS v4.32 y el driver de NPU cargado.
- Latencia y throughput: 3,80 tok/s en decodificación y 32,9 tok/s en prefill con 512 tokens en W8A8; con 2048 tokens en caché, 2,92 tok/s y 31,6 tok/s respectivamente.
- VRAM en GPU comercial: no disponible. La model card no documenta ejecución en GPU; el flujo descrito es específico de la NPU NPX6.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card remite al Renesas AI Dashboard para comparar este modelo con otros, pero no incluye cifras de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3.5-9B-GGUF | 9.197.093.888 | no disponible (ejemplos con `-c 4096`) | 3,80 tok/s decode, 32,9 tok/s prefill en NPX6 W8A8 | Apache 2.0 | Hugging Face (repo Renesas) |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (upstream) |
| Alternativas de 9B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni comportamiento por idioma; cualquier afirmación al respecto requeriría evaluar el modelo base Qwen/Qwen3.5-9B por separado.
- El modelo no puede ejecutarse en FP16 sobre la NPU NPX6 por falta de memoria; el rendimiento publicado corresponde exclusivamente a W8A8 con Q8_0 row-scale, que introduce una divergencia KL de 0,034 y una coincidencia del 92,7 % en el token top frente a CPU F32.
- El throughput es bajo para uso interactivo: 3,80 tok/s en decodificación y 2,92 tok/s con 2048 tokens en caché. Conviene dimensionar las expectativas de latencia en consecuencia.
- El SDK NPX_Toolkit se distribuye por un portal seguro con login myRenesas, y el flujo está probado sobre R-Car X5H con xOS v4.32; no hay garantía de funcionamiento en otras plataformas o versiones.
- Los ficheros deben descargarse en la revisión concreta indicada (`c180435b2a55807bb4583ddd55e2f32309717f77`) y verificarse con los SHA-256 publicados; la cuantización W8A8 debe coincidir con el hash `a9703ac7c63c00181481801e57b23c7b7a9495157e7b96a0c9153229271f4221` para que las cifras de rendimiento sean comparables.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia. El repositorio incluye el texto en `LICENSE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dashboard de IA de Renesas: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Microcontroladores y microprocesadores de Renesas: https://www.renesas.com/en/products/microcontrollers-microprocessors
- Wikipedia (Renesas Electronics): https://en.wikipedia.org/wiki/Renesas_Electronics
