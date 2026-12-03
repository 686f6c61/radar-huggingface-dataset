# paincupid/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B es la variante de 7.500 millones de parametros de la tercera generacion de la familia de modelos de traduccion multilingue Hy-MT de Tencent. Este repositorio concreto (`paincupid/Hy-MT3-7B-GGUF`) es una cuantizacion en formato GGUF, generada con imatrix, del modelo original `tencent/Hy-MT3-7B`. El modelo resuelve traduccion automatica de alta fidelidad en 102 idiomas, ampliando los 38 de la generacion anterior, y esta optimizado para seguir restricciones del usuario (glosarios, placeholders, formato enriquecido).

La relevancia actual del modelo radica en su enfoque industrial: incluye datos de dominio de videojuegos y tolerancia a errores de OCR para traduccion de imagenes, ademas de una suite de evaluacion automatica basada en rubricas (TransRubric) publicada junto al modelo. Con licencia Apache 2.0 y pesos abiertos, es una alternativa practica a APIs comerciales de traduccion para despliegues on-premise.

La cuantizacion GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, lo que reduce la barrera de entrada frente al modelo original en safetensors. No obstante, la model card del repositorio cuantizado es escasa: hereda la informacion del modelo base de Tencent y no documenta detalles especificos del proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante especifica en la informacion disponible) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no disponible (no es MoE; la variante MoE es Hy-MT3-30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | 102 idiomas (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 17,7 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que pertenece a la familia Hy-MT3 de Tencent, que incluye variantes densas de 1.8B y 7B y una variante MoE de 30B-A3B. El modelo esta especializado en traduccion y no se presenta como un modelo de proposito general. La model card del modelo base menciona que la generacion Hy-MT3 reduce en datos de escenarios reales las traducciones erroneas un 43%, las omisiones o adiciones un 74% y los errores de seguimiento de instrucciones un 40% respecto a Hy-MT2.

Respecto al entrenamiento, la informacion proporcionada no especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que el modelo incorpora datos de alta calidad del dominio de videojuegos, construidos con el equipo de Honor of Kings, y que esta optimizado para tolerar errores de OCR en pipelines de traduccion de imagenes. El repositorio cuantizado anade la etiqueta `imatrix`, lo que sugiere el uso de una matriz de importancia para calibrar la cuantizacion, pero no se documentan los parametros exactos del proceso.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con especial enfasis en pares chino-principal y en idiomas de bajos recursos.
- Seguimiento de restricciones del usuario: glosarios, placeholders, formato enriquecido y terminologia especifica.
- Traduccion en escenarios reales (WildMTBench-202611) y en dominios industriales como localizacion de videojuegos.
- Traduccion de imagenes en pipelines con OCR en cascada, con correccion de errores de reconocimiento.
- Capacidad conversacional (etiqueta `conversational` en el repo), lo que permite interacciones multi-turno para refinar traducciones.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servicios desplegados.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Localizacion de videojuegos: el modelo incorpora datos del dominio y una herramienta open source (TiMiHOKGameTranslator) para integrarse en pipelines de desarrollo; es adecuado por su manejo de placeholders, texto enriquecido y terminologia consistente.
- Traduccion de documentacion tecnica multilingue: con 102 idiomas y soporte de glosarios, permite mantener terminologia coherente en manuales y bases de conocimiento.
- Traduccion de imagenes con OCR: su tolerancia a errores de OCR lo hace util en la traduccion de capturas, comics o interfaces graficas donde el texto reconocido contiene ruido.
- Atencion al cliente multilingue: la etiqueta conversacional y la compatibilidad con endpoints permiten desplegarlo como servicio de traduccion en tiempo real en centros de soporte.
- Traduccion de contenido editorial y marketing: el enfoque en fidelidad a restricciones del usuario reduce el riesgo de omitir o anadir informacion en textos sensibles.
- Despliegue on-premise en entornos con requisitos de privacidad: al ser Apache 2.0 y estar en formato GGUF, puede ejecutarse en infraestructura propia sin enviar datos a APIs externas.
- Investigacion en traduccion automatica: la publicacion de TransRubric y de benchmarks como IFMTBench facilita la evaluacion reproducible y la comparacion con otros sistemas.

## Benchmarks y rendimiento

La model card del modelo base incluye graficos de resultados (imagenes `main_result.png` y `efficiency.png`) pero no proporciona los valores numericos en texto. Los benchmarks mencionados son FLORES-200, FLORES-200 low-resource, WMT26, Mandarin⇔Minority, WildMTBench-202611 e IFMTBench, evaluados con TransRubric. No se han publicado resultados numericos de benchmarks en la informacion disponible para esta ficha, por lo que no se presenta tabla comparativa de cifras.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no documentarse los niveles de cuantizacion del repo. Como referencia orientativa, un modelo denso de 7,5B en GGUF suele requerir entre 4 y 9 GB de VRAM segun cuantizacion (Q4 a Q8), pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion. Por tamano, es plausible su ejecucion en GPUs de consumo, pero no se confirma.
- Cabe en GPU de consumo: probable por tamano, aunque sin confirmacion documental.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte para despliegue como endpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B (este repo, GGUF) | 7,5B | no disponible | 102 | Apache 2.0 | GGUF |
| Hy-MT3-1.8B | 1,8B | no disponible | 102 | Apache 2.0 | safetensors/GGUF |
| Hy-MT3-30B-A3B (MoE) | 30B totales, 3B activos | no disponible | 102 | Apache 2.0 | safetensors/GGUF |
| Hy-MT2-7B (generacion anterior) | 7B | no disponible | 38 | Apache 2.0 | safetensors/GGUF |

La model card indica que Hy-MT3-30B-A3B supera en modo no-thinking a modelos como Qwen3.8-Max, Kimi-K3.1-Pro y DeepSeek-V4.1-Flash en traduccion general, y que Hy-MT3-1.8B supera a APIs comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash. No se dispone de cifras numericas para comparar el 7B con estas alternativas.

## Limitaciones y advertencias

- La model card del repositorio cuantizado es practicamente identica a la del modelo base y no documenta el proceso de cuantizacion ni los niveles incluidos.
- No se detalla la longitud de contexto, lo que impide planificar documentos largos con garantias.
- No se especifican los idiomas concretos soportados, solo el total de 102.
- Riesgo de alucinacion y de errores en idiomas de bajos recursos: aunque la model card reporta mejoras, no se ofrecen cifras por idioma.
- El modelo esta especializado en traduccion; no debe asumirse un rendimiento de proposito general en razonamiento o codigo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento del modelo base, no documentadas en la informacion disponible.
- Al ser una cuantizacion de terceros (`paincupid`), no hay garantia de equivalencia exacta con el modelo original de Tencent.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paincupid/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Coleccion Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Coleccion Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe tecnico (arXiv): https://arxiv.org/pdf/2611.27673
- GitHub del proyecto: https://github.com/Tencent-Hunyuan/Hy-MT3
- Herramienta de traduccion para videojuegos: https://github.com/Tencent/TiMiHOKGameTranslator
- TransRubric: https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- Web oficial: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
