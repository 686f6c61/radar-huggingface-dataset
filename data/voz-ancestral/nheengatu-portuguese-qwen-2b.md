# voz-ancestral/nheengatu-portuguese-qwen-2b

## Resumen

NheengatuMT Qwen3.5-2B (seed 2, paso 11.000) es un modelo de traduccion automatica neuronal para el par nheengatu (codigo ISO `yrl`) y portugues (`pt`), desarrollado por el proyecto voz-ancestral y publicado bajo licencia Apache-2.0. Se obtiene mediante ajuste fino supervisado del modelo base Qwen/Qwen3.5-2B, con 1.881.825.088 parametros de pesos completos y un repositorio de 7,5 GB en formato safetensors. Su relevancia radica en ser el unico artefacto del proyecto sin la herencia no comercial de NLLB, por lo que es el unico utilizable para construir un servicio comercial.

El trabajo se enmarca en el articulo "The Constitution Speaks Nheengatu: An Open MT System and Reproducible Corpus Pipeline for the Amazonian Lingua Geral", presentado en WMT 2026, que documenta tanto el sistema de traduccion como el pipeline reproducible de corpus. El modelo se posiciona explicitamente como apoyo a la escritura y a la lectura, nunca como traduccion oficial.

La ficha debe leerse con las advertencias del autor muy presentes: ningun hablante nativo ha evaluado las salidas, la ortografia producida es una tradicion heredada de las fuentes de entrenamiento (no consensuada con la comunidad), y los modos de fallo documentados incluyen degeneracion en texto largo y mayor fluencia que fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B (tipo `qwen3_5_text`, transformer decoder-only) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | nheengatu (`yrl`), portugues (`pt`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 7,5 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | text-generation |
| Seed / paso de entrenamiento | seed 2, paso 11.000 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 con 1,88 mil millones de parametros. Sobre esa base se aplica un ajuste fino supervisado orientado a traduccion bidireccional pt<->yrl, segun se desprende de las etiquetas del repositorio (`base_model:finetune:Qwen/Qwen3.5-2B`, `translation`) y de los resultados presentados para ambas direcciones.

El autor documenta que se entrenaron tres seeds y tres checkpoints tardios por seed, y que el checkpoint publicado corresponde a la seed 2 por liderar el conjunto near-domain, el registro mas cercano a texto de uso general. Este criterio de seleccion se declara explicitamente: las medias tardias de las tres seeds son 27,67 en juridico pt->yrl y 62,37 en near-domain pt->yrl, de modo que el checkpoint publicado queda por encima de la media de su propio conjunto. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

El articulo asociado (arXiv:2610.14760, WMT 2026) describe el sistema de traduccion y el pipeline reproducible de corpus para la lingua geral amazonica, incluyendo un glosario terminologico y mecanismos de decodificacion restringida. El autor senala que la decodificacion restringida multiplica por cinco la tasa de degeneracion medida en beam-4 libre (1,7%).

## Capacidades

- Traduccion automatica bidireccional portugues <-> nheengatu (`pt` -> `yrl` y `yrl` -> `pt`).
- Generacion de texto en registro conversacional y near-domain, segun la etiqueta `conversational` del repositorio.
- Apoyo a la escritura y a la lectura en nheengatu, posicionamiento declarado por el autor.
- Integracion con el ecosistema transformers y compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de decodificacion restringida mediante glosario terminologico, aunque el autor advierte que multiplica la degeneracion.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Apoyo a la escritura comunitaria: el modelo puede asistir a hablantes y aprendices en la redaccion de textos en nheengatu, con la salvedad explicita de que la ortografia producida es provisional y no autoritativa.
- Traduccion de material near-domain: textos de uso general, conversacionales o divulgativos en portugues pueden traducirse a nheengatu con chrF++ de 62,97 en pt->yrl sobre el conjunto de desarrollo near-domain, el mejor resultado del proyecto en ese registro.
- Lectura asistida de documentos en nheengatu: la direccion yrl->pt alcanza 59,86 chrF++ en near-domain, lo que permite generar borradores de comprension lectora para hablantes de portugues.
- Investigacion en lenguas de bajos recursos: el modelo y su pipeline de corpus reproducible sirven como linea base para experimentos de MT en lenguas indigenas, con metricas y modos de fallo documentados en el articulo.
- Construccion de servicios comerciales: al ser el unico artefacto del proyecto sin herencia no comercial de NLLB y estar bajo Apache-2.0, es el unico apto para integrarse en un producto o servicio con animo de lucro.
- Evaluacion comparativa de sistemas de MT: el checkpoint permite reproducir la comparacion frente al seq2seq de 600M del proyecto, donde pierde de forma conclusiva en juridico y vence en near-domain.
- Generacion de borradores para revision humana: en flujos donde un hablante nativo revisa la salida, el modelo acelera la produccion de primeras versiones siempre que se controle la longitud (la repeticion empieza hacia las 40 palabras de fuente y degenera en bucle pasadas las 60).

## Benchmarks y rendimiento

Metrica chrF++ sobre conjuntos de desarrollo, segun la model card:

| Conjunto | pt->yrl | yrl->pt |
|---|---|---|
| Juridico (legal) | 28,01 | 31,61 |
| Near-domain | 62,97 | 59,86 |

Medias tardias de las tres seeds (referencia declarada por el autor): 27,67 en juridico pt->yrl y 62,37 en near-domain pt->yrl. El checkpoint publicado (seed 2) queda por encima de esas medias.

Comparacion cualitativa declarada en la model card: en texto juridico el modelo pierde de forma conclusiva frente al seq2seq de 600M del proyecto segun la regla del articulo; en near-domain vence. La tasa de degeneracion medida en beam-4 libre es del 1,7%, y la decodificacion restringida la multiplica por cinco.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (1,88 mil millones de parametros), en fp16 rondaria los 3,8 GB de pesos, en int8 unos 1,9 GB y en int4 alrededor de 1 GB, mas overhead de contexto y activaciones; estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo con suficiente VRAM, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NheengatuMT Qwen3.5-2B (este) | 1,88 mil millones | no disponible | chrF++ 28,01/31,61 juridico; 62,97/59,86 near-domain | Apache-2.0 | Hugging Face |
| Seq2seq 600M del mismo proyecto | ~600 millones | no disponible | Vence en juridico; pierde en near-domain | no disponible | no disponible |
| Otros artefactos del proyecto voz-ancestral | no disponible | no disponible | no disponible | Con herencia no comercial de NLLB | no disponible |

El autor indica que el proyecto cuenta con siete modelos en total y que este es el unico sin la herencia no comercial de NLLB. No se dispone de datos detallados de los otros seis en la informacion proporcionada.

## Limitaciones y advertencias

- Ningun hablante nativo ha evaluado las salidas: toda la evidencia de calidad proviene de metricas automaticas e inspeccion de personas que no hablan la lengua.
- La ortografia producida es una tradicion especifica heredada de las fuentes de entrenamiento; la Academia da Lingua Nheengatu fue contactada y no respondio, y el autor declara que el silencio no se trata como consentimiento.
- Terminologia juridica falla con confianza: en un articulo constitucional retenido, los siete modelos del proyecto acertaron el marco legal completo y erraron la misma palabra. En el conjunto juridico, el 8,7% de los tokens de contenido no aparece en entrenamiento y ninguno tiene entrada en el glosario.
- Degeneracion en texto largo: con decodificacion libre la repeticion empieza hacia las 40 palabras de fuente y se convierte en bucle pasadas las 60. Tasa medida del 1,7% en beam-4 libre; la decodificacion restringida la quintuplica.
- Fluencia superior a la adecuacion: las salidas son mas fluidas que fieles, y las frases plausibles que la fuente no dice son el modo de fallo mas peligroso para uso comunitario porque no parecen errores.
- El checkpoint fue seleccionado por liderar near-domain, no por ser la mediana: esta por encima de la media de su propio conjunto, lo que debe tenerse en cuenta al comparar.
- Posicionamiento del autor: apoyo a la escritura y la lectura, nunca traduccion oficial.
- Licencia Apache-2.0: permite uso comercial, pero las advertencias anteriores siguen aplicando en produccion.
- No se documentan datos de contexto maximo, cuantizaciones ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voz-ancestral/nheengatu-portuguese-qwen-2b
- Articulo (arXiv): https://arxiv.org/abs/2610.14760
- Articulo (ACL Anthology): https://aclanthology.org/2026.wmt-main.4/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
