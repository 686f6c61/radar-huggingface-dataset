# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4

## Resumen

V100-MegaSpeed-Honeypot-V-4 es un empaquetado y cuantización especializada de DeepSeek-V4.1-Flash-1214, publicado por ProprietaryLegal (Nick Mermiges, fundador de PLI Labs). No es un checkpoint general: los ficheros están troceados para ejecutarse en un único nodo con cuatro Tesla V100-SXM2 de 32 GB conectadas por NVLink, con todos los expertos enrutados de la arquitectura MoE repartidos entre la memoria de las tarjetas y la RAM del host mediante offload de CPU.

El modelo base es un MoE de DeepSeek con 15.360 expertos enrutados en 40 capas, de los cuales el 40 % reside de forma permanente en GPU y el resto se calcula en CPU a partir de memoria del sistema. La cuantización emplea NVFP4/MXFP4 de 4 bits para los expertos, conservando seis matrices por capa en el FP8 original de DeepSeek. El repositorio ocupa 421 GB e incluye un drafter DSpark para decodificación especulativa.

Su relevancia radica en demostrar que un modelo de esta escala (contexto de hasta 524.288 tokens) puede servirse sobre hardware Volta de 2018 con un motor, kernels y scripts propios, descartando todo el stack estándar (Transformers, llama.cpp, Ollama, vLLM convencional). El modelo es solo de texto: la torre de visión no está incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1), con tablas Engram adicionales |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (3 chats concurrentes); 128K medido para prefill |
| Tipos de cuantizacion | NVFP4/MXFP4 (4 bits) en expertos enrutados; FP8 en seis matrices por capa; tablas Engram en 4 bits (original FP8, coseno 0.9934) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | ficheros binarios propios `experts/*.bin` (160 x 1,80 GB), `engram.bin`, `dense.gguf`, `safetensors`, drafter en `drafter/` |
| Experto enrutados | 15.360 (384 por capa x 40 capas), 260 GiB totales |
| Reparto de expertos | 40 % en GPU (128 GiB en 4x32 GB), 60 % en RAM del host |
| Tamaño del repositorio | 421 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Decodificacion especulativa | Sí, drafter DSpark (7,93 GB) + tabla de ranking `coarse-head/` (no usada desde 2026-12-29) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de DeepSeek-V4.1-Flash-1214: 40 capas con 384 expertos enrutados por capa (15.360 en total), a los que se añaden dos tablas Engram (capas 1 y 14) que suman 110,6 GB en el empaquetado. Los expertos enrutados provienen de LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 (@cfb4d6fa), remapeados a una potencia de dos por cada 32 valores en lugar de una escala FP8 por cada 16, sin redondeo adicional, de modo que conservan los valores del checkpoint de DeepSeek a 4 bits. Las seis matrices por capa que no son expertos se mantienen en el FP8 original y se sirven como tensores safetensors, por encima de las copias en `dense.gguf`.

El particionado es fijo: cada una de las cuatro tarjetas recibe un cuarto de los expertos en caliente (ficheros `L00-r0-hot.bin` a `L39-r3-hot.bin`, 160 ficheros de 1,80 GB) y el resto de expertos reside en la RAM del host, calculado por el procesador donde se encuentre. Se denomina "honeypot" porque asume que esa porción de expertos seguirá el flujo de la conversación sin abandonar la CPU. No se ha publicado información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

La inferencia se apoya en decodificación especulativa con el drafter DSpark para absorber la latencia del offload de CPU. El motor, los kernels y los scripts son propios del repositorio de GitHub, no compatibles con vLLM, llama.cpp, Ollama o LM Studio estándar.

## Capacidades

- Generación de texto en inglés, con contexto largo de hasta 524.288 tokens en tres conversaciones concurrentes.
- Razonamiento y generación de código (el benchmark interno reporta 132,6 tokens/s en código, por encima de otras tipologías textuales).
- Decodificación especulativa integrada que reduce el tiempo hasta el primer token de seguimiento en chats largos (0,33 s para preguntas cortas con thinking desactivado).
- Soporte de modo thinking (desactivable, según el benchmark de latencia).
- Sin capacidad multimodal: la torre de visión no se incluye; solo texto.
- Tool calling y uso en agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de modelos de 15.360 expertos sobre GPUs Volta amortizadas: el paquete permite poner en producción un MoE mucho mayor que la VRAM disponible de la máquina aprovechando el offload a RAM del host, con 40 % de expertos en GPU y 60 % en CPU. Adecuado para laboratorios con Tesla V100 existentes que no pueden adquirir Ampere o Hopper.
- Reutilización de infraestructura de centros de datos legacy: 128 GiB de VRAM Volta más 308 GiB de RAM (411 recomendado) y un SSD de ~455 GB son los requisitos, lo que evita la renovación completa del parque GPU para servir un modelo de contexto masivo.
- Procesamiento de documentos largos en inglés: con 524.288 tokens de contexto y 6.804 tokens/s de prefill, se pueden resumir o analizar libros completos, expedientes legales o bases de código extensas en una sola pasada.
- Asistentes conversacionales multi-turno de gran contexto: el pipeline mantiene hasta tres chats simultáneos con contexto completo y, al reutilizar una parte de los expertos en GPU, mantiene el tiempo hasta el primer token en 0,33 s tras un prompt de 128K.
- Investigación sobre cuantización NVFP4/MXFP4 en hardware SM70: el repositorio documenta cómo llevar pesos a 4 bits con un escalado por potencia de dos y mide el impacto en la calidad (coseno de 0,9934 en las tablas Engram), útil para estudiar el trade-off bits-plataforma.
- Pruebas de decodificación especulativa con offload asimétrico: el drafter DSpark y su tabla de ranking permiten evaluar cuánto se gana en latencia cuando los expertos viven parcialmente en CPU, un patrón relevante para servir modelos MoE en clústeres con memoria heterogénea.
- Reproducción de benchmarks sobre hardware concreto: las cifras publicadas (114–133 tokens/s, 6.804 tokens/s de prefill, 19,1–19,5 s para 128K) se obtuvieron con condiciones documentadas (V100-SXM2 32 GB a 200 W, Threadripper PRO de 12 núcleos, temperatura 0), lo que permite comparar sistemáticamente con otras configuraciones de offload.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se han publicado datos de rendimiento medidos el 2026-12-26 sobre cuatro V100-SXM2 32 GB a 200 W, Threadripper PRO de 12 núcleos, temperatura 0, una ejecución por celda:

