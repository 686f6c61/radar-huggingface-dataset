# Professorminta/mande-ia.v4

## Resumen
Mande-IA v4 es un asistente conversacional para Mali, desarrollado por Issa Minta (Minta Services), que responde en bambara (bamanankan), frances e ingles y puede ejecutarse completamente offline en un ordenador personal. No es un modelo entrenado desde cero, sino la base meta-llama/Llama-3.1-8B-Instruct configurada mediante un system prompt propio, unos parametros de generacion ajustados (temperatura 0,5, penalizacion de repeticion 1,1) y una ventana de contexto de 8192 tokens. Su relevancia esta en el nicho: cubre una de las lenguas africanas con menos recursos naturales para LLM, con un enfoque deliberado de frases cortas, vocabulario sencillo y ejemplos locales; no se declara un proceso de finetune con pesos modificados mas alla del ajuste de configuracion.

El modelo se distribuye principalmente como pesos gestionados por Ollama (comando `ollama run professor-minta/mande-ia.v4`), aproximadamente 5 GB de descarga y 8 GB de RAM minima (16 GB recomendados). El repositorio de Hugging Face contiene la descripcion, el Modelfile y referencias al ecosistema (v3 con base Llama 3.2 3B, dataset lexico de bambara, Space de prueba y curso en linea). Existe un hermano "v3" mas ligero (~2 GB) para equipos antiguos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Llama 3.1 8B Instruct) |
| Parametros totales | ~8 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion declarada en el model card) |
| Tipos de cuantizacion | No disponible (los pesos se sirven via Ollama; el autor no publica la lista de variantes) |
| Idiomas soportados | Bambara (bamanankan, bm), frances (fr), ingles (en) |
| Licencia | Llama 3.1 Community License (llama3.1) |
| Formato de pesos | No disponible en Hugging Face (distribucion via Ollama; el repositorio aporta Modelfile y pagina descriptiva) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only con 8 mil millones de parametros, RoPE, GQA y 8192 tokens de ventana de contexto en la configuracion oficial. Mande-IA v4 no publica detalles de finetune adicional con datos propios: segun el model card, el modelo se construye sobre el modelo base aplicando un system prompt de Mande-IA y unos ajustes de generacion concretos (temperatura 0,5, contexto de 8192 tokens, penalizacion de repeticion 1,1), materializados en el Modelfile incluido en el repositorio.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card aparecen etiquetas `base_model:finetune`, pero sin detalle sobre el procedimiento. El autor mantiene paralelamente un dataset lexico de bambara (mande-ia-bambara-lexicon) que se sugiere como substrato para mejoras futuras del dominio bambara-hablante.

## Capacidades
- Generacion de texto y conversacion multi-turno en bambara, frances e ingles, ajustandose al idioma del mensaje del usuario.
- System prompt orientado a frases cortas, vocabulario sencillo y ejemplos contextualizados en Mali.
- Tolerancia a mensajes escritos de forma rapida o sin tildes (p. ej. "bjr", "slt", "i ni ce") segun el model card.
- Rechazo explicito cuando no sabe algo ("dice que no sabe en lugar de inventar") como comportamiento esperado.
- Ejecucion offline mediante Ollama, sin necesidad de conexion a internet tras la descarga inicial.
- Hereda las capacidades generales de Llama 3.1 8B Instruct (codigo, razonamiento, tool calling en la base), aunque el model card no las documenta especificamente para esta variante.

