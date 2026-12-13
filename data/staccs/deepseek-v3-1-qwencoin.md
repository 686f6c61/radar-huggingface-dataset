# staccs/DeepSeek-V3.1-Qwencoin

## Resumen

DeepSeek-V3.1-Qwencoin es un artefacto publicado por el usuario staccs en Hugging Face que se presenta como un "open bake" del modelo base deepseek-ai/DeepSeek-V3.1. No es un modelo entrenado desde cero ni un ajuste fino convencional: la model card describe un intento de incorporar circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) dentro de los pesos del modelo, pero el propio autor reconoce que ese objetivo no se ha cumplido en el commit actual. La ficha de estado incluye filas marcadas como "pending" y una explícitamente como "fail" en la comprobación de que el forward lee el circuito.

El repositorio contiene pesos en formato safetensors con cuantización FP8 (E4M3), distribuidos en 163 archivos que suman aproximadamente 641,3 GiB (694,1 GB de tamaño total del repo). El número de parámetros declarado en safetensors es de 684.489.845.504, coherente con la familia DeepSeek-V3. La licencia declarada es MIT, aunque la model card indica que la licencia upstream queda truncada en el texto disponible.

La relevancia de este artefacto es más documental que práctica: sirve como ejemplo de publicación de un experimento incompleto, con una pasarela de verificación explícita que aún no ha pasado. Para desarrolladores e investigadores, la lectura correcta es que se trata de un checkpoint cuantizado del modelo base sin garantías de que los circuitos anunciados estén operativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV3ForCausalLM (model_type: deepseek_v3), transformer con mezcla de expertos |
| Parametros totales | 684.489.845.504 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) |
| Idiomas soportados | no disponible |
| Licencia | MIT (texto upstream truncado en la model card) |
| Formato de pesos | safetensors (fp8), 163 archivos, 641,3 GiB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia DeepseekV3ForCausalLM, es decir, un transformer con mezcla de expertos (MoE) según la nomenclatura del modelo base DeepSeek-V3.1. El repositorio no aporta detalles propios sobre el entrenamiento: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La model card indica explícitamente que el modelo no está "abliterated" y que se trata del base stock, cuantizado a FP8.

El elemento diferencial que anuncia el autor es la incorporación de circuitos ejecutables (SHA-256, QWork/1, Leanify/1) mediante tensores adicionales, con la restricción de no renombrar, redimensionar ni rescalar los tensores upstream. Sin embargo, la propia pasarela de verificación marca la fila `forward-reads-circuit` como "fail", señalando que el checkpoint preparado no tiene mapa de pesos y que "una construcción que no produjo tensores no es un bake". Las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están pendientes. No hay evidencia de que el forward estándar ejecute los circuitos anunciados.

## Capacidades

- Generación de texto conversacional, heredada del modelo base DeepSeek-V3.1.
- Razonamiento y generación de código, presumiblemente equivalentes al base en la medida en que la cuantización FP8 no degrade la calidad; no hay mediciones publicadas en este repositorio.
- Soporte de tool calling en el formato nativo de la familia (`openai_tools_jinja`), mencionado en la lista de trabajo como objetivo pendiente, no como capacidad verificada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Circuitos SHA-256, QWork/1 y Leanify/1: anunciados pero no verificados; la pasarela indica fallo en la comprobación de que el forward los lea.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de artefactos de investigación: usar el repositorio como caso de estudio de publicación de un experimento incompleto con pasarela de verificación explícita, útil para enseñar buenas prácticas de trazabilidad en modelos abiertos.
- Pruebas de carga de checkpoints FP8: cargar los safetensors en transformers o vLLM para validar pipelines de despliegue con cuantización FP8 a gran escala, dado que el repo está pensado para ejecutarse con esos runtimes.
- Benchmarking de infraestructura: medir tiempos de carga y throughput de un checkpoint de ~641 GiB en clústeres con GPUs de 80 GB o superiores, como ejercicio de planificación de capacidad.
- Auditoría de integridad de pesos: comparar los tensores del repo con el checkpoint upstream de DeepSeek-V3.1 para verificar que no se han renombrado ni alterado, tal como exige la lista de trabajo del autor.
- Docencia sobre licencias y atribución: analizar la discrepancia entre la licencia MIT declarada y el texto upstream truncado en la model card.
- Reproducción de la pasarela de verificación: ejecutar las comprobaciones pendientes (`stock-loader`, `sha256-trace`, etc.) para determinar si el artefacto cumple lo que anuncia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 641,3 GiB, por lo que se necesita un total de al menos 641,8 GiB de memoria agregada.
- GPU recomendadas: clústeres con múltiples A100 80 GB, H100 80 GB o equivalentes; el número mínimo de GPUs se deduce del tamaño (al menos 9 unidades de 80 GB solo para pesos, sin margen para KV cache).
- Consumer GPU: no cabe en ninguna GPU de consumo; la tabla del autor confirma "no" para 24 GB, 36 GB y 128 GB Strix Halo.
- Opciones de despliegue: transformers y vLLM con safetensors; no hay GGUF en el repositorio. TensorFold (ROCm, MLX, MPS) está anunciado como futuro, con PRs abiertos y sin tokens generados aún desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| staccs/DeepSeek-V3.1-Qwencoin | 684,5 B | no disponible | MIT | safetensors FP8, 641,3 GiB |
| deepseek-ai/DeepSeek-V3.1 (base) | no disponible en esta ficha | no disponible | ver licencia upstream | safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este artefacto y el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- El propio autor declara que el bake está abierto y que el circuito no está probado en los pesos de este commit; la fila `forward-reads-circuit` figura como "fail".
- No hay evidencia de que los circuitos SHA-256, QWork/1 y Leanify/1 se ejecuten en el forward estándar; las comprobaciones de conformidad están pendientes.
- La model card retira explícitamente afirmaciones de versiones anteriores sobre circuitos en los pesos; no deben tomarse como vigentes.
- La licencia MIT declarada convive con un texto de licencia upstream truncado, lo que genera incertidumbre sobre las condiciones reales de uso comercial.
- El tamaño del repositorio (694,1 GB) y la ausencia de GGUF limitan el despliegue a infraestructura de datacenter.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide planificar aplicaciones multilingües o de contexto largo con garantías.
- Riesgo de alucinación y sesgos: no evaluados en este repositorio; se heredan del modelo base sin mediciones propias.
- El modelo no es un verificador de pruebas ni un procedimiento de decisión axiomático, según las "non-claims" del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/DeepSeek-V3.1-Qwencoin
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
