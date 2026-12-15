# ThakiCloud/Thaki-Paxis-Cost-27B-SFT-v0.1

## Resumen

Thaki-Paxis-Cost-27B-SFT-v0.1 es un adaptador LoRA de rango 32 desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. Corresponde al rol "Cost" dentro de un agente de programación con tool calling cuyo propósito es reparar errores en repositorios de código. El adaptador se ha entrenado mediante supervisión fina (SFT) sobre 278 trayectorias exitosas de corrección de bugs generadas en tareas de mutación sobre bibliotecas Python con licencias permisivas.

El modelo se publica como recurso experimental, no como un especialista terminado: la propia model card indica que no se ha medido si el adaptador realiza mejor el rol Cost que el modelo base ni si un agente que lo utilice resuelve más tareas. Lo único verificado es que la pérdida de validación sobre los turnos del rol baja de 0,296 a 0,256 (un 13,7 %) respecto al modelo base, y que el adaptador se carga correctamente en vLLM y PEFT. Es relevante ahora porque ejemplifica una tendencia de adaptadores LoRA específicos por rol dentro de agentes de código, pero debe tratarse como un punto de partida para iteraciones futuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, alfa 64, dropout 0,05) sobre Qwen/Qwen3.8-27B (arquitectura híbrida con proyecciones Mamba) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.8-27B tiene 27B de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica que el servicio cuantizado NVFP4 no ha sido evaluado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y peft-causal-lm/) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas lineales del modelo base Qwen3.8-27B en precisión BF16, abarcando 496 módulos, incluidas las proyecciones Mamba de la arquitectura híbrida. Se entrenó con rango 32, alfa 64, dropout 0,05, tasa de aprendizaje 1e-4 y 3 épocas, conservando el checkpoint de la época 1 por ser el de menor pérdida de validación (las épocas 2 y 3 fueron peores).

Los datos de entrenamiento consisten en 278 trayectorias exitosas de corrección de bugs generadas por el adaptador harness-hub/Qwen3.8-27B-super-adapter (Apache-2.0) sobre tareas de mutación construidas a partir de bibliotecas Python con licencias MIT, BSD o Apache-2.0. No se emplearon datos propietarios ni de clientes. La pérdida se calcula únicamente sobre los turnos del asistente de la trayectoria exitosa más corta de cada tarea (la selección de trayectoria define el rol Cost); el resto de turnos de la conversación actúa como contexto sin pérdida. La asignación de turnos a roles es basada en reglas, no anotada manualmente. No se aplicó aprendizaje por refuerzo.

## Capacidades

- Generación de texto orientada a la reparación de errores en código Python dentro de un agente de tool calling.
- Soporte de tool calling y function calling, al estar entrenado sobre trayectorias de agente con herramientas.
- Razonamiento multi-paso limitado a la ejecución del rol Cost en trayectorias de corrección de bugs.
- Capacidad multilingüe: no disponible; no se documenta.
- Capacidades especiales: ninguna documentada (sin modo thinking, visión ni audio).
- No se ha medido el rendimiento del rol ni la tasa de resolución de tareas del agente que lo usa.

## Casos de uso

- Reparación automática de bugs en repositorios Python: el adaptador imita la trayectoria exitosa más corta de cada tarea, por lo que puede integrarse en un agente que reciba un fallo de test y ejecute el ciclo de diagnóstico y parche con el menor número de pasos posible.
- Evaluación de adaptadores LoRA por rol en pipelines de agentes: sirve como ejemplo reproducible de cómo separar roles (Cost, diagnóstico, edición) en adaptadores independientes sobre un mismo modelo base.
- Investigación sobre optimización de coste en agentes: aunque no se ha medido el coste real, el entrenamiento con la trayectoria más corta lo convierte en un candidato para experimentos que comparen número de llamadas a herramientas y tokens consumidos.
- Integración en pipelines de CI/CD con vLLM: la model card incluye un script de despliegue en vLLM y un cliente de ejemplo, lo que permite levantar el adaptador como servicio de generación de texto para tareas de corrección de código.
- Generación de datos sintéticos de trayectorias de agente: al estar entrenado sobre trayectorias de un adaptador "super" (harness-hub), puede usarse para estudiar la destilación de trayectorias en adaptadores especializados.
- Pruebas de carga y concurrencia en vLLM: la model card advierte de diferencias en las salidas bajo peticiones concurrentes con LoRA sobre esta arquitectura híbrida, por lo que es útil como caso de prueba para validar el comportamiento de vLLM en producción.
- Prototipado de agentes de código experimentales: como punto de partida para iteraciones posteriores, dado que el autor lo describe explícitamente como versión inicial.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador | Variacion |
|---|---|---|---|
| Pérdida de validación (NLL de turnos del rol) | 0,296 | 0,256 | -13,7 % |
| Media por fila | 0,187 | 0,134 | -28,3 % |

