# syvai/Qwen4-35B-A3B-HyperQwen

## Resumen

Qwen4-35B-A3B-HyperQwen es una redistribución cuantizada del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario syvai bajo el paraguas del proyecto HyperQwen. Su objetivo es hacer viable la inferencia de un modelo MoE de gran tamaño en una única GPU de consumo de 24 GB, en concreto una RTX 3090. Para ello combina varias técnicas de cuantización: los expertos enrutados se mantienen en NVFP4 (tal como los publicó RadixArk), las capas densas y el LM head pasan a int8 weight-only, el embedding de tokens a NVFP4 y las proyecciones GDN de cada capa a int4 mediante GPTQ.

El modelo base es la versión NVFP4 de RadixArk (RadixArk/Qwen4-35B-A3B-NVFP4), a su vez derivada del Qwen/Qwen4-35B-A3B original. La nomenclatura "35B-A3B" indica un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token, aunque el recuento real de safetensors asciende a 56.376.690.595 parámetros, presumiblemente por la inclusión de la tabla PLE de n-gramas y la capa MTP.

La relevancia de esta ficha radica en su enfoque de despliegue: no es un modelo nuevo, sino un empaquetado de pesos optimizado para un stack muy concreto (vLLM nightly con parches propios). El autor reporta cifras de rendimiento notables en una RTX 3090 a 270 W: unos 2.820 tok/s agregados con 96 peticiones concurrentes, y 230 tok/s en prosa, 400 en matemáticas y código y 589 en problemas de HumanEval para un solo usuario.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4), con capa MTP y tabla PLE de n-gramas |
| Parametros totales | 56.376.690.595 (recuento de safetensors); denominación comercial 35B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, embedding, MTP), int8 weight-only ModelOpt INT8_PB_WO grupos de 128 (capas densas y LM head), int4 GPTQ (proyecciones GDN) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards principales + sidecars `ple-ngram.safetensors` y `w4_gptq.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B original: un transformer con mezcla de expertos en el que solo se activa una fracción reducida de los parámetros por token (aproximadamente 3B de 35B). El modelo incorpora además una capa MTP (multi-token prediction) y una tabla PLE de n-gramas de 20,5 GB que permanece en memoria de host. Esta ficha no aporta detalles sobre el dataset de preentrenamiento original, el número de tokens vistos ni las etapas de alineación (RLHF/DPO) del modelo base; esa información correspondería a la model card de Qwen.

El trabajo de syvai consiste exclusivamente en la conversión y cuantización de los pesos. Partiendo de RadixArk/Qwen4-35B-A3B-NVFP4 en la revisión `b5e5f103`, se aplicó el conversor `qwen4/scripts/convert_q4.py` con las opciones `--mtp quant --lm-head int8 --embed nvfp4 --dense int8`. El sidecar int4 de las proyecciones GDN se generó con `w4_calibrate.py` y `gptq_w4.py`, calibrado sobre 311.366 tokens procedentes de fragmentos de 14 libros de Project Gutenberg, artículos de Wikipedia en ocho idiomas, código Python y documentos Markdown. La cuantización NVFP4 original fue realizada por RadixArk con NVIDIA Model Optimizer.

## Capacidades

- Generación de texto en modo `text-generation`, incluyendo prosa, matemáticas y código, según las métricas de velocidad reportadas por el autor.
- Razonamiento y resolución de problemas de código: el autor mide rendimiento específico sobre problemas de HumanEval.
- Decodificación especulativa mediante un drafter DFlash2 opcional (657 tok/s frente a 589 tok/s en HumanEval según la model card).
- Predicción multi-token (MTP) para el modo de un solo usuario, orientado a minimizar la latencia de la primera respuesta.
- Servicio concurrente de múltiples peticiones mediante el modo `conc`, con unos 2.820 tok/s agregados en 96 peticiones simultáneas.
- API compatible con OpenAI a través de `vllm serve`, lo que facilita la integración con clientes existentes.
- Capacidades multilingües: no disponibles en la información proporcionada (la calibración incluyó ocho idiomas, pero no se documenta el soporte real del modelo).
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de gran tamaño en hardware de consumo: el caso principal es servir Qwen4-35B-A3B en una única RTX 3090 de 24 GB, algo imposible con los pesos en precisión completa o en formatos estándar de 16 bits. El empaquetado NVFP4 + int8 + int4 reduce el peso en GPU a unos 21,7 GB más el sidecar int4 de 1,1 GB.
- Generación de código asistida en local: con 400 tok/s en código y 589 tok/s en HumanEval para un solo usuario, es adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión a la nube.
- Razonamiento matemático interactivo: la velocidad de 400 tok/s en matemáticas permite cadenas de razonamiento largas con baja latencia percibida, útil en asistentes de tutoría o resolución de problemas paso a paso.
- Servicio de chat multiusuario en una sola tarjeta: el modo `conc` con 96 peticiones concurrentes y 2.820 tok/s agregados lo hace viable para equipos pequeños o demos públicas con tráfico moderado.
- Prototipado e investigación en cuantización: al incluir los scripts de conversión, calibración GPTQ y el stack de parches, sirve como banco de pruebas reproducible para estudiar el impacto de NVFP4, int8 e int4 en un MoE real.
- Evaluación de decodificación especulativa: la integración del drafter DFlash2 y de la capa MTP permite medir en condiciones reales la ganancia de latencia de estas técnicas sobre un modelo de 35B.
- Inferencia en entornos con restricciones de red o privacidad: al ejecutarse íntegramente en local con vLLM, los datos no salen de la máquina, lo que encaja en casos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, GSM8K, etc.). Solo se reportan métricas de velocidad medidas por el autor en una RTX 3090 a 270 W:

| Metrica | Valor |
|---|---|
| Throughput agregado (96 peticiones concurrentes, modo `conc`) | ~2.820 tok/s |
| Velocidad un usuario, prosa | 230 tok/s |
| Velocidad un usuario, matemáticas y código | 400 tok/s |
| Velocidad un usuario, HumanEval | 589 tok/s |
| Velocidad un usuario, HumanEval con drafter DFlash2 | 657 tok/s |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM: una única GPU NVIDIA de 24 GB es suficiente según el autor; los pesos principales ocupan 21,7 GB y el sidecar int4 añade 1,1 GB.
- Memoria de host: 40 GB libres, necesarios en parte para la tabla PLE de n-gramas de 20,5 GB que permanece en RAM.
- Disco: 45 GB libres para el repositorio completo (43,2 GB de tamaño de repo).
- GPU recomendadas: RTX 3090 (configuración de referencia del autor); otras tarjetas de 24 GB como RTX 4090 o A10G no están documentadas en la información disponible.
- Controladores: driver compatible con CUDA 13.
- Despliegue: exclusivamente mediante vLLM nightly con la serie de parches del directorio `qwen4/` del repositorio HyperQwen. Stock vLLM, SGLang y transformers no leen estos formatos.
- Opciones de servicio: Docker Compose (`qwen4/docker-compose.yml`, modos `conc` y `mtp`) o entorno virtual con `uv` y `nvcc` en el PATH (`qwen4/install.sh` y `qwen4/serve.sh`).
- API: `vllm serve` expone la API compatible con OpenAI en `127.0.0.1:8000` con el nombre de modelo `qwen4`.
- Latencia y throughput: ver tabla de benchmarks; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HyperQwen (esta ficha) | ~35B (56,4B en safetensors), ~3B activos | no disponible | NVFP4 + int8 + int4 GPTQ | Apache-2.0 | Solo vLLM nightly con parches HyperQwen; 1 GPU de 24 GB |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~35B, ~3B activos | no disponible | NVFP4 | Apache-2.0 | Stack NVFP4 compatible; requiere más VRAM que esta versión |
| Qwen/Qwen4-35B-A3B (original) | ~35B, ~3B activos | no disponible | BF16/FP16 (presumiblemente) | Apache-2.0 | vLLM, SGLang, transformers; no cabe en 24 GB |

La comparativa se limita a la cadena de derivación del propio modelo, ya que la información proporcionada no incluye datos de modelos alternativos de otros fabricantes. No se dispone de resultados de benchmarks de calidad que permitan comparar rendimiento entre estas variantes; la diferencia principal es de formato de pesos y requisitos de hardware.

## Limitaciones y advertencias

- Dependencia de un stack no estándar: los pesos solo cargan en una versión nightly de vLLM con los parches del repositorio HyperQwen. No funcionan en vLLM estándar, SGLang ni transformers, lo que limita la portabilidad y complica el mantenimiento a largo plazo.
- Naturaleza experimental: al tratarse de una cuantización de terceros sobre una versión nightly, no hay garantía de estabilidad, soporte ni actualizaciones por parte de Qwen.
- Posible degradación por cuantización: la combinación de NVFP4, int8 weight-only e int4 GPTQ puede introducir pérdida de calidad frente al modelo original en BF16, especialmente en tareas sensibles a la precisión numérica. No se han publicado evaluaciones de calidad que lo cuantifiquen.
- Sesgos: no disponibles en la información proporcionada; se heredan los del modelo base Qwen4-35B-A3B, que no se documentan en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a los modelos de lenguaje y no se han publicado métricas específicas.
- Idiomas: no se documenta el soporte multilingüe real, pese a que la calibración GPTQ usó textos en ocho idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen y de la cuantización NVFP4 de RadixArk, que el autor declara compatibles con Apache-2.0.
- Requisitos de memoria de host: los 40 GB de RAM libre y la tabla PLE de 20,5 GB en host son un requisito que puede pasar desapercibido en servidores con poca memoria.
- Contexto: no disponible; no se puede evaluar su idoneidad para tareas de ventana larga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/syvai/Qwen4-35B-A3B-HyperQwen
- Modelo base (Qwen original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Documentación del track Qwen4 (mediciones y receta): https://github.com/syv-ai/HyperQwen/blob/main/qwen4/README.md
