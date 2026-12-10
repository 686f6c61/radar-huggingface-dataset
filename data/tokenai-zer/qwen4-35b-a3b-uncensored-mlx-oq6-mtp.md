# TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp es una cuantización no oficial en formato oMLX oQ6 del modelo Qwen4-35B-A3B Uncensored en BF16 publicado por AtomicChat, empaquetada por el usuario independiente TokenAI-zer para su ejecución en Apple Silicon. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos) que conserva tanto el codificador de visión como la cabeza MTP del modelo original, lo que habilita la decodificación especulativa Lightning MTP en oMLX.

El checkpoint combina 56.823 millones de parámetros lógicos distribuidos en cuatro componentes: el modelo de lenguaje (35,038B), una tabla de embeddings de n-gramas (20,480B), la cabeza MTP (0,859B) y el codificador de visión (0,447B). La cuantización aplica Affine 6-bit con grupo 64 por defecto, aunque la tabla de n-gramas usa grupo 32 y el codificador de visión se mantiene en BF16, resultando en 6,859 bits efectivos por peso sobre el conjunto del checkpoint y un directorio total de 45,40 GiB (48,75 GB).

Su relevancia radica en que permite ejecutar un modelo de 35B con contexto declarado de hasta 1.048.576 tokens en hardware Apple Silicon con memoria unificada, algo inviable con los pesos BF16 originales. La variante está pensada para oMLX 0.8.6rc1 o superior y requiere activar Trust Remote Code, ya que el tokenizador y el renderizado de chat dependen de código Python incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE con Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, 40 capas) |
| Parametros totales | 56.823.261.843 (logicos); 35,038B en el modelo de lenguaje |
| Parametros activos | top-8 de 256 expertos enrutados mas 1 experto compartido por token (no se publica el numero exacto de parametros activos) |
| Longitud de contexto | 1.048.576 tokens segun config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ6 (Affine 6-bit grupo 64 por defecto; tabla n-gram grupo 32; vision en BF16); variantes oQ4 y oQ8 disponibles |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (10 shards, 45,37 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4MoeForConditionalGeneration, un transformer MoE de 40 capas que alterna en proporcion 3:1 capas con Gated DeltaNet y capas con Qwen Sparse Attention, con un tamano oculto de 2048. Cada capa MoE dispone de 256 expertos enrutados con activacion top-8 mas un experto compartido. Incluye una tabla de embeddings de n-gramas en la capa 2 (20,480B de parametros logicos) y una cabeza MTP de una capa (0,859B) que se conserva con la opcion preserve-MTP de oQ en Affine 6-bit grupo 64. El codificador de vision (0,447B) se mantiene integro en BF16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta cuantizacion tampoco documenta el proceso de entrenamiento del modelo base. La innovacion tecnica destacable de esta variante es la preservacion de la cabeza MTP para decodificacion especulativa Lightning MTP en oMLX, con tasas de aceptacion de borradores medidas entre el 69,9% y el 80,4% en las pruebas publicadas. La cuantizacion es lossy y los pesos derivan de la revision `95e7771c7eddf10c46201b6f425bf03d353b175c` de los pesos BF16 fusionados de AtomicChat.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable mediante `reasoning_effort` (valores como `low` documentados en las pruebas).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision conservado en BF16.
- Generacion de codigo: las pruebas de velocidad generan funciones Python con type hints, docstring y tests de pytest.
- Decodificacion especulativa Lightning MTP con cabeza MTP dedicada, que acelera la generacion aceptando borradores del propio modelo.
- Capacidades multilingues limitadas a ingles y chino.
- Variante "uncensored": el modelo base de AtomicChat esta disenado sin los filtros de rechazo habituales, lo que afecta al tipo de respuestas que produce.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo genera funciones completas con type hints y tests en decodificacion de un solo request a 84-97 tok/s en un M5 Max, adecuado para autocompletado y generacion de tests en entornos de desarrollo sobre Apple Silicon sin GPU dedicada.
- Analisis de documentos con imagenes: al conservar el codificador de vision, puede procesar capturas, diagramas o documentos escaneados junto a texto, util para extraccion de informacion en flujos de trabajo locales.
- Procesamiento de contextos muy largos: el limite declarado de 1.048.576 tokens permite ingerir repositorios, expedientes o libros completos en una sola ventana, siempre que la memoria unificada del equipo lo soporte.
- Prototipado de agentes y pipelines de razonamiento: el modo de razonamiento configurable y la cabeza MTP permiten experimentar con generacion de cadenas de razonamiento y decodificacion especulativa en un equipo de sobremesa.
- Investigacion sobre alineacion y modelos sin censura: la variante uncensored sirve para estudiar el comportamiento del modelo ante peticiones que los modelos alineados rechazan, en entornos de investigacion controlados.
- Despliegue offline en estaciones de trabajo Apple: el formato MLX y el requisito de oMLX con Trust Remote Code permiten ejecutar el modelo sin conexion, util en entornos con requisitos de privacidad o sin acceso a la nube.
- Generacion de texto bilingue ingles-chino: para tareas de traduccion o redaccion en esos dos idiomas, que son los unicos declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye pruebas de velocidad de decodificacion en un MacBook Pro con Apple M5 Max (18 nucleos de CPU, 40 de GPU, 128 GB de memoria unificada, macOS 27.2.1) y oMLX 0.8.6rc1, con `reasoning_effort=low`, `max_tokens=4096` y Lightning MTP activado:

| Variante | Tokens generados (3 ejecuciones) | Tokens de razonamiento | Velocidad de decodificacion | Borradores MTP aceptados |
|---|---|---|---|---|
| oQ4-mtp | 1.503 / 962 / 826 | 462 / 0 / 18 | 126,9 / 106,2 / 154,3 tok/s | 72,8% / 79,9% / 78,1% |
| oQ6-mtp | 885 / 987 / 1.139 | 6 / 16 / 176 | 94,2 / 84,5 / 97,5 tok/s | 77,0% / 79,3% / 80,4% |
| oQ8-mtp | 913 / 1.080 / 751 | 3 / 8 / 6 | 95,6 / 84,2 / 126,9 tok/s | 69,9% / 79,6% / 77,8% |

La media de tres ejecuciones cortas para oQ6 es de 92,1 tok/s (rango 84-98). El autor advierte que son pruebas cortas de un solo request y que un benchmark completo daria resultados distintos. En oQ6 la tabla de n-gramas se mapea desde SSD con Memory Guard en modo `aggressive`; en oQ4 residia en memoria con modo `balanced`.

## Requisitos de hardware

- Memoria: el directorio del modelo ocupa 45,40 GiB (48,75 GB); se necesita memoria unificada suficiente para los pesos mas el contexto, por lo que un equipo de 64 GB es el minimo practico y 128 GB resulta holgado.
- Hardware objetivo: Apple Silicon exclusivamente, por el formato MLX; las pruebas se realizaron en un M5 Max con 128 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables, ya que los pesos MLX estan pensados para Apple Silicon; no se documenta soporte en CUDA.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior con Trust Remote Code activado; el tokenizador usa `tiktoken`, que oMLX incluye. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92,1 tok/s de media en decodificacion con oQ6 en el hardware de prueba; oQ4 alcanza 129,1 tok/s y oQ8 102,2 tok/s de media en las mismas condiciones.
- Almacenamiento: los 10 shards safetensors suman 45,37 GiB; conviene SSD rapido porque la tabla de n-gramas puede mapearse desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp (este) | 56,823B logicos (35,038B LM) | 1.048.576 tokens | oQ6, 6,859 bits/peso | apache-2.0 | MLX para Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp | 56,823B logicos | 1.048.576 tokens | oQ4, 4,958 bits/peso | apache-2.0 | MLX, 32,82 GiB |
| Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp | 56,823B logicos | 1.048.576 tokens | oQ8, 8,736 bits/peso | apache-2.0 | MLX, 57,82 GiB |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16) | 56,823B logicos | 1.048.576 tokens | BF16 | apache-2.0 | GGUF/BF16, modelo base |

