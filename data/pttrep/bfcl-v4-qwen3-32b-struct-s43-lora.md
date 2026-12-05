# PTTREP/bfcl-v4-qwen3-32b-struct-s43-lora

## Resumen

El modelo `PTTREP/bfcl-v4-qwen3-32b-struct-s43-lora` es un adaptador LoRA (concretamente QLoRA, r=16) entrenado sobre el modelo base Qwen/Qwen3-32B por el usuario PTTREP. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación que debe cargarse junto con el modelo base de 32 mil millones de parámetros de Qwen. Su propósito declarado es formar parte de un estudio sobre la representación de la documentación de herramientas en BFCL v4 (Berkeley Function Calling Leaderboard, versión 4), una de las evaluaciones de referencia para la capacidad de function calling en modelos de lenguaje.

El adaptador corresponde a la ejecución `struct_s43` (semilla 43) del citado estudio, centrada en la forma de presentar la documentación de herramientas al modelo durante el entrenamiento. El repositorio contiene únicamente los pesos LoRA en formato safetensors (1,6 GB), junto con el archivo de configuración del adaptador, un `run.json` con la configuración de entrenamiento y checkpoints intermedios (checkpoint-150). No incluye los pesos del modelo base.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card extendida, sin licencia declarada y sin resultados de benchmarks publicados. Resulta útil como material reproducible para quien estudie el ajuste fino de Qwen3-32B para function calling, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, r=16) sobre transformer decoder-only Qwen3-32B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 32B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible (los del modelo base Qwen3-32B) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con rango r=16 sobre el modelo Qwen/Qwen3-32B en la revisión `9216db5781bf21249d130ec9da846c4624c16137`. QLoRA combina la congelación de los pesos del modelo base, cuantizados en precisión reducida durante el entrenamiento, con la inserción de matrices de bajo rango entrenables en las capas de atención y proyección. El resultado es un conjunto de pesos de adaptación de 1,6 GB que se carga con `peft.PeftModel.from_pretrained` sobre el base.

El entrenamiento forma parte de un estudio sobre la representación de la documentación de herramientas en BFCL v4, con la ejecución etiquetada como `struct_s43` y semilla 43. El repositorio incluye un `run.json` con la configuración y los datos registrados por el script de entrenamiento, así como un checkpoint intermedio (checkpoint-150). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el foco del experimento parece ser la forma de estructurar la documentación de herramientas (de ahí `struct`) más que una innovación arquitectónica.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-32B.
- Function calling / tool calling: es la capacidad objetivo del ajuste, orientada a la evaluación BFCL v4.
- Interpretación de documentación de herramientas en formato estructurado, según el eje del estudio (`struct`).
- Soporte de conversaciones multi-turno con llamadas a herramientas, en la medida en que lo permita el base.
- Capacidades multilingües: no disponibles de forma específica para el adaptador; dependen del base.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) para este adaptador.

## Casos de uso

- Investigación reproducible en function calling: cargar el adaptador sobre Qwen3-32B para replicar el experimento `struct_s43` y comparar la representación estructurada de la documentación de herramientas frente a otras variantes del estudio.
- Evaluación en BFCL v4: usar el adaptador como participante en la suite de evaluación de function calling para medir su tasa de acierto en llamadas simples, múltiples y paralelas.
- Estudio de QLoRA sobre modelos de 32B: servir como referencia de configuración (r=16, semilla 43) para quienes investiguen el ajuste eficiente en memoria de modelos grandes.
- Comparación de semillas y formulaciones: al existir variantes del mismo estudio, permite aislar el efecto de la semilla y de la forma de presentar las herramientas.
- Prototipado de asistentes con herramientas: en entornos de laboratorio, probar pipelines de agente que invoquen APIs externas mediante el adaptador antes de decidir si se consolida el ajuste.
- Docencia y formación: ejemplo práctico de cómo se publica un adaptador PEFT con checkpoints y configuración de entrenamiento para su inspección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 1,6 GB, pero requiere cargar el modelo base Qwen3-32B. En bf16, el base necesita del orden de 64 GB de VRAM; en cuantización de 8 bits, alrededor de 32-34 GB; en 4 bits, en torno a 18-20 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo con cuantización de 4 bits y posiblemente con offloading.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 únicamente con cuantización agresiva (4 bits) y gestión cuidadosa de memoria; no cabe en GPUs de 16 GB o menos sin offloading a CPU.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre transformers; para servicio se puede fusionar con el base y servir con vLLM o TGI, o mantener el adaptador y usar el soporte multi-LoRA de vLLM. llama.cpp y Ollama requerirían conversión a GGUF del modelo fusionado, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTTREP/bfcl-v4-qwen3-32b-struct-s43-lora | Adaptador sobre 32B | no disponible | Function calling (BFCL v4) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-32B (base) | 32B | no disponible | Modelo generalista | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros adaptadores del mismo estudio (variantes de semilla/estructura) | Adaptador sobre 32B | no disponible | Function calling (BFCL v4) | no disponible | Presumiblemente en el mismo perfil de autor; no confirmado |

La comparación con alternativas consolidadas de function calling (por ejemplo, modelos especializados en tool use de otros proveedores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar Qwen3-32B, con el coste de almacenamiento y VRAM asociado.
- Sin licencia declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Sin resultados de benchmarks publicados: no hay evidencia numérica de mejora sobre el base en BFCL v4 ni en otras tareas.
- Artefacto de investigación con cero descargas y cero likes: no hay validación comunitaria ni soporte.
- Riesgo de alucinación y sesgos: heredados del modelo base Qwen3-32B, no evaluados específicamente para este adaptador.
- Cobertura idiomática no documentada: depende del base y no se ha verificado para el adaptador.
- Fecha de creación registrada en 2026-12-04, posterior a la fecha habitual de consulta; conviene confirmar la integridad del repositorio antes de usarlo.
- El checkpoint intermedio incluido (checkpoint-150) puede no corresponder al estado final; usar el adaptador raíz para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-struct-s43-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Revisión del base citada: `9216db5781bf21249d130ec9da846c4624c16137`
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la información proporcionada
- Paper o blog del estudio de representación de documentación de herramientas: no disponible en la información proporcionada
