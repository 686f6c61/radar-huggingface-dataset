# S3ckn11g0r/CROWN-Krea2-Douyin-Babe-OOTD

## Resumen

CROWN-Krea2-Douyin-Babe-OOTD es un adaptador LoRA de estilo y estética para generación de imagen a texto, creado por el usuario S3ckn11g0r (marca NineCrowns / CROWN) sobre el modelo base krea/Krea-2-Turbo. Su propósito es reproducir el aspecto de retratos y fotografías de moda OOTD (outfit of the day) propios de influencers de Douyin, con rostros de rasgos de Asia Oriental, piel con textura real y prendas con detalle de tejido nítido.

El adaptador se entrenó a resolución nativa de 1024×1536 con un rango de LoRA de 64 y un conjunto de 295 imágenes etiquetadas individualmente con Qwen3-VL, filtrando previamente por nitidez (Laplacian >= 85). La innovación declarada por el autor es una arquitectura de entrenamiento que congela por completo el bloque TextFusionTransformer y solo actualiza las 224 capas SingleStreamBlock, con el objetivo de evitar el desenfoque en primeros planos.

Es relevante ahora porque los LoRA de estética hiperrealista para modelos de difusión de última generación permiten a estudios pequeños y creadores individuales obtener resultados de calidad comercial sin reentrenar el modelo base, y porque este adaptador está calibrado específicamente para la inferencia rápida de 8 pasos de Krea 2 Turbo (CFG 1.0, mu 1.15), lo que reduce el coste computacional por imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión de imagen a texto; el autor indica que solo se entrenan las 224 capas SingleStreamBlock y se congela el TextFusionTransformer |
| Parámetros totales | No disponible (el fichero de pesos ocupa 435,94 MB en safetensors, con rango 64) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | No disponible; el adaptador se distribuye en safetensors y se aplica sobre el base en bf16 (krea2_turbo_bf16.safetensors o krea2_raw_bf16.safetensors) |
| Idiomas soportados | No disponible (el prompt de instancia y las etiquetas de entrenamiento están en inglés; la documentación está en inglés y chino) |
| Licencia | bespoke-lora-license (etiqueta "other" en Hugging Face, con enlace a civitai.com/user/NineCrowns) |
| Formato de pesos | safetensors (CROWN_Krea2_Douyin_Babe_Edgy_OOTD_V1_r64.safetensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 entrenado sobre krea/Krea-2-Turbo, con compatibilidad declarada también con krea2_raw_bf16.safetensors. El autor describe un esquema de "Blocks-Only Architecture" en el que únicamente se actualizan las 224 capas SingleStreamBlock del modelo base mientras el TextFusionTransformer permanece congelado y a cero. Según la model card, esta decisión busca preservar el microcontraste y eliminar el emborronado típico en retratos en primer plano.

El entrenamiento se realizó en un clúster de 8×NVIDIA B200 a resolución nativa de 1024×1536. El conjunto de datos son 295 imágenes de retrato y moda de estética Douyin, filtradas por nitidez con un umbral de Laplacian >= 85 y etiquetadas una a una con Qwen3-VL. El adaptador se ajustó con el adaptador de de-destilación de Ostris para mantener la calidad en la inferencia de 8 pasos propia de Krea 2 Turbo. No se detallan en la información disponible el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de difusión de imagen).

## Capacidades

- Generación de imagen a texto fotorrealista con estética de influencer de Douyin y moda OOTD.
- Retratos en primer plano con rasgos de Asia Oriental: estructura facial, línea de mandíbula en V, poros de piel con dispersión subsuperficial, brillos en el iris y hebras de cabello individuales.
- Fotografía de moda en plano medio o tres cuartos: proporciones de cintura y cadera, manos de cinco dedos, texturas de punto, satén, terciopelo y denim, con iluminación urbana e interior de foco profundo.
- Control de estilo mediante dos palabras de activación: crown_babe_face para primeros planos y crown_babe_ootd para planos de moda en tres cuartos.
- Inferencia rápida en 8 pasos con CFG 1.0 y mu 1.15 sobre Krea 2 Turbo; compatible también con el modo de 28 pasos y CFG 3.5 de Krea 2 Raw.
- Integración con ComfyUI y flujos de trabajo en la nube (RunningHub Global y RunningHub CN).
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades de audio o vídeo; es exclusivamente un adaptador de imagen.

## Casos de uso

