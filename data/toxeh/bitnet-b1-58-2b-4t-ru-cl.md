# ToxeH/bitnet-b1.58-2B-4T-ru-cl

## Resumen

ToxeH/bitnet-b1.58-2B-4T-ru-cl es un modelo de lenguaje derivado de la familia BitNet b1.58, publicada originalmente por Microsoft Research. Se trata de una variante de 2.400 millones de parametros aproximadamente, entrenada con pesos ternarios (-1, 0, +1), lo que reduce drasticamente los requisitos de memoria y el coste computacional frente a modelos de precision completa equivalentes. El identificador del repositorio sugiere un ajuste orientado a ruso ("ru") y posiblemente a continuacion de preentrenamiento o calibracion ("cl") sobre el checkpoint base de 2B entrenado con 4 billones de tokens (4T).

El modelo se distribuye en formato safetensors con codigo personalizado (`custom_code`), lo que implica que la arquitectura no es cargable con `transformers` estandar sin importar los modulos definidos por el autor. El repositorio, de 238,4 GB, es desproporcionadamente grande para un modelo de 2,4B parametros, lo que apunta a la presencia de multiples checkpoints, estados del optimizador, versiones intermedias o pesos en precision completa junto a los ternarios.

La relevancia de esta ficha reside en que BitNet b1.58 representa una de las lineas mas activas de investigacion en eficiencia de inferencia: modelos ternarios que, con kernels especializados, pueden ejecutarse en CPU con un consumo energetico muy inferior al de transformers convencionales. Sin embargo, la informacion publica de este repositorio concreto es practicamente inexistente (sin model card, sin licencia declarada, sin benchmarks), por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BitNet b1.58 (pesos ternarios -1, 0, +1); detalles exactos no disponibles |
| Parametros totales | 2.412.820.480 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos ternarios nativos (1,58 bits por peso); otras cuantizaciones no disponibles |
| Idiomas soportados | presumiblemente ruso e ingles (por el sufijo "ru"); no confirmado oficialmente |
| Licencia | no disponible |
| Formato de pesos | safetensors con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La familia BitNet b1.58, descrita en el paper "The Era of 1-bit LLMs" de Microsoft Research, sustituye las multiplicaciones matriciales de precision completa por sumas enteras mediante pesos restringidos al conjunto {-1, 0, +1}. Esto permite, con kernels adecuados (bitnet.cpp, T-MAC), ejecutar inferencia en CPU con un ahorro energetico sustancial y sin necesidad de GPUs de gran VRAM. El checkpoint base referenciado en el nombre (2B-4T) corresponde a un modelo de 2.000 millones de parametros entrenado con 4 billones de tokens.

No se dispone de informacion sobre la composicion del dataset de este derivado concreto, el volumen de tokens adicionales empleados en el ajuste "ru-cl", ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documenta si el ajuste consistio en continuar el preentrenamiento en ruso, en calibracion de los factores de escala por capa o en otra transformacion. El unico dato estructural verificable es el recuento de parametros en safetensors y la presencia de codigo personalizado para cargar el modelo.

## Capacidades

- Generacion de texto autoregresiva en la linea de los modelos BitNet b1.58 de 2B.
- Razonamiento basico y respuesta a instrucciones, condicionado al ajuste aplicado (no documentado).
- Capacidades multilingues: probablemente ruso e ingles por el sufijo del identificador, sin confirmacion oficial.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion eficiente en CPU mediante kernels ternarios especializados (bitnet.cpp, T-MAC), si el checkpoint es compatible.

## Casos de uso

- Despliegue en CPU sin GPU: el modelo ternario permite inferencia en servidores sin acelerador, usando bitnet.cpp o T-MAC, lo que abarata el coste por token en entornos de bajo trafico.
- Procesamiento de texto en ruso en el borde (edge): si el ajuste "ru" es correcto, puede emplearse para tareas de resumen o clasificacion en dispositivos con recursos limitados.
- Prototipado de investigacion en cuantizacion ternaria: util como punto de partida para estudiar el impacto del ajuste ru-cl sobre el checkpoint base 2B-4T.
- Generacion de texto offline en portatiles: con pesos ternarios y kernels optimizados, cabe en memoria RAM convencional (del orden de 1-2 GB en formato empaquetado, aunque el repo ocupa 238 GB por checkpoints adicionales).
- Filtrado y moderacion de contenido en ruso: tareas de clasificacion de baja latencia donde un modelo de 2B es suficiente.
- Educacion e investigacion academica: comparacion de modelos ternarios frente a FP16 en tareas de generacion controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; en teoria, un modelo ternario de 2,4B requiere del orden de 0,5-1 GB para los pesos empaquetados, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM deberia bastar si se dispone de kernels compatibles; no confirmado.
- Cabe en GPU consumer: previsiblemente si (RTX 3060, RTX 4060, etc.), aunque la falta de kernels estandar para este checkpoint concreto lo hace incierto.
- Opciones de despliegue: bitnet.cpp (Microsoft), T-MAC, llama.cpp (soporte parcial de BitNet), y carga via `transformers` con `trust_remote_code=True` importando el `custom_code` del autor.
- Latencia y throughput: no disponibles. El repo de 238,4 GB sugiere que la descarga y el almacenamiento son el principal cuello de botella practico, no el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ToxeH/bitnet-b1.58-2B-4T-ru-cl | 2,41B | no disponible | no disponible | Hugging Face (20 descargas) |
| microsoft/bitnet-b1.58-2B-4T | ~2B | no disponible en esta ficha | MIT (habitual en Microsoft) | Hugging Face, ampliamente usado |
| Llama 3.2 1B | 1,24B | 128k | Llama Community License | Hugging Face, muy extendido |
| Qwen2.5 1.5B | 1,54B | 32k | Apache 2.0 | Hugging Face, muy extendido |

La comparativa con Llama 3.2 1B y Qwen2.5 1.5B es orientativa en cuanto a tamano, no en cuanto a rendimiento: no hay benchmarks publicados para este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, licencia, idiomas ni intencion del ajuste.
- Licencia no declarada: riesgo legal para uso comercial; debe contactarse con el autor antes de desplegar en produccion.
- Repositorio de 238,4 GB para un modelo de 2,4B: probablemente contiene checkpoints redundantes, estados de optimizador o pesos FP; conviene inspeccionar antes de descargar.
- Requiere `trust_remote_code=True` y codigo personalizado: riesgo de seguridad y de mantenimiento a largo plazo.
- Riesgo de alucinacion inherente a modelos de 2B, agravado por la falta de evaluacion publicada.
- Idiomas no confirmados: el sufijo "ru" sugiere ruso, pero no hay garantia de calidad ni de cobertura.
- Sesgos desconocidos: sin informacion sobre la composicion del corpus, no es posible evaluar sesgos de genero, etnicos o politicos.
- Compatibilidad de kernels incierta: no todos los checkpoints BitNet b1.58 son directamente ejecutables con bitnet.cpp; requiere validacion.
- Fecha de creacion futura (2026-12-09): metadato anomalo que sugiere posible error de publicacion o cuenta de prueba; tratar con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ToxeH/bitnet-b1.58-2B-4T-ru-cl
- Paper BitNet b1.58 ("The Era of 1-bit LLMs"): https://arxiv.org/abs/2402.17764
- Repositorio bitnet.cpp (Microsoft): https://github.com/microsoft/BitNet
- Checkpoint base de referencia (microsoft/bitnet-b1.58-2B-4T): https://huggingface.co/microsoft/bitnet-b1.58-2B-4T
- T-MAC (kernels de bajo bit): https://github.com/microsoft/T-MAC