La validación se realizó sobre 18 filas reservadas de 10 tareas; el intervalo de confianza al 95 % de la media por fila del adaptador es [0,091, 0,195], con remuestreo por tarea. La model card advierte que esta métrica mide la capacidad de predecir los turnos Cost de trayectorias conocidas como buenas y no es una puntuación de rendimiento. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la información disponible; tampoco se ha medido si el adaptador resuelve más tareas ni si reduce el coste en llamadas a herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Qwen3.8-27B (27B de parámetros) y de la cuantización empleada. El adaptador LoRA ocupa 1,9 GB en el repositorio.
- GPU recomendadas: no especificadas. El autor indica que la carga en vLLM y PEFT se comprobó en GPU, sin detallar modelo.
- Cabe en GPU de consumo: no disponible; un modelo base de 27B en BF16 no cabe en GPUs de consumo habituales, aunque con cuantización podría requerir menos memoria (no evaluado).
- Opciones de despliegue: vLLM (script serve/serve_vllm.sh incluido) y PEFT con AutoModelForCausalLM (carpeta peft-causal-lm/). La model card advierte de que con el diseño de claves incorrecto vLLM omite el adaptador silenciosamente y se ejecuta el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-Paxis-Cost-27B-SFT-v0.1 | 27B (LoRA rango 32) | No disponible | Pérdida de validación 0,256 (sin benchmark de tareas) | Apache-2.0 | Hugging Face (ThakiCloud) |
| Qwen/Qwen3.8-27B | 27B | No disponible | Pérdida de validación 0,296 en la misma tarea | Apache-2.0 | Hugging Face (Qwen) |
| harness-hub/Qwen3.8-27B-super-adapter | 27B (adaptador LoRA) | No disponible | No disponible | Apache-2.0 | Hugging Face (harness-hub) |

No se dispone de datos suficientes para comparar con otros adaptadores de rol de la misma categoría; la información disponible solo permite contrastar con el modelo base y con el adaptador que generó las trayectorias de entrenamiento.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente sobre trayectorias de reparación de bugs en Python; no se afirma nada sobre otros lenguajes, tareas de largo horizonte, calidad conversacional ni seguridad.
- No se ha medido si el adaptador mejora el rol Cost frente al modelo base ni si un agente que lo utiliza resuelve más tareas.
- No se ha medido nada relacionado con el coste real (número de llamadas a herramientas o tokens consumidos) pese al nombre del rol.
- La validación se apoya en solo 18 filas de 10 tareas, con intervalos solapados con el modelo base.
- El profesor (harness-hub/Qwen3.8-27B-super-adapter) se entrenó sobre conjuntos públicos de tareas de agente, lo que puede introducir sesgos heredados.
- Con LoRA sobre esta arquitectura híbrida en vLLM se han observado salidas bajo peticiones concurrentes distintas a las secuenciales.
- Si se carga con el diseño de claves incorrecto, vLLM omite el adaptador silenciosamente y se ejecuta el modelo base.
- El servicio cuantizado en NVFP4 no ha sido evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se publica como experimental y sin garantías de rendimiento; no debe desplegarse en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Cost-27B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador que generó las trayectorias: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
