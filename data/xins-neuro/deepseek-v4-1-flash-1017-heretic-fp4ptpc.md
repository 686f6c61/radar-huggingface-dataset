# xins-neuro/DeepSeek-V4.1-Flash-1017-heretic-FP4PTPC

## Resumen

DeepSeek-V4.1-Flash-1017-heretic-FP4PTPC es una conversión no oficial del checkpoint pqhaz/DeepSeek-V4.1-Flash-1017-heretic, un modelo derivado de la familia DeepSeek V4.1 con un ajuste orientado a reducir el comportamiento de rechazo (variante "heretic"). El autor de esta conversión es el usuario xins-neuro, que publica el checkpoint en formato FP4PTPC optimizado para el stack ATOM sobre aceleradores AMD MI300X. No se trata de un lanzamiento oficial de DeepSeek.

El modelo es un transformer de gran escala con aproximadamente 484.600 millones de parámetros totales almacenados en safetensors, lo que lo sitúa en la categoría de modelos de pesos abiertos de tamaño muy grande. La conversión conserva los expertos enrutados en FP4 y aplica escalas FP8 por canal a determinados pesos densos, con el objetivo de reducir el espacio en disco y la huella de memoria frente al checkpoint nativo.

Su relevancia es acotada y muy específica: está pensado para despliegues en hardware AMD Instanced MI300X mediante la receta ATOM FP4PTPC, con un motor TP4 que ocupa cuatro GPUs. No es un checkpoint de propósito general ni el formato nativo del repositorio de origen, por lo que su uso queda restringido a infraestructuras que ya operan ese stack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia DeepSeek V4.1; detalles internos de capas y atención no disponibles) |
| Parametros totales | 484.619.644.114 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 (expertos enrutados), FP8 por canal (pesos lineales densos seleccionados), w8a8_fp8, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards), formato FP4PTPC para ATOM |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia DeepSeek V4.1, identificada en los tags como deepseek_v41. El checkpoint contiene 484.619.644.114 parámetros distribuidos en 48 shards de pesos, con tokenizer y configuraciones preservados del modelo de origen. No se especifican número de capas, dimensión oculta, mecanismo de atención ni si emplea mezcla de expertos, aunque la mención explícita a "expertos enrutados" en FP4 sugiere una arquitectura con componentes de tipo MoE.

El entrenamiento original corresponde al modelo base pqhaz/DeepSeek-V4.1-Flash-1017-heretic, del que no se aportan datos sobre volumen de tokens, composición del dataset ni fases de alineación como RLHF o DPO. La innovación técnica documentada en esta ficha es la propia conversión: el script checkpoint/fp4ptpc.py convert --draft native --workers 8 genera el checkpoint FP4PTPC, manteniendo FP4 en los expertos enrutados y aplicando escalas FP8 por canal a pesos densos seleccionados. Se documenta que 38 tensores de atención wo_b difieren respecto a la conversión del checkpoint oficial, junto con 11 tensores de escala FP8 derivados verificados de forma independiente; el resto de tensores coincide.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado text-generation y la etiqueta conversational.
- Comportamiento "heretic": el ajuste del modelo base está orientado a reducir rechazos, lo que puede traducirse en respuestas menos restrictivas ante solicitudes sensibles.
- Razonamiento y generación de código: capacidades esperables en la familia DeepSeek V4.1, aunque no se documentan de forma explícita en la información disponible.
- Soporte de tool calling y function calling: no disponible en la documentación proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas no está informado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en clústeres AMD MI300X: el checkpoint está preparado para la receta ATOM FP4PTPC con un motor TP4 sobre cuatro GPUs, por lo que encaja en infraestructuras que ya operan ese stack y quieren servir un modelo de ~485.000 millones de parámetros con pesos en FP4/FP8.
- Evaluación de cuantización FP4PTPC: sirve como referencia para comparar la calidad de la conversión frente al checkpoint nativo, dado que el autor documenta coincidencias y divergencias tensor a tensor.
- Investigación sobre alineación y rechazo: la variante "heretic" permite estudiar cómo se comporta un modelo de gran escala con menor tendencia al rechazo en tareas de análisis de robustez y seguridad.
- Generación de texto conversacional a gran escala: el pipeline text-generation y la etiqueta conversational lo habilitan para asistentes y chat, siempre que la infraestructura soporte el tamaño del checkpoint.
- Reproducibilidad de conversiones: los ficheros FP4PTPC.SHA256SUMS y fp4ptpc_checkpoint_manifest.json permiten verificar identidades de ficheros en pipelines de despliegue con pinning estricto.
- Pruebas de integración en ATOM: útil para validar recetas de runtime, imágenes y parámetros como DSPARK=0, caché KV en BF16 y caché de índices en FP8 antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 510,3 GB en disco y el despliegue validado usa un motor TP4 sobre cuatro GPUs MI300X, lo que implica repartir los pesos entre cuatro aceleradores.
- GPU recomendadas: AMD Instanced MI300X, en configuración de cuatro unidades por motor TP4 según la receta ATOM FP4PTPC.
- GPU de consumo: no cabe en GPU de consumo; el tamaño de parámetros y del repositorio lo impide.
- Opciones de despliegue: stack ATOM con la receta FP4PTPC para MI300X; otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este checkpoint.
- Configuración de runtime: mantener DSPARK=0, caché KV en BF16, caché de índices en FP8 y los pins de imagen y runtime validados por la receta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-heretic-FP4PTPC | 484.619.644.114 | no disponible | MIT | Hugging Face, conversión no oficial para ATOM/MI300X |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic (modelo base) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Checkpoint oficial DeepSeek V4.1 (referencia citada en la model card) | no disponible | no disponible | no disponible en esta ficha | Repositorio oficial de origen |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de DeepSeek y no debe presentarse como tal.
- Formato no nativo: el checkpoint FP4PTPC no es el formato nativo del repositorio de origen; solo debe usarse con la receta ATOM validada.
- Divergencias documentadas: 38 tensores de atención wo_b y 11 tensores de escala FP8 derivados difieren respecto a la conversión del checkpoint oficial; el resto coincide.
- Identidad de despliegue: el SHA-1 de FP4PTPC.SHA256SUMS es la revisión del checkpoint, no un commit Git; los despliegues deben fijar el commit completo del repositorio.
- Riesgo de alucinación: no cuantificado en la documentación; aplicable el riesgo habitual de los modelos generativos de gran escala.
- Sesgos: no documentados; la variante "heretic" puede reducir salvaguardas y aumentar la probabilidad de contenido sensible o inapropiado.
- Idiomas y contexto: sin información sobre cobertura lingüística ni longitud de ventana, lo que impide garantizar su idoneidad en escenarios multilingües o de contexto largo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en aplicaciones reguladas.
- Requisitos de infraestructura: el despliegue exige hardware MI300X y el stack ATOM, lo que limita su portabilidad a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xins-neuro/DeepSeek-V4.1-Flash-1017-heretic-FP4PTPC
- Modelo base: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Commit del modelo base citado: 12d58ad0878b5008e80d720251adb969a0069412
- Revisión original de la conversión: 108823cc2f001301302fc7106242cbba8d0682fc