| Métrica | Valor |
|---|---:|
| Escritura con prompts cortos (mediana por tipo de texto) | 114–133 tokens/s |
| Velocidad en código | 132,6 tokens/s |
| Prefill de 128K tokens | 6.804 tokens/s (19,1–19,5 s) |
| Primer token tras pregunta corta en chat de 128K (thinking off) | 0,33 s |
| Chats concurrentes (hasta 524.288 tokens cada uno) | 3 |

Varios chats concurrentes comparten la velocidad de uno.

## Requisitos de hardware

- VRAM: 4 x 32 GB = 128 GiB en Tesla V100-SXM2 en una única placa NVLink (solo V100-SXM2, no V100-PCIE ni otras Volta).
- Memoria del host: 308 GiB mínimo, 411 GiB recomendado; CPU con ocho núcleos y AVX2.
- Almacenamiento: ~455 GB en SSD, idealmente NVMe, para los 421 GB del repositorio más caché.
- Controlador: NVIDIA 550 a 580.
- No cabe en GPUs de consumo (RTX 4090, etc.): el formato está cortado para cuatro tarjetas y no es cargable por los engines estándar.
- Despliegue: exclusivamente con el motor propio y los scripts del repositorio de GitHub (`scripts/install.sh`, `scripts/model.sh`); no compatible con vLLM, llama.cpp, Ollama, LM Studio ni Transformers.
- Latencia y throughput: según la tabla anterior (114–133 tokens/s de escritura, 6.804 tokens/s de prefill, 0,33 s de TTFT en contexto de 128K).

## Comparativa con modelos similares

La página del autor señala dos alternativas para el mismo checkpoint base: el checkpoint original de DeepSeek y el paquete NVFP4 de LibertAIDAI. Con la información disponible solo se pueden comparar en formato y uso, no en rendimiento del modelo final.

| Aspecto | V100-MegaSpeed-Honeypot-V-4 | DeepSeek-V4.1-Flash-1214 (checkpoint) | LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 |
|---|---|---|---|
| Formato | Ficheros propios `experts/*.bin` + GGUF + safetensors | Checkpoint estándar | Paquete NVFP4 |
| Cuantización | NVFP4/MXFP4 en expertos, FP8 en 6 matrices por capa | FP8 (original) | NVFP4 |
| Tamaño | 421 GB | no disponible | no disponible |
| Hardware objetivo | 4x V100-SXM2 32 GB + RAM host | no disponible | no disponible |
| Engines compatibles | Solo motor propio | Stack estándar (Transformers/vLLM) | no disponible |
| Licencia | MIT | no disponible | no disponible |

## Limitaciones y advertencias

- "No es un checkpoint general": los ficheros están cortados para cuatro V100-SXM2 y dispuestos para su motor; Transformers, llama.cpp, Ollama, LM Studio y vLLM estándar no pueden cargarlo. Para otras máquinas, el autor remite al checkpoint de DeepSeek o al paquete NVFP4 de LibertAIDAI.
- Solo texto: la torre de visión no está incluida.
- Idioma: únicamente inglés según la model card; no disponible el comportamiento en otros idiomas.
- Hardware muy específico: V100-SXM2 en placa NVLink, 308–411 GiB de RAM, CPU con AVX2 y controlador 550–580. Un fallo en cualquier requisito impide el despliegue.
- Dependencia crítica del offload a CPU: el 60 % de los expertos se calcula en RAM; el rendimiento real puede degradarse si el flujo de expertos no se comporta como espera el "honeypot" o si la memoria del host está bajo presión.
- Licencia MIT declarada, pero el modelo base y los pesos pueden estar sujetos a las condiciones del checkpoint de DeepSeek; no se documentan restricciones adicionales en la información disponible.
- `coarse-head/` (55 MB) está en el repositorio pero el servidor no lo usa desde el 2026-12-29: posible confusión sobre qué ficheros son necesarios.
- Riesgo de alucinación y sesgos: no disponible información específica en la documentación.
- Los benchmarks publicados miden velocidad, no calidad del modelo; no hay evaluaciones de MMLU, HumanEval u otras.
- El repositorio se llamaba Volta 4X AmPLIfy hasta el 28 de diciembre de 2026: los enlaces y descargas antiguos redirigen aquí, lo que puede dificultar la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4
- Repositorio GitHub: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4
- Tablas de rendimiento: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4/blob/main/docs/speed.md
- Requisitos completos: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4#what-it-needs
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete NVFP4 de LibertAIDAI: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Página del autor: https://proprietarylegal.ai
- PLI Labs: https://proprietarylegal.ai/labs.html
