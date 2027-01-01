# SLM-Records/BananaMind__BananaMind-1.5-Base

## Resumen

BananaMind-1.5-Base es un modelo de lenguaje causal de pequeno tamano (75.054.720 parametros) entrenado desde cero por SLM-Records (BananaMind) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer decoder-only de estilo Llama, con 12 capas, atencion con query agrupada (GQA) y una ventana de contexto de 4096 tokens.

El modelo se presenta como la primera incursion completamente preentrenada de su autor en la categoria de modelos medianos, orientada al idioma ingles y a un uso generalista de generacion de texto. El entrenamiento se realizo sobre aproximadamente 27.000 millones de tokens de texto web de estilo FineWeb-Edu, con un tokenizador BPE de 32.000 entradas entrenado especificamente para este proyecto.

Su relevancia practica es limitada pero clara: se trata de un punto de partida compacto y ligero (0,2 GB en el repositorio de pesos) pensado para experimentacion, investigacion sobre entrenamiento desde cero y despliegues en hardware modesto. El autor indica que trabajos posteriores, incluida una version ajustada por instrucciones, estan en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parametros totales | 75.054.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 12 capas, tamano oculto 640, tamano intermedio 1728, 10 cabezas de atencion, 5 cabezas clave-valor (GQA), activacion SiLU, RMSNorm y embeddings de entrada y salida atados.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de un transformer causal de solo decodificador al estilo Llama, con attention de query agrupada (grouped-query attention). El vocabulario de 32.000 tokens proviene de un tokenizador BPE a nivel de byte entrenado a medida, y la ventana de contexto efectiva es de 4096 tokens.

El preentrenamiento se llevo a cabo con BF16 sobre aproximadamente 27.000 millones de tokens de texto web en ingles de estilo FineWeb-Edu, entrenado desde cero. El autor menciona un coste de entrenamiento de 103,31 dolares y el uso de una GPU RTX Pro 6000. No se documentan en la informacion disponible fases de alineamiento como RLHF o DPO: se trata de un modelo de base, no de un modelo ajustado por instrucciones.

## Capacidades

- Generacion de texto en ingles mediante modelizacion autorregresiva con ventana de 4096 tokens.
- Continuacion de texto y prediccion de siguiente token; es un modelo base, por lo que no tiene comportamiento de asistente conversacional nativo.
- Capacidad de razonamiento y matematicas elemental, evaluada mediante ArithMark-2.0 (26,68%), con resultados modestos.
- No hay soporte documentado de tool calling ni de function calling en la informacion disponible.
- No hay soporte documentado de agentes ni de razonamiento multietapa.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se reportan capacidades de vision, audio ni modo de razonamiento especial (thinking).

## Casos de uso

- Experimentacion e investigacion sobre preentrenamiento: el modelo sirve como referencia reproducible para estudiar el efecto del tamano, el numero de tokens y la arquitectura en modelos de 75M, util en laboratorios academicos y cursos de formacion en IA.
- Ajuste fino (fine-tuning) como base para tareas especificas: partiendo de los pesos en safetensors y el tokenizador BPE, se puede adaptar a tareas concretas de generacion o clasificacion con hardware modesto.
- Prototipos rapidos de generacion de texto en maquina local: al ocupar poco espacio (repositorio de 0,2 GB) y tener 75M de parametros, puede ejecutarse en CPU o en GPU de consumo para pruebas de concepto de generacion de texto en ingles.
- Evaluacion de pipelines de generacion (decodificacion, muestreo, temperatura, top-p): el modelo sirve para probar configuraciones de generacion y elementos como `do_sample` o `max_new_tokens` en un entorno de bajo coste.
- Docencia sobre tokenizadores y arquitectura de transformers: la combinacion de GQA, RMSNorm, SiLU y embeddings atados con un tokenizador BPE a nivel de byte permite ilustrar con un modelo pequeno los detalles de implementacion.
- Linea base de comparacion: el rendimiento publicado en HellaSwag, ARC y PIQA lo convierte en una linea base util para comparar modelos pequenos propios frente a una referencia conocida.
- Generacion de texto de continuacion en aplicaciones de demostracion: puede usarse en demos de prompt completion en ingles donde no se requiera alta calidad ni razonamiento complejo.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-2.0 | Media |
|---|---:|---:|---:|---:|---:|---:|
| BananaMind-1.5-Base | 30,91% | 42,38% | 23,98% | 60,55% | 26,68% | 36,90% |
| Gemma 3 IT 270M | 37,70% | no disponible | no disponible | 66,20% | no disponible | no disponible |
| Zupra-1.6-Instruct-Ultra-Exp | 29,66% | 34,41% | 25,51% | 59,74% | 30,44% | 35,95% |
| KeyLM 75M | 29,66% | 35,73% | 23,98% | 60,50% | 25,80% | 35,13% |
| GPT-2 124M | 31,26% | 39,35% | 22,35% | 62,08% | 26,48% | 36,30% |

