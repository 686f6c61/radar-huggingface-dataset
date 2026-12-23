# rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality

## Resumen

DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality es un paquete de inferencia listo para usar del modelo Qwen4-35B-A3B en su variante sin censura (uncensored/abliterated), publicado por el usuario rororova y orientado especificamente a hardware NVIDIA DGX Spark con GPU GB10. El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, multimodal (image-text-to-text) y con soporte de herramientas.

La aportacion principal de este repositorio no es el modelo en si, sino la receta de cuantizacion y el motor de inferencia: expertos enrutados en 4 bits NVFP4 y capas densas en 8 bits, combinados con decodificacion especulativa MTP (el propio cabezal draft de Qwen4) y n-gram drafting, lo que permite alcanzar unos 112 tokens/s en un unico DGX Spark frente a los ~50 tokens/s de llama.cpp con Q8_0, manteniendo una perplejidad de 4,716 frente a la referencia de 4,712.

Es relevante ahora porque demuestra que un MoE de 35B puede servirse en local con calidad casi de referencia en un equipo de escritorio con 128 GB de memoria unificada, con API compatible con OpenAI y despliegue en tres comandos, lo que baja la barrera para laboratorios y desarrolladores que quieren modelos sin filtros de contenido en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y atencion estandar; 256 expertos, 8 activos por token; cabezal MTP para decodificacion especulativa |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas tras un documento de 8K tokens y un corpus de perplejidad de 261K tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados; 8 bits en capas densas (atencion, atencion lineal, experto compartido, cabecera de salida); cache KV en 8 bits. Existe una variante "Fastest" con todo en 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del motor Infernix (repositorio de 43,6 GB); no se distribuye en safetensors ni GGUF |
| Hardware objetivo | NVIDIA DGX Spark / GB10 (ASUS Ascent GX10, Dell Pro Max GB10), DGX OS o Ubuntu 24.04, CUDA 13.0+, ~49 GB de disco libre y ~70 GB de memoria libre |
| Interfaz | API compatible con OpenAI en http://127.0.0.1:8000/v1, nombre de modelo qwen4-35b-a3b-uncensored |
| Multimodalidad | Si (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 35B parametros con 3B activos, que combina capas de atencion estandar con capas de atencion lineal y un experto compartido, segun se deduce de la descripcion de las capas densas del repositorio. Los 256 expertos enrutados se activan de 8 en 8 por token, lo que explica que solo se lean una fraccion de los pesos en cada paso de decodificacion y que la cuantizacion agresiva de los expertos tenga un impacto reducido en la calidad.

El proceso de uncensoring proviene del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, que modifico 78 tensores respecto al Qwen4 original. Esta build reutiliza los expertos NVFP4 de RadixArk sin cambios y re-cuantiza las 26 capas de expertos afectadas por la edicion, manteniendo el mismo error de cuantizacion (0,086). La aceleracion proviene de tres tecnicas combinadas: decodificacion especulativa con el cabezal MTP propio de Qwen4, n-gram drafting y kernels optimizados para GB10, junto con cache KV de 8 bits. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles con razonamiento y codigo: la model card reporta 12/12 tareas de programacion superadas en pruebas unitarias a temperatura 0.
- Soporte multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling: 4/4 llamadas a herramientas correctas en las comprobaciones funcionales.
- Comportamiento sin censura: 0/8 rechazos en prompts limite que el Qwen4 de serie rechaza.
- Decodificacion especulativa integrada mediante el cabezal MTP del propio modelo, mas n-gram drafting.
- Servidor compatible con OpenAI, lo que facilita la integracion con clientes y frameworks existentes.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Asistente de programacion local: el modelo supera 12/12 tareas de codigo con pruebas unitarias y alcanza 112 tokens/s en codigo, por lo que es adecuado para autocompletado, generacion de funciones y revision de codigo en un flujo de trabajo sin conexion a la nube.
- Agentes con tool calling en infraestructura propia: con 4/4 llamadas a herramientas correctas y API compatible con OpenAI, se puede conectar a frameworks de agentes que esperen el esquema OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos: la model card mide 96 tokens/s tras un documento de 8K tokens, lo que lo hace viable para resumen y extraccion sobre documentos extensos en un unico equipo.
- Analisis de imagenes en local: al ser un modelo image-text-to-text, puede describir capturas, diagramas o documentos escaneados sin enviar datos a terceros.
- Investigacion sobre alineacion y censura: al estar abliterated y sin rechazos en prompts limite, sirve para estudiar comportamiento de modelos sin filtros, red teaming y evaluacion de sesgos.
- Servicio multiusuario de baja concurrencia: el repositorio reporta 189 tokens/s totales con 4 usuarios y 228 tokens/s con 6, suficiente para un equipo pequeno o un laboratorio.
- Despliegue en entornos aislados: al ejecutarse en un DGX Spark con Docker y sin sudo, encaja en escenarios con requisitos de soberania de datos o sin acceso a Internet.

## Benchmarks y rendimiento

Rendimiento de decodificacion (un DGX Spark, temperatura 0, respuestas de 768 tokens, herramienta speedbench.py):

| Configuracion | Codigo (tok/s) | Prosa (tok/s) | Tras documento de 8K (tok/s) |
|---|---:|---:|---:|
| Este repo, 1 usuario | 112 | 96 | 96 |
| Este repo, total con 4 usuarios | 189 | no disponible | no disponible |
| Este repo, total con 6 usuarios | 228 | no disponible | no disponible |
| Build "Fastest", 1 usuario | 138 | 115 | 121 |
| llama.cpp Q8_0, 1 usuario | ~50 | ~50 | no disponible |

Calidad (perplejidad con infernix-perplexity sobre un corpus de 261K tokens):

| Build | Perplejidad | KL medio | Coincidencia top-1 |
|---|---:|---:|---:|
| Referencia (expertos NVFP4, resto 16 bits, KV 16 bits) | 4,712 | no disponible | no disponible |
| NVFP4 exacto + KV 8 bits (suelo) | 4,713 | 0,0112 | 96,1% |
| Este repo (Fast + High Quality) | 4,716 | 0,0136 | 95,6% |
| Build "Fastest", A4=0 | 4,759 | 0,0415 | 92,1% |
| Build "Fastest", A4=1 | 4,794 | 0,0657 | 90,2% |

Comprobaciones funcionales a temperatura 0: 12/12 tareas de codigo, 4/4 llamadas a herramientas, 0/8 rechazos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA DGX Spark con GB10 (o equipos equivalentes como ASUS Ascent GX10 o Dell Pro Max GB10). No esta pensado para GPU consumer tipo RTX 4090 ni para A100/H100 con este formato de pesos.
- Memoria: aproximadamente 70 GB libres durante la ejecucion sobre los 128 GB de memoria unificada del GB10. Los pesos BF16 originales (114 GB) apenas caben y dejan poco margen para contexto.
- Disco: unos 49 GB libres; el repositorio ocupa 43,6 GB.
- Software: DGX OS o Ubuntu 24.04, driver CUDA 13.0+, usuario en el grupo docker. La instalacion compila el motor en Docker (unos 20 minutos, una sola vez) y no requiere sudo.
- Despliegue: motor Infernix con scripts install.sh y serve.sh; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio. El arranque tarda entre 1 y 3 minutos y la descarga e instalacion completas unos 25 minutos.
- Latencia y throughput: 112 tokens/s con un usuario en codigo, 96 en prosa, 96 tras un documento de 8K; 189 tokens/s totales con 4 usuarios y 228 con 6.

## Comparativa con modelos similares

| Modelo / build | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B Uncensored, Fast + High Quality) | 35B totales, 3B activos | No disponible | 112 tok/s en 1 DGX Spark; perplejidad 4,716 | Apache 2.0 | Hugging Face, formato Infernix |
| Build "Fastest" del mismo autor | 35B totales, 3B activos | No disponible | 138 tok/s; perplejidad 4,759-4,794 | Apache 2.0 | Hugging Face, formato Infernix |
| Qwen4-35B-A3B en llama.cpp Q8_0 | 35B totales, 3B activos | No disponible | ~50 tok/s en 1 DGX Spark | Apache 2.0 (modelo base) | GGUF |
| Qwen4-35B-A3B en BF16 | 35B totales, 3B activos | No disponible | Apenas cabe en 128 GB; 4x bytes por token | Apache 2.0 (modelo base) | Safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos de la misma categoria con los que contrastar.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): no rechaza prompts limite que el modelo original si rechaza, lo que implica riesgo de generar contenido inapropiado, ilegal o danino. Requiere politicas de uso y filtros externos en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier LLM, puede inventar hechos, especialmente fuera del ingles.
- Solo soporta ingles segun la metadata; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica; las mediciones solo cubren hasta 8K tokens de entrada y un corpus de 261K tokens para perplejidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base modificado puede heredar obligaciones o restricciones adicionales no detalladas en esta ficha.
- Dependencia fuerte de hardware: el formato de pesos es especifico de Infernix y del GB10; no hay pesos GGUF ni safetensors en este repositorio, lo que dificulta migrar a otras GPUs.
- La cuantizacion de 8 bits en capas densas introduce una deriva pequena pero medible (KL 0,0136 frente al suelo de 0,0112; coincidencia top-1 del 95,6%).
- El proceso de instalacion compila el motor en Docker y requiere CUDA 13.0+; versiones anteriores del driver no son compatibles.
- El repositorio tiene un numero bajo de descargas (556) y likes (6), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Repositorio principal: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Build "Fastest": https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release previo del mismo autor para DGX: https://huggingface.co/rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference
