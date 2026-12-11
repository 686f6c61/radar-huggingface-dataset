# solfird/Solfird-Translate-EU-7A1B

## Resumen

Solfird-Translate-EU-7A1B es un modelo de traduccion automatica neuronal especializado en las 24 lenguas oficiales de la Union Europea, desarrollado por Solfird AI a partir del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B-base de OVH. Cubre 46 direcciones de traduccion (ingles con cada una de las otras 23 lenguas, en ambos sentidos), incluyendo lenguas de bajos recursos como el maltes y el irlandes, y esta orientado especificamente a texto juridico, regulatorio y administrativo.

El modelo emplea una arquitectura hibrida de tipo Mamba (etiquetada como mamba-3) con mezcla de expertos (MoE), con aproximadamente 6.773 millones de parametros totales y alrededor de 1.000 millones de parametros activos por token (unos 1.500 millones contando las capas de embedding y salida). Su ventana de contexto y el resto de especificaciones finas no estan detalladas en la informacion disponible. Segun el autor, funciona en una unica GPU de 32 GB y su entrenamiento completo, incluyendo generacion de datos, entrenamiento y evaluacion, costo menos de 500 USD de computo y llamadas a modelos, contando los intentos fallidos.

La relevancia del modelo radica en su relacion calidad-tamano: sobre legislacion europea nueva, iguala a EuroLLM-9B, NLLB-200-distilled-1.3B y Tower-Plus-2B en chrF++ y supera a los tres en COMET-22, ademas de aventajar a modelos mucho mayores como Qwen3.8-27B, Gemma-4-26B-A4B y EuroLLM-1.7B-Instruct. Se distribuye con licencia Apache 2.0 y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba (mamba-3) con mezcla de expertos (MoE), arquitectura `olala` del modelo base |
| Parametros totales | 6.773.124.144 (segun safetensors) |
| Parametros activos | Aproximadamente 1.000 millones por token (unos 1.500 millones incluyendo embedding y capa de salida) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 24 lenguas oficiales de la UE: en, bg, cs, da, de, el, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de OVHaiLLM/Olala-v1.0-mini-7A1B-base, un transformer hibrido con capas Mamba (mamba-3) y mezcla de expertos que OVH preentreno. Solfird AI continuo el preentrenamiento sobre maltes e irlandes, dos lenguas de bajos recursos dentro de la UE, y despues lo entreno para traduccion mediante ajuste fino supervisado (SFT) seguido de una breve etapa de preferencias. El coste total del proceso, incluyendo generacion de datos, entrenamiento y evaluacion frente a todos los competidores, fue inferior a 500 USD de computo y llamadas a modelos, contando los intentos fallidos.

La innovacion principal es la combinacion de eficiencia arquitectonica (solo alrededor de 1.000 millones de parametros activos por token gracias al MoE) con un enfoque de datos centrado en lenguas europeas de bajos recursos. El autor reporta que el modelo base obtenia 9,7 chrF++ hacia maltes y se agotaba en el limite de longitud en tres de cada cuatro respuestas, mientras que este modelo alcanza 71,2 sobre legislacion europea nueva. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Traduccion automatica en 46 direcciones: ingles con cada una de las otras 23 lenguas oficiales de la UE, en ambos sentidos.
- Traduccion especializada en texto juridico, regulatorio y administrativo (legislacion de la UE).
- Cobertura de lenguas de bajos recursos: maltes e irlandes, con mejora sustancial respecto al modelo base.
- Generacion de texto conversacional (etiqueta `conversational` en la model card).
- Capacidad multilingue amplia dentro del marco de las 24 lenguas oficiales de la UE.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Traduccion de legislacion europea: el modelo traduce actos juridicos nuevos entre ingles y las 23 lenguas restantes, con calidad medida sobre textos publicados despues de su entrenamiento, lo que lo hace adecuado para flujos de documentacion regulatoria.
- Localizacion de documentacion administrativa publica: organismos que necesitan publicar avisos, formularios y guias en todas las lenguas oficiales de la UE pueden usar el modelo para una primera traduccion revisable, reduciendo coste frente a servicios de traduccion dedicados.
- Traduccion hacia lenguas de bajos recursos: para maltes e irlandes, donde las herramientas comerciales suelen tener cobertura limitada, el modelo ofrece una calidad medida de 71,2 chrF++ en legislacion nueva, muy por encima del modelo base.
- Asistencia a traductores juridicos: generacion de borradores de traduccion que el revisor humano pule, gracias a la especializacion en registro legal y a la fidelidad terminologica medida con COMET-22 (0,9079).
- Procesamiento de corpus regulatorios multilingues: traduccion por lotes de textos normativos para su analisis comparado entre Estados miembros, con 46 direcciones disponibles en un unico modelo.
- Despliegue en infraestructura modesta: al requerir una sola GPU de 32 GB y tener alrededor de 1.000 millones de parametros activos, encaja en entornos con presupuesto de hardware limitado para traduccion interna de documentos.
- Investigacion en traduccion de bajos recursos: sirve como referencia reproducible (pesos abiertos, Apache 2.0, coste de entrenamiento documentado) para estudiar tecnicas de continuacion de preentrenamiento y SFT en lenguas minoritarias.

## Benchmarks y rendimiento

Resultados sobre legislacion europea nueva (actos publicados el 1 de mayo de 2026 o despues), ingles hacia las demas lenguas. Mayor es mejor. La marca ▲ indica que este modelo va por delante con un intervalo de confianza del 95 % por encima de cero; sin marca, no hay diferencia medible.

