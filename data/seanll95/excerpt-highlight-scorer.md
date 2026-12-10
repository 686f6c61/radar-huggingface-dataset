# seanll95/excerpt-highlight-scorer

## Resumen

Excerpt highlight scorer es un modelo de ranking de texto publicado por el usuario seanll95 en Hugging Face. Se trata de un cross-encoder basado en una arquitectura tipo ELECTRA, exportado a Core ML y pensado para ejecutarse en dispositivos Apple. Su tarea no es la generacion de texto, sino puntuar pasajes candidatos segun la probabilidad de que un lector los subraye o destaque, una tarea de ranking de relevancia subjetiva.

El modelo se utiliza en la aplicacion iOS Excerpt, concretamente en la funcionalidad Suggested Highlights, que descarga el modelo en el primer uso en lugar de incluirlo en el binario de la app. Esta decision de diseno explica el formato Core ML y la organizacion del repositorio por revisiones (v1, v2, etc.), que permite fijar una version concreta y descargar solo ese directorio.

La relevancia del modelo es limitada y muy especifica: no es un modelo de proposito general, no esta pensado para inferencia en servidor y no documenta idiomas, benchmarks ni datos de entrenamiento. El repositorio ocupa 0,7 GB y acumula 7 descargas en el momento de la consulta. La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion tecnica detallada limita seriamente su evaluacion fuera de su caso de uso original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder tipo ELECTRA (no se especifica la variante exacta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos en formato Core ML compilado en dispositivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage) |
| Tokenizador | WordPiece (tokenizer.json) |
| Entradas | input_ids, attention_mask, token_type_ids |
| Salidas | logits |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como un cross-encoder Core ML. El nombre del paquete, `electra-crowd-v4.mlpackage`, sugiere una base ELECTRA y un entrenamiento con datos de anotacion colectiva (crowd), probablemente etiquetas de subrayados realizados por lectores reales. La tarea es de ranking: dado un pasaje candidato, el modelo emite logits que reflejan la probabilidad de que ese pasaje sea destacado por un lector.

No se documenta el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El paquete incluye `tokenizer_config.json` y `manifest.json` descritos como "provenance only", es decir, sin funcion operativa mas alla de trazabilidad. El batch dimension esta fijado a 1 y la aplicacion gestiona el batching mediante `MLArrayBatchProvider`, lo que indica un diseno orientado a inferencia interactiva en dispositivo y no a throughput masivo.

## Capacidades

- Puntuacion de pasajes: genera logits de relevancia para un par (consulta o documento, pasaje candidato) en un esquema cross-encoder.
- Ranking de candidatos: permite ordenar multiples pasajes por probabilidad de ser destacados.
- Inferencia en dispositivo: formato Core ML compilado en el dispositivo Apple, sin necesidad de servidor.
- Versionado por revisiones: el repositorio organiza cada version en un directorio de nivel superior, lo que permite fijar y descargar una revision concreta.
- Tokenizacion WordPiece incluida en el paquete.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Funcionalidad Suggested Highlights en la app Excerpt: el modelo puntua pasajes de un texto y la app muestra los que superan un umbral, descargando la revision fijada en el primer uso. Es su caso de uso original y documentado.
- Lectura asistida en aplicaciones iOS: integracion mediante Core ML para resaltar automaticamente fragmentos relevantes de articulos o libros sin enviar contenido a un servidor.
- Filtrado de candidatos en pipelines de resumen extractivo: usar los logits como senal de seleccion para elegir frases representativas antes de un paso de generacion.
- Anotacion asisitida de corpus: preetiquetar pasajes candidatos a destacar para que anotadores humanos revisen, reduciendo el coste de anotacion manual.
- Procesamiento con privacidad: al ejecutarse en dispositivo, es adecuado para textos sensibles que no deben salir del terminal.
- Prototipado de ranking de relevancia subjetiva: servir como linea base para experimentos de seleccion de contenido en entornos Apple, dado su formato Core ML y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple con soporte Core ML (iPhone, iPad, Mac con Neural Engine o GPU compatible).
- VRAM estimada: no disponible. El repositorio ocupa 0,7 GB, pero no se detalla el reparto entre pesos y metadatos.
- GPU recomendadas: no aplica en el sentido habitual; el destino es hardware Apple. Para conversion o experimentacion en escritorio se puede usar un Mac con chip de la serie M.
- Cabe en GPU de consumo: no hay datos para confirmarlo; el formato Core ML no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: Core ML en iOS y macOS mediante `MLArrayBatchProvider`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Excerpt highlight scorer | Cross-encoder ELECTRA (Core ML) | no disponible | no disponible | Apache 2.0 | Core ML | Hugging Face, 7 descargas |
| Alternativas de cross-encoder para ranking | Cross-encoder | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Documentacion tecnica muy escasa: no se publican parametros, contexto, idiomas, datos de entrenamiento ni evaluacion.
- Especificidad de dominio: el modelo esta entrenado para predecir subrayados de lectores, no para relevancia general ni para generacion.
- Idiomas no declarados: no se puede asumir soporte multilingue ni siquiera monolingue mas alla de lo que sugiera el tokenizador WordPiece.
- Riesgo de sesgo: al entrenarse con anotaciones de una comunidad concreta, los criterios de "destacable" pueden reflejar sesgos de ese grupo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los logits pueden sobrevalorar pasajes llamativos sin relevancia real.
- Dependencia de plataforma: el formato Core ML limita su uso fuera del ecosistema Apple.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del servicio Excerpt si se reutiliza en un producto competidor.
- Baja adopcion: 7 descargas y 0 likes, sin evidencia de validacion externa.
- Sin garantias de mantenimiento: el autor publica revisiones manualmente y la app fija una constante de version, lo que puede dejar revisiones antiguas sin soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seanll95/excerpt-highlight-scorer
- Aplicacion Excerpt: https://octetmediteranee.eu/excerpt/
