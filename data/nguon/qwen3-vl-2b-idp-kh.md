# Nguon/Qwen3-VL-2B-IDP-KH

## Resumen

Qwen3-VL-2B-IDP-KH es un modelo multimodal de tipo vision-language (VL) publicado por el usuario Nguon en Hugging Face, derivado de la familia Qwen3-VL de 2 mil millones de parametros y adaptado al jemer (khmer, codigo `km`). El repositorio contiene pesos en formato safetensors con arquitectura `qwen3_vl` y una licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo resuelve tareas de comprension conjunta de imagen y texto, incluyendo la extraccion de informacion de documentos (IDP, por sus siglas en ingles *intelligent document processing*), en un contexto multilingue que cubre jemer, ingles y chino. Su relevancia actual radica en ser una variante de bajo coste computacional (2.127.532.032 parametros totales, repositorio de 4,3 GB) orientada a un idioma de bajos recursos como el jemer, donde existen pocos modelos open source con capacidades de vision.

La model card publicada no incluye informacion tecnica detallada sobre entrenamiento, datos, benchmarks ni instrucciones de uso, por lo que muchos apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal vision-language) |
| Parametros totales | 2.127.532.032 (aproximadamente 2,13 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | km (jemer), en (ingles), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,3 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del Hub es `qwen3_vl`, correspondiente a la familia Qwen3-VL, un modelo transformer multimodal que combina un codificador de vision con un modelo de lenguaje de la serie Qwen3. El numero de parametros totales registrado en el Hub es de 2.127.532.032, coherente con una variante de 2B de la familia.

No se ha publicado en la informacion disponible ningun dato sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla el procedimiento de adaptacion al jemer ni si se realizo ajuste fino supervisado, continuacion de preentrenamiento o traduccion de datos de instrucciones.

## Capacidades

- Procesamiento multimodal de imagen y texto, segun la arquitectura `qwen3_vl` declarada.
- Generacion de texto en jemer, ingles y chino.
- Extraccion de informacion de documentos (IDP) por el sufijo `IDP` del nombre del modelo, aunque la model card no describe el procedimiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Digitalizacion de documentos administrativos en jemer: el modelo puede recibir imagenes de formularios, carnets o facturas y devolver texto estructurado en jemer o ingles, aprovechando su naturaleza vision-language y el soporte del idioma `km` declarado en los metadatos.
- Extraccion de campos clave en pipelines de IDP: integrado en un flujo de procesamiento documental, el modelo puede identificar y transcribir campos como nombres, fechas o numeros de identificacion a partir de imagenes escaneadas.
- Atencion al cliente en jemer con soporte de imagenes: un asistente conversacional puede recibir capturas de pantalla o fotos enviadas por el usuario y responder en jemer o ingles, aunque la longitud de contexto no esta documentada.
- Traduccion asistida jemer-ingles y jemer-chino: el modelo cubre los tres idiomas declarados y puede emplearse para traduccion de texto y de contenido presente en imagenes.
- Analisis de imagenes en aplicaciones educativas: apoyo a la comprension de material grafico en jemer, como diagramas o ilustraciones de libros de texto, con respuestas en el mismo idioma.
- Prototipado rapido en entornos con recursos limitados: al tener 2,13 mil millones de parametros y un repositorio de 4,3 GB, puede desplegarse en GPU de consumo para pruebas de concepto de aplicaciones multimodales en jemer.
- Moderacion o clasificacion de contenido visual con etiquetas en jemer: el modelo puede describir imagenes y generar etiquetas o resumenes en jemer para sistemas de catalogacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,3 GB de pesos mas overhead de activaciones y cache KV, en torno a 6-8 GB en funcion de la longitud de contexto.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2,5-3 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 1,5-2 GB de pesos.
- GPU recomendadas para produccion: A100, H100 o L40S para despliegues concurrentes; RTX 4090 o RTX A6000 para inferencia de baja latencia en una sola tarjeta.
- GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) en fp16 o cuantizado.
- Opciones de despliegue: no hay informacion especifica en la model card; al ser un modelo `qwen3_vl` con pesos safetensors, es compatible con frameworks que soporten la arquitectura Qwen3-VL (por ejemplo, transformers con soporte de la familia, vLLM o TGI si la version instalada incluye el modelo). No se confirma soporte de GGUF ni de llama.cpp en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-2B-IDP-KH (este modelo) | 2,13B | no disponible | km, en, zh | Apache 2.0 | Variante adaptada al jemer, sin benchmarks publicados |
| Qwen3-VL-2B (base) | aproximadamente 2B | no disponible en esta ficha | multilingue (familia Qwen) | Apache 2.0 | Modelo base de la familia; el presente modelo deriva de el |
| Qwen2-VL-2B | aproximadamente 2B | no disponible en esta ficha | multilingue | Apache 2.0 | Generacion anterior de la familia VL de Qwen |
| Otros modelos VL de 2B (por ejemplo, variantes de PaliGemma o SmolVLM) | 2-3B | no disponible en esta ficha | principalmente ingles y multilingue europeo | licencias variables | No cubren jemer de forma nativa |

La comparativa se limita a la familia Qwen porque la informacion proporcionada no incluye datos de benchmarks ni de contexto que permitan contrastes cuantitativos con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B, es esperable una tasa de errores mayor que en variantes de mayor tamano, especialmente en tareas de extraccion de texto en jemer.
- La cobertura del jemer no esta verificada con benchmarks publicados; el sufijo `IDP-KH` sugiere adaptacion al idioma, pero no hay evidencia cuantitativa en la informacion disponible.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con documentos extensos.
- No se indica si el modelo soporta tool calling, modo thinking ni razonamiento multi-paso; no debe asumirse en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no hay restricciones adicionales declaradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria ni informes de uso en produccion.
- No se dispone de informacion sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni sobre compatibilidad verificada con motores de inferencia concretos.

## Enlaces

- Hugging Face: https://huggingface.co/Nguon/Qwen3-VL-2B-IDP-KH
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
