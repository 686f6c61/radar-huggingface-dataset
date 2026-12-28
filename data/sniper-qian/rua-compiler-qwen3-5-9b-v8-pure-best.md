# sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure-best

## Resumen

RUA-Compiler-Qwen3.5-9B-V8-Pure-best es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B orientado a robótica, publicado por el usuario sniper-qian en Hugging Face. El pipeline declarado en el Hub es `robotics` y las etiquetas del repositorio incluyen `robotwin`, `tool-use` y `qwen3_5`, lo que indica que el modelo está especializado en la compilación de llamadas a herramientas (tool-use) dentro de entornos de manipulación robótica simulados, presumiblemente el benchmark RoboTwin.

Se trata de un checkpoint intermedio denominado "Checkpoint 122", correspondiente a la época 2 de un entrenamiento de diez épocas sobre 450 demostraciones internas, con el codificador de visión congelado. Fue seleccionado por tener la menor pérdida de validación a nivel de token (0,44626464) entre los diez checkpoints evaluados, midiendo predicción de la siguiente llamada. El repositorio pesa 18,8 GB y contiene 9.409.813.744 parámetros en formato safetensors, con licencia Apache 2.0.

Su relevancia es acotada: se publica el 27 de diciembre de 2026 con cero descargas y cero likes, sin resultados de éxito en bucle cerrado ni benchmarks publicados. Es un artefacto de investigación más que un modelo listo para producción, útil para quienes trabajan en generación de planes de acción robóticos mediante modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B, con codificador de visión congelado durante el ajuste) |
| Parametros totales | 9.409.813.744 (9,41 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9,41 mil millones de parámetros, y hereda sus componentes de lenguaje y visión. El ajuste se realizó sobre 450 demostraciones internas durante diez épocas, con el codificador de visión congelado y sin modificar, lo que implica que las capacidades visuales provienen del modelo base y el entrenamiento se concentró en el mapeo de observaciones a llamadas de herramienta o acciones robóticas.

El entrenamiento usó precisión BF16 y un tamaño de lote global de 64. La selección del checkpoint se basó en la pérdida de validación a nivel de token, calculada sobre 22.377 tokens supervisados que abarcan 174 decisiones en una demostración completa y 29 prefijos auditados. La métrica de selección mide la predicción de la siguiente llamada, no el éxito en bucle cerrado, que se evalúa por separado y no se reporta en la información disponible. No se documenta el uso de RLHF, DPO ni otras etapas de alineación posteriores al ajuste supervisado.

## Capacidades

- Generacion de texto y razonamiento heredada del modelo base Qwen3.5-9B.
- Prediccion de llamadas a herramientas (tool-use) y compilacion de acciones roboticas a partir de observaciones, que es la tarea principal de ajuste.
- Soporte de agentes y razonamiento de multiples pasos en entornos de manipulacion (por la etiqueta `robotwin` y la metrica de prediccion de la siguiente llamada).
- Capacidades de vision perceptual, procedentes del codificador de vision congelado del modelo base.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en el repositorio).
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Planificacion de acciones en simulacion robotica: el modelo genera la siguiente llamada de herramienta o accion a partir de una observacion visual y un prefijo de decisiones previas, lo que permite integrarlo en un bucle de control para tareas de manipulacion en RoboTwin u otros simuladores compatibles.
- Generacion y compilacion de scripts de control: su orientacion a tool-use lo hace util para traducir instrucciones en lenguaje natural a llamadas de funcion estructuradas que ejecuta un planificador externo.
- Banckmark de investigacion en aprendizaje por imitacion: sirve como referencia intermedia (checkpoint 122) para comparar la evolucion de la perdida de validacion frente al checkpoint final 610.
- Evaluacion de estrategias de congelacion de encoders: al haberse congelado el codificador de vision, el modelo es un caso de estudio para medir el impacto del ajuste solo en el modulo de lenguaje sobre tareas visuales.
- Prototipado de agentes de herramienta en investigacion: la prediccion de la siguiente llamada puede reutilizarse en entornos de agentes que requieran seleccion de herramientas con contexto de decisiones previas.
- Docencia y reproduccion experimental: el repositorio incluye el historial de validacion y las sumas de verificacion, lo que facilita reproducir la comparacion entre checkpoints en un entorno academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la perdida de validacion a nivel de token del checkpoint seleccionado (0,44626464), medida sobre 22.377 tokens supervisados y 174 decisiones, sin comparacion frente a modelos externos ni tasa de exito en bucle cerrado.

