# saitejabandaru/hiresight-resume-ai

## Resumen

HireSight Resume AI es un modelo de clasificacion de texto basado en DeBERTa-v3-base, afinado por Sai Teja Bandaru para extraer perfiles estructurados, puntuaciones de compatibilidad con sistemas ATS y categorias de rol a partir de texto de curriculos no estructurado. El modelo realiza una tarea de sequence classification sobre 25 categorias laborales (la model card menciona 25 categorias en los datos y 24 en el diagrama de arquitectura) y esta pensado para plataformas de RRHH y ATS.

Se trata de un fine-tuning de `microsoft/deberta-v3-base` con 184,4 millones de parametros, entrenado sobre un conjunto de 2.484 curriculos etiquetados en 25 categorias de empleo. El autor reporta una precision de validacion del 91,5 %. Es relevante para desarrolladores que necesitan un clasificador ligero de curriculos que se pueda cargar directamente con `transformers` y desplegar en infraestructura modesta, con licencia Apache 2.0 que permite uso comercial.

El modelo fue publicado originalmente en Kaggle con DOI y replicado en Hugging Face con los mismos ficheros. Solo soporta ingles y su alcance funcional se limita a clasificacion de texto: no es un modelo generativo ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder, sequence classification) |
| Parametros totales | 184.440.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-v3-base usa tipicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |
| Tarea | text-classification (sequence classification) |
| Modelo base | microsoft/deberta-v3-base |
| Numero de clases | 25 categorias laborales (24 en el diagrama de la model card) |
| Tamano del repositorio | 0,4 GB |
| Descargas en Hugging Face | 49 |
| Likes en Hugging Face | 1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de DeBERTa-v3-base: un encoder transformer con mecanismo de atencion desacoplada y embeddings mejorados (disentangled attention y enhanced mask decoder), al que se anade una cabeza de clasificacion de secuencia. El pipeline es: tokenizador DeBERTa, encoder DeBERTa-v3 y cabeza de clasificacion que produce una de las categorias laborales.

El entrenamiento consistio en un fine-tuning supervisado sobre 2.484 curriculos etiquetados en 25 categorias de empleo. La model card no detalla el numero de tokens, la composicion del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (lo cual es esperable, al tratarse de un clasificador y no de un modelo generativo). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto de curriculos en categorias laborales (25 clases segun los datos de entrenamiento).
- Extraccion de perfiles estructurados y puntuaciones de compatibilidad ATS segun la descripcion del autor.
- Deteccion del rol o categoria profesional a partir de texto libre de curriculo.
- Inferencia directa mediante `transformers` con la pipeline `text-classification`.
- Compatible con Text Embeddings Inference y endpoints compatibles segun los tags del Hub.
- Soporte exclusivo de ingles.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Clasificacion automatica de curriculos en un ATS: el modelo recibe el texto del curriculo y devuelve la categoria laboral, permitiendo enrutar candidaturas a los equipos de reclutamiento correspondientes sin revision manual inicial.
- Filtrado previo de candidaturas: en un pipeline de seleccion, se puede usar para descartar o priorizar curriculos por rol antes de aplicar filtros mas costosos, aprovechando su tamano reducido y su baja latencia esperada.
- Puntuacion de compatibilidad con ATS: segun el autor, el modelo puede producir puntuaciones de compatibilidad ATS, utiles para dar feedback automatico a candidatos sobre su curriculo.
- Enriquecimiento de bases de datos de talento: clasificar curriculos historicos almacenados para etiquetarlos por rol y facilitar busquedas y segmentacion en un CRM de RRHH.
- Analitica de mercado laboral: procesar lotes de curriculos anonimizados para medir la distribucion de perfiles por categoria y detectar tendencias de contratacion.
- Integracion en portales de empleo: al subir un curriculo, el modelo sugiere automaticamente la categoria profesional del candidato y las ofertas relevantes.
- Prototipado rapido en investigacion de RRHH: al cargarse con `transformers` y pesar 0,4 GB, permite experimentar con clasificacion de curriculos en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy (validacion) | 91,5 % | Reportado por el autor en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es la precision de validacion del 91,5 % sobre el conjunto de 2.484 curriculos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7-0,8 GB para los pesos (184,4 M de parametros), mas overhead de activaciones y tokenizador; en fp16/bf16 se reduce a unos 0,4 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G, A100 o H100, aunque el modelo es lo bastante pequeno para no requerir GPU de datacenter.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HireSight Resume AI | 184,4 M | no disponible | Clasificacion de curriculos (25 clases) | Apache 2.0 | Hugging Face y Kaggle |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (tipico) | Modelo base encoder | MIT | Hugging Face |
| Modelos de clasificacion de curriculos en el Hub | no disponible | no disponible | Clasificacion de curriculos | variable | Hugging Face |

La comparativa mas directa es con su modelo base `microsoft/deberta-v3-base`: mismos parametros (184,4 M), pero HireSight anade una cabeza de clasificacion afinada para 25 categorias laborales y reporta un 91,5 % de precision en validacion. No se dispone de datos de otros clasificadores de curriculos especificos para comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Solo soporta ingles: los curriculos en otros idiomas no estan cubiertos y probablemente degraden la precision.
- El dataset de entrenamiento es pequeno (2.484 curriculos), por lo que puede haber sesgos de dominio y sobreajuste a los formatos y roles presentes en esos datos.
- La model card no documenta analisis de sesgos por genero, edad, etnia u otros atributos protegidos; en un contexto de RRHH esto es un riesgo relevante que debe evaluarse antes de produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas o poco calibradas en curriculos atipicos o con roles ambiguos.
- La model card menciona 25 categorias en los datos y 24 en el diagrama de arquitectura; existe una discrepancia no resuelta sobre el numero exacto de clases.
- No se documentan la longitud de contexto efectiva, la cuantizacion soportada ni los requisitos de hardware; estos datos deben verificarse en el `config.json` del repositorio.
- Uso comercial permitido por la licencia Apache 2.0, pero el uso en decisiones de contratacion puede estar sujeto a regulacion especifica (por ejemplo, normativa de IA en RRHH) que el autor no aborda.
- El modelo tiene muy poca traccion (49 descargas, 1 like) y no se han publicado evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/hiresight-resume-ai
- Kaggle (publicacion original): https://www.kaggle.com/models/saitejabandaruin/hiresight-resume-ai
- DOI: https://doi.org/10.34740/kaggle/m/740649
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