En esta tabla, BananaMind-1.5-Base obtiene una media de 36,90%, por delante de KeyLM 75M, GPT-2 124M y Zupra-1.6 en la media reportada, aunque por debajo de Gemma 3 IT 270M en HellaSwag y PIQA (sin datos completos para este ultimo en la informacion disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: con 75M de parametros, en FP16/BF16 el modelo requiere menos de 1 GB de VRAM; en cuantizacion de 4 u 8 bits (cuando este soportada por la libreria de despliegue) se reduce aun mas.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en una RTX Pro 6000; para inferencia basta cualquier GPU moderna con CUDA, incluidas GPU de consumo (por ejemplo, serie RTX 4090/3060 y superiores).
- Cabe en GPU de consumo sin problema dado su tamano; tambien es viable en CPU para pruebas con baja latencia.
- Opciones de despliegue: el ejemplo de la model card usa la libreria `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` en PyTorch; no se documentan en la informacion disponible despliegues concretos con vLLM, llama.cpp, Ollama o TGI, aunque el tamano del modelo es compatible con estas herramientas.
- Latencia y throughput: no hay cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (media) | Disponibilidad |
|---|---|---|---|---|---|
| BananaMind-1.5-Base | 75,05M | 4096 | Apache 2.0 | 36,90% | Hugging Face (safetensors) |
| GPT-2 124M | 124M | 1024 (no disponible en esta ficha) | MIT (no confirmado en esta ficha) | 36,30% | Ampliamente disponible |
| KeyLM 75M | 75M | no disponible | no disponible | 35,13% | no disponible |
| Gemma 3 IT 270M | 270M | no disponible | no disponible | no disponible (solo HellaSwag y PIQA) | no disponible |

En la comparativa, BananaMind-1.5-Base iguala o supera en media a GPT-2 124M con menos parametros y con una ventana de contexto de 4096 tokens, y queda por delante de KeyLM 75M y Zupra-1.6 en la media de las cinco pruebas reportadas. Frente a Gemma 3 IT 270M, los datos disponibles no permiten una comparacion completa, aunque en HellaSwag y PIQA Gemini 3 IT 270M muestra valores superiores.

## Limitaciones y advertencias

- Modelo base: no esta ajustado por instrucciones, por lo que no debe esperarse un comportamiento de asistente ni seguir ordenes complejas sin fine-tuning adicional.
- Riesgo de alucinacion: al ser un modelo de base entrenado sobre texto web, puede generar contenido factualmente incorrecto; no es fiable para tareas de precision.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en otros idiomas no esta garantizado.
- Contexto limitado a 4096 tokens: no adecuado para documentos muy largos sin tecnicas adicionales.
- Rendimiento modesto en razonamiento aritmetico (26,68% en ArithMark-2.0) y en ARC-Challenge (23,98%), lo que limita su uso en tareas que requieran razonamiento complejo.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo tan pequeno y de base conviene validar el comportamiento antes de integrarlo en produccion.
- Datos de introspeccion limitados: no se documentan cuantizaciones disponibles ni soporte de despliegue en llama.cpp/vLLM; conviene verificar la compatibilidad antes de usarlo en produccion.
- Modelo muy reciente (creado el 31 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta; no existe ecosistema ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-1.5-Base
- Modelo en Hugging Face (referencia del autor): https://huggingface.co/BananaMind/BananaMind-1.5-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio del autor (referencias de la ficha): SLM-Records en Hugging Face
- Benchmarks y capturas: `benchmarks.png` y `chart_parameter_size.png` incluidos en el repositorio del modelo