| Metrica | Valor | Contexto |
|---|---|---|
| Perdida de validacion (token) | 0,44626464 | 22.377 tokens supervisados, 174 decisiones |
| Tamano de validacion | 1 demostracion completa + 29 prefijos auditados | Metrica de seleccion de checkpoint |
| Exito en bucle cerrado | no disponible | Se evalua por separado, no reportado |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18-19 GB solo para los pesos (18,8 GB de repositorio), mas memoria para el contexto y las activaciones en inferencia; en la practica se recomienda al menos 24 GB para un modelo de 9,4 mil millones de parametros en BF16.
- Cuantizacion a 8 bits: alrededor de 10 GB de VRAM; a 4 bits: alrededor de 6 GB, aunque no se han publicado variantes cuantizadas de estos pesos.
- GPU recomendadas: A100 40 GB, H100, o GPUs de consumo con 24 GB como la RTX 4090 para BF16. En GPUs de 16 GB seria necesario cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16; en tarjetas de 16 GB o menos solo con cuantizacion, no disponible en el repositorio.
- Opciones de despliegue: no disponible de forma especifica; los pesos safetensors son compatibles con vLLM, TGI y transformers, pero no se documenta ninguna.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUA-Compiler-Qwen3.5-9B-V8-Pure-best | 9,41 mil millones | no disponible | Robotica / tool-use | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (modelo base) | ~9 mil millones | no disponible | Lenguaje y vision general | Apache 2.0 | Publico en Hugging Face |
| RUA-Compiler-Qwen3.5-9B-V8-Pure (checkpoint final 610) | 9,41 mil millones | no disponible | Robotica / tool-use | Apache 2.0 | Rama del mismo repositorio |
| Otros modelos roboticos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base Qwen3.5-9B, del que hereda arquitectura y licencia, y con el checkpoint final 610 del mismo proyecto. No se disponen de datos de otros modelos de robotica de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta ningun analisis de sesgos del ajuste.
- Riesgo de alucinacion: no evaluado; al tratarse de un ajuste para prediccion de llamadas de herramienta, puede emitir llamadas plausibles pero incorrectas si la observacion difiere de las distribuciones de entrenamiento.
- Limitaciones de contexto y idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repositorio.
- Evaluacion incompleta: la seleccion del checkpoint se baso en la perdida de prediccion de la siguiente llamada, no en el exito de la tarea en bucle cerrado, que no se reporta. El rendimiento real en robótica no esta validado.
- Datos de entrenamiento reducidos y propietarios: 450 demostraciones internas no verificables, lo que limita la generalizacion fuera de la distribucion de esas demostraciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene verificar las condiciones del modelo base.
- Caveat para produccion: checkpoint intermedio de un ajuste de investigacion, con cero descargas y sin soporte, no recomendado para despliegue en produccion sin evaluacion propia en el dominio objetivo.
- Fecha de publicacion reciente (27 de diciembre de 2026) y actualizacion el mismo dia, lo que sugiere un artefacto en evolucion sin estabilidad garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure-best
- Checkpoint final 610: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure/tree/bcc12ea3ef6c9ab2dc3562da02b85cbaaaa2a660
- Historial de validacion: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure/blob/bcc12ea3ef6c9ab2dc3562da02b85cbaaaa2a660/metrics/validation.csv
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
