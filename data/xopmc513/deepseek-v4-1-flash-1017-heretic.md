# XopMC513/DeepSeek-V4.1-Flash-1017-Heretic

## Resumen

DeepSeek V4.1 Flash 1017 Heretic es un derivado comunitario del checkpoint DeepSeek V4.1 Flash 1017 de DeepSeek-AI, publicado por XopMC513 bajo la marca Strata. Se trata de un modelo de mezcla de expertos (MoE) multimodal con capacidades de razonamiento, uso de herramientas y vision, adaptado mediante una edicion ARA ("gentle Heretic") sobre 16 matrices escritoras en FP8. El objetivo declarado es ofrecer una variante con comportamiento de rechazo atenuado, preservando el resto de componentes del modelo original.

El paquete se distribuye en dos variantes: una en precision original (510,30 GB, 48 shards safetensors) y otra en formato mixto NVFP4 compacto (406,99 GB, 48 shards empaquetados nativos). Esta segunda variante emplea un formato propietario denominado Strata, que no es GGUF ni NVFP4 estandar de Transformers o ModelOpt, y requiere un runtime compatible con sus codecs. El repositorio completo ocupa 993,8 GB en disco.

La relevancia del modelo radica en su contexto declarado de hasta 1.048.576 posiciones y en la preservacion de los expertos enrutados, la memoria condicional Engram, los componentes de vision y las etapas DSpark/MTP de decodificacion especulativa. La licencia es MIT, heredada del modelo base, y la model card no reclama resultados de benchmarks estandarizados ni certificacion de calidad de vision para esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con memoria condicional Engram, vision y decodificacion especulativa DSpark/MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; numero de expertos enrutados no especificado) |
| Longitud de contexto | hasta 1.048.576 posiciones segun la arquitectura de origen; configuraciones medidas a 256k y 512k |
| Tipos de cuantizacion | MXFP4, FP8, BF16 y F32 en el checkpoint fuente; variante compacta con NVFP4 mixto (expertos E2M1 de 4 bits, Engram Q4 con escalas BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards); variante compacta en formato nativo Strata |
| Tamano de pesos | 510,30 GB (precision original) / 406,99 GB (NVFP4 mixto) |
| Modalidades | texto e imagen (image-text-to-text) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 (revision 1bae0e1088993b9b82de08f59de5be5a34e42170) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 46.080 matrices de expertos enrutados principales, complementado por dos tablas grandes de memoria condicional Engram, un router, expertos compartidos, embeddings, cabeza de salida, componentes de vision y tres etapas borrador DSpark/MTP para decodificacion especulativa. El checkpoint fuente ya emplea almacenamiento mixto MXFP4, FP8, BF16 y F32, por lo que "precision original" no equivale a BF16 en todos los tensores.

La adaptacion Heretic aplica una edicion ARA restringida a 16 matrices escritoras en FP8: proyecciones de salida de atencion y down-projections de expertos compartidos en las capas 10, 13, 17, 20, 23, 27, 30 y 33. La modificacion usa rango 50, actualizaciones pequenas con norma restringida y los bloques de escala FP8 originales. El resto de tensores se preserva segun la politica de adaptacion, incluidos expertos enrutados, routers, embeddings, cabeza de salida, Engram, vision y DSpark/MTP. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO especificas de esta adaptacion.

La receta de cuantizacion compacta conserva los valores E2M1 de 4 bits de los expertos y comprime la representacion de escalas de forma sin perdida mediante el codec `ds1017-e2m1-scale-delta-rolealign-v4`; las tablas Engram usan Q4 agrupado con escalas BF16 mediante `deepseek41-signed-uniform-bf16-group-v1`. No hay poda de expertos ni cuota forzada de Q3 en expertos. El termino NVFP4 describe la receta de almacenamiento mixto, no una ejecucion nativa en Tensor Cores FP4 para todas las operaciones.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo thinking a traves del codificador de mensajes DeepSeek 1017.
- Uso de herramientas y function calling, con assets de codificacion de herramientas incluidos en el paquete.
- Procesamiento de imagenes (image-text-to-text) mediante los componentes de vision preservados.
- Decodificacion especulativa con tres etapas borrador DSpark/MTP, que requieren verificacion de tokens por el modelo objetivo.
- Memoria condicional Engram para recuperacion condicionada de informacion.
- Capacidades multilingues limitadas al ingles segun la model card.
- Razonamiento multi-paso y flujos de agente, segun los tags `reasoning` y `tool-use`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 posiciones teoricas), lo que permite mantener historiales extensos y documentacion de referencia en la misma ventana.
- Generacion de codigo en produccion: el soporte de tool calling y el modo thinking permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y analisis de errores con llamadas a herramientas externas.
- Analisis de documentos e imagenes: la pipeline image-text-to-text posibilita extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Agentes de investigacion multi-paso: las etapas DSpark/MTP y el razonamiento extendido facilitan tareas de planificacion y ejecucion con verificacion de tokens especulativos en un runtime compatible.
- Procesamiento de corpus largos: con contextos de 256k a 512k medidos, es adecuado para resumen y extraccion sobre expedientes, contratos o bases de conocimiento extensas.
- Despliegue en infraestructura con multiples GPU: la variante NVFP4 mixta reduce el almacenamiento a 406,99 GB, lo que permite servir el modelo en configuraciones con dos RTX 4090 y CPU compartida segun las mediciones del autor.
- Investigacion sobre alineacion y rechazo: la edicion Heretic sobre 16 matrices permite estudiar el efecto de modificaciones acotadas en el comportamiento de rechazo sin alterar el resto de componentes.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros). Solo se publican mediciones locales de velocidad con el runtime Strata en CPU mas dos RTX 4090, con banco de expertos compartido en host, MTP verificado contra el objetivo y prompts nuevos:

