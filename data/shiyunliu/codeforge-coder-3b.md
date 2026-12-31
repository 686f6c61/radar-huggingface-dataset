# shiyunliu/CodeForge-Coder-3B

## Resumen

CodeForge-Coder-3B es un adaptador LoRA publicado por el usuario shiyunliu sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct, orientado a la resolucion de problemas de programacion en Python con entrada y salida estandar, tanto de forma autonoma como mediante reparacion de codigo a partir de la retroalimentacion de ejecucion (execution feedback). El adaptador se aplica una sola vez sobre el modelo base de 3B parametros y anade 3.686.400 parametros entrenables distribuidos en 36 capas.

El entrenamiento combina tres fases secuenciales: SFT sobre reparaciones verificadas por ejecucion, GRPO con recompensas de ejecucion y DPO sobre pares de preferencia de primeras respuestas. La relevancia actual radica en que documenta de forma reproducible un pipeline de post-entrenamiento para correccion de codigo, con resultados medidos sobre problemas historicos de CodeContests y Codeforces, y libera tanto el adaptador final como las herramientas de evaluacion (CodeForge-RL).

La licencia es `qwen-research` (marcada como `other`), restringida a investigacion y evaluacion no comercial. El repositorio contiene unicamente los pesos del adaptador (tamano 0.0 GB); los pesos del modelo base no se incluyen y deben obtenerse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) con adaptador LoRA sobre `q_proj` y `v_proj` (r=16, alpha=32) |
| Parametros totales | 3B en el modelo base; el adaptador anade 3.686.400 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors BF16; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `qwen-research` (etiqueta `other`, uso no comercial de investigacion y evaluacion) |
| Formato de pesos | PEFT/LoRA en safetensors; requiere `transformers` 4.57.6 y `peft` 0.18.1 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un transformer decoder-only de 3B parametros. El adaptador ataca las proyecciones `q_proj` y `v_proj` de las 36 capas con rango 16 y alpha 32, sumando 3.686.400 parametros; los 144 tensores fueron verificados contra el checkpoint original. El entrenamiento partio de una piscina de 1.816 problemas de entrenamiento seleccionados de CodeContests (`deepmind/code_contests`).

El pipeline consta de tres etapas: SFT de reparacion con 8.192 reparaciones verificadas por ejecucion (peso de edicion 4, penalizacion de copia 0.02, semilla 17); GRPO de reparacion con 384 estados de error, seis candidatos por estado y recompensas de ejecucion (dos actualizaciones por lote de grupo, lr 5e-6, semilla 17); y DPO de primera respuesta con 2.048 pares de preferencia sobre el mismo problema, extraidos de 501 problemas de entrenamiento (referencia congelada pre-DPO, beta 0.1, lr 4e-5, 128 pasos, semilla de mezclado 43). La motivacion de la fase DPO fue corregir dos fallos detectados: copia de la entrega fallida y perdida de precision en problemas nuevos.

## Capacidades

- Generacion de programas completos de Python 3 que leen de entrada estandar y escriben en salida estandar, usando solo la biblioteca estandar.
- Reparacion de codigo a partir de un problema, una entrega fallida y retroalimentacion de ejecucion (por ejemplo, `wrong_answer` con un ejemplo fallido).
- Razonamiento de un solo paso orientado a la resolucion del problema y a la correccion de errores, sin comentarios en la salida generada.
- Generacion en modo deterministico (greedy, `do_sample=False`) y por muestreo, segun el script de la model card.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles en la metadatos del repositorio.
- Modo de razonamiento explicito, vision o audio: no disponible.

## Casos de uso

- Evaluacion de investigacion en generacion de codigo: el adaptador permite reproducir el pipeline SFT/GRPO/DPO y medir tasas de aprobacion en problemas de CodeContests o Codeforces con las utilidades de CodeForge-RL.
- Reparacion automatica en entornos de desarrollo: integrar el adaptador en un flujo que, tras una ejecucion fallida de los tests, envie el problema, el codigo fallido y el primer ejemplo fallido al modelo para obtener una version corregida.
- Tutoria de programacion: usar el modelo para proponer correcciones acotadas a un ejercicio de entrada/salida estandar, mostrando el codigo corregido sin comentarios adicionales.
- Investigacion sobre aprendizaje por retroalimentacion de ejecucion: emplear los adaptadores intermedios y el adaptador final como referencia comparativa en estudios de GRPO y DPO aplicados a codigo.
- Generacion de candidatos para filtrado posterior: muestrear varias respuestas por problema y filtrarlas ejecutando los tests disponibles, aprovechando la tasa de aprobacion documentada para seleccionar los mejores resultados.
- Prototipado de pipelines de evaluacion automatizada: construir un banco de pruebas que compare primeras respuestas, reparaciones greedy y reparaciones muestreadas sobre un conjunto fijo de problemas con cobertura parcial de tests.

