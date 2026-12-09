# Zubr-AI/lingva-buslik-0.8b

## Resumen

Lingva Buslik 0.8B es un modelo de traduccion automatica de 890 millones de parametros desarrollado por Zubr-AI (bajo el identificador alekringtonnn-ai). Su proposito es cubrir la traduccion de frases cortas y de documentos extensos en hardware modesto, incluyendo telefonos moviles, donde modelos de traduccion de 8B o superiores no caben. Se distribuye en formato GGUF y su licencia es Apache 2.0.

El modelo no es un fine-tune convencional: el autor declara un pipeline de entrenamiento propio que destila los datos y el conocimiento de la linea PLaMo (arquitectura plamo3) en un modelo compacto. La innovacion tecnica central es la generacion de tokens con vocabulario restringido (VCTG, vocabulary-constrained token generation), que limita la generacion a un diccionario apropiado a la tarea de traduccion, y una organizacion jerarquica del texto en grupos semanticos (grupo general, subgrupos y mini-grupos) que permite procesar documentos largos por bloques manteniendo coherencia terminologica.

El modelo declara soporte para 51 idiomas y una ventana de contexto de 256K tokens, ademas de deteccion automatica de idioma y parametros explicitos de idioma origen, idioma destino, registro y glosario. Es relevante para quienes necesitan traduccion multilingue de bajo coste computacional, con despliegue en CPU o GPU de consumo y sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linea PLaMo (plamo3), transformer; generacion con vocabulario restringido (VCTG) |
| Parametros totales | 890.344.960 (~0,89B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (256K, segun model card) |
| Tipos de cuantizacion | GGUF; 3 variantes de cuantizacion en el repositorio (detalle de tipos no disponible) |
| Idiomas soportados | 51 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 1,4 GB; archivos cuantizados desde ~0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura procede de la linea PLaMo (plamo3), un transformer de traduccion. Segun la model card, el modelo no copia pesos ni aplica un fine-tune estandar: se describe como un entrenamiento propio desde cero que destila los datos y el conocimiento del modelo plamo3 en un traductor de 0,8B. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion principal es VCTG (vocabulary-constrained token generation): en lugar de muestrear sobre todo el vocabulario, la generacion se restringe a un diccionario adecuado a la tarea, lo que segun el autor acelera la generacion, mantiene el registro estilistico y evita derivas en textos largos. Sobre esa base se construye un arbol semantico jerarquico: un grupo general con el tema del texto, subgrupos con temas mas especificos y mini-grupos que almacenan un numero fijo de palabras. Cada frase se traduce dentro del grupo al que pertenece, con su propio contexto local, y los grupos intercambian contexto entre si para mantener la coherencia terminologica a lo largo del documento. El texto completo se procesa grupo a grupo.

## Capacidades

- Traduccion automatica multilingue entre 51 idiomas, con deteccion automatica de idioma (por ejemplo, entrada en japones o ingles y salida en el otro).
- Traduccion de frases cortas y de documentos extensos, apoyada en la ventana de 256K tokens y en el procesamiento por grupos semanticos.
- Parametros de control explicitos: `target_lang`, `source_lang`, `form` (registro) y `glossary` (glosario terminologico).
- Generacion de tokens con vocabulario restringido (VCTG) para salida estilisticamente consistente.
- Conversacional: la etiqueta `conversational` figura entre las del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento explicito; no disponibles.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede traducir paginas de documentacion o README entre los 51 idiomas soportados dentro de un mismo flujo de integracion, con el glosario configurado para fijar terminologia de producto.
- Localizacion de aplicaciones moviles: al ocupar desde ~0,4 GB en GGUF, puede ejecutarse en el propio dispositivo o en un servidor de bajos recursos para traducir cadenas de interfaz y textos de ayuda sin llamadas a APIs externas.
- Atencion al cliente multilingue: traduccion de conversaciones de soporte entre idiomas con deteccion automatica del idioma de entrada, usando el parametro `form` para mantener un registro adecuado.
- Traduccion de contratos y documentos legales extensos: la ventana de 256K tokens y el arbol de grupos semanticos permiten procesar un documento completo manteniendo coherencia terminologica entre secciones mediante el intercambio de contexto entre grupos.
- Traduccion de articulos y contenido editorial largo: el procesamiento grupo a grupo evita la deriva estilistica en textos de varias decenas de miles de palabras, con el glosario fijando nombres propios y terminos recurrentes.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo de 0,8B en GGUF, puede ejecutarse en CPU para traducir grandes volumenes de texto con coste de infraestructura bajo.
- Traduccion de subtitulos y transcripciones: frases cortas con deteccion automatica de idioma y salida estilisticamente consistente gracias a VCTG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamano, un modelo de 0,89B en cuantizacion de 4 bits ocupa del orden de 0,5 GB de pesos, y en 8 bits alrededor de 0,9 GB, a lo que hay que sumar la memoria de la cache KV, que crece con la ventana de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU de consumo con al menos 2-4 GB de VRAM libre deberia poder alojar el modelo en cuantizaciones bajas.
- GPU de consumo: si cabe en GPU de consumo; el autor indica ejecucion en PC, portatiles, servidores y telefonos.
- Opciones de despliegue: el formato es GGUF, por lo que es compatible con llama.cpp y con runners basados en GGUF como Ollama; la libreria declarada es VCTG. No se confirma soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor afirma generacion rapida por la restriccion de vocabulario, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lingva Buslik 0.8B | ~0,89B | 256K | Apache 2.0 | GGUF | Traduccion multilingue con VCTG y grupos semanticos |
| Modelos de traduccion de la linea PLaMo (plamo3) | no disponible | no disponible | no disponible | no disponible | Base de conocimiento y datos del modelo; mayor tamano segun el autor |
| Traductores genericos de ~1B (por ejemplo, variantes pequenas de NLLB o M2M) | ~0,6-1,3B | no disponible | varía (a menudo no comercial) | safetensors, GGUF en algunos casos | Alternativas de la misma categoria; no se dispone de comparacion de rendimiento |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados que respalden las afirmaciones de calidad del autor; conviene validar el modelo en el dominio concreto antes de usarlo en produccion.
- La model card no detalla la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos idiomaticos o culturales; se desconoce el comportamiento en registros muy especializados.
- Riesgo de alucinacion y de traducciones plausibles pero incorrectas, inherente a los modelos generativos, especialmente en terminologia tecnica o juridica sin glosario.
- El procesamiento por grupos semanticos y la restriccion de vocabulario son mecanismos descritos por el autor sin validacion externa publicada; su comportamiento real puede diferir del descrito.
- Aunque se declaran 51 idiomas, no se especifica el volumen de datos por idioma; la calidad puede ser desigual entre los idiomas con menos recursos (por ejemplo, ceb, jv, my, ne).
- La ventana de 256K tokens exige memoria de cache KV proporcional al contexto utilizado; en hardware muy limitado habra que reducir el contexto efectivo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y verificar las obligaciones de atribucion.
- El repositorio tiene pocas descargas (411) y un solo like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/lingva-buslik-0.8b
- Repositorio citado en la model card: alekringtonnn-ai/lingva-buslik-0.8b (no se proporciona URL directa)
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
