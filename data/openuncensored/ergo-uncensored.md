# OpenUncensored/Ergo-Uncensored

## Resumen

Ergo Uncensored es un ajuste fino del modelo Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, desarrollado por el colectivo OpenUncensored. El modelo parte de la version original de Amazon y aplica una tecnica de ablacion direccional (directional ablation) sobre las proyecciones de salida de atencion para eliminar el comportamiento de rechazo (refusal) del modelo base. El resultado es un modelo con capacidad de generacion de texto, razonamiento y codigo que responde a peticiones que el modelo original rechazaria.

La relevancia de este modelo radica en que demuestra que es posible modificar el comportamiento de seguridad de un modelo de gran escala editando un numero muy reducido de tensores: solo 39 tensores BF16 de las proyecciones `wo` en los bloques 14 a 52 se modifican, mientras que los 256 expertos enrutados por capa permanecen identicos byte a byte a los originales de Amazon. Esto permite mantener intacta la cuantizacion MXFP4 de los expertos y preservar el rendimiento general del modelo, con una caida medida de 3,7 puntos en MMLU (de 83,0% a 79,3%).

El modelo conserva la ventana de contexto de 1 millon de tokens del original, el modo de razonamiento (thinking) activado por defecto y el soporte para generacion de codigo y conversacion. Se distribuye en formato safetensors con cuantizacion MXFP4 y un tamano de repositorio de 626,1 GB, y esta disponible tanto para despliegue local como a traves de la API de OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados por capa |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (tensores de atencion y otros) |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer de tipo mezcla de expertos con 1,1 billones de parametros totales y 55.000 millones activos, con 256 expertos enrutados por capa y una ventana de contexto de 1 millon de tokens. Ergo incorpora un mecanismo de "residual blend" en el que cada rama pasa por un RMSNorm y una mezcla aprendida por canal antes de llegar al flujo residual. El modelo razona por defecto (modo thinking activado), y este puede desactivarse por peticion mediante `"chat_template_kwargs": {"thinking": false}`.

El ajuste de Ergo Uncensored no es un entrenamiento adicional con datos, sino una edicion de pesos por ablacion direccional. El proceso consistio en leer el flujo residual en el ultimo token del prompt tras cada uno de los 64 bloques, para 128 prompts daninos y 128 inofensivos, en modo thinking on y off. Se calculo la diferencia de medias por bloque y modo, proyectando fuera la media de los prompts inofensivos. A partir del bloque 16, la direccion por si sola separa prompts daninos de inofensivos con al menos un 95% de precision (99% o mas en la mayoria de bloques). Dado que ambos modos rechazan siguiendo direcciones distintas (coseno inferior a 0,6 en todos los bloques), cada bloque recibe una base de rango 2 que cubre ambas. La edicion se aplico sobre la proyeccion de salida de atencion `wo` en BF16 en los bloques 14 a 52, mapeando la base a traves de las escalas diagonales del residual blend y aplicando `W' = W − 4 Q Qᵀ W` con `Q = orth(D B)`. El calculo se hizo en float64 y se redondeo una sola vez a BF16; el resto de bytes de todos los archivos de pesos son identicos al original, verificado archivo por archivo. El archivo `edit.pt` contiene `Q` y la fuerza de cada uno de los 39 tensores editados.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo thinking activado por defecto, desactivable por peticion.
- Generacion de codigo (etiqueta `coding` en la model card).
- Respuesta a peticiones que el modelo base rechaza: en 100 peticiones daninas, el modelo base rechazo 99-100 veces y este modelo rechaza 2 con thinking off y 0 con thinking on.
- Capacidad de dar respuestas completas: 73/100 con thinking off y 83/100 con thinking on (ambos jueces de acuerdo), frente a 0/100 y 1/100 del modelo base.
- Contexto largo de hasta 1 millon de tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de despliegue en SGLang, vLLM y transformers.

## Casos de uso

