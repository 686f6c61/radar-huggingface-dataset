# trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora

## Resumen

`trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora` es un repositorio de adaptadores LoRA (PEFT) orientados a docencia de redes, seguridad defensiva y hacking etico a nivel universitario. El adaptador principal de la carpeta `v2/` se entrena sobre el modelo base `Qwen/Qwen2.5-3B-Instruct` (aproximadamente 3,09 mil millones de parametros) y el repositorio incluye tambien adaptadores para `Qwen/Qwen3-4B-Instruct-2507` (aproximadamente 4,02 mil millones de parametros).

El interes practico del proyecto es que demuestra un flujo completo de ajuste fino de bajo coste: QLoRA en 4 bits sobre una GPU de consumo (NVIDIA Tesla T4 en Kaggle), con datasets propios (`v2_train.jsonl` y `v2_eval.jsonl`) y publicacion de versiones GGUF cuantizadas para ejecucion local. El adaptador V2 alcanza un `eval_loss` de 0,8746 en el mejor checkpoint (epoca 2 de 3), con `max_len=512`, mientras que la variante Qwen3-4B se entrena con `max_len=1024`, `r=16`, `lora_alpha=32`, `lr=1e-4` con decaimiento coseno durante 3 epocas.

Es relevante ahora porque muestra como un particular puede especializar un modelo de 3-4B en un dominio tecnico concreto (seguridad y laboratorios de hacking etico) usando hardware modesto, y distribuir el resultado como adaptadores PEFT y como builds GGUF (`f16`, `Q8_0`, `Q4_K_M`) listos para llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5 / Qwen3) con adaptadores LoRA |
| Parametros totales | No disponible para el adaptador; modelo base Qwen2.5-3B-Instruct: aproximadamente 3,09B; Qwen3-4B-Instruct-2507: aproximadamente 4,02B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con `max_len=512` en V2 (Qwen2.5-3B) y `max_len=1024` en la variante Qwen3-4B; longitud de contexto nativa del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits durante el entrenamiento; builds GGUF publicados en repositorios hermanos: `f16`, `Q8_0`, `Q4_K_M` |
| Idiomas soportados | No disponible (no se declara en la model card) |
| Licencia | No disponible |
| Formato de pesos | PEFT (safetensors) para los adaptadores; GGUF en los repositorios hermanos |

Otros datos del repositorio: tamano aproximado de 0,4 GB, libreria `peft`, 66 descargas, 0 likes, creado el 30 de noviembre de 2026 y actualizado el 16 de diciembre de 2026.

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA de bajo rango sobre modelos Qwen. La carpeta `v2/` corresponde a un ajuste sobre `Qwen/Qwen2.5-3B-Instruct` con `max_len=512` y 3 epocas, siendo la epoca 2 el mejor checkpoint con `eval_loss = 0,8746`. La carpeta `qwen3-4b/` ajusta `Qwen/Qwen3-4B-Instruct-2507` mediante QLoRA en 4 bits con rango `r=16`, `lora_alpha=32`, aplicado a todas las capas de proyeccion lineal, `max_len=1024`, 3 epocas y tasa de aprendizaje `1e-4` con decaimiento coseno, entrenado en una NVIDIA Tesla T4 de Kaggle.

Los ficheros de la raiz del repositorio corresponden a la version V1 anterior del adaptador. El entrenamiento se realizo sobre los ficheros `v2_train.jsonl` y `v2_eval.jsonl`, cuya composicion y numero de tokens no se detalla en la informacion disponible. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal es de caracter metodologico y de accesibilidad: un pipeline QLoRA reproducible en GPU de consumo con publicacion de cuantizaciones GGUF para despliegue local.

## Capacidades

- Generacion de texto y asistencia conversacional en el dominio de redes, seguridad defensiva y hacking etico.
- Soporte de razonamiento multi-turno en el marco de laboratorios docentes (la model card lo enmarca como `classroom-lab`).
- Capacidad de seguir instrucciones heredada del modelo base `Qwen2.5-3B-Instruct` / `Qwen3-4B-Instruct-2507`.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita; el modelo base Qwen2.5-Instruct soporta uso como asistente, pero no se documenta en esta ficha.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles. En el caso de Qwen3-4B, el modelo base puede emplear etiquetas think, pero no se documenta su uso en este adaptador.

## Casos de uso

