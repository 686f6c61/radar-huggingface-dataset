# OrtariaCore/Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Glimmer-1.5-30B-Uncensored-GGUF es una distribucion en formato GGUF de un ajuste ("abliterated" o uncensored) del modelo base Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario OrtariaCore el 29 de diciembre de 2026. El repositorio contiene dos ficheros resultantes de un proceso de eliminacion de rechazos (abliteration) sobre el modelo original: una cuantizacion Q4_K_XL de 24 GB de Kujirachan sin modificar y una version reducida a 16 GB generada por OrtariaCore. El modelo cuenta con 27.854.794.240 parametros en los metadatos del Hub (etiquetado comercialmente como 30B) y se distribuye bajo licencia Apache 2.0.

El proposito declarado por el autor es ofrecer un modelo conversacional que responda a peticiones que la version original rechaza, incluidas peticiones daninas. La model card no documenta arquitectura, datos de entrenamiento ni resultados de evaluacion, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. La relevancia de esta ficha es, por tanto, limitada: se trata de un derivado comunitario reciente con documentacion tecnica muy escasa y con advertencias explicitas de responsabilidad sobre el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer segun la nomenclatura convencional; no documentada en la model card) |
| Parametros totales | 27.854.794.240 en los metadatos del Hub (etiquetado como 30B) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_XL (24 GB, original de Kujirachan) y una cuantizacion de 16 GB hecha por OrtariaCore |
| Idiomas soportados | No disponibles (el campo de idiomas en el Hub aparece vacio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 15,7 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la model card ni en los metadatos del Hub. El fichero se presenta como GGUF, formato de inferencia generado por llama.cpp, lo que indica que el modelo se exporto desde pesos de otro formato no especificado. No se documentan numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo base.

Respecto al proceso de derivacion, la model card indica que el fichero Q4_K_XL de 24 GB procede de Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF y se incluye sin modificar, mientras que el fichero de 16 GB fue producido por OrtariaCore a partir de el. El termino "Abliterated" del nombre del modelo fuente corresponde a la tecnica de abliteration, que elimina direcciones de rechazo del espacio de activaciones para suprimir el comportamiento de negativa del modelo alineado. No se detalla el metodo exacto ni los datos usados en ese proceso.

## Capacidades

- Generacion de texto en modo conversacional, segun la etiqueta "conversational" del Hub.
- Compatibilidad declarada con endpoints de inferencia ("endpoints_compatible").
- Respuesta a peticiones que el modelo original rechaza, incluidas peticiones daninas segun la propia model card.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision y audio: no disponibles.
- Multilingue: no disponible (no se declaran idiomas).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Evaluacion de seguridad y red teaming: el proposito practico del modelo es generar respuestas que modelos alineados rechazan, lo que permite a equipos de seguridad probar filtros, clasificadores y politicas de despliegue con un modelo que actua como fuente de contenido no filtrado.
- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo base frente a la version modificada permite medir el efecto de eliminar direcciones de rechazo sobre capacidades generales, tasas de alucinacion y seguridad.
- Generacion de contenido de ficcion o creativo sin restricciones: el modo conversacional sin filtros de negativa puede ser util para autores que necesitan asistencia en tramas o personajes sensibles, siempre con revision humana posterior.
- Inferencia local en equipos con poca VRAM: la cuantizacion GGUF de 16 GB es la opcion mas accesible del repositorio para ejecutar el modelo con llama.cpp, Ollama o LM Studio en una GPU consumer de gama alta o en CPU con RAM suficiente; la de 24 GB requiere un equipo superior.
- Aplicaciones de chat autoalojado: al ser compatible con endpoints y exportarse a GGUF, puede integrarse en servidores locales de inferencia para asistencia de escritura o analisis de texto sin enviar datos a la nube.
- Test de robustez de cadenas de seguridad en produccion: usar las respuestas del modelo como caso adversario en baterias de pruebas automatizadas para validar que un filtro rechaza contenido dañino de forma consistente.
- Fine-tuning posterior: los pesos GGUF no son adecuados para entrenamiento directo sin conversion y requieren el modelo base para trabajos de ajuste; el valor de este repositorio es principalmente de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de 16 GB requiere aproximadamente 16-18 GB de VRAM para cargar en GPU con algo de margen para el contexto (ventana de KV cache); el fichero Q4_K_XL de 24 GB requiere aproximadamente 24-26 GB. Los calculos exactos de KV cache dependen de la longitud de contexto, que no se documenta.
- GPU recomendadas: para la cuantizacion de 16 GB, GPU consumer de gama alta (por ejemplo RTX 4090 de 24 GB) o GPU de datos como A10, L40S o A100 de 40 GB. Para la de 24 GB, se recomienda A100 40 GB o H100; tambien puede repartirse entre dos GPUs consumer con offload.
- Equipos consumer: la version de 16 GB si cabe en una GPU de 24 GB de VRAM (como RTX 4090 o RTX 3090) y puede ejecutarse parcialmente en CPU con llama.cpp; la de 24 GB no cabe en GPU consumer individual sin offload.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (formato GGUF nativo); tambien es posible usarlo en servidores compatibles con endpoints. vLLM y TGI requieren conversion desde GGUF o el modelo base en safetensors, no disponible en este repositorio.
- Latencia y throughput: no disponibles.
- RAM del sistema: con offload a CPU, prever al menos 16-24 GB de RAM ademas de la VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Documentacion |
|---|---|---|---|---|---|
| Glimmer-1.5-30B-Uncensored-GGUF (OrtariaCore) | 27,85B | No disponible | Apache 2.0 | GGUF | Minima (model card breve) |
| Muse-Glimmer-1.5-30B (meta-models) | 27,85B (herencia) | No disponible | No disponible en esta ficha | No disponible | No disponible |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF | 27,85B (herencia) | No disponible | No disponible | GGUF | No disponible |
| Otros modelos abliterated de ~30B | Variable | Variable | Variable | GGUF | No disponible |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas; los tres primeros modelos comparten base, por lo que las diferencias se limitan al proceso de abliteration y a la cuantizacion. Cualquier comparativa con modelos de otros autores (Llama, Qwen, Mistral de tamano equivalente) requeriria datos no disponibles en esta fuente.

## Limitaciones y advertencias

- La model card advierte explicitamente de que estos ficheros responden a peticiones que el original rechaza, incluidas peticiones daninas; el usuario asume la responsabilidad de su uso y se remite a la Usage Policy de Meta.
- Riesgo elevado de contenido danino o inapropiado en las respuestas, derivado del proceso de abliteration.
- Sesgos conocidos: no disponibles; al no documentarse los datos de entrenamiento del modelo base, no se pueden caracterizar sesgos especificos, aunque el filtrado de seguridad suprimido puede aumentar sesgos estereotipados o contenido ofensivo.
- Riesgo de alucinacion: no cuantificado; la abliteration puede degradar la calidad de respuestas y el seguimiento de instrucciones, sin que haya datos publicados que lo confirmen.
- Contexto e idiomas limite: no disponibles.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de aviso de licencia; sin embargo, la model card remite a la Usage Policy de Meta, que puede imponer restricciones adicionales sobre el uso derivado del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: caracter reciente y sin validacion comunitaria.
- El fichero de 16 GB no documenta el esquema de cuantizacion empleado ni su perdida de calidad frente al Q4_K_XL de 24 GB.
- Produce contenido filtrado: no se recomienda su uso en atencion al cliente ni en aplicaciones de cara al publico sin un filtro de salida adicional.
- Los pesos GGUF no son directamente compatibles con entrenamiento o fine-tuning mediante las herramientas habituales de transformers sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrtariaCore/Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fuente del fichero Q4_K_XL: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- Documento de politica de uso referenciado en la model card (ruta interna del repositorio): USAGE_POLICY.md
