# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un ajuste fino supervisado (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, a su vez derivado de la familia Qwen3 en su variante de 1.7B parametros. Lo desarrolla el usuario reaperdoesntknow, vinculado a Convergent Intelligence LLC (Research Division), dentro de una coleccion denominada DistilQwen que agrupa destilaciones de Qwen3-30B-A3B hacia modelos de 1.7B y 0.6B. El modelo esta pensado para generacion de texto conversacional y despliegue en entornos de borde (edge), con un enfoque declarado de destilacion de conocimiento y bajo coste computacional.

El modelo cuenta con 2.031.739.904 parametros reales (segun safetensors) y un repositorio de 4,1 GB, lo que sugiere pesos en BF16. La model card es extremadamente escasa en cuanto a datos de entrenamiento, composicion del dataset, idiomas y licencia: se limita a indicar que se entreno con TRL 0.29.1, Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2, y a incluir una seccion teorica sobre "Discrepancy Calculus" (DISC) de caracter marcadamente especulativo y sin validacion empirica publicada.

Su relevancia actual es limitada pero concreta: se trata de un modelo pequeno (1.7B) que puede ejecutarse en GPU de consumo y en CPU, orientado a experimentacion con destilacion y a prototipos conversacionales de bajo coste. No obstante, la ausencia de benchmarks, de licencia clara y de documentacion sobre datos de entrenamiento lo convierten en una opcion de riesgo para produccion, adecuada principalmente para investigacion y pruebas controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, segun tags y nombre); detalles no disponibles |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3, sin confirmar en la model card) |
| Tipos de cuantizacion | No disponible (repo en safetensors, presumiblemente BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | Safetensors |
| Modelo base | reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored |
| Framework de entrenamiento | TRL 0.29.1 (SFT) |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su origen en Qwen3 y de los tags que indican "qwen3", "text-generation" y "distillation". Por el nombre y el tamano (1,7B), se trata de un transformer decoder-only denso, no MoE. El modelo se entreno mediante SFT con TRL, partiendo de DiStil-Qwen3-1.7B-uncensored, que a su vez forma parte de una cadena de destilacion desde Qwen3-30B-A3B segun la propia model card.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card incluye una seccion teorica sobre "Discrepancy Calculus" (DISC) que afirma aplicar una descomposicion de tipo "Mesh Fundamental Identity" al espacio de pesos, pero no aporta evidencia empirica, metricas ni reproducibilidad; debe tratarse como una afirmacion del autor sin validacion independiente. No se documentan innovaciones tecnicas verificables como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el ejemplo de uso de la model card (pipeline de transformers con formato de roles).
- Ajuste fino supervisado orientado a instrucciones, derivado de una cadena de destilacion.
- Etiquetas think: el modelo base pertenece a la familia Qwen3, que emplea etiquetas think, aunque no se confirma su comportamiento en este ajuste.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision o audio: no disponible (modelo solo de texto).
- Compatibilidad declarada con text-generation-inference y endpoints (segun tags).

## Casos de uso

- Prototipos de chatbot conversacional en local: el modelo puede ejecutarse con la pipeline de transformers en una GPU de consumo y gestionar dialogos de varios turnos, adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Experimentacion con destilacion de conocimiento: util como nodo intermedio en cadenas de destilacion desde modelos mayores (Qwen3-30B-A3B) hacia tamanos pequenos, para estudiar la transferencia de capacidades.
- Despliegue en entornos de borde: con 2.000 millones de parametros y pesos en safetensors de 4,1 GB, puede ejecutarse en dispositivos con recursos limitados o en CPU con cuantizacion posterior, aunque esta no se documente.
- Generacion de texto asistida en herramientas internas: integrable via transformers o TGI para tareas de redaccion y respuesta a preguntas de baja complejidad.
- Evaluacion comparativa de ajustes SFT: sirve como referencia para medir el efecto de distintos datasets de instrucciones sobre un mismo modelo base.
- Filtrado y clasificacion de texto en pipelines: por su tamano reducido, puede emplearse en tareas de preprocesado o etiquetado donde la latencia importa mas que la precision maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4-5 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa; no confirmada por el autor).
- VRAM estimada en FP16/INT8: en torno a 2-3 GB para pesos cuantizados a 8 bits, si se genera la cuantizacion (no se distribuye GGUF oficial).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para despliegue con mayor throughput; cabe en GPU de consumo.
- CPU: viable para inferencia con llama.cpp u Ollama si se convierte a GGUF, aunque no se ofrece ese formato en el repositorio.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (segun tags), y potencialmente vLLM o llama.cpp previa conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Disctil-Qwen3-1.7B | 2,03B | No disponible | No disponible | Hugging Face (safetensors) |
| Qwen3-1.7B (oficial) | ~1,7B | 32K (segun documentacion oficial de Qwen3) | Apache 2.0 | Hugging Face, amplia adopcion |
| Qwen3-1.7B-Coder-Distilled-SFT (mismo autor) | ~1,7B | No disponible | No disponible | Hugging Face, 1.677 descargas |
| DiStil-Qwen3-1.7B-uncensored (modelo base) | ~1,7B | No disponible | No disponible | Hugging Face, 1.602 descargas |

La comparativa con el Qwen3-1.7B oficial es la mas relevante: este ultimo ofrece licencia Apache 2.0, contexto documentado y benchmarks publicos, mientras que Disctil-Qwen3-1.7B carece de esos datos. Frente a sus hermanos de la coleccion DistilQwen, comparte limitaciones de documentacion.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia empirica de su calidad frente al modelo base ni frente a Qwen3-1.7B oficial.
- Licencia no especificada: no se puede confirmar el uso comercial; la model card indica "licence: license" sin contenido util.
- Idiomas no declarados: no se garantiza soporte multilingue ni la calidad en castellano.
- Riesgo de alucinacion: inherente a modelos de 1,7B y agravado por la falta de evaluacion.
- Modelo base "uncensored": el ajuste parte de una variante sin censura, lo que puede implicar menor alineacion de seguridad y mayor probabilidad de contenido inapropiado.
- Seccion teorica (DISC) sin validacion independiente: las afirmaciones sobre "Discrepancy Calculus" y el "Meta-Discrepancy Theorem" no cuentan con replicacion ni revision por pares.
- Datos de entrenamiento no documentados: imposible evaluar sesgos, contaminacion o composicion del dataset.
- Contexto no confirmado: aunque Qwen3 soporta contextos amplios, no se garantiza que este ajuste los preserve.
- Sin formato GGUF ni cuantizaciones oficiales: el despliegue en CPU o en hardware limitado requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo destacado de la coleccion: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Paper "Three Teachers to Dual Cognition": https://doi.org/10.57967/hf/8184
- Paper "Discrepancy Calculus": https://doi.org/10.57967/hf/8194
- Repositorio TRL: https://github.com/huggingface/trl