| Contexto rellenado | Generacion (tokens/s) | Procesamiento de prompt nuevo (tokens/s) |
|---|---:|---:|
| 256k | 54,9 | 4.695 |
| 512k | 58,1 | 5.392 |

Cada entrada corresponde a una peticion completada de 512 tokens de salida, verificada contra su control correspondiente. El autor advierte que los resultados dependen de hardware, runtime y configuracion, y que el paquete de aproximadamente 407 GB en disco no equivale al requisito de RAM, ya que las representaciones y caches residentes en host necesitan memoria adicional.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el paquete compacto ocupa 406,99 GB en disco y el de precision original 510,30 GB, por lo que la inferencia completa exige agregacion de memoria entre GPU y host.
- Configuracion medida por el autor: CPU mas dos RTX 4090 con runtime Strata y banco de expertos compartido en host.
- No cabe en una unica GPU de consumo; requiere offloading a CPU o multiples GPU de alta capacidad (A100, H100, H200) para mantener los expertos en memoria de dispositivo.
- Opciones de despliegue: runtime Strata compatible con los codecs `ds1017-e2m1-scale-delta-rolealign-v4` y `deepseek41-signed-uniform-bf16-group-v1`; la variante de precision original requiere soporte de la arquitectura DeepSeek 1017 y operadores cuantizados. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 54,9 tokens/s de generacion a 256k y 58,1 tokens/s a 512k en la configuracion indicada; procesamiento de prompt nuevo de 4.695 y 5.392 tokens/s respectivamente.
- El codigo fuente del runtime no forma parte de esta release de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 Heretic | no disponible | hasta 1.048.576 | MIT | safetensors / Strata nativo | Hugging Face, runtime propio |
| DeepSeek V4.1 Flash 1017 (base) | no disponible | hasta 1.048.576 | MIT (segun derivado) | safetensors con MXFP4/FP8/BF16/F32 | Hugging Face, DeepSeek-AI |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card no reclama resultados de benchmarks estandarizados, tasas de rechazo ni perplejidad de corpus completo para esta release; solo se realizaron cribados locales de perdida.
- La conversion compacta introduce cambios numericos por la cuantizacion Q4 de Engram y la edicion Heretic, aunque los valores principales de los expertos se preservan.
- El formato Strata es propietario y no es compatible con GGUF ni con NVFP4 estandar de Transformers o ModelOpt; requiere un loader especifico cuyos codecs deben soportarse.
- No se deben mezclar shards de las dos variantes; cada variante debe descargarse completa con sus nombres de fichero, indice de tensores y configuracion.
- El modelo solo declara soporte de ingles, lo que limita su uso en produccion multilingue.
- La edicion Heretic modifica el comportamiento de rechazo; esto puede implicar riesgos de seguridad y requiere evaluacion propia antes de desplegar en entornos sensibles.
- La licencia MIT permite uso comercial, pero el autor no certifica la calidad de vision ni la compatibilidad con todas las librerias de serving.
- Riesgo de alucinacion no cuantificado en la informacion disponible; debe evaluarse con pruebas propias.
- El paquete de pesos no incluye el codigo fuente del runtime, lo que anade dependencia de terceros para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XopMC513/DeepSeek-V4.1-Flash-1017-Heretic
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Manifiesto del paquete: https://huggingface.co/XopMC513/DeepSeek-V4.1-Flash-1017-Heretic/blob/main/PACKAGE.json
- Licencia: https://huggingface.co/XopMC513/DeepSeek-V4.1-Flash-1017-Heretic/blob/main/LICENSE
- Variante en precision original: https://huggingface.co/XopMC513/DeepSeek-V4.1-Flash-1017-Heretic/tree/main/HereticOriginalPrecision
- Variante NVFP4 mixta: https://huggingface.co/XopMC513/DeepSeek-V4.1-Flash-1017-Heretic/tree/main/MixedNVFP4-v4
