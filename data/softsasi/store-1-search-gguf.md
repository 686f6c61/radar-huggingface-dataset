# Softsasi/Store-1-Search-GGUF

## Resumen

Store-1-Search-GGUF es la distribucion cuantizada en formato GGUF del modelo Softsasi/Store-1-Search, un fine-tune de Qwen3.5-0.8B desarrollado por Softsasi (Bangladesh) y orientado especificamente a busqueda semantica de productos, reranking y expansion de consultas en entornos de comercio electronico. El modelo resuelve un problema muy concreto: convertir consultas de usuario en ingles, bengali y banglish (bengali romanizado) en salidas JSON estructuradas que un motor de busqueda pueda consumir directamente, con adherencia estricta a un esquema predefinido.

La relevancia de esta release radica en su tamano: 772.845.888 parametros (menos de 0,8B), lo que permite desplegarlo en CPU, dispositivos edge y microservicios con menos de 1 GB de RAM. El autor reporta una mejora sustancial frente al modelo base sin fine-tunear en la tarea especifica: del 0% al 100% de adherencia al esquema JSON y del 0% al 86% de precision en la tarea multilingue sobre un conjunto de validacion de 50 casos.

Se distribuye en dos cuantizaciones principales (Q4_K_M de 547 MB y Q8_0 de 834 MB) mas un proyector multimodal F16-mmproj de 205 MB heredado del contenedor Qwen3_5, que el autor indica que no es necesario para la busqueda de texto. La licencia es Apache 2.0 y los pesos estan disponibles publicamente en Hugging Face, Ollama y Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (547 MB), Q8_0 (834 MB), F16-mmproj (205 MB, proyector multimodal) |
| Idiomas soportados | Ingles (en), bengali (bn), banglish (romanizacion del bengali) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen 3.5, y se ha fine-tuneado sobre el dataset Softsasi/Store-1-Search-Dataset (990 filas, declarado libre de PII). El checkpoint publicado corresponde al paso 40 de entrenamiento, seleccionado por ser el de menor perdida de validacion (0,1889). El fine-tune se ha fusionado con los pesos base y posteriormente se ha cuantizado a GGUF, generando los ficheros Q4_K_M y Q8_0 que componen esta release.

La innovacion tecnica principal no esta en la arquitectura (que se mantiene identica al modelo base) sino en la especializacion: el modelo ha sido entrenado para emitir JSON valido conforme a un esquema de busqueda, gestionar consultas multilingues con mezcla de escrituras y servir como componente de reranking dentro de un pipeline de recuperacion. El autor menciona que el contenedor original Qwen3_5 incluye un proyector multimodal, exportado como F16-mmproj.gguf, aunque no se utiliza para la tarea de busqueda de texto. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de JSON estructurado conforme a un esquema predefinido (100% de adherencia reportada en el conjunto de validacion).
- Busqueda semantica de productos a partir de consultas en lenguaje natural.
- Reranking de resultados de busqueda.
- Expansion de consultas (query expansion) para mejorar la recuperacion.
- Procesamiento multilingue: ingles, bengali y banglish (bengali escrito con caracteres latinos).
- Generacion de texto conversacional (pipeline text-generation).
- Compatibilidad con endpoints OpenAI a traves de llama.cpp (`--jinja`).
- Soporte de modo "think" desactivable (`think=False`), segun la evaluacion del autor.
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Busqueda de productos en tienda online: el modelo recibe la consulta del usuario y devuelve un JSON con terminos expandidos, filtros y candidatos, que el backend consume directamente para consultar el indice. Su tamano reducido permite ejecutarlo en la misma maquina que el servicio web.
- Reranking en pipelines de recuperacion: tras una primera fase de recuperacion vectorial o por palabras clave, el modelo reordena los candidatos segun relevancia semantica, mejorando la precision del top-k.
- Expansion de consultas multilingue: en mercados de Bangladesh, los usuarios escriben en bengali, ingles o banglish; el modelo normaliza y expande la consulta a un formato canonico antes de la busqueda.
- Microservicio de busqueda en edge o CPU: con 547 MB en Q4_K_M y menos de 1 GB de RAM, puede desplegarse en contenedores ligeros, dispositivos de bajo consumo o entornos sin GPU.
- Atencion al cliente en comercio electronico: interpretar la intencion de la consulta del cliente y mapearla a categorias o productos del catalogo mediante salida JSON.
- Prototipado rapido de motores de busqueda: al ser compatible con Ollama y llama.cpp, permite levantar un endpoint OpenAI-compatible en minutos para validar un producto antes de invertir en infraestructura mayor.
- Filtrado y clasificacion de catalogo: usar la salida estructurada para etiquetar productos con atributos derivados de descripciones textuales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto de validacion de 50 casos de Softsasi/Store-1-Search-Dataset, con temperatura 0.0 y `think=False`:

