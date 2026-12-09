# Percykeith123/gemma4-stage-b-v3-lora-2

## Resumen

`gemma4-stage-b-v3-lora-2` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Percykeith123 sobre el modelo base `google/gemma-4-26B-A4B-it`. No se trata de un modelo completo, sino de un conjunto de pesos diferenciales (delta weights) que deben combinarse en tiempo de inferencia con el modelo base de Google para funcionar. El adaptador está entrenado con la receta de ajuste supervisado (SFT) denominada Halo, según el archivo de configuración `operator_loop/configs/sft-gemma4-stage-b-v3.yaml`, en el marco de la competición Halo, pista `ft-gemma`.

La tarea concreta para la que se ha ajustado el adaptador es la clasificación de acciones de agentes en tres categorías: `allow`, `block` y `escalate`, devolviendo la decisión en formato JSON. Se trata, por tanto, de un componente de política de seguridad o enrutamiento para sistemas de agentes, no de un modelo de propósito general. El checkpoint publicado corresponde al paso 122 de entrenamiento con semilla 0.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, un tamaño de 0.0 GB (lo que sugiere que los pesos pueden no estar realmente subidos o son de tamaño despreciable), y no incluye información sobre licencia, idiomas ni resultados de evaluación. Cualquier uso en producción requeriría validar primero la integridad del repositorio y la disponibilidad efectiva de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE (modelo base Gemma 4) |
| Parametros totales | no disponible (adaptador LoRA con r=8; el modelo base es 26B-A4B) |
| Parametros activos | no disponible para el adaptador; el modelo base es MoE con 4B activos segun su denominacion |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato PEFT) |
| Rango LoRA (r) | 8 |
| Alpha LoRA | 16 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj |
| Checkpoint | paso 122, semilla 0 |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 aplicado exclusivamente a las proyecciones de atención (query, key, value y output) del modelo base `google/gemma-4-26B-A4B-it`. El modelo base, por su denominación, es un transformer con mezcla de expertos (MoE) de aproximadamente 26 mil millones de parámetros totales y unos 4 mil millones activos por token, en su variante instruct. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

El entrenamiento siguió la receta Halo SFT definida en `operator_loop/configs/sft-gemma4-stage-b-v3.yaml`, dentro de la competición Halo (pista `ft-gemma`). La tarea de ajuste es la clasificación de acciones de agente en tres etiquetas (`allow`, `block`, `escalate`) con salida JSON. El autor proporciona un script de evaluación, `verifier_model/eval/score_fresh60.py`, que combina el modelo base y el adaptador mediante `--model-path` y `--lora-path` para generar métricas en `metrics.json`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de acciones de agente en tres categorías: `allow`, `block` y `escalate`.
- Generación de decisiones estructuradas en formato JSON.
- Herencia de las capacidades del modelo base Gemma 4 26B-A4B-it (generación de texto, razonamiento, código), aunque el ajuste LoRA está orientado específicamente a la tarea de clasificación.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; dependería del modelo base.
- Soporte de agentes y razonamiento multi-paso: el adaptador está diseñado para integrarse en bucles de agentes como módulo de decisión, no para razonamiento autónomo.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Política de seguridad en agentes autónomos: el adaptador clasifica cada acción propuesta por un agente como permitida, bloqueada o escalada, integrándose en el bucle de ejecución antes de invocar herramientas externas. Es adecuado porque su salida JSON es directamente parseable por el orquestador.
- Enrutamiento de acciones en pipelines de automatización: en un sistema que ejecuta comandos o llamadas a API, el adaptador actúa como filtro previo que decide si la acción se ejecuta, se rechaza o requiere revisión humana.
- Moderación de operaciones en asistentes de código: antes de aplicar un parche o ejecutar un comando shell generado por un agente, el adaptador evalúa el riesgo y devuelve `block` o `escalate` según corresponda.
- Control de acceso en herramientas internas: el adaptador puede clasificar solicitudes de agentes sobre recursos sensibles y derivar a escalado humano las que superen un umbral de riesgo.
- Evaluación comparativa de políticas de agente: el script `score_fresh60.py` permite medir la precisión del adaptador frente a un conjunto de 60 casos frescos, útil para comparar variantes de la receta Halo.
- Investigación en ajuste LoRA para tareas de clasificación: al ser un adaptador pequeño (r=8) sobre un MoE grande, sirve como caso de estudio de eficiencia de ajuste y de comportamiento de LoRA en modelos con mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona un script de evaluación (`score_fresh60.py`) que genera un archivo `metrics.json`, pero no se incluyen los valores obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; requiere cargar el modelo base `google/gemma-4-26B-A4B-it` completo (26B parámetros totales, 4B activos). En precisión de 16 bits, el modelo base necesitaría del orden de 52 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, se requerirían GPU de clase A100 (80 GB) o H100 para FP16, o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No disponible; con cuantización agresiva del modelo base podría evaluarse, pero no se documenta.
- Opciones de despliegue: PEFT (librería declarada), con integración en transformers; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables para clasificación de acciones de agente sobre Gemma 4, ni se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Tamaño del repositorio de 0.0 GB: los pesos del adaptador podrían no estar efectivamente subidos o ser de tamaño despreciable; conviene verificar la integridad antes de cualquier uso.
- Licencia no especificada: no se puede confirmar el uso comercial; además, la licencia del modelo base Gemma de Google impone sus propias condiciones que deben respetarse.
- Idiomas no especificados: se desconoce el comportamiento multilingüe del adaptador.
- Tarea muy restringida: solo clasifica acciones en tres categorías; no es un modelo de propósito general.
- Riesgo de alucinación: al heredar el modelo base y generar salida JSON, puede producir etiquetas inválidas o formato incorrecto; se requiere validación del esquema en producción.
- Sesgos: no documentados; al ser un ajuste sobre un modelo base propietario de Google, puede heredar sesgos del mismo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su precisión en la tarea de clasificación.
- Dependencia del modelo base: cualquier cambio o retirada de `google/gemma-4-26B-A4B-it` invalida el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Percykeith123/gemma4-stage-b-v3-lora-2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Script de evaluación mencionado (no enlazado en la model card): `verifier_model/eval/score_fresh60.py`
- Configuración de entrenamiento mencionada (no enlazada): `operator_loop/configs/sft-gemma4-stage-b-v3.yaml`
- Resultado de búsqueda web no relacionado con el modelo: https://www.reddit.com/r/Unity3D/comments/1221rm9/whats_the_best_way_to_learn_unity_in_2023/