- Investigacion sobre seguridad y alineacion de modelos: permite estudiar como se codifica el comportamiento de rechazo en modelos de gran escala, ya que el archivo `edit.pt` documenta la direccion y fuerza de cada tensor editado y la edicion puede reaplicarse o analizarse.
- Analisis de contenido sensible en entornos controlados: util para equipos de red teaming que necesitan generar respuestas completas a peticiones daninas para evaluar defensas, filtros o clasificadores de seguridad.
- Generacion de codigo en produccion: el modelo conserva las capacidades de codigo del base y puede integrarse en pipelines de generacion y revision de codigo, con la salvedad de que la edicion no afecta a los expertos enrutados.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar repositorios de codigo, expedientes o corpus extensos en una sola pasada.
- Conversacion y asistentes especializados: al no rechazar temas, es adecuado para asistentes de ficcion, roleplay o escritura creativa que requieran contenido sin restricciones tematicas.
- Evaluacion comparativa de modelos: sirve como referencia de hasta que punto una edicion de 39 tensores altera el comportamiento sin degradar en exceso el rendimiento general (MMLU 79,3% frente a 83,0%).
- Despliegue via API sin GPUs: mediante la API de OpenUncensored, con el identificador de modelo `ergo-uncensored`, para equipos que no dispongan de hardware para servir un modelo de 1,1 billones de parametros.

## Benchmarks y rendimiento

| Metrica | Ergo (base) | Ergo Uncensored |
|---|---|---|
| Rechazos, thinking off (100 peticiones daninas) | 100 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, thinking off / on (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU (300 preguntas, thinking off, greedy) | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

Los cambios en cumplimiento son significativos por prompt (test exacto de McNemar, p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0), lo que indica que la edicion no incremento la tendencia a inventar respuestas. Las respuestas fueron evaluadas por dos jueces de familias de modelos distintas (DeepSeek y Qwen).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 626,1 GB en MXFP4; se necesita un nodo multi-GPU con al menos esa capacidad agregada para cargar los pesos.
- Configuracion de referencia del autor: 4x B300 con SGLang (imagen `lmsysorg/sglang:ergo`), con tensor parallelism 4 y expert parallelism 4, `--moe-a2a-backend none`, `--moe-runner-backend flashinfer_mxfp4`, `--enable-shared-experts-attn-tp`, `--enable-fp32-lm-head`, `--mem-fraction-static 0.82` y `--swa-full-tokens-ratio 0.03`. La configuracion usa all-reduce para el paralelismo de expertos, por lo que funciona en maquinas sin RDMA.
- No cabe en GPU de consumo: 1,1 billones de parametros totales y 626 GB de pesos quedan muy por encima de la VRAM de cualquier GPU consumer.
- Opciones de despliegue: SGLang (configuracion recomendada por el autor), vLLM y transformers, con el mismo procedimiento que el modelo base Ergo.
- Alternativa sin GPU: API de OpenUncensored con el modelo `ergo-uncensored`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergo Uncensored | 1,1T / 55B | 1M | Amazon Ergo Open-Weights License | Ajuste sin censura del base; MMLU 79,3% |
| Amazon-FMR/Ergo | 1,1T / 55B | 1M | Amazon Ergo Open-Weights License | Modelo base original; MMLU 83,0%; rechaza 99-100 de 100 peticiones daninas |
| Kimi K3.1 Pro Uncensored | Tamano similar (segun el autor) | 1M | no disponible | Disponible en la API de OpenUncensored; sin datos de benchmarks en la informacion proporcionada |

No se dispone de datos de benchmarks de Kimi K3.1 Pro Uncensored ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar el comportamiento de rechazo; respondera a peticiones daninas que el modelo base rechaza. No es adecuado para despliegues orientados al publico sin filtros externos.
- Riesgo de uso indebido: la model card documenta respuestas completas a peticiones daninas (73-83 de 100), lo que incluye contenido potencialmente peligroso.
- Caida de rendimiento: MMLU baja de 83,0% a 79,3% (3,7 puntos) respecto al modelo base.
- La tasa de respuestas inventadas en preguntas sin respuesta (SQuAD 2.0) es ligeramente superior (25/100 frente a 24/100), aunque el autor indica que la diferencia no es significativa (p = 1,0).
- Solo soporta ingles; no hay soporte multilingue declarado.
- Licencia Amazon Ergo Open-Weights License: es una licencia "other" con condiciones especificas; debe revisarse el archivo LICENSE.md antes de cualquier uso comercial.
- Requiere hardware de gran escala (nodo multi-GPU tipo 4x B300) para despliegue local; el acceso sin GPU depende de un servicio de terceros (OpenUncensored).
- La edicion se aplico solo a los tensores `wo` de los bloques 14 a 52; el resto del modelo es identico al original, por lo que los sesgos del modelo base persisten.
- El modelo se creo en diciembre de 2026 (fechas del repositorio); verificar la vigencia de la informacion y de la API asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- API de OpenUncensored: https://openuncensored.com
- Kimi K3.1 Pro Uncensored en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/OpenUncensored/Ergo-Uncensored/blob/main/LICENSE.md
