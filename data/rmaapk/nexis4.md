# rmaapk/nexis4

## Resumen

NEXIS-4 es un repositorio publicado por el usuario rmaapk en Hugging Face que se presenta como la base de planificacion textual y los materiales originales del proyecto musical NEXIS-4. No se trata de un modelo entrenado desde cero: el unico artefacto de modelo declarado es una copia cuantizada del modelo Qwen2.5-0.5B-Instruct en formato GGUF (concretamente `qwen2.5-0.5b-instruct-q2_k.gguf`), destinada a generar letras, secciones de cancion y planificacion de composicion. El repositorio incluye ademas un corpus vectorial en formato Parquet y documentacion sobre una politica de voicebanks sinteticos para cuatro identidades de cantante (SOLA, VEXA, LUMEN, KAIYA).

El dato de parametros reportado por safetensors (630.167.424) no coincide con el tamano de Qwen2.5-0.5B (aproximadamente 494 millones de parametros), lo que sugiere que el recuento corresponde a la agregacion de tensores del repositorio o a componentes adicionales no documentados en la model card. El tamano del repositorio (57,8 GB) es muy superior al de un GGUF Q2_K de 0,5B (del orden de 400 MB), lo que apunta a que el grueso del espacio lo ocupan el corpus vectorial y otros materiales auxiliares.

La relevancia de este repositorio es limitada como modelo de IA generativa: no aporta pesos originales, no documenta entrenamiento propio y su licencia es mixta (BSL 1.1 para materiales originales de RMAA, Apache-2.0 para el GGUF de Qwen subyacente). Resulta de interes unicamente como ejemplo de empaquetado de un pipeline creativo musical sobre un modelo pequeno de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct); no se documenta arquitectura propia |
| Parametros totales | 630.167.424 segun safetensors del repositorio; el modelo base Qwen2.5-0.5B-Instruct tiene aproximadamente 494 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens en su version original, dato no confirmado para este empaquetado) |
| Tipos de cuantizacion | Q2_K (unico archivo GGUF declarado) |
| Idiomas soportados | no disponible |
| Licencia | BSL 1.1 para materiales originales de RMAA; Apache-2.0 para el GGUF de Qwen subyacente |
| Formato de pesos | GGUF (archivo `qwen2.5-0.5b-instruct-q2_k.gguf`); corpus adicional en Parquet |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor. El unico artefacto de inferencia es una cuantizacion Q2_K del modelo Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atencion causal estandar, publicado originalmente por Alibaba Qwen bajo licencia Apache-2.0. No se documenta en la model card ningun proceso de entrenamiento adicional, fine-tuning, RLHF, DPO ni dataset de preentrenamiento propio asociado a NEXIS-4.

La parte original del proyecto es la planificacion del sistema musical: estructura de cancion objetivo (Intro, Verse 1, Chorus 1, Rap Verse, Chorus 2, Verse 3, Chorus 3, Bridge, Outro, con guitarra excluida del arreglo por defecto), una politica de voicebanks construidos exclusivamente con datos sinteticos para las cuatro identidades SOLA, VEXA, LUMEN y KAIYA, y un corpus vectorial almacenado en `vector/parquet`. No se especifican ni el numero de tokens del corpus, ni la composicion del dataset, ni innovaciones tecnicas de atencion o decodificacion.

## Capacidades

- Generacion de texto en ingles (idioma del modelo base Qwen2.5-0.5B-Instruct), orientada a letras de canciones, secciones y planificacion de composicion.
- Planificacion estructurada de canciones segun la plantilla de secciones definida por el proyecto.
- Generacion de texto unicamente; no genera audio cantado ni sintesis de voz (la model card lo indica explicitamente).
- No se documenta soporte de tool calling ni function calling en este empaquetado.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Borradores de letras de canciones: el modelo puede generar texto de relleno o propuestas de versos y estribillos a partir de un tema dado, aprovechando su naturaleza text-only y su bajo coste de inferencia en Q2_K.
- Planificacion de estructura de composicion: dado que el proyecto define una plantilla fija de secciones (Intro, versos, estribillos, rap, bridge, outro), el modelo puede usarse para esbozar el contenido tematico de cada seccion.
- Prototipado rapido en local: al ser un GGUF Q2_K de 0,5B, puede ejecutarse en CPU o en GPU de gama baja con llama.cpp u Ollama, lo que lo hace util para iterar ideas sin infraestructura dedicada.
- Exploracion de corpus vectorial: el repositorio incluye `vector/parquet`, que puede emplearse para busqueda semantica o recuperacion de material de referencia en un pipeline de generacion musical.
- Educacion y demostracion de pipelines creativos: sirve como ejemplo de como empaquetar un modelo pequeno junto con datos auxiliares y documentacion de licencias para un proyecto artistico.
- Generacion de descripciones y metadatos de canciones: el modelo puede redactar notas de linernote, descripciones de pistas o textos promocionales a partir de un esquema breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q2_K de un modelo de 0,5B ocupa del orden de 400-500 MB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU o CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, y en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia deberia ser muy baja en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NEXIS-4 (este repo) | 630.167.424 segun safetensors; base Qwen2.5-0.5B | no disponible | BSL 1.1 + Apache-2.0 | Hugging Face, 108 descargas |
| Qwen2.5-0.5B-Instruct | ~494 millones | 32.768 tokens (version original) | Apache-2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B-Instruct | ~1.540 millones | 32.768 tokens (version original) | Apache-2.0 | Hugging Face, ampliamente disponible |
| SmolLM2-360M-Instruct | ~360 millones | 8.192 tokens (aprox.) | Apache-2.0 | Hugging Face, ampliamente disponible |

La comparativa se limita al modelo base efectivo, ya que NEXIS-4 no aporta pesos propios ni benchmarks. Frente a Qwen2.5-0.5B-Instruct, la unica diferencia es la cuantizacion Q2_K y el empaquetado con materiales del proyecto musical.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos son una cuantizacion Q2_K de Qwen2.5-0.5B-Instruct, con la perdida de calidad asociada a una cuantizacion de 2 bits.
- El recuento de parametros reportado (630.167.424) no coincide con el tamano del modelo base declarado, lo que genera incertidumbre sobre el contenido real de los tensores.
- El tamano del repositorio (57,8 GB) es desproporcionado respecto al modelo; la mayor parte corresponde a datos auxiliares (corpus vectorial), no a pesos.
- No se documentan idiomas soportados ni evaluacion multilingue.
- Riesgo de alucinacion inherente a un modelo de 0,5B, especialmente en tareas de razonamiento o hechos verificables.
- La licencia BSL 1.1 aplica solo a materiales originales de RMAA; el uso del GGUF de Qwen queda sujeto a Apache-2.0. Es necesario revisar `MODEL_LICENSES.md` antes de un uso comercial.
- Los voicebanks de SOLA, VEXA, LUMEN y KAIYA estan pendientes de construccion; el repositorio no incluye aun sintesis de voz ni audio cantado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El pipeline no esta declarado en Hugging Face, lo que limita la integracion automatica con herramientas del ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rmaapk/nexis4
- Corpus vectorial: https://huggingface.co/rmaapk/nexis4/tree/main/vector/parquet
- DOI del corpus: https://doi.org/10.57967/hf/11502
- DOI del repositorio: https://doi.org/10.57967/hf/11621
- Modelo base Qwen2.5-0.5B-Instruct-GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
