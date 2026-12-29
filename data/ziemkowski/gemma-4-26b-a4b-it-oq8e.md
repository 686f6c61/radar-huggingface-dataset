# ziemkowski/gemma-4-26B-A4B-it-oQ8e

## Resumen

`ziemkowski/gemma-4-26B-A4B-it-oQ8e` es una cuantizacion de precision mixta del modelo Gemma 4 26B-A4B en su variante instruct (`it`), generada con la herramienta oQ (oMLX v0.8.9) y publicada por el usuario ziemkowski en Hugging Face. El checkpoint esta empaquetado en formato MLX, pensado para ejecutarse en el framework MLX de Apple Silicon, y no es un modelo entrenado desde cero sino una redistribucion cuantizada de la familia Gemma 4.

El nombre indica una arquitectura de mezcla de expertos (MoE) con 26B de parametros totales y 4B activos: la model card confirma un total logico de 25.806B de pesos, de los cuales 25.236B corresponden al modelo de lenguaje y 0.570B a la torre de vision, lo que confirma que es un modelo multimodal (texto e imagen). La cuantizacion aplica 8 bits afine con grupo 64 al 97,748% de los pesos y mantiene en BF16 el 2,252% restante, con una media efectiva de 8,669 bits por peso y un almacenamiento total de 26,043 GiB (27,964 GB).

