# ronke21/rlcl-Qwen2.5-3B-Instruct-chem-s124

## Resumen

rlcl-Qwen2.5-3B-Instruct-chem-s124 es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct desarrollado por el usuario ronke21. El nombre sugiere un entrenamiento orientado a mitigar el olvido catastrofico (forgetting) mediante una tecnica denominada RLCL, con un adaptador LoRA ya fusionado en los pesos finales (tag lora-merged) y un dominio de especializacion aparentemente quimico (sufijo chem). No obstante, la model card publica no aporta informacion sobre el dataset, el procedimiento de entrenamiento ni los hiperparametros empleados.

El modelo conserva la arquitectura transformer decoder-only de la familia Qwen2.5, con 3.085.938.688 parametros totales (aproximadamente 3.09 mil millones) y un tamano de repositorio de 6.2 GB en formato safetensors. Al derivar de Qwen2.5-3B-Instruct, hereda el tokenizador, la ventana de contexto y las capacidades conversacionales del modelo base, si bien no se confirma en la informacion disponible que dichas capacidades se mantengan intactas tras el ajuste.

La relevancia de este modelo es limitada en terminos practicos: cuenta con 2 descargas y 0 likes en el momento de la consulta, el acceso esta restringido (gated) y no se publican resultados de evaluacion. Resulta util como referencia para quienes investigan tecnicas de mitigacion del olvido catastrofico sobre modelos pequenos, pero no como un modelo de produccion validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), segun tag qwen2 |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible (solo safetensors publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tecnica de ajuste | RLCL con LoRA fusionado (lora-merged) |
| Acceso | restringido (gated) |
| Tamano del repositorio | 6.2 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings de tokens compartidos con la cabeza de salida (weight tying), tal como define la familia Qwen2.5. El modelo base fue preentrenado por Alibaba Qwen y posteriormente ajustado con instrucciones y preferencias; el proceso exacto de RLHF/DPO del base no se detalla en la informacion proporcionada.

Sobre ese base, ronke21 aplico un ajuste fino identificado como RLCL (probablemente alguna variante de regularizacion para contrarrestar el olvido catastrofico) y fusiono el adaptador LoRA resultante en los pesos finales, de ahi el tag lora-merged. El sufijo chem apunta a un dataset de dominio quimico, pero no se especifica el numero de tokens de entrenamiento, la composicion del dataset, la tasa de aprendizaje ni la configuracion de LoRA (rango, alpha, modulos objetivo). Tampoco se documenta si se aplico RLHF o DPO adicional tras el ajuste. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat, presumiblemente preservados tras el ajuste (no verificado).
- Conocimiento especializado en quimica, segun el sufijo chem del identificador (no documentado).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el modelo base lo soporta, pero el ajuste podria haber degradado esta capacidad.
- Capacidades de agente y razonamiento multi-paso: no confirmadas tras el ajuste.
- Capacidades multilingues: no disponibles; el base soporta multiples idiomas, pero el ajuste podria haber reducido el rendimiento en idiomas distintos del usado en entrenamiento.
- Modo thinking explicito: no disponible.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion para estudiar si la tecnica RLCL preserva las capacidades del base Qwen2.5-3B-Instruct tras un ajuste de dominio; se evaluaria con benchmarks del base antes y despues del ajuste.
- Experimentos de ajuste en dominio quimico: util para prototipar respuestas a preguntas de quimica en entornos de laboratorio o docencia, siempre que se valide la calidad de las respuestas con revision experta.
- Fine-tuning posterior sobre tareas quimicas especificas: al ser un modelo de 3B con LoRA ya fusionado, puede servir como punto de partida para nuevos ajustes con recursos limitados (una sola GPU consumer de 24 GB es suficiente para LoRA en fp16 con cuantizacion).
- Evaluacion de tecnicas de fusion de adaptadores: permite comparar el efecto de fusionar un LoRA frente a mantenerlo separado, midiendo degradacion en tareas generales.
- Generacion de texto tecnico asistida en pipelines de investigacion: integrable via transformers o text-generation-inference (el tag endpoints_compatible lo indica) para generar borradores de descripciones quimicas, con supervision humana obligatoria.
- Reproducibilidad de experimentos academicos: util para replicar resultados de mitigacion de forgetting en modelos pequenos, dado que el autor publica los pesos finales aunque no la configuracion de entrenamiento.
- Despliegue en entornos con restricciones de hardware: con 3B parametros, cabe en GPU consumer para inferencia en cuantizacion de 8 o 4 bits, aunque no se publican pesos GGUF y habria que generarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6.2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 7 y 9 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3.5 a 4.5 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2 a 3 GB, permitiendo contexto largo en GPUs de 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas en cuantizacion, y con 12 GB o mas en fp16.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama previa conversion a GGUF (no se publican pesos GGUF).
- Latencia y throughput estimados: no disponibles; para un modelo de 3B en una RTX 4090 en fp16 cabria esperar decenas de tokens por segundo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-chem-s124 | 3.09B | no disponible | no disponible | gated, 2 descargas | Ajuste de dominio quimico con LoRA fusionado |
| Qwen/Qwen2.5-3B-Instruct | 3.09B | 32.768 tokens (segun model card del base) | Apache 2.0 (segun model card del base) | publico, ampliamente usado | Modelo base, capacidades generales verificadas |
| Llama 3.2 3B Instruct | 3.21B | 128.000 tokens | Llama 3.2 Community License | publico (gated en Meta) | Alternativa generalista de tamano similar |
| Phi-3.5-mini-instruct | 3.8B | 128.000 tokens | MIT | publico | Alternativa generalista con contexto largo |

La comparacion con el modelo base es la mas relevante: cualquier uso en produccion deberia justificarse frente a Qwen2.5-3B-Instruct, que cuenta con documentacion completa, licencia Apache 2.0 y evaluaciones publicadas. Los datos de contexto y licencia del base se toman de la model card oficial de Qwen y no de la informacion proporcionada para este ajuste.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, hiperparametros, evaluaciones ni limitaciones, lo que impide validar el modelo para cualquier uso serio.
- Riesgo elevado de olvido catastrofico residual: aunque la tecnica RLCL pretende mitigarlo, no hay evidencia publicada de que las capacidades generales del base se conserven.
- Riesgo de alucinacion: inherente a los modelos de 3B, agravado por la falta de evaluacion tras el ajuste de dominio; en quimica, las alucinaciones pueden tener consecuencias graves.
- Sesgos desconocidos: no se analizan sesgos de genero, raza, idioma ni dominio; el dataset de ajuste no es publico.
- Limitaciones de idioma: no se especifica que idiomas cubre el ajuste; probablemente el entrenamiento se centro en un unico idioma, degradando el multilingue del base.
- Licencia no disponible: impide determinar si el uso comercial esta permitido; ademas, el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe respetarse.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados.
- Sin pesos cuantizados publicados: habria que generarlos, con el riesgo de degradacion adicional no medida.
- Trazabilidad limitada: el autor no publica repositorio de codigo ni paper asociado; la tecnica RLCL no se describe.
- No apto para produccion sin validacion exhaustiva en el dominio objetivo y sin revision por expertos en quimica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-chem-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Documentacion de text-generation-inference: https://huggingface.co/docs/text-generation-inference
- Paper de Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
