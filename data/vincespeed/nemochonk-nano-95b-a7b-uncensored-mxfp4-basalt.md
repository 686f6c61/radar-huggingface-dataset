# vincespeed/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4.basalt

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MXFP4.basalt es un checkpoint publicado en Hugging Face por el usuario vincespeed bajo licencia MIT. El nombre indica que se trata de una variante "uncensored" (sin filtros de contenido) de un modelo de arquitectura MoE (Mixture of Experts) con 95.000 millones de parametros totales y aproximadamente 7.000 millones de parametros activos, cuantizado en formato MXFP4 y con el sufijo ".basalt", que sugiere un formato o pipeline de cuantizacion propio del autor.

La model card publicada es practicamente vacia: solo contiene la declaracion de licencia MIT, sin descripcion tecnica, datos de entrenamiento, benchmarks ni instrucciones de uso. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline declarado ni idiomas especificados. Por tanto, toda la informacion tecnica mas alla de lo que sugiere el nombre del modelo debe considerarse no verificada.

Su relevancia es limitada y debe evaluarse con cautela: se trata de un modelo derivado y cuantizado de terceros, sin documentacion, sin evaluaciones publicadas y sin trazabilidad sobre el modelo base. Es util unicamente como referencia para quienes sigan experimentos de cuantizacion MXFP4 sobre arquitecturas MoE de gran tamano, pero no es recomendable para produccion sin una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "95B-A7B"; no confirmada en la model card) |
| Parametros totales | 95B (segun el nombre del modelo; no confirmado) |
| Parametros activos | 7B (segun el nombre del modelo; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (segun el nombre del modelo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el sufijo ".basalt" no corresponde a un formato estandar conocido) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura. El nombre del repositorio sugiere una arquitectura de mezcla de expertos con 95.000 millones de parametros totales y 7.000 millones activos por token, un patron habitual en modelos MoE de tipo "A7B" (por ejemplo, familias derivadas de arquitecturas tipo Qwen-MoE o similares). Sin embargo, no se especifica el modelo base, el numero de expertos, el mecanismo de enrutamiento ni la dimension de las capas.

Tampoco se documentan los datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. El termino "Uncensored" sugiere que se ha eliminado o reducido el alineamiento de seguridad mediante ajuste fino o ablation, pero no se aporta ningun detalle metodologico. La cuantizacion MXFP4 (formato de punto flotante de 4 bits con escala compartida por bloque, definido en el estandar OCP Microscaling) es el unico elemento tecnico identificable, y se desconoce si se aplico mediante herramientas estandar como llm-compressor o mediante un pipeline propio denotado por ".basalt".

## Capacidades

- Generacion de texto: capacidad esperada en cualquier modelo de lenguaje, pero no verificada ni documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.
- Comportamiento "uncensored": segun el nombre, el modelo no aplicaria los filtros de rechazo habituales, pero no hay evidencia documentada de ello.

## Casos de uso

- Evaluacion de cuantizacion MXFP4 en modelos MoE: el checkpoint puede servir para medir la degradacion de calidad al pasar un MoE de 95B a 4 bits, comparando perplejidad y benchmarks frente al modelo en precision completa. Es adecuado porque el formato MXFP4 esta pensado para reducir huella de memoria en GPUs con soporte de microscaling.
- Experimentacion en entornos de investigacion con GPU de memoria limitada: con 95B totales y 7B activos, un MoE cuantizado a 4 bits podria caber en configuraciones de 1-2 GPU de 80 GB, permitiendo probar tecnicas de enrutamiento o analisis de expertos sin acceso a clusters grandes.
- Estudio de los efectos de la eliminacion de alineamiento ("uncensored"): investigadores de seguridad pueden analizar como cambia la tasa de rechazo y la toxicidad respecto al modelo base, siempre que se identifique primero cual es ese modelo base.
- Generacion de texto creativo sin restricciones de contenido: para usuarios que busquen escritura sin filtros, el modelo podria emplearse en tareas de ficcion o roleplay, aunque la ausencia de evaluaciones impide garantizar coherencia o calidad.
- Prototipado de pipelines de inferencia con formatos de cuantizacion no estandar: el sufijo ".basalt" sugiere un formato propio, por lo que el checkpoint es util para probar herramientas de carga y conversion de pesos personalizadas.
- Base para ajuste fino posterior (LoRA/QLoRA): al ser un modelo cuantizado de gran tamano con licencia MIT, podria usarse como punto de partida para adaptaciones de dominio, aunque la cuantizacion de 4 bits complica el entrenamiento y requeriria de-cuantizacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 95B parametros en MXFP4 (4 bits por peso), el peso del modelo ocupa aproximadamente 47,5 GB, mas overhead de escalas y activaciones; se estima un minimo de 55-65 GB de VRAM para inferencia en una sola GPU o en configuracion tensor-parallel.
- GPU recomendadas: H100 80 GB (una unidad puede ser suficiente en el limite), A100 80 GB, o dos GPU de 48 GB (L40S, A6000) en tensor-parallel.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en una sola unidad; requeriria al menos 3 GPU de 24 GB con offloading agresivo, con latencia muy alta.
- Opciones de despliegue: no disponible. El formato ".basalt" no es estandar, por lo que vLLM, llama.cpp, Ollama o TGI no lo cargaran sin conversion previa a safetensors/GGUF. Se desconoce si existe soporte para MXFP4 en las herramientas habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4.basalt | 95B totales / 7B activos (segun nombre) | no disponible | MIT | Hugging Face, 0 descargas, sin documentacion |
| Qwen3-30B-A3B (referencia MoE similar) | 30B totales / 3B activos | 128K (segun documentacion publica del modelo) | Apache 2.0 | Hugging Face, ampliamente documentado |
| Mixtral 8x7B | 47B totales / 13B activos | 32K | Apache 2.0 | Hugging Face, ampliamente documentado |

La comparativa es orientativa: no se dispone de datos verificados del modelo evaluado mas alla de su nombre, por lo que la comparacion se limita a parametros y licencia. Los modelos de referencia citados cuentan con documentacion completa, benchmarks publicados y soporte en herramientas de inferencia estandar, ventajas de las que carece este checkpoint.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card solo declara la licencia MIT; no hay informacion sobre arquitectura, entrenamiento, contexto ni uso previsto.
- Modelo base no identificado: no se indica de que modelo deriva, lo que impide evaluar su procedencia, sus sesgos o sus condiciones originales de uso.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni pruebas de calidad, no puede asumirse fiabilidad en tareas factuales.
- Sesgos conocidos: no disponibles; el ajuste "uncensored" puede aumentar la probabilidad de contenido toxico, sesgado o inseguro.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero al ser un modelo derivado, podria heredar restricciones del modelo base si este tuviera una licencia mas restrictiva; no es posible verificarlo.
- Formato de pesos no estandar: el sufijo ".basalt" y la cuantizacion MXFP4 pueden requerir herramientas especificas; no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Sin senal de adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte.
- Fecha de creacion futura en los metadatos (2026-12-19): inconsistencia que sugiere que los datos del repositorio pueden no ser fiables.
- No apto para produccion sin evaluacion independiente: la combinacion de cuantizacion agresiva, falta de documentacion y alineamiento eliminado lo desaconseja para despliegues reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vincespeed/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4.basalt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
