# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint de investigación derivado de un proceso de entrenamiento más amplio (5.000 de 5.234 pasos) asociado a un repositorio de GitHub denominado `imagined-experience`, cuyo nombre sugiere trabajo sobre aprendizaje por experiencia imaginada o planificación en entornos simulados. El nombre del modelo incluye la referencia `alfworld`, un entorno de referencia para agentes que resuelven tareas de manipulación de objetos mediante instrucciones en lenguaje natural.

El checkpoint se distribuye únicamente con los pesos del modelo, sin estado del optimizador, e incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes de los datasets y el commit de git utilizado. No se ha publicado información sobre el pipeline, los idiomas soportados ni resultados de benchmarks. El modelo hereda la licencia `llama3.2` del modelo base y, por tanto, las restricciones de uso de la familia Llama 3.2.

Por su naturaleza, se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a reproducibilidad experimental más que a uso en producción. Su relevancia es limitada fuera del contexto del proyecto que lo generó, pero resulta útil para investigadores que quieran reproducir o extender los experimentos de `imagined-experience` sobre agentes en ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer decoder-only Llama 3.2 de 3B parámetros en su variante Instruct. No se introduce ninguna modificación arquitectónica conocida; se trata de un ajuste de los pesos del modelo base. El nombre del checkpoint indica un entrenamiento con tamaño de batch 16 (`bs16`), una rama de experimento `IWM` y una variante `realshared`, dentro de la ejecución `NR_RUN=srralfabreal` del repositorio `github.com/patrickamadeus/imagined-experience`, en la rama `repro/srreal`.

El checkpoint corresponde al paso 5.000 de un total de 5.234, por lo que el modelo no está entrenado hasta el final del schedule. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite la reproducción del entrenamiento, pero esos detalles no se han publicado en la model card.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Llama 3.2 3B Instruct, incluyendo generación de texto, respuesta a preguntas y razonamiento de sentido común.
- Código y matemáticas: capacidades básicas de generación de código y resolución de problemas matemáticos sencillos, limitadas por el tamaño de 3B parámetros del modelo base.
- Tool calling / function calling: no confirmado en la información proporcionada; el modelo base Llama 3.2 Instruct soporta formatos de tool calling, pero no se verifica que el fine-tune los conserve.
- Agentes y razonamiento multi-paso: el nombre del checkpoint (`alfworld`) sugiere entrenamiento orientado a tareas de agente en el entorno ALFWorld, que requiere planificación multi-paso y manipulación de objetos mediante instrucciones en lenguaje natural.
- Capacidades multilingües: no disponibles; no se especifican los idiomas cubiertos por el fine-tune.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en agentes sobre ALFWorld: el modelo puede utilizarse como política de agente en el entorno ALFWorld para reproducir o comparar los experimentos del proyecto `imagined-experience`, generando secuencias de acciones a partir de observaciones textuales del entorno.
- Reproducibilidad de experimentos: dado que el repositorio incluye configuración, hashes de dataset y commit, el checkpoint sirve como punto de partida para reanudar o auditar el entrenamiento en el paso 5.000.
- Estudio de aprendizaje por experiencia imaginada: investigadores interesados en técnicas de "imagined experience" pueden usar este checkpoint como referencia para analizar el efecto del entrenamiento sobre el modelo base.
- Evaluación de fine-tunes de bajo presupuesto: con 3B parámetros, el modelo es adecuado para experimentos académicos en una sola GPU, permitiendo iterar sobre variantes de entrenamiento sin infraestructura grande.
- Generación de texto asistida en tareas de planificación: para prototipos de planificación de tareas domésticas simuladas, el modelo puede generar pasos de acción dados objetivos en lenguaje natural.
- Baseline para comparativas de agentes: puede emplearse como línea base frente a otros fine-tunes del mismo modelo base en tareas de razonamiento secuencial y manipulación de objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) aproximadamente 14,4 GB; en bf16/fp16 aproximadamente 7,2 GB; en cuantización de 8 bits aproximadamente 3,6 GB; en 4 bits aproximadamente 1,8 GB (estimaciones basadas en los 3.606.752.256 parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con margen; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16; GPUs con 8-12 GB pueden ejecutar cuantizaciones de 8 o 4 bits.
- ¿Cabe en consumer GPU? Sí: en bf16 cabe en GPUs de 12 GB o más con margen limitado; en cuantización de 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se han publicado conversiones GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMrealshared (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación, checkpoint en paso 5.000/5.234 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base, sin fine-tune específico para agentes |
| Qwen2.5-3B-Instruct | 3,1B | 32k (según model card oficial) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k (según model card oficial) | MIT | Hugging Face | Alternativa de tamaño similar orientada a razonamiento |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo hereda los sesgos del corpus de entrenamiento del modelo base Llama 3.2, no caracterizados en esta ficha.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de 3B parámetros; no se ha evaluado específicamente en este checkpoint.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto efectiva ni los idiomas cubiertos por el fine-tune; el modelo base soporta varios idiomas, pero el ajuste puede haber alterado esa cobertura.
- Restricciones de licencia: la licencia `llama3.2` impone condiciones de uso comercial, atribución y políticas de uso aceptable de Meta; es necesario revisar los términos antes de cualquier despliegue en producción.
- Checkpoint incompleto: el modelo corresponde al paso 5.000 de 5.234, por lo que no refleja el estado final del entrenamiento previsto.
- Sin estado del optimizador: el repositorio solo contiene pesos; para reanudar el entrenamiento es necesario recuperar el estado desde la máquina de entrenamiento original.
- Cero adopción: sin descargas ni likes, sin pipeline declarado y sin resultados de benchmarks; no hay evidencia externa de su rendimiento.
- Artefacto de investigación: no está pensado para uso en producción ni para tareas generales de generación de texto sin una evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Entorno ALFWorld (referencia): https://github.com/alfworld/alfworld
