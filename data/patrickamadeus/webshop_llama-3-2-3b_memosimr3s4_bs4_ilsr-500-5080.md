# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.500.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.500.5080 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente los pesos correspondientes al paso 500 de un calendario de entrenamiento de 5.080 pasos, perteneciente a la ejecución identificada como NR_RUN=srrwsmemoqr3s4, brazo MemoSimR3S4, dentro de la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada y agentes que interactúan con interfaces web), aunque la información disponible no detalla la composición del dataset.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.212 millones de parámetros. Al ser un fine-tune de un modelo instruct, hereda las capacidades base de generación de texto, razonamiento y seguimiento de instrucciones, pero no se han publicado evaluaciones específicas de este checkpoint.

La relevancia de esta ficha es limitada en términos prácticos: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin model card descriptiva más allá de los metadatos de entrenamiento, y sin benchmarks publicados. Es útil principalmente para reproducir o auditar el proceso de entrenamiento del proyecto imagined-experience, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y tokenizador BPE de 128k entradas. El fine-tune no introduce cambios arquitectónicos conocidos; se limita a actualizar los pesos del modelo base.

El entrenamiento se realizó con un calendario de 5.080 pasos, con tamaño de batch 4 (bs4) y un brazo experimental denominado MemoSimR3S4. El checkpoint publicado corresponde al paso 500, es decir, aproximadamente el 9,8 % del total del calendario. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit git, pero esa información no se ha incluido en la model card pública. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra etapa de alineación posterior. El nombre "webshop" y la estructura del proyecto imagined-experience apuntan a un entrenamiento sobre entornos de agente tipo WebShop, pero es una inferencia no confirmada.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso básico y conversación multi-turno, sujeto a la ventana de contexto efectiva del fine-tune (no confirmada).
- Capacidad de código y matemáticas elementales, limitada por el tamaño de 3B parámetros del modelo base.
- Soporte de tool calling / function calling: no confirmado para este checkpoint; el modelo base Llama 3.2 Instruct lo soporta, pero el fine-tune puede haber alterado este comportamiento.
- Soporte de agentes: plausible dado el nombre "webshop" y el proyecto imagined-experience, pero no documentado.
- Capacidades multilingües: no disponibles; el modelo base soporta oficialmente ocho idiomas, pero no se confirma que el fine-tune los preserve.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 500 para comparar curvas de aprendizaje con otros brazos del proyecto imagined-experience y validar la metodología MemoSimR3S4.
- Auditoría de entrenamiento: inspeccionar la carpeta `resume/` para verificar configuración, hashes de dataset y commit git, y reproducir el pipeline en la rama repro/srreal.
- Agentes en entornos WebShop: si el fine-tune está efectivamente orientado a compra simulada, podría usarse para evaluar políticas de agente en entornos de comercio electrónico sintético, aunque sin benchmarks publicados no hay garantía de rendimiento.
- Prototipado rápido en local: con 3,2B parámetros y pesos safetensors, el modelo cabe en GPUs de consumo (por ejemplo, RTX 4090 en fp16) para experimentos de bajo coste.
- Generación de texto asistida en dominios de nicho: si el dataset de fine-tune cubre un dominio concreto, podría emplearse para generar respuestas especializadas, previa validación cualitativa.
- Base para nuevos fine-tunes: al ser un checkpoint intermedio, puede servir como punto de partida para experimentos de continuación de entrenamiento o de destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (requiere cuantización manual, ya que no se publican variantes GGUF).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) para experimentación en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.500.5080 | 3,21B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k tokens | llama3.2 | Hugging Face (oficial) |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32k tokens | Apache 2.0 | Hugging Face (oficial) |
| google/gemma-2-2b-it | 2,61B | 8k tokens | Gemma | Hugging Face (oficial) |

La comparación con el modelo base es la más directa: este checkpoint es un fine-tune parcial del Llama 3.2 3B Instruct, por lo que su rendimiento debería ser similar o inferior en tareas generales, salvo en el dominio específico de entrenamiento. Frente a Qwen2.5-3B-Instruct y Gemma-2-2b-it, las alternativas oficiales ofrecen documentación completa, benchmarks publicados y soporte de la comunidad, ventajas de las que carece este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 500 de 5.080): no representa el resultado final del entrenamiento y puede estar infraentrenado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en ninguna tarea.
- Sin model card descriptiva: se desconoce el dataset, la composición lingüística y el objetivo exacto del fine-tune.
- Riesgo de alucinación: heredado del modelo base y potencialmente agravado por un fine-tune parcial sin etapa de alineación documentada.
- Sesgos conocidos: no documentados para este checkpoint; se heredan los del modelo base Llama 3.2.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Idiomas soportados no confirmados: el fine-tune podría haber degradado el multilingüismo del modelo base.
- Sin soporte de la comunidad: 0 descargas y 0 likes implican ausencia de validación externa y de informes de errores.
- Uso en producción no recomendado sin una evaluación exhaustiva previa y sin comparación con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.500.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