| Sistema | Parametros activos por token | chrF++, 23 lenguas | COMET-22, 22 lenguas |
|---|---|---|---|
| Solfird-Translate-EU-7A1B | aprox. 1.500 millones | 72,52 | 0,9079 |
| NLLB-200-distilled-1.3B | 1.300 millones | 71,98 | 0,8965 ▲ |
| OVH Olala-v1.0-translate (sus 11 lenguas) | aprox. 1.500 millones | 74,04 (este modelo 74,16) | 0,9045 ▲ (este modelo 0,9060) |
| EuroLLM-1.7B-Instruct | 1.660 millones | 63,47 ▲ | 0,8718 ▲ |
| Tower-Plus-2B (sus 13 lenguas) | 2.600 millones | 73,66 (este modelo 73,69) | 0,9055 ▲ (este modelo 0,9067) |
| Gemma-4-26B-A4B | 3.800 millones de 25.200 | 65,83 ▲ | 0,8851 ▲ |
| EuroLLM-9B | 9.200 millones | 72,71 | 0,9053 ▲ |
| Qwen3.8-27B | 27.800 millones | 69,68 ▲ | 0,9023 ▲ |

Notas metodologicas: chrF++ mide caracteres y palabras compartidos con una referencia humana (0-100); COMET-22 es una puntuacion neuronal de calidad (0-1) que no cubre maltes. Los recuentos de parametros incluyen la tabla de embedding y la capa de salida. Los textos de prueba se publicaron despues de la recogida de datos de entrenamiento de todos los sistemas comparados, salvo Qwen3.8-27B (agosto de 2026). Cada fila de entrenamiento se verifico contra cada texto de prueba y se eliminaron las 35 muestras que compartian redaccion con filas de entrenamiento. Cada conjunto se puntuo una sola vez por modelo terminado, con bootstrap emparejado sobre actos completos de la UE.

Donde otros van por delante: EuroLLM-9B supera en 0,63 a este modelo en documentos formateados de la UE; EuroLLM-9B, Qwen3.8-27B y Gemma-4-26B-A4B puntuan mas alto en frases cortas cotidianas; Tower-Plus-2B va por delante hacia ingles en frases escritas por modelo; NLLB-200-distilled-1.3B supera en 6,14 hacia maltes y NLLB-200-3.3B de Meta, solo en irlandes, en 1,33.

## Requisitos de hardware

- VRAM estimada: el autor indica que funciona en una unica GPU de 32 GB; el repositorio pesa 13,6 GB en safetensors, por lo que la inferencia en precision completa o media requiere ese orden de memoria.
- GPU recomendadas: una GPU de 32 GB (por ejemplo, V100 de 32 GB o A100 de 40 GB) segun el requisito declarado; no se detallan otros modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; con 6.773 millones de parametros totales, una cuantizacion a 4 bits podria situarse en el rango de 4-5 GB, pero no se documentan tipos de cuantizacion ni su viabilidad.
- Opciones de despliegue: transformers 5.19.0 con `trust_remote_code=True` (version probada); para servicio rapido, el fork de vLLM de OVH. Upstream vLLM, llama.cpp y mlx-lm no cargan esta arquitectura todavia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | chrF++ (23 lenguas) | COMET-22 | Licencia |
|---|---|---|---|---|---|
| Solfird-Translate-EU-7A1B | aprox. 1.500 millones | no disponible | 72,52 | 0,9079 | Apache 2.0 |
| EuroLLM-9B | 9.200 millones | no disponible | 72,71 | 0,9053 | no disponible en la informacion |
| NLLB-200-distilled-1.3B | 1.300 millones | no disponible | 71,98 | 0,8965 | no disponible en la informacion |
| Tower-Plus-2B | 2.600 millones | no disponible | 73,66 (13 lenguas) | 0,9055 | CC BY-NC-SA 4.0 (solo no comercial) |

Solfird-Translate-EU-7A1B ofrece calidad comparable o superior a modelos densos mucho mayores con una fraccion de los parametros activos, y a diferencia de Tower-Plus-2B su licencia Apache 2.0 permite uso comercial. Frente a NLLB-200-distilled-1.3B, mejora en COMET-22 pero queda por detras hacia maltes. Los datos de longitud de contexto de los competidores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de fidelidad en textos juridicos: aunque la calidad medida es alta, se trata de traduccion automatica y requiere revision humana en contextos regulatorios con consecuencias legales.
- Rendimiento inferior a competidores en escenarios concretos: EuroLLM-9B supera en 0,63 chrF++ en documentos formateados de la UE; varios modelos mayores puntuan mas alto en frases cortas cotidianas; NLLB-200-distilled-1.3B supera en 6,14 hacia maltes y NLLB-200-3.3B en 1,33 hacia irlandes.
- Cobertura limitada a las 24 lenguas oficiales de la UE: no se documenta soporte de otras lenguas fuera de ese conjunto.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True` y la version transformers 5.19.0; versiones posteriores pueden eliminar el argumento `cache_position` y romper la carga. Upstream vLLM, llama.cpp y mlx-lm no soportan la arquitectura, lo que limita las opciones de despliegue estandar.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en documentos muy largos.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al entrenarse sobre legislacion de la UE, el registro y el estilo estan sesgados hacia ese dominio.
- Modelo con cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026: ecosistema de validacion externa practicamente inexistente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base OVH.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solfird/Solfird-Translate-EU-7A1B
- Demo: https://huggingface.co/spaces/solfird/Solfird-Translate-EU
- Informe tecnico (PDF): https://github.com/solfird/eu-translator/blob/main/eu-translator.pdf
- Resultados y evidencia: https://github.com/solfird/eu-translator
- Solfird AI: https://solfird.ai
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-base
