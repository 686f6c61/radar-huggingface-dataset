# ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4

## Resumen
Volta-4X-AmPLIfy (rebautizado como V100 Megaspeed Honeypot V-4) es una conversión y empaquetado del modelo MoE DeepSeek-V4.1-Flash-1214 para servirlo desde una placa de cuatro GPU Tesla V100-SXM2 de 32 GB conectadas por NVLink con tensor parallelism de grado 4. El desarrollo lo firma el autor "ProprietaryLegal" para su proyecto PLI Labs, y no es un checkpoint de uso general, sino un formato específico dividido en ficheros binarios y GGUF parciales consumidos exclusivamente por el motor propio documentado en su repositorio.

El modelo base tiene 15 360 expertos enrutados, un total de 40 capas y tablas Engram en las capas 1 y 14. Como los pesos de expertos cuantizados ocupan 260 GiB y las cuatro tarjetas suman 128 GiB, la mayor parte de los expertos residen en memoria host y aproximadamente dos quintas partes permanecen también en GPU para acelerar la generación. El repositorio pesa 421 GB y no incluye el tower de visión, por lo que es exclusivamente texto.

Es relevante ahora porque demuestra una vía poco explorada para ejecutar un modelo de billones de parámetros sobre hardware legacy SM70 sin perder expertos ni cuantizar por debajo del formato NVFP4/mxfp4 original, empleando descarga de expertos a CPU y decodificación especulativa con un drafter DSpark propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram (capas 1 y 14) |
| Parámetros totales | No disponible de forma explícita; 15 360 expertos enrutados en 40 capas |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 524 288 tokens (3 chats simultáneos) |
| Tipos de cuantización | NVFP4 / mxfp4 en expertos enrutados; FP8 en seis matrices por capa; pesos densos en GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, binarios personalizados de expertos (por capa y tarjeta), ficheros `engram.bin` + `engram.json` |

## Arquitectura y entrenamiento
El modelo base, DeepSeek-V4.1-Flash-1214, es un transformer de mezcla de expertos con 40 capas y 15 360 expertos enrutados. Esta conversión no entrena el modelo: reorganiza el checkpoint para que el kernel de inferencia pueda mantener los expertos enrutados en memoria host y transferir por NVLink únicamente la cuarta parte correspondiente a cada tarjeta. Los expertos conservan la cuantización original de DeepSeek en NVFP4/mxfp4, con un factor de escala por cada 32 elementos en lugar de uno FP8 por cada 16; el autor indica que los valores no se redondean. Las seis matrices por capa que DeepSeek publicó en FP8 se copian tal cual en `DeepSeek-V4.1-Flash-1214-dense8.safetensors` y se superponen a las copias parciales del `dense.gguf`.

Se añaden dos tablas Engram (110,6 GB) en las capas 1 y 14, un drafter DSpark de 7,93 GB para decodificación especulativa y una tabla de ranking de 55 MB para la cabeza del drafter. No se dispone de información sobre el corpus de entrenamiento, el número de tokens, si hubo RLHF o DPO, ni detalles arquitectónicos internos del modelo base más allá de los citados.

## Capacidades
- Generación de texto en inglés de un solo turno y conversaciones multi-turno.
- Contexto largo hasta 524 288 tokens con tres conversaciones simultáneas en la configuración de referencia.
- Decodificación especulativa mediante el drafter DSpark incluido.
- Modo de razonamiento opcional (thinking) controlable, ya que las mediciones citadas distinguen "thinking off".
- Descarga selectiva de expertos a CPU con cálculo en el procesador cuando el experto no está residente en GPU.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales en la model card.
- Visión no soportada: el tower de visión no se incluye en el repositorio.

