# Reeirl/reel-irl-models

## Resumen

Reel IRL on-device models es un repositorio de modelos ligeros en formato ONNX pensados para ejecutarse directamente en el telefono dentro de la aplicacion Reel IRL, sin enviar datos del usuario a servidores externos. El repositorio agrupa dos componentes: THX-01, un clasificador de categoria de lugar derivado de mmBERT (jhu-clsp/mmBERT-base), y place-tagger-v2, un etiquetador de entidades (nombre y direccion) afinado desde microsoft/Multilingual-MiniLM-L12-H384. El autor es Reeirl y el conjunto se publica bajo licencia Apache-2.0.

La relevancia actual radica en el enfoque "on-device": modelos pequenos, cuantizados a 8 bits y empaquetados en un unico artefacto de 0,6 GB que la app descarga una sola vez. Esto permite clasificacion de lugares y extraccion de entidades sobre texto multilingue (14 idiomas) con privacidad por diseno y sin dependencia de red. No se trata de un modelo generativo generalista, sino de un paquete de tareas especificas de NLP para una aplicacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base para THX-01; MiniLM-L12-H384 para place-tagger-v2) |
| Parametros totales | no disponible (repo de 0,6 GB; pesos en 8-bit ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit ONNX |
| Idiomas soportados | en, de, fr, es, it, ar, zh, ja, ko, th, vi, id, ms, tl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx), vocab.json, merges.bin, norm.json |

## Arquitectura y entrenamiento

THX-01 es un clasificador de categoria de lugar basado en mmBERT (jhu-clsp/mmBERT-base), exportado a ONNX en 8 bits y acompanado de vocab.json y merges.bin para el tokenizador. Su salida es una sugerencia de categoria para un lugar. place-tagger-v2 es un modelo de etiquetado de secuencias afinado desde microsoft/Multilingual-MiniLM-L12-H384 (MIT) usando el tokenizador de xlm-roberta-base (MIT), tambien en ONNX de 8 bits; emplea un esquema BIO con las etiquetas O, B-NAME, I-NAME, B-ADDR e I-ADDR para marcar nombre y direccion en el texto de una publicacion social. Incluye vocab.json como vocabulario unigram [piece, score] y norm.json con la normalizacion por caracter del tokenizador.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni sobre uso de RLHF o DPO. Ambos modelos son encoders de tarea especifica, no modelos generativos, por lo que no aplica un pipeline de alineamiento conversacional. La innovacion principal es el empaquetado on-device: descarga unica por la app y ejecucion local sin datos de usuario en los ficheros.

## Capacidades

- Clasificacion de categoria de lugar a partir de texto (THX-01).
- Extraccion de entidades de nombre de lugar y direccion en publicaciones sociales con etiquetado BIO (place-tagger-v2).
- Procesamiento multilingue en 14 idiomas: ingles, aleman, frances, espanol, italiano, arabe, chino, japones, coreano, tailandes, vietnamita, indonesio, malayo y filipino.
- Ejecucion local en dispositivo (on-device) mediante ONNX en 8 bits.
- No dispone de generacion de texto, razonamiento libre, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Autocompletado de categoria en una app de lugares: al escribir una resena o publicacion, THX-01 sugiere la categoria del sitio a partir del texto; al ser un clasificador ONNX de 8 bits, la inferencia se ejecuta en el telefono sin latencia de red.
- Extraccion de nombre y direccion de una publicacion social: place-tagger-v2 etiqueta B-NAME/I-NAME y B-ADDR/I-ADDR para rellenar automaticamente la ficha de un lugar dentro de la app.
- Privacidad por diseno en aplicaciones de geolocalizacion: al descargarse una sola vez y ejecutarse localmente, los textos del usuario no salen del dispositivo, lo que facilita el cumplimiento de normativas de proteccion de datos.
- Soporte multilingue en mercados internacionales: con 14 idiomas cubiertos, la misma app puede procesar publicaciones en espanol, arabe, japones o tailandes sin modelos separados por idioma.
- Moderacion o enriquecimiento offline: en escenarios con conectividad intermitente, el paquete ONNX permite clasificar y etiquetar contenido almacenado localmente y sincronizar despues.
- Pipeline de analisis de resenas en servidor ligero: los mismos ficheros ONNX pueden ejecutarse en un backend con ONNX Runtime para preprocesar grandes volumenes de resenas antes de un analisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma exacta; el repositorio completo ocupa 0,6 GB y los pesos estan en ONNX de 8 bits, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no aplica para el caso principal (ejecucion en CPU de telefono mediante ONNX Runtime); en servidor puede ejecutarse en CPU o en cualquier GPU compatible con ONNX Runtime.
- GPU de consumo: el diseno on-device implica que cabe en hardware movil y en cualquier PC de consumo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (movil y escritorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reel IRL on-device models (THX-01 + place-tagger-v2) | Encoders de clasificacion y NER, ONNX 8-bit | no disponible | no disponible | Apache-2.0 | Hugging Face (Reeirl/reel-irl-models) |
| jhu-clsp/mmBERT-base | Encoder multilingue base | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| microsoft/Multilingual-MiniLM-L12-H384 | Encoder multilingue compacto | no disponible en la informacion | no disponible | MIT | Hugging Face |

La comparativa se limita a los modelos base citados en la model card; no se dispone de datos de rendimiento para contrastar metricas.

## Limitaciones y advertencias

- Modelos de tarea especifica: no generan texto ni razonan; su uso fuera de clasificacion de categoria y etiquetado de entidades no esta soportado.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de clasificaciones erroneas o entidades mal etiquetadas en textos ambiguos o ruidosos.
- No se documentan sesgos conocidos ni evaluaciones de robustez por idioma.
- La longitud de contexto no esta publicada, lo que limita saber que textos largos pueden procesarse.
- La licencia Apache-2.0 permite uso comercial, pero THX-01 incluye mmBERT y place-tagger-v2 deriva de MiniLM (MIT); deben respetarse los avisos de LICENSE y NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se especifica el pipeline de Hugging Face ni documentacion de integracion fuera de la app Reel IRL.

## Enlaces

- Hugging Face: https://huggingface.co/Reeirl/reel-irl-models
- mmBERT (modelo base de THX-01): https://huggingface.co/jhu-clsp/mmBERT-base
- Multilingual-MiniLM-L12-H384 (modelo base de place-tagger-v2): https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- xlm-roberta-base (tokenizador): https://huggingface.co/FacebookAI/xlm-roberta-base