| Metrica | Modelo base (qwen3.5:0.8b) | Softsasi Store-1-Search | Ganancia |
|---|---|---|---|
| Adherencia a esquema JSON valido | 0,0% (0/50) | 100,0% (50/50) | +100,0 pp |
| Precision EN / Bangla / Banglish | 0,0% (0/50) | 86,0% (43/50) | +86,0 pp |
| Velocidad de generacion | 1,2 tok/s | 4,4 tok/s | 3,7x mas rapido |
| Latencia media end-to-end en CPU | 79,73 s | 15,54 s | 5,1x mas rapido |
| RAM pico cargada (`/api/ps`) | 520,2 MB | 626,8 MB (Q4_K_M) | cabe en <1 GB |

Perdida de validacion en el checkpoint-40: 0,1889.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 547 MB para Q4_K_M y 834 MB para Q8_0 en pesos; en la practica el autor reporta 626,8 MB de RAM pico con Q4_K_M en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU y edge. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede alojarlo con holgura, pero no es el escenario objetivo.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run hf.co/Softsasi/Store-1-Search-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf Softsasi/Store-1-Search-GGUF:Q8_0 --jinja --port 8080 -ngl 99`), y cualquier runtime compatible con GGUF. Tambien es compatible con endpoints OpenAI.
- Latencia y throughput reportados en CPU: 4,4 tok/s de generacion y 15,54 s de latencia media end-to-end con Q4_K_M en el entorno de evaluacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Softsasi/Store-1-Search-GGUF | 772,8 M | no disponible | Apache 2.0 | Busqueda de productos, reranking, JSON | HF, Ollama, Kaggle |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache 2.0 | Generacion de texto general | HF |
| Modelos de embedding/reranking dedicados (p. ej. familias BGE, E5) | variable (decenas a cientos de M) | variable | variable | Recuperacion y reranking | HF |

La comparacion con el modelo base es la mas directa: mismo tamano y licencia, pero el fine-tune especializa la salida en JSON y en el dominio de busqueda multilingue EN/BN/Banglish. Frente a modelos de embedding puros, Store-1-Search-GGUF ofrece generacion de texto estructurado, lo que permite combinar expansion de consultas y reranking en una sola llamada. No se dispone de comparaciones con otros modelos de busqueda especializados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta altamente especializado en busqueda de productos y JSON; su rendimiento en tareas generales de generacion de texto sera inferior al de modelos mayores o al propio Qwen3.5 sin fine-tunear en dominios ajenos.
- Los benchmarks publicados son declarados por el autor, no verificados de forma independiente, y se basan en un conjunto de validacion de solo 50 casos.
- Riesgo de alucinacion en la generacion de terminos de busqueda o atributos de producto no presentes en el catalogo; conviene validar la salida contra el indice real.
- Cobertura linguistica limitada a ingles, bengali y banglish; no se documenta soporte de castellano ni de otros idiomas.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso con catalogos o descripciones largas.
- El modo "think" debe desactivarse explicitamente para el rendimiento reportado; con el activado la latencia aumentara.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base Qwen3.5-0.8B y del dataset de entrenamiento antes de un despliegue en produccion.
- El fichero F16-mmproj.gguf corresponde a un proyector multimodal heredado del contenedor Qwen3_5 y el autor indica que no es necesario para la busqueda de texto; no debe asumirse capacidad de vision operativa sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Softsasi/Store-1-Search-GGUF
- Pesos fusionados 16-bit: https://huggingface.co/Softsasi/Store-1-Search
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Store-1-Search-Dataset
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Modelo publicador (24B ASO/Legal): https://huggingface.co/Softsasi/Store-1-Publisher
- Demo Space: https://huggingface.co/spaces/Softsasi/Store-1-Search-Demo
- Repositorio GitHub: https://github.com/Softsasi/Store-1-Search
- Suite unificada en GitHub: https://github.com/Softsasi/-Softsasi-AI-Suite
- Informe tecnico (PDF): https://github.com/Softsasi/-Softsasi-AI-Suite/blob/main/evals/paper/Softsasi_Enterprise_AI_Suite_Technical_Report.pdf
- Harness de evaluacion: https://github.com/Softsasi/-Softsasi-AI-Suite/blob/main/evals/eval_runner.py
- Ollama: https://ollama.com/Softsasi/store-1-search
- Kaggle (modelo): https://www.kaggle.com/models/shakilanowersamrat/store-1-search
- Kaggle (dataset): https://www.kaggle.com/datasets/shakilanowersamrat/store-1-search-dataset
- Aplicacion en produccion: https://store.softsasi.com
- Web del autor: https://www.softsasi.com