- Generación de catálogos de moda para comercio electrónico: el LoRA produce planos de tres cuartos con texturas de tejido nítidas (punto, satén, denim) y proporciones corporales realistas, adecuadas para fichas de producto de marcas de ropa femenina.
- Creación de contenido para redes sociales: con la palabra de activación crown_babe_face se obtienen primeros planos de rostro con poros y brillos en los ojos, útiles para publicaciones de moda y belleza en plataformas tipo Douyin, Instagram o TikTok.
- Prototipado de campañas publicitarias: permite a un equipo de marketing generar variantes de una misma modelo virtual con distintas prendas OOTD en 8 pasos por imagen, reduciendo el coste frente a una sesión fotográfica real.
- Pruebas de concepto de videojuegos y avatares: el adaptador sirve para generar retratos de personajes femeninos de estilo asiático contemporáneo con coherencia estética entre planos.
- Generación de material para aplicaciones de probador virtual: combinado con un pipeline de segmentación de prendas, el LoRA aporta el realismo de piel y tela necesario para que el resultado sea creíble.
- Ilustración editorial y revistas digitales: los planos de tres cuartos con iluminación urbana e interior de foco profundo encajan en reportajes de moda que requieren estética de influencer.
- Investigación en estética de modelos de difusión: el esquema de congelar el TextFusionTransformer y entrenar solo los SingleStreamBlock es un punto de partida reproducible para estudiar cómo afecta el rango del LoRA a la nitidez en primeros planos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, preferencia humana) ni comparaciones numéricas con otros LoRA. El autor únicamente aporta ocho imágenes de muestra generadas a peso 0.85 sobre Krea 2 Turbo en 8 pasos, sin datos objetivos asociados.

## Requisitos de hardware

- El adaptador en sí ocupa 435,94 MB en safetensors, por lo que su carga en memoria es marginal; el requisito real lo marca el modelo base Krea 2 Turbo en bf16.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende íntegramente del modelo base krea/Krea-2-Turbo, cuyos requisitos no se detallan en la model card.
- GPU recomendadas: el autor entrenó en 8×NVIDIA B200, pero no especifica GPU mínimas ni recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no disponible; no se indica si el base cabe en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: ComfyUI (formato nativo del adaptador), RunningHub Global y RunningHub CN con flujos de trabajo en la nube. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles. El autor indica que la inferencia se realiza en 8 pasos con CFG 1.0 y mu 1.15 sobre krea2_turbo_bf16.safetensors, o en 28 pasos con CFG 3.5 sobre krea2_raw_bf16.safetensors, sin cifras de tiempo por imagen.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural, los LoRA de estética de retrato para modelos de difusión de imagen suelen compartir el mismo patrón (adaptador de bajo rango sobre un base concreto, palabras de activación y licencia propia del creador), pero no se han encontrado en la búsqueda datos verificables de alternativas concretas para Krea 2 Turbo.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CROWN-Krea2-Douyin-Babe-OOTD | LoRA r64, 435,94 MB | No aplica (imagen) | Sin benchmarks publicados | bespoke-lora-license | Hugging Face, RunningHub, Civitai |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está entrenado exclusivamente con retratos de mujeres de rasgos de Asia Oriental en estética Douyin, por lo que reproducirá ese canon de belleza y puede degradar la calidad con otros fenotipos, edades o géneros.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta (manos, dedos, ojos) pese a que el autor declara manos de cinco dedos naturales; no hay evaluación independiente que lo confirme.
- Limitaciones de contexto e idioma: no es un modelo de texto; las palabras de activación están en inglés y la documentación mezcla inglés y chino. No se especifican idiomas soportados para los prompts.
- Restricciones de licencia: la licencia es bespoke-lora-license, con enlace a civitai.com/user/NineCrowns. No se detallan en la información disponible los términos exactos de uso comercial, por lo que es imprescindible consultar la licencia completa antes de un despliegue en producción.
- Dependencia del modelo base: el adaptador solo funciona sobre krea/Krea-2-Turbo (y, según el autor, sobre krea2_raw_bf16.safetensors); no es un modelo autónomo y hereda las limitaciones y la licencia del base.
- Caveat de producción: el autor recomienda pesos de LoRA entre 0.80 y 0.95 (las muestras se generaron a 0.85); fuera de ese rango la estética puede saturarse o perder realismo. No hay datos de estabilidad a otras resoluciones distintas de 1024×1536.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del adaptador.
- La model card incluye enlaces promocionales a servicios de terceros (RunningHub, h3xron.xyz) y un aviso sobre un servicio externo no auditado; conviene tratarlos con cautela y no como parte del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/S3ckn11g0r/CROWN-Krea2-Douyin-Babe-OOTD
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Página del creador en Civitai: https://civitai.com/user/NineCrowns
- Modelo en Civitai: https://civitai.com/models/3046366
- RunningHub Global (LoRA): https://www.runninghub.ai/model/public/2120441234207805442
- RunningHub Global (flujo ComfyUI): https://www.runninghub.ai/workflow/2120530349796134914
- RunningHub Global (webapp): https://www.runninghub.ai/ai-detail/2120530408679968769
- RunningHub CN (LoRA): https://www.runninghub.cn/model/public/2120454047747633153
- RunningHub CN (flujo): https://www.runninghub.cn/workflow/2120528075787161602
- RunningHub CN (webapp): https://www.runninghub.cn/ai-detail/2120528153214013441
- Servicio externo mencionado en la model card (no auditado): https://h3xron.xyz