La relevancia practica es acotada pero clara: permite ejecutar un modelo multimodal de ~26B (con ~4B activos por token) en equipos Apple Silicon con memoria unificada limitada, a un coste de almacenamiento de unos 28 GB, sin requerir infraestructura de GPU dedicada. La ficha se limita a los datos disponibles en la model card; el resto de campos se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (modelo de lenguaje + torre de vision), segun el nombre `26B-A4B-it`; detalles de capas y configuracion no disponibles |
| Parametros totales | 25.806B logicos (25.236B lenguaje + 0.570B vision) |
| Parametros activos | ~4B (inferido del sufijo A4B del nombre; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: 8 bits afine grupo 64 (97,748% de los pesos, 8,50 bits/peso) + BF16 (2,252% de los pesos, 16 bits/peso); media efectiva 8,669 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 28,0 GB (26,043 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint deriva de Gemma 4 26B-A4B-it, un modelo de mezcla de expertos con torre de vision, cuantizado y redistribuido por ziemkowski mediante oQ (oMLX v0.8.9). La distribucion de bits documentada por el autor es la siguiente: 25.225B de pesos en cuantizacion afine de 8 bits con grupo de 64 elementos (24,961 GiB, 8,50 bits/peso efectivos) y 0.581B de pesos conservados en BF16 (1,082 GiB, 16 bits/peso), lo que da una media efectiva de 8,669 bits/peso sobre 25.806B de pesos logicos.

Por componente, el modelo de lenguaje ocupa 26,824 GB (24,982 GiB) y la torre de vision 1,139 GB (1,061 GiB). La model card no documenta el proceso de entrenamiento original, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; toda esa informacion es no disponible. Tampoco se describen innovaciones de decodificacion (speculative decoding, attention lineal, etc.) ni el metodo exacto de cuantizacion mas alla de la precision mixta afine.

## Capacidades

- Generacion de texto y razonamiento conversacional, dado que la variante es instruct (`it`).
- Procesamiento multimodal de imagenes: el checkpoint incluye una torre de vision de 0.570B de parametros.
- Capacidad de mezcla de expertos con ~4B de parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 26B.
- Capacidades concretas de tool calling, function calling, razonamiento multi-paso y uso como agente: no documentadas en la model card (no disponible).
- Idiomas soportados: no disponible.
- Modo de razonamiento (thinking mode): no disponible.

## Casos de uso

- Ejecucion local en macOS sobre Apple Silicon: al estar en formato MLX con 26,043 GiB de almacenamiento, el modelo cabe en equipos Mac con 32 GB o 64 GB de memoria unificada y permite inferencia local sin GPU dedicada. Es adecuado porque MLX esta optimizado para el chasis hardware de Apple.
- Prototipado de asistentes multimodales en escritorio: la presencia de torre de vision permite procesar imagenes acompanadas de instrucciones de texto en local, utiles para demos de analisis de capturas o documentos antes de escalar a produccion.
- Evaluacion comparativa de cuantizacion: el checkpoint documenta con detalle la distribucion de bits por grupo y la compresion lograda (de BF16 a 8,669 bits/peso efectivos), por lo que es un buen punto de partida para medir la perdida de calidad frente al modelo original en una tarea concreta.
- Investigacion academica con requisitos de privacidad: al ejecutarse sobre hardware propio, evita enviar prompts e imagenes a servicios en la nube, algo relevante para experimentos con datos sensibles.
- Generacion de codigo asistida en local: aunque la model card no documenta benchmarks de codigo, la variante instruct y el tamano activo (~4B) son compatibles con autocompletado y chat de programacion en el editor si se dispone de memoria suficiente.
- Integracion en pipelines de desarrollo sobre Mac: con la libreria MLX se puede exponer el modelo como servicio local para pruebas de integracion y validacion de prompts, sin coste de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de cuantizacion y almacenamiento (bits/peso efectivos, GiB por componente), no de calidad (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Memoria: el checkpoint ocupa 26,043 GiB (27,964 GB), por lo que se necesita una maquina con al menos 32 GB de memoria unificada/VRAM para cargarlo, y con margen comodo (48-64 GB) si se quiere contexto largo y decodificacion en paralelo.
- Plataforma objetivo: Apple Silicon (M-series) con el framework MLX, dado que el formato del repo es MLX/safetensors y la libreria declarada es `mlx`.
- GPU NVIDIA/CUDA: no disponible; el formato MLX no esta pensado para CUDA, aunque las safetensors podrian convertirse con herramientas externas no documentadas en la model card.
- Opciones de despliegue: MLX (libreria declarada). vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint (no disponible) y ademas esperarian formatos GGUF o pesos HF estandar, no MLX.
- Latencia y throughput: no disponibles. El tamano activo (~4B parametros, segun el sufijo A4B) sugiere coste por token mas bajo que un modelo denso de 26B, pero sin mediciones publicadas no se puede cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| `ziemkowski/gemma-4-26B-A4B-it-oQ8e` | 25.806B totales (~4B activos, segun nombre) | no disponible | MLX, safetensors | no disponible | Cuantizacion oQ 8 bits + BF16; torre de vision incluida |
| Gemma 4 26B-A4B-it original | no disponible en la informacion | no disponible | pesos HF estandar | no disponible | Modelo base del que deriva; no disponible en esta busqueda |
| Otras cuantizaciones comunitarias de Gemma 4 26B-A4B-it | no disponible | no disponible | no disponible | no disponible | No se ha recuperado informacion de alternativas concretas |

No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada; la comparativa se limita al checkpoint cuantizado y a su modelo origen.

## Limitaciones y advertencias

- La model card no declara licencia. Antes de cualquier uso comercial es obligatorio verificar la licencia del modelo Gemma 4 original y los terminos de la herramienta oQ; sin esa verificacion, el uso comercial debe considerarse no autorizado.
- No hay evaluaciones de calidad publicadas: la cuantizacion a ~8,669 bits/peso puede introducir degradacion en tareas sensibles (matematicas, codigo, seguimiento de instrucciones), y no existe evidencia en el repo de que no lo haga.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la consulta (2026-12-28): es un checkpoint sin comunidad que lo valide, por lo que no debe tratarse como referencia estable en produccion.
- El alcance del recuento de parametros no esta verificado por Hugging Face; los datos de 25.806B provienen de la model card del autor.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente compatible con stacks CUDA como vLLM o TGI.
- Riesgo de alucinacion, sesgos conocidos y comportamiento multilingue: no documentados en la model card, por lo que deben evaluarse empiricamente antes de produccion.
- La confianza en sistemas agente o tool calling no esta respaldada por documentacion alguna en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/ziemkowski/gemma-4-26B-A4B-it-oQ8e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
