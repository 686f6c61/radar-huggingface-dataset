# netprojects/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario netprojects. El modelo base es un transformer denso de 30.000 millones de parametros disenado por Meta para tareas de programacion y trabajo agente, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millon de tokens. Esta version convierte los pesos de precision completa de Meta a 8 bits mediante cuantizacion afina con grupo de tamano 64, manteniendo el codificador visual en bfloat16.

La relevancia de esta ficha radica en que ofrece una alternativa practica para ejecutar un modelo multimodal (entrada de imagen y texto) y con tool calling sobre Macs con Apple Silicon, un ecosistema donde las cuantizaciones especificas para MLX son escasas. El repositorio ocupa 33,5 GB y esta pensado para equipos con 64 GB de memoria unificada o mas, ya que requiere mover pesos de gran tamano.

La licencia Apache 2.0 del modelo base facilita su uso comercial y su distribucion. No obstante, la cuantizacion introduce una degradacion medible pero pequena: segun los datos del autor, el modelo reproduce el siguiente token del modelo en bfloat16 el 97,1 % de las veces sobre documentos y alcanza 193/200 en GSM8K, frente al 100 % teorico del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (segun la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (segun la model card) |
| Tipos de cuantizacion | 8 bits afina, grupo 64 (pesos); codificador visual en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 33,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros. La model card indica que esta disenado para programacion y trabajo agente, con un mecanismo de esfuerzo de razonamiento ajustable y una ventana de contexto de 1 millon de tokens. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible.

La innovacion tecnica de esta version concreta reside en la cuantizacion: se aplica una conversion de 8 bits con cuantizacion afina y grupo de 64 sobre los pesos de precision completa de Meta, dejando el codificador visual en bfloat16 para preservar las capacidades de vision. Segun los datos del autor, esta configuracion conserva el 99,1 % de coincidencia del siguiente token con respecto al modelo en bfloat16 sobre las respuestas propias del modelo y el 97,1 % sobre documentos externos, con una divergencia KL de 0,001 y 0,011 respectivamente.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable.
- Generacion de codigo y asistencia en tareas de programacion.
- Entrada multimodal: acepta imagenes junto con texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso.
- Ventana de contexto de hasta 1 millon de tokens.
- Capacidades multilingues: no se especifican los idiomas soportados.
- Modo de razonamiento ajustable (el modelo base permite controlar el esfuerzo de razonamiento).

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y revisar codigo en un Mac con Apple Silicon sin depender de la nube, aprovechando sus 30B de parametros y su ventana de 1M tokens para trabajar sobre repositorios completos.
- Agentes autonomos con tool calling: puede integrarse en flujos agente que invocan funciones externas, ya que la model card confirma que el soporte de tool calling funciona en esta build.
- Analisis de documentos largos: con 1M tokens de contexto, es adecuado para resumir, extraer informacion o responder preguntas sobre libros, expedientes o bases de codigo extensas.
- Procesamiento de imagenes y texto: al conservar el codificador visual en bfloat16, puede describir imagenes, responder preguntas sobre capturas o extraer texto de documentos escaneados.
- Prototipado de investigacion en IA: investigadores que necesiten evaluar un modelo de 30B en un entorno controlado y local pueden usar esta cuantizacion para experimentos de razonamiento y agentes.
- Despliegue en entornos con privacidad de datos: al ejecutarse localmente en Apple Silicon, evita enviar informacion sensible a servicios externos.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion de tests mediante tool calling, siempre que el hardware lo permita.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor de la cuantizacion, comparando esta build con el modelo base en bfloat16 ejecutado en MLX sobre un MacBook Pro M5 Max de 128 GB.

| Metrica | 8-bit MLX | Referencia BF16 |
|---|---|---|
| Coincidencia de siguiente token (respuestas propias) | 99,1 % | 100 % |
| Coincidencia de siguiente token (documentos) | 97,1 % | 100 % |
| KL (respuestas propias) | 0,001 | 0 |
| KL (documentos) | 0,011 | 0 |
| GSM8K (200 preguntas, decodificacion greedy) | 193/200 | No disponible |
| Memoria pico en las pruebas | 34,6 GB | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas en Mac con Apple Silicon, segun la tabla del autor (el repositorio ocupa 33,5 GB y la memoria pico medida es de 34,6 GB).
- GPU recomendadas: Apple Silicon de gama alta con al menos 64 GB de memoria unificada (el autor midio sobre un MacBook Pro M5 Max de 128 GB). No se proporcionan datos para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 64 GB o mas. Para equipos con menos memoria, el autor recomienda builds de menor precision (4-bit LayerFit, 17,4 GB; 3-bit LayerFit, 13,9 GB; 2-bit LayerFit TCQ text-only, 7,5 GB).
- Opciones de despliegue: MLX y MLX-VLM (biblioteca indicada en la model card). Para llama.cpp existen archivos GGUF publicados por el mismo autor. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit (esta build) | 30B | 1M tokens | 8-bit MLX (grupo 64) | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-4bit LayerFit | 30B | 1M tokens | 4-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-GGUF | 30B | 1M tokens | GGUF (varias precisiones) | Apache 2.0 | Hugging Face, llama.cpp |
| Muse-Glimmer-1.5-30B (base, BF16) | 30B | 1M tokens | bfloat16 | Apache 2.0 | Hugging Face |

No se dispone de datos sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una pequena degradacion: el 97,1 % de coincidencia de siguiente token sobre documentos y una divergencia KL de 0,011 sobre documentos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como todo modelo de lenguaje, existe riesgo inherente.
- Limitaciones de contexto o idioma: no se especifican los idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe conservar los avisos de licencia y atribucion.
- Requisitos de hardware: necesita al menos 64 GB de memoria unificada en Apple Silicon para esta build de 8 bits; en equipos con menos memoria puede no cargar.
- Dependencia de bibliotecas: requiere MLX y, para imagenes, MLX-VLM. No hay soporte documentado para otras plataformas de inferencia.
- Fecha de los datos: las mediciones del autor se realizaron en diciembre de 2026, por lo que pueden variar con versiones posteriores de MLX.
- No se han publicado resultados de benchmarks estandar, lo que dificulta la comparacion objetiva con otros modelos de la misma categoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Complemento de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build 2-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
