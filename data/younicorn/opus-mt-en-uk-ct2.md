# Younicorn/opus-mt-en-uk-CT2

## Resumen

`opus-mt-en-uk-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-uk` (familia OPUS-MT de Helsinki-NLP), orientada a la traduccion de ingles a ucraniano. El autor de la conversion es Younicorn y el artefacto se publica en Hugging Face con licencia Apache 2.0. El modelo base es un transformer encoder-decoder entrenado por Helsinki-NLP dentro de su proyecto OPUS de traduccion neuronal de codigo abierto.

La conversion incluye dos carpetas de pesos (`float16/` e `int8_float16/`) con cuantizacion de 8 bits en el segundo caso, de modo que el tipo de computo se elige al cargar el modelo. El objetivo practico es ofrecer un artefacto listo para servidores de inferencia con CTranslate2, con huella de memoria reducida (377-473 MB en carga ligera) y latencias de decenas de miles de frases por minuto en una GPU de consumo como la RTX 4070 Ti.

Su relevancia es de nicho: no es un modelo nuevo ni innovador, sino un empaquetado optimizado de un modelo de traduccion preexistente. Resulta util para quien necesite un pipeline de traduccion EN->UK con CTranslate2 sin tener que realizar la conversion y cuantizacion por su cuenta. No hay informacion sobre el numero de parametros del modelo base ni sobre la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de Helsinki-NLP/opus-mt-en-uk; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (carpeta `float16/`, carga como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 en CPU Intel); int8_float16 (carpeta `int8_float16/`, carga como tipos int8) |
| Idiomas soportados | en (origen), uk (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`); tamano total del repo 0.2 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `Helsinki-NLP/opus-mt-en-uk`, un transformer secuencia a secuencia de la familia OPUS-MT, orientado a traduccion neuronal de ingles a ucraniano. El autor de esta ficha no aporta datos sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre el numero de tokens de entrenamiento, la composicion del corpus o el uso de tecnicas de alineamiento tipo RLHF/DPO.

La aportacion especifica de `opus-mt-en-uk-CT2` es la conversion a CTranslate2 con dos variantes de precision. La carpeta `float16/` almacena los pesos en precision media (158 MB) y admite carga en diversos tipos de computo, incluidos float16, bfloat16, float32 y variantes int8/int16. La carpeta `int8_float16/` aplica cuantizacion de 8 bits a aproximadamente la mitad del tamano (83 MB) y solo admite los tipos int8 al cargar. Segun mediciones del autor en una RTX 4070 Ti con CUDA, `float16/` alcanza 222.9 frases por segundo y `int8_float16/` 164.1 frases por segundo, con calidades chrf muy proximas (49.83 frente a 49.99) en el conjunto fleurs-en-uk.

## Capacidades

- Traduccion automatica de texto de ingles a ucraniano.
- Inferencia optimizada con CTranslate2 en GPU (CUDA) y CPU.
- Dos niveles de precision seleccionables al cargar el modelo: float16 y int8_float16.
- Soporte de bfloat16 e int8_bfloat16 en el caso de la carpeta `float16/` (util en GPUs Ampere o superiores).
- Soporte de int16 en CPUs Intel para la carpeta `float16/`.
- No se documentan capacidades de razonamiento, generacion libre, codigo, matematicas, vision, audio, tool calling, agentes ni modo "thinking".
- No se documentan capacidades multilingues mas alla del par en->uk.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a ucraniano: el modelo recibe texto en ingles y devuelve la traduccion en ucraniano; con 164-223 frases por segundo en una RTX 4070 Ti permite procesar lotes de manuales o articulos en minutos.
- Localizacion de interfaz de usuario y cadenas de software: al ser un modelo ligero (83-158 MB) encaja en pipelines de CI/CD que traduzcan ficheros de recursos de forma incremental y reproducible.
- Procesamiento de flujos de noticias o contenidos editoriales: el despliegue con CTranslate2 permite servir peticiones concurrentes con una huella de memoria de 377-473 MB, adecuada para entornos de bajo coste.
- Traduccion de correos y comunicaciones internas en aplicaciones de empresa: el modelo cabe en una GPU de consumo y puede ejecutarse en local, lo que evita enviar contenido sensible a servicios externos.
- Enriquecimiento de datos para entrenamiento de otros modelos: traduccion masiva de corpora en ingles a ucraniano para generar datos paralelos o sinteticos.
- Prestacion de traduccion en entornos con recursos limitados (edge o CPU): las variantes int8 y float16 que admiten carga en CPU (incluido int16 en Intel) permiten ejecutar el modelo sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica mediciones sobre `fleurs-en-uk` con la metrica chrf en una NVIDIA RTX 4070 Ti (12 GB) usando CTranslate2 y CUDA. La memoria indicada corresponde a carga ligera.

| Variante | Tamano | Ejecucion | chrf (fleurs-en-uk) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| `float16/` | 158 MB | CUDA, CPU | 49.83 | 222.9 frases/s | 473 MB |
| `int8_float16/` | 83 MB | CUDA, CPU | 49.99 | 164.1 frases/s | 377 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible. Tampoco hay comparaciones publicadas frente a otros modelos de traduccion.

## Requisitos de hardware

- VRAM estimada: 377 MB en carga ligera con `int8_float16/` y 473 MB con `float16/`; un lote mayor incrementa la memoria consumida.
- GPU recomendadas: cualquiera compatible con CUDA; las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB).
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 20/30/40 series, incluso con 4-6 GB de VRAM), ademas de GPUs de centro de datos como A100 o H100 con uso minimo.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto) y cualquier servidor compatible con CTranslate2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 222.9 frases por segundo con `float16/` y 164.1 frases por segundo con `int8_float16/` en RTX 4070 Ti; no se proporcionan latencias por frase ni datos de CPU.
- La carpeta `float16/` admite carga en float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo para CPUs Intel); la carpeta `int8_float16/` solo admite tipos int8.

## Comparativa con modelos similares

El autor no publica comparativas frente a otros modelos de traduccion. Como referencias del mismo ecosistema, se puede situar junto al propio modelo base:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| opus-mt-en-uk-CT2 | no disponible | no disponible | Apache 2.0 | CTranslate2 (float16, int8_float16) | chrf 49.83-49.99 en fleurs-en-uk |
| Helsinki-NLP/opus-mt-en-uk | no disponible | no disponible | Apache 2.0 (segun el artefacto) | Hugging Face Transformers | no disponible en esta ficha |
| Otros modelos de traduccion EN->UK | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de otros autores (Marian, NLLB, M2M-100 u otros) sin inventar datos.

## Limitaciones y advertencias

- Es un artefacto derivado: la calidad depende integramente del modelo base `Helsinki-NLP/opus-mt-en-uk`, cuyos datos de entrenamiento, sesgos y limitaciones no se documentan en la model card.
- Solo traduce de ingles a ucraniano; no es un modelo generativo ni un asistente conversacional.
- Riesgo de alucinacion y de traducciones erroneas en dominios especializados (terminologia legal, medica o tecnica) no cubiertos por el corpus de entrenamiento del modelo base.
- No hay informacion sobre longitud maxima de secuencia soportada ni sobre el tratamiento de entradas largas; las frases muy largas podrian truncarse o degradarse.
- Los datos de velocidad y memoria proceden de un unico entorno (RTX 4070 Ti, CUDA) y de una carga ligera; en CPU o con lotes grandes las cifras seran distintas.
- La cuantizacion int8 incrementa ligeramente la calidad chrf reportada (49.99 frente a 49.83), pero no hay evaluacion independiente que lo confirme ni analisis de sesgo por cuantizacion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los corpus OPUS (que pueden arrastrar restricciones de origen) antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-uk-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-uk
- Repositorio del proyecto OPUS (referencia de la familia): https://github.com/Helsinki-NLP/OPUS-MT (no enlazado en la model card; referencia habitual del ecosistema)