Las tres variantes oQ comparten arquitectura, contexto y licencia; difieren en huella de memoria y velocidad (oQ4 es la mas rapida y pequena, oQ8 la de mayor fidelidad). No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion es lossy: los 6,859 bits efectivos por peso implican una perdida de fidelidad respecto a los pesos BF16 originales, no cuantificada en la model card.
- La variante es "uncensored": el modelo base de AtomicChat elimina los filtros de rechazo, por lo que puede generar contenido inapropiado o danino; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de tasas de alucinacion.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Contexto: aunque la config declara 1.048.576 tokens, el contexto usable depende de la memoria disponible, por lo que en equipos de 64 GB sera mucho menor en la practica.
- Licencia: apache-2.0 permite uso comercial, pero el autor se declara independiente de AtomicChat, Qwen y Alibaba Cloud; conviene verificar la licencia del modelo base enlazada en la model card.
- Dependencia de codigo remoto: requiere Trust Remote Code porque el tokenizador y el renderizado de chat ejecutan Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`), lo que implica riesgos de seguridad y de reproducibilidad.
- Compatibilidad limitada: solo oMLX 0.8.6rc1 o superior en Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las pruebas de velocidad son cortas y de un solo request, no un benchmark completo.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp
- Variante oQ4-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Licencia del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