## Casos de uso
- Asistentes comunitarios para zonas con conectividad intermitente: el modelo puede desplegarse en local con Ollama y usarse en centros de informacion, escuelas o puestos administrativos sin internet, atendiendo consultas en bambara y frances.
- Educacion en lengua materna: apoyo a estudiantes y docentes de Mali con explicaciones sencillas y ejemplos locales; la configuracion de frases cortas y vocabulario simple reduce la barrera linguistica frente a un LLM generico.
- Atencion al publico bilingue en administracion publica: gestion de consultas de primer nivel en frances y bambara (horarios, tramites basicos, orientacion) con la salvedad de que no conoce informacion actualizada en tiempo real.
- Traduccion de apoyo frances-bambara: uso como borrador en traducciones informales o correccion de mensajes entre hispanohablantes funcionales en frances y hablantes de bambara, validando siempre con hablantes nativos.
- Aplicaciones de mensajeria offline (SMS, tactil, clase): integracion via Ollama en clientes locales o redes locales para entornos con ancho de banda limitado.
- Investigacion y aprendizaje en IA para lenguas africanas: base de partida accesible (8B, ~5 GB) para proyectos academicos de evaluacion en lenguas mande y para construir finetunes especificos.
- Prototipado de asistentes de voz o imagen: la version online (ia.mintaservices.com) expone voz, fotos y llamadas; el usuario puede desarrollar integraciones similares partiendo de este modelo local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5 GB en cuantizacion Q4 (la descarga de Ollama declarada) para el modelo de 8B; las variantes en mayor precision requieren entre 8 y 16 GB si se ejecutan en GPU, pero el autor documenta sobre todo el requisito de RAM.
- Memoria del sistema: 8 GB de RAM como minimo y 16 GB recomendados segun el model card; ejecucion CPU viable.
- GPU recomendadas: no disponibles en el model card; por tamano del modelo base (8B) cabe holgadamente en RTX 4090, A100, H100 o tarjetas de gama media con cuantizacion Q4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion Q4 (RTX 3060/4060/4070/4090, entre otras) o incluso en CPU con RAM suficiente.
- Opciones de despliegue: Ollama (`ollama run professor-minta/mande-ia.v4`) como via oficial. Otras herramientas (llama.cpp, vLLM, TGI) no aparecen documentadas para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Base | Parametros | Contexto | Idiomas | Licencia | Distribucion |
|---|---|---|---|---|---|---|
| Mande-IA v4 | Llama 3.1 8B Instruct | ~8B | 8192 tokens | bm, fr, en | Llama 3.1 Community | Ollama (~5 GB) |
| Mande-IA v3 | Llama 3.2 3B Instruct | ~3B | No disponible | bm, fr, en (segun model card v3) | Llama 3.2 (no confirmada en ficha) | Ollama (~2 GB) |
| Llama 3.1 8B Instruct (base) | - | 8B | 8192 (oficial) | Multilingue general (sin enfoque especifico en bm) | Llama 3.1 Community | Hugging Face, Ollama y otras |
| LLM generico en bambara | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El bambara del modelo "todavia esta mejorando y puede contener errores", segun el propio autor; se recomienda revision humana en produccion.
- No hay datos publicados de evaluacion en bambara ni comparativa con otros modelos; el rendimiento real en ese idioma debe validarse con hablantes nativos.
- Modo offline: no conoce noticias, meteo ni precios actuales; cualquier consulta que dependa de informacion en tiempo real requerira herramientas o datos externos.
- Riesgo de alucinacion presente como en cualquier LLM de 8B; el model card advierte explicitamente de consultar profesionales en temas de salud, dinero o legales.
- Licencia Llama 3.1 Community License: uso comercial permitido bajo las condiciones de Meta (incluida la clausula de usuarios mensuales y los requisitos de atribucion); no es una licencia permisiva tipo Apache.
- Los repositorios en Hugging Face no alojan pesos en safetensors: la unica distribucion verificada es Ollama, lo cual limita la portabilidad a otros runtimes.
- Sin informacion sobre sesgos especificos, seguridad, filtros de contenido ni procedimiento de evaluacion; en entornos regulados o con poblaciones vulnerables conviene anadir guardrails.
- No hay registro publico de la cuantizacion, del proceso de entrenamiento ni de la procedencia de los datos de ajuste, mas alla del system prompt y los parametros de generacion.

## Enlaces
- Repositorio principal en Hugging Face: https://huggingface.co/Professorminta/mande-ia.v4
- Pagina en Ollama: https://ollama.com/professor-minta/mande-ia.v4
- Version v3: https://huggingface.co/Professorminta/mande-ia.v3
- Space de demostracion (Mande-IA Chat): https://huggingface.co/spaces/Professorminta/mande-ia-chat
- Dataset de bambara: https://huggingface.co/datasets/Professorminta/mande-ia-bambara-lexicon
- Codigo fuente: https://github.com/Professor-minta/Mande-IA
- Version online (voz, fotos, llamadas): https://ia.mintaservices.com
- Curso/autor: https://mintaservices.com y https://mintaservices.com/academy/08-ollama-mande-ia.html
- Sitio de datos para mejorar el bambara: https://data.mintaservices.com
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
