# TIESresearch/TIES-Voice-1.24B

## Resumen

TIES-Voice-1.24B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por TIESresearch, publicado en Hugging Face bajo la libreria NeMo de NVIDIA. Con 1.240 millones de parametros, esta disenado especificamente para transcripcion multilingue con un enfoque claro en lenguas indicas y del sur de Asia, cubriendo 22 idiomas que incluyen hindi, bengali, tamil, telugu, urdu, nepali, sánscrito y una veintena de variedades regionales del subcontinente.

El modelo se distribuye en formato NeMo (`.nemo`), pesa aproximadamente 5 GB en el repositorio y requiere acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es "other", lo que implica que las condiciones exactas de uso comercial deben consultarse en la model card oficial, no asumibles por defecto.

Su relevancia actual reside en la escasez de modelos ASR open source con cobertura amplia y equilibrada de lenguas indicas de bajos recursos (brx, doi, kok, mai, mni, sat, sd), un nicho tradicionalmente mal atendido por los grandes modelos multilingues como Whisper, que priorizan idiomas de altos recursos. Para equipos que construyen productos de voz en India, Bangladesh, Sri Lanka, Nepal o Pakistan, TIES-Voice-1.24B representa una alternativa especializada que un ASR generico no cubre con la misma granularidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (empaquetado NeMo; presumiblemente encoder-decoder tipo Conformer/Transformer, no confirmado) |
| Parametros totales | 1.240 millones (1,24 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 22: en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | other (consultar model card; acceso restringido) |
| Formato de pesos | NeMo (`.nemo`); tamano del repo 5,0 GB |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible el detalle de la arquitectura interna (si es Conformer, Transformer encoder-decoder o hibrida), ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado especifico. El unico dato estructural confirmado es que el modelo se empaqueta y distribuye mediante el framework NeMo de NVIDIA, lo que implica compatibilidad con el ecosistema de inferencia y fine-tuning de NeMo (NeMo Toolkit, NeMo Run) y con los formatos de checkpoint que este framework espera.

La cobertura linguistica declarada (22 idiomas, con fuerte presencia de lenguas indicas de bajos recursos) sugiere un entrenamiento multilingue conjunto con datos de habla de esos idiomas, pero no se especifica la cantidad de horas por idioma ni el balance entre ellos. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos de adaptacion por idioma. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa y no debe asumirse.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 22 idiomas, con especial cobertura de lenguas indicas: asamés, bengali, bodo, dogri, gujarati, hindi, kannada, cachemir, konkani, maithili, malayalam, manipuri, marati, nepali, oriya, punyabi, sánscrito, santali, sindhi, tamil, telugu y urdu, ademas de ingles.
- Transcripcion de audio a texto en un unico modelo, sin necesidad de seleccionar un checkpoint distinto por idioma (segun la etiqueta multilingue del repositorio; no se detalla el mecanismo de seleccion de idioma).
- Integracion con el ecosistema NeMo para pipelines de ASR (preprocesado de audio, inferencia y postprocesado).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo ASR, no un LLM generativo de proposito general).
- Capacidades especiales (modo thinking, vision, audio de entrada adicional): no disponible; la unica modalidad documentada es audio de entrada y texto de salida.

## Casos de uso

- Transcripcion de reuniones y llamadas en hindi, bengali o tamil: el modelo puede convertir audio de reuniones corporativas en texto para actas y busqueda posterior, cubriendo idiomas que los ASR genericos tratan con mayor tasa de error.
- Subtitulado automatico para plataformas de video regionales: generar subtitulos en lenguas indicas de bajos recursos (maithili, santali, konkani) donde no existen pipelines comerciales asequibles.
- Atencion al cliente por voz en el subcontinente: transcribir llamadas de soporte en urdu, nepali o punyabi para alimentar sistemas de analitica y QA sobre conversaciones.
- Digitalizacion de archivos orales y patrimonio cultural: transcribir grabaciones en sánscrito, sindhi o manipuri para proyectos de preservacion linguistica y corpus academicos.
- Accesibilidad: generar transcripciones en tiempo real para personas con discapacidad auditiva en contextos donde el idioma principal es una lengua indicada de bajos recursos.
- Investigacion en linguistica computacional: disponer de un ASR open source con cobertura declarada de 22 idiomas permite construir corpus paralelos y evaluar sesgos por idioma sin depender de APIs propietarias.
- Preprocesado para pipelines de NLP: convertir audio en texto para alimentar clasificadores, resumidores o sistemas de recuperacion de informacion en idiomas indicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (1,24 B parametros), en FP16 el modelo requiere del orden de 2,5-3 GB solo para pesos, mas overhead de activaciones y del runtime NeMo; en cuantizacion INT8 podria reducirse a ~1,3-1,5 GB, aunque no se confirman formatos de cuantizacion soportados.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, una GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia poder alojarlo en FP16; GPU de datacenter (A100, H100, L40S) para lotes grandes o baja latencia.
- Cabe en GPU consumer: probablemente si, en GPUs con 8 GB o mas de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: NeMo Toolkit (framework nativo declarado); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada y, al ser un modelo ASR empaquetado en `.nemo`, no es esperable que funcione directamente en esos runtimes de LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| TIES-Voice-1.24B | 1,24 B | 22 (foco indico) | no disponible | other (gated) | NeMo | Hugging Face, acceso restringido |
| OpenAI Whisper large-v3 | ~1,55 B | ~99 | 30 s de audio por ventana | MIT | safetensors / CT2 | Abierto, sin gating |
| NVIDIA NeMo Canary-1B | ~1 B | 4 (en, de, fr, es) | no disponible | CC-BY-4.0 | NeMo | Abierto |
| Meta MMS (Massively Multilingual Speech) | ~1 B (por variante) | >1.100 | no disponible | CC-BY-NC 4.0 | PyTorch | Abierto, no comercial |

TIES-Voice-1.24B se diferencia por su cobertura profunda de lenguas indicas de bajos recursos, frente a Whisper (mas idiomas en total pero menor calidad en lenguas de bajos recursos) y Canary (solo cuatro idiomas). La comparacion cuantitativa de WER no es posible con los datos disponibles.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga; no es un modelo de uso inmediato.
- Licencia "other": las condiciones de uso comercial no se detallan en la informacion disponible y deben verificarse en la model card antes de integrarlo en produccion.
- Sin benchmarks publicados: no hay datos de WER por idioma, lo que impide estimar la calidad real en cada una de las 22 lenguas; el rendimiento puede variar drasticamente entre idiomas mayoritarios (hindi, bengali) y de bajos recursos (santali, bodo, dogri).
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto plausible pero incorrecto en audio ruidoso, con acentos marcados o con cambio de codigo (code-switching), especialmente en lenguas con pocos datos.
- Sesgos desconocidos: no se documenta la composicion del dataset ni el balance por idioma, genero o variedad dialectal, por lo que no es posible evaluar sesgos sistematicos.
- Limitaciones de contexto: se desconoce la longitud maxima de audio procesable por ventana; la mayoria de ASR requieren segmentacion previa.
- Ecosistema limitado: al estar empaquetado en NeMo, la integracion con herramientas estandar de LLM (vLLM, Ollama) no esta soportada; requiere infraestructura NeMo.
- Modelo de nicho con pocas descargas (4) y pocos likes (4) en el momento de la consulta: senal de adopcion muy temprana y escasa validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TIESresearch/TIES-Voice-1.24B
- NeMo Toolkit (framework de despliegue): https://github.com/NVIDIA/NeMo
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados al modelo.
