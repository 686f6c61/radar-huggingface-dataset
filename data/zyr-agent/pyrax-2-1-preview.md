# zyr-AGENT/PYRAX-2.1-Preview

## Resumen

PYRAX-2.1-Preview es un ajuste fino (fine-tuning) experimental de Qwen2.5-Coder-1.5B-Instruct desarrollado por zyr-AGENT, orientado especificamente a la deteccion y correccion de bugs en codigo Python. Se trata de la tercera iteracion de la familia PYRAX, construida mediante LoRA apilados sobre el modelo base y sobre la iteracion anterior (PYRAX-1-Preview), con 1000 pasos adicionales de entrenamiento y unos 16000 ejemplos.

El modelo resuelve un problema concreto: mejorar la capacidad de un modelo pequeno (1.5B parametros) para localizar y reparar errores en funciones Python a partir de la funcion defectuosa y sus tests. Es relevante porque demuestra que ajustes finos bien dirigidos con datos sinteticos de inyeccion de bugs y commits reales pueden mejorar tareas especificas en modelos de menos de 2B parametros, aptos para entornos con recursos limitados.

La ficha se basa exclusivamente en la informacion publicada en la model card; el modelo es una preview no lista para produccion y no cuenta con descargas ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste fino con LoRA fusionado sobre Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | No disponible (modelo base de 1.5B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16; cuantizaciones GGUF/AWQ no mencionadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16 fusionado en la raiz del repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct (licencia Apache-2.0) y aplica una cadena de ajustes: primero se incorpora el LoRA de PYRAX-1-Preview, despues se entrena PYRAX-2-Preview durante 500 pasos y, finalmente, se entrena un nuevo LoRA (r=16, alpha=32) sobre el resultado y se fusiona en los pesos. El entrenamiento de esta ronda consta de 1000 pasos con batch efectivo de 16, aproximadamente 16000 ejemplos y un schedule de learning rate coseno con LR 0.0001.

Los datos de entrenamiento combinan pares de correccion de bugs generados a partir de soluciones de nvidia/OpenCodeInstruct (se inyecta un bug pequeno y se conserva solo si el original pasa los tests y la copia defectuosa falla), commits reales de correccion de bugs de bigcode/commitpackft (Python), y datos de replay de bigcode/self-oss-instruct-sc2-exec-filter-50k y OpenCodeInstruct, ademas de creeperdatasets/python_debugging. La mezcla reportada es: 5456 pares de bug inyectado, 3975 de self-oss-instruct, 3000 commits de correccion, 3987 de OpenCodeInstruct y 68 de python_debugging. Se eliminaron las filas que mencionaban nombres de funciones de HumanEval o MBPP. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y codigo Python, con foco en deteccion y correccion de bugs.
- Reparacion de funciones defectuosas a partir de la funcion con bug y sus tests (tarea HumanEvalFix).
- Generacion de codigo Python a partir de descripcion (HumanEval, MBPP).
- Conversacion en formato instruct (el modelo base es Instruct; la model card incluye el tag conversational).
- Capacidad multilingue: no disponible (idiomas no declarados).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Correccion automatica de bugs en pipelines de CI: el modelo recibe la funcion Python defectuosa y sus tests y devuelve una version corregida; su entrenamiento especifico en HumanEvalFix lo hace adecuado para un paso de auto-reparacion en integracion continua.
- Asistente de depuracion en el IDE: integrado como modelo local, sugiere parches para funciones que fallan en tiempo de ejecucion a partir del codigo y los tests existentes.
- Generacion de tests y codigo de relleno: con buen rendimiento en MBPP (61.87%), puede generar funciones Python sencillas a partir de descripciones, util para prototipado rapido.
- Educacion y formacion en programacion: al mostrar correcciones de bugs con contexto de tests, sirve como herramienta didactica para explicar errores comunes en Python.
- Despliegue en entornos con recursos limitados: al derivar de un modelo de 1.5B, es viable en GPU de consumo o incluso CPU con cuantizacion, para tareas de codigo acotadas.
- Evaluacion comparativa de tecnicas de fine-tuning: su cadena documentada de LoRA apilados y sus scripts de entrenamiento y evaluacion en `code/` lo convierten en una referencia reproducible para investigar ajustes finos en modelos pequenos.
- Clasificacion y triaje de commits: los datos de commitpackft sugieren utilidad para identificar commits que corrigen bugs, aunque esta capacidad no esta evaluada explicitamente en la model card.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, pass@1, una muestra por problema y el mismo harness y prompt de sistema para todos los modelos. Son ejecuciones propias del autor, no cifras oficiales de leaderboard.

| Test | PYRAX-1-Preview | PYRAX-2-Preview | PYRAX-2.1-Preview |
|---|---|---|---|
| HumanEvalFix (correccion de bugs) | 29.88% (49/164) | 40.85% (67/164) | 45.12% (74/164) |
| HumanEval | 65.24% (107/164) | 64.02% (105/164) | 62.80% (103/164) |
| MBPP | 59.53% (153/257) | 61.87% (159/257) | 61.87% (159/257) |

HumanEvalFix usa el split Python de bigcode/humanevalpack (164 funciones con un bug cada una). HumanEval cubre los 164 problemas completos y MBPP el split sanitized de tests (257 problemas). Las puntuaciones de correccion de bugs de los tres modelos provienen de una misma ejecucion con los mismos ajustes; las de HumanEval y MBPP de PYRAX-1-Preview y PYRAX-2-Preview provienen de una ronda anterior con el mismo harness. No hay datos de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 3.1 GB con pesos fp16; para un modelo base de 1.5B, la inferencia en fp16 requiere aproximadamente 3-4 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: no confirmado por el autor; por tamano del modelo base es plausible en GPUs de consumo, pero no hay datos publicados.
- Opciones de despliegue: transformers y text-generation-inference (tags del repo); endpoints_compatible. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PYRAX-2.1-Preview | Base 1.5B (no verificado) | No disponible | HumanEvalFix 45.12%, HumanEval 62.80%, MBPP 61.87% (ejecucion propia) | Apache-2.0 | Hugging Face (0 descargas, preview) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |
| PYRAX-2-Preview | Base 1.5B | No disponible | HumanEvalFix 40.85%, HumanEval 64.02%, MBPP 61.87% | Apache-2.0 | Hugging Face (iteracion previa) |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una preview experimental y el propio autor indica que no esta lista para produccion.
- El rendimiento en HumanEval disminuye en cada iteracion (65.24% en PYRAX-1, 62.80% en PYRAX-2.1), lo que sugiere un posible olvido catastrofico hacia la generacion general de codigo al especializarse en correccion de bugs.
- Las puntuaciones son ejecuciones propias del autor con un harness no verificado externamente y una unica muestra por problema; la varianza puede ser alta en conjuntos de 164-257 problemas.
- No hay validacion independiente ni descargas registradas; el modelo no ha sido contrastado por la comunidad.
- Riesgo de alucinacion en la generacion de parches: no se reportan tasas de parches incorrectos que pasen tests parciales.
- Idiomas soportados no declarados; el enfoque en Python y en datos en ingles limita su uso fuera de ese ambito.
- Restricciones de atribucion: los datos de entrenamiento incluyen OpenCodeInstruct (CC BY 4.0, requiere atribucion) y self-oss-instruct-sc2-exec-filter-50k (ODC-BY); la licencia Apache-2.0 del modelo no elimina esas obligaciones de atribucion al reutilizar los datos.
- La cadena de LoRA apilados y los scripts no han sido auditados de forma independiente; reproducibilidad no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyr-AGENT/PYRAX-2.1-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Iteracion previa: https://huggingface.co/zyr-AGENT/PYRAX-1-Preview
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset bigcode/commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset creeperdatasets/python_debugging: https://huggingface.co/datasets/creeperdatasets/python_debugging