## Benchmarks y rendimiento

Los resultados proceden del informe original de experimentos (anterior a la replica independiente de CodeForge-RL), medidos sobre 254 problemas historicos de CodeContests con tres intentos por problema:

| Checkpoint | Primeras respuestas aprobadas | Aprobadas tras como mucho una reparacion | Reparacion de error fijo (media por tarea) |
|---|---:|---:|---:|
| Qwen base | 106/762 | 109/762 | 2.50% |
| Repair SFT | 110/762 | 124/762 | 6.85% |
| Repair SFT + GRPO | 108/762 | 126/762 | 7.07% |
| Adaptador final | 125/762 | 139/762 | 9.43% |

En un conjunto separado de 109 problemas de Codeforces de 85 concursos, con un intento greedy y ocho muestreados por problema, el adaptador final aprobo 77/981 intentos iniciales y 83/981 tras reparacion, frente a 56 y 65 de SFT + GRPO y 43 y 44 del modelo base. Los intervalos de confianza bootstrap al 95% por concurso incluyen cero para ambas diferencias frente a SFT + GRPO. Otras submuestras pequenas de APPS y TACO mostraron resultados mixtos. No se han publicado datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en BF16 ocupa aproximadamente 6 GB; la model card exige una GPU CUDA con soporte BF16 y carga con `dtype=torch.bfloat16`.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM en BF16; las referencias del autor no citan modelos concretos.
- GPU de consumo: el modelo cabe en tarjetas como RTX 4070 o superiores en BF16; en cuantizaciones de menor precision del modelo base cabria en tarjetas con 4-6 GB, aunque el adaptador LoRA debe combinarse o cargarse sobre el base.
- Opciones de despliegue: la model card aporta un ejemplo con PyTorch, `transformers` 4.57.6 y `peft` 0.18.1. vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeForge-Coder-3B | 3B base + 3,7M adaptador | No disponible | Reparacion de codigo con feedback de ejecucion | `qwen-research` (no comercial) | Adaptador PEFT en HF |
| Qwen2.5-Coder-3B-Instruct | 3B | No disponible | Base instructiva de codigo | Qwen (verificar terminos) | Pesos completos en HF |
| Otros modelos de 3B orientados a codigo (p. ej. series Qwen2.5-Coder) | 3B | No disponible | Generacion de codigo general | Segun variante | HF |

El adaptador parte del propio Qwen2.5-Coder-3B-Instruct y lo especializa en un subconjunto estrecho (Python, entrada/salida estandar, reparacion). La comparativa de rendimiento con alternativas de 3B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-research`: uso exclusivamente no comercial de investigacion y evaluacion; cualquier uso comercial queda restringido.
- Las metricas publicadas proceden de tareas seleccionadas con cobertura parcial de tests, y no se puede excluir solapamiento con datos de preentrenamiento.
- Los intervalos bootstrap al 95% incluyen cero en las comparaciones frente a SFT + GRPO en el conjunto de Codeforces; otras submuestras de APPS y TACO fueron mixtas.
- Rendimiento sensible al idioma: los metadatos indican solo ingles; no hay evidencia de soporte fiable en castellano.
- Riesgo de alucinacion en programas y de copia de entregas fallidas, motivo por el que se anadio la fase DPO; la model card recomienda revisar el codigo generado y ejecutarlo solo en un entorno aislado y desechable.
- No se incluyen pesos del modelo base, enunciados, entregas ni tests; el repositorio tiene tamano 0.0 GB y requiere descargar el base por separado.
- No hay informacion sobre longitud de contexto, cuantizaciones soportadas ni requisitos de despliegue en motores de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiyunliu/CodeForge-Coder-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia: https://huggingface.co/shiyunliu/CodeForge-Coder-3B/blob/main/LICENSE.txt
- CodeRepair-PostTraining: https://github.com/zhujianxunshan/CodeRepair-PostTraining
- Informe de experimentos original: https://github.com/zhujianxunshan/CodeRepair-PostTraining/blob/main/docs/extension.md
- CodeForge-RL: https://github.com/zhujianxunshan/CodeForge-RL
- Dataset: https://huggingface.co/datasets/deepmind/code_contests