## Casos de uso
- Servicio de chat de contexto muy largo sobre equipos V100 ya amortizados: la ventana de 524 288 tokens permite cargar manuales técnicos o bases de código extensas en una sola conversación, con tres sesiones concurrentes por placa.
- Investigación sobre ejecución híbrida CPU/GPU de modelos MoE masivos: el repositorio permite reproducir exactamente el esquema de descarga de expertos y medir latencia y throughput con un drafter especulativo propio.
- Evaluación de cuantización NVFP4/mxfp4 en hardware SM70: útil para comparar pérdida de calidad frente al checkpoint FP8 de DeepSeek sin recompilar kernels.
- Demos internas de razonamiento de un solo idioma en entornos con restricciones de adquisición de H100 o A100, aprovechando las V100 SXM2 en placa NVLink.
- Benchmarking de redes NVLink de cuatro tarjetas: las métricas de aceleración de lectura de prompts de 128K en 19 segundos sirven como referencia de ancho de banda efectivo.
- Sustitución de un servicio en la nube para prototipos de generación de texto en inglés en los que la licencia MIT del paquete de conversión no genere trabas internas, siempre que se disponga del hardware descrito.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento del servidor de referencia:

| Métrica (4× V100-SXM2 32 GB, 200 W, Threadripper PRO 12 núcleos, temperatura 0) | Valor |
|---|---|
| Escritura según tipo de texto | 114 a 133 tokens/s |
| Lectura de prompt de 128K tokens | 19 s |
| Primera palabra de seguimiento en chat de 128K (pregunta corta, thinking off) | 0,33 s |
| Chats simultáneos (hasta 524 288 tokens cada uno) | 3 |

## Requisitos de hardware
- Cuatro Tesla V100-SXM2 de 32 GB en una placa NVLink con tensor parallelism de grado 4. No hay soporte oficial para otras configuraciones.
- 308 GiB de RAM host mínimo, 411 GiB recomendado, porque los 15 360 expertos residen en memoria.
- CPU con ocho núcleos y AVX2 mínimo.
- Controlador NVIDIA entre la versión 550 y la 580.
- 455 GB de espacio en disco aproximadamente.
- No cabe en GPU consumer (RTX 4090, etc.): los ficheros son específicos de cuatro V100 y no se pueden cargar en transformers, llama.cpp, Ollama, LM Studio ni vLLM estándar.
- Despliegue únicamente con el motor y los scripts del repositorio de GitHub del autor (instalación vía `scripts/install.sh`).
- Throughput estimado: 114-133 tokens/s por chat en escritura y primera palabra en 0,33 s tras prompt de 128K con el modo thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento servidor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-4X-AmPLIfy (esta conversión) | 15 360 expertos en 40 capas | 524 288 | 114-133 tokens/s en 4× V100 | MIT en el paquete | Solo Hugging Face y repo del autor |
| DeepSeek-V4.1-Flash-1214 (checkpoint original) | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | huggingface.co/deepseek-ai |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | Mismos pesos que el original | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- El paquete no es un checkpoint general: transformers, llama.cpp, Ollama, LM Studio y vLLM convencional no pueden cargarlo. Solo funciona con el motor del repositorio del autor.
- Requisitos de hardware muy estrechos: exactamente cuatro V100-SXM2 32 GB en NVLink; otras tarjetas o configuraciones no están soportadas.
- Solo inglés; no hay garantía de comportamiento en otros idiomas.
- Sin capacidad multimodal: el tower de visión no se incluye.
- No constan benchmarks de calidad, por lo que el impacto de la conversión en la precisión es desconocido.
- El modelo base puede alucinar habitualmente en tareas de hechos, matemáticas y código; no hay evaluación publicada que lo cuantifique.
- La licencia MIT aplica al paquete de conversión; la licencia y las condiciones del modelo base y del pack NVFP4 de LibertAIDAI deben verificarse antes de uso comercial.
- La tolerancia a fallos es alta en espacio y movimiento de memoria: se necesitan 308-411 GiB de RAM host y latencias de NVLink estables.
- El nombre cambió de "Volta 4X AmPLIfy" a "V100 Megaspeed Honeypot V-4" el 28 de diciembre de 2026; enlaces antiguos pueden romperse.

## Enlaces
- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4
- Repositorio GitHub del motor y scripts: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4
- Tablas de velocidad: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4/blob/main/docs/speed.md
- Sitio del creador: https://proprietarylegal.ai y https://proprietarylegal.ai/labs.html
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack NVFP4 de referencia: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Banner: https://raw.githubusercontent.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4/main/docs/img/banner.png
- Gráfica de velocidad (claro): https://raw.githubusercontent.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4/main/docs/img/speed-light.svg
- Gráfica de velocidad (oscuro): https://raw.githubusercontent.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4/main/docs/img/speed-dark.svg