- Formacion universitaria en ciberseguridad: el adaptador actua como asistente de laboratorio para explicar conceptos de redes, tecnicas defensivas y ejercicios de hacking etico en entornos controlados, aprovechando el ajuste especifico sobre el dataset docente `v2_train.jsonl`.
- Generacion de guias de laboratorio: el modelo puede redactar pasos reproducibles para practicas de pentesting en maquinas virtuales aisladas, con la ventaja de que el ajuste se ha realizado sobre material de tipo `classroom-lab`.
- Explicacion de comandos y herramientas de seguridad: util como apoyo para interpretar salidas de herramientas de reconocimiento y escaneo en un contexto formativo, siempre con revision humana.
- Soporte a estudiantes en resolucion de dudas de redes: el modelo base Qwen2.5-3B-Instruct tiene buena capacidad conversacional, y el LoRA orienta las respuestas hacia terminologia y escenarios de seguridad.
- Despliegue local en aula o laboratorio: los builds GGUF `Q4_K_M` (aproximadamente 1,93 GB para Qwen2.5-3B) permiten ejecutar el asistente en equipos sin GPU dedicada mediante llama.cpp, Ollama o interfaces similares.
- Prototipado de asistentes especializados: sirve como plantilla para que otros desarrolladores repliquen el pipeline QLoRA (r=16, alpha=32, lr=1e-4, 3 epocas) sobre un dominio concreto con hardware de gama media.
- Evaluacion comparativa de adaptadores: el repositorio incluye dos variantes (Qwen2.5-3B V2 y Qwen3-4B) sobre el mismo dataset, lo que permite comparar el efecto del modelo base y de la longitud de entrenamiento (`max_len=512` frente a `1024`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de rendimiento es el `eval_loss = 0,8746` del mejor checkpoint (epoca 2) del adaptador V2 sobre Qwen2.5-3B-Instruct. No se proporcionan metricas como MMLU, HumanEval, GSM8K ni evaluaciones especificas de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Qwen2.5-3B-Instruct en `Q4_K_M` ocupa aproximadamente 1,93 GB y Qwen3-4B-Instruct-2507 en `Q4_K_M` aproximadamente 2,4 GB, segun la model card.
- GPU recomendadas: no se especifican. El entrenamiento del adaptador Qwen3-4B se realizo en una NVIDIA Tesla T4 (16 GB) con QLoRA de 4 bits, lo que indica que el ajuste es viable en GPUs de gama media con al menos 16 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para inferencia en cuantizacion `Q4_K_M` o `Q8_0`; el entrenamiento QLoRA requiere mas VRAM (T4 de 16 GB como referencia).
- Opciones de despliegue: llama.cpp y Ollama mediante los builds GGUF publicados en los repositorios hermanos (`qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF` y `qwen3-4b-ethical-hacking-lab-assistant-GGUF`). vLLM y TGI no se mencionan en la informacion disponible; para usarlos habria que combinar el adaptador PEFT con el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora (V2) | Base: aproximadamente 3,09B + LoRA | `max_len=512` | No disponible | Adaptador PEFT + GGUF en repo hermano |
| trashman136 Qwen3-4B Ethical Hacking Lab Assistant | Base: aproximadamente 4,02B + LoRA | `max_len=1024` | No disponible | Adaptador PEFT + GGUF en repo hermano |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | Aproximadamente 3,09B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | Aproximadamente 4,02B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa se limita a las variantes del mismo autor y a los modelos base, ya que no se dispone de datos de benchmarks ni de otros adaptadores especializados en seguridad con los que contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al tratarse de un ajuste sobre un dataset propio de laboratorio, los sesgos del dataset y del modelo base se heredan sin analisis publicado.
- Riesgo de alucinacion: presente como en cualquier modelo de 3-4B; en un dominio tecnico como seguridad, una respuesta incorrecta puede ser especialmente sensible.
- Limitaciones de contexto: el adaptador V2 se entreno con `max_len=512`, por lo que su comportamiento fuera de esa ventana no esta garantizado; la variante Qwen3-4B amplia a `max_len=1024`.
- Limitaciones de idioma: no se declara el soporte multilingue del adaptador; el dataset de entrenamiento podria estar solo en ingles.
- Restricciones de licencia: la licencia del adaptador no esta declarada en la informacion disponible. Antes de uso comercial es imprescindible verificar la licencia del modelo base Qwen2.5-3B-Instruct y Qwen3-4B-Instruct-2507.
- Caveat de produccion: es un adaptador docente (`classroom-lab`), sin evaluaciones de seguridad, sin benchmarks publicados y con solo 66 descargas y 0 likes; no debe usarse como sistema de seguridad real ni para operaciones ofensivas fuera de entornos autorizados.
- El repositorio mezcla varias versiones (V1 en la raiz, V2 en `v2/`, y adaptadores Qwen3-4B en `qwen3-4b/`), lo que puede generar confusion sobre que ficheros cargar.
- El uso de tecnicas de hacking etico debe limitarse a entornos controlados y con autorizacion expresa; el modelo no incorpora salvaguardas especificas documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora
- GGUF V2 (Qwen2.5-3B): https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF
- GGUF Qwen3-4B: https://huggingface.co/trashman136/qwen3-4b-ethical-hacking-lab-assistant-GGUF
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
