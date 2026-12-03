# trymirai/Qwen3.5-9B-Ambient

## Resumen

Qwen3.5-9B-Ambient es un ajuste fino (post-training) del modelo base Qwen/Qwen3.5-9B desarrollado por Mirai Labs (autor trymirai en Hugging Face), especializado en computer-use sobre macOS: operar aplicaciones nativas del Mac en lugar de simular clics sobre la pantalla. El modelo parte de la arquitectura transformer de Qwen3.5-9B y se entrena en dos fases (supervised fine-tuning sobre trazas de uso de macOS generadas con modelos maestros mayores, y reinforcement learning con recompensas por curriculum y por grupo que priorizan la velocidad de completado) dentro de maquinas virtuales macOS en sandbox.

La relevancia practica viene de su empaquetado: los pesos se distribuyen cuantizados (proyecciones del transformer en INT4 asimetrico con escalas bfloat16, grupo 64 y transformadas Hadamard-32; filas key/value de atencion en INT8) para ejecutarse completamente en dispositivo sobre Apple silicon mediante el motor de inferencia propio uzu, con decodificacion especulativa incluida en el repositorio. Segun la model card, resuelve el 55% de un conjunto de evaluacion de 770 tareas de computer-use en macOS, frente al 39% del Qwen3.5-9B base y al 58% de un modelo tres veces mayor (Qwen3.8-27B).

El checkpoint declara 5.199.426.048 parametros reales en safetensors (etiquetado comercialmente como 9B), licencia Apache 2.0 y un tamano de repositorio de 13,0 GB. Es un modelo de nicho: no es un LLM generalista sino un agente de escritorio optimizado para latencia en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B) con encoder de vision; cuantizacion INT4/INT8 y decodificacion especulativa |
| Parametros totales | 5.199.426.048 (dato real en safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Proyecciones del transformer: INT4 asimetrico, grupo 64, escalas bfloat16, Hadamard-32 en ambos ejes. Atencion key/value: INT8. Tablas de vocabulario: 2.496 filas INT8 + 245.824 filas INT4. Encoder de vision: YAQA INT8 simetrico, grupo 64, Hadamard-32, escalas bfloat16. Draft model (speculator): 2-bit MLX, grupo 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-9B e incorpora un encoder de vision (el INT8 de Qwen3.5-9B-Vision-L), necesario para interpretar la pantalla y el estado de las aplicaciones. Sobre esa base, Mirai Labs aplica un post-training en dos etapas: primero supervised fine-tuning sobre trazas de computer-use en macOS generadas con ayuda de modelos maestros mayores; despues reinforcement learning con modelado de recompensa basado en curriculum y en grupo, con enfasis explicito en la velocidad de completado de la tarea. Ambas etapas se ejecutan en maquinas virtuales macOS en sandbox, sobre tareas sembradas a partir de personas usuarias sinteticas cuyos Macs contienen archivos, historial de navegador, calendarios, mensajes y correo realistas.

La innovacion tecnica principal esta en el empaquetado para inferencia local: cuantizacion INT4 asimetrica con transformadas Hadamard-32 (que reduce el error de cuantizacion al rotar los ejes antes de redondear), INT8 para las filas key/value de atencion y para el encoder de vision, y un esquema de vocabulario mixto que mantiene contiguas las filas INT8 para preservar el token de mascara del draft model. El directorio `speculator/` incluye un draft model DFlash de seis capas, un modelo Weaver de una capa para construir el arbol de decodificacion especulativa y una cabeza de confianza aprendida, todo adaptado a las salidas de este agente y entrenado con quantization-aware training contra este checkpoint.

## Capacidades

- Computer-use en macOS: operar aplicaciones nativas mediante las operaciones propias del sistema, no mediante clics simulados sobre la pantalla.
- Comprension visual de la interfaz gracias al encoder de vision INT8 integrado.
- Razonamiento multi-paso orientado a la ejecucion de tareas de escritorio (planificacion, ejecucion de acciones, verificacion).
- Modo thinking activado por defecto en la configuracion recomendada (temperatura 1.0, top-k 20, top-p 0.95).
- Ejecucion completamente offline en dispositivo sobre Apple silicon.
- Generacion de texto (pipeline declarado: text-generation).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible (no se mencionan).

## Casos de uso

- Automatizacion de tareas de escritorio en macOS: el modelo puede gestionar flujos como organizar archivos, actualizar calendarios o procesar correo usando las operaciones nativas del sistema, lo que reduce la fragilidad frente a cambios de interfaz en comparacion con agentes que simulan clics.
- Asistente personal local con privacidad estricta: al ejecutarse completamente en dispositivo y funcionar offline, es adecuado para usuarios que no pueden enviar datos de su Mac a servicios en la nube (entornos legales, sanitarios o corporativos con requisitos de confidencialidad).
- Agente de soporte dentro de una aplicacion de escritorio: integrado en un producto tipo Mirai, puede ejecutar acciones solicitadas en lenguaje natural sobre las apps instaladas, con latencia baja gracias a la decodificacion especulativa en Apple silicon.
- Evaluacion e investigacion en computer-use: sirve como checkpoint de referencia para medir agentes de escritorio en maquinas virtuales macOS en sandbox, con un conjunto publico de 770 tareas descrito en la model card.
- Prototipado de agentes con restricciones de latencia: el sesgo de entrenamiento hacia la velocidad de completado y el speculator incluido lo hacen adecuado para escenarios donde el tiempo hasta la solucion importa (la model card reporta ventaja frente a Qwen3.8-27B hasta unos 11 minutos de presupuesto y frente a GPT-6.1 Sol hasta unos 25 segundos).
- Despliegue en hardware de consumo Apple: permite construir demos y herramientas internas en un Mac con M5 Pro u otros chips Apple silicon sin GPU dedicada, usando el motor uzu.
- Generacion de trazas sinteticas de uso de escritorio: util para aumentar datasets de entrenamiento de agentes, dado que el modelo fue entrenado sobre trazas de personas sinteticas con entornos realistas.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto propio de 770 tareas de computer-use en macOS, ejecutadas en maquinas virtuales en sandbox; el resultado de Ambient es la media de 3 ejecuciones, el resto de una sola):

| Modelo | Tareas resueltas |
|---|---|
| Qwen3.5-9B base | 39% |
| Qwen3.5-9B-Ambient (este checkpoint, cuantizado) | 55% |
| Qwen3.8-27B base | 58% |
| GPT-6.1 Sol | 88% |

En tiempo hasta la solucion medido en un M5 Pro, la model card indica que Qwen3.5-9B-Ambient resuelve mas tareas que Qwen3.8-27B para cualquier presupuesto de hasta unos 11 minutos, y mas que GPT-6.1 Sol para presupuestos de hasta unos 25 segundos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio estimado: el repositorio ocupa 13,0 GB; al estar cuantizado en INT4/INT8, la inferencia requiere del orden de esa cifra de memoria unificada, aunque no se detalla el reparto exacto en la informacion disponible.
- Hardware objetivo: Apple silicon (la model card cita un M5 Pro para las mediciones y macOS 27.0 o superior para el producto Mirai).
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el motor uzu esta disenado para Apple silicon y no se documenta soporte para CUDA.
- Cabe en GPU de consumo: si, en chips Apple silicon de gama alta con memoria unificada suficiente; no se especifica el minimo exacto.
- Opciones de despliegue: motor uzu (https://github.com/trymirai/uzu), con compilacion desde fuente documentada en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo la comparativa de tiempo hasta la solucion por tarea descrita en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas resueltas (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Ambient | 5.199.426.048 (reales) | no disponible | 55% | Apache 2.0 | Hugging Face, motor uzu |
| Qwen3.5-9B (base) | no disponible | no disponible | 39% | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.8-27B (base) | no disponible (tres veces mayor, segun la card) | no disponible | 58% | no disponible | no disponible |
| GPT-6.1 Sol | no disponible | no disponible | 88% | propietaria | servicio comercial |

La comparativa se limita al benchmark propio de Mirai Labs; no hay datos publicos que permitan comparar con otros agentes de computer-use de la misma categoria.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta post-entrenado para computer-use en macOS; su rendimiento como LLM generalista puede haberse degradado respecto al Qwen3.5-9B base y no se documenta.
- Dependencia de plataforma: el motor uzu y el producto Mirai estan orientados a Apple silicon con macOS 27.0 o superior; no se documenta soporte para otras plataformas.
- Riesgo de alucinacion en acciones: como agente que ejecuta operaciones sobre el sistema, un paso erroneo puede modificar archivos, calendarios o correo; la model card indica que el entrenamiento y la evaluacion se realizan en maquinas virtuales en sandbox, lo que sugiere precaucion en produccion.
- Evaluacion limitada: los resultados provienen de un conjunto propio de 770 tareas y de una sola ejecucion para los modelos comparados (tres para Ambient); no hay benchmarks independientes.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; el entrenamiento usa personas usuarias sinteticas, lo que puede introducir sesgos de simulacion.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero el producto Mirai esta en beta cerrada y el enlace de registro aparece marcado como placeholder en la model card.
- Configuracion sensible: la model card advierte que los valores por defecto de `config.json` (thinking on, temperatura 1.0, top-k 20, top-p 0.95) son los usados en evaluacion y para los que se ajusto el speculator; cambiarlos puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Qwen3.5-9B-Ambient
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Encoder de vision de referencia: https://huggingface.co/trymirai/Qwen3.5-9B-Vision-L
- Motor de inferencia uzu: https://github.com/trymirai/uzu
- Documentacion de uzu: https://github.com/trymirai/uzu/blob/main/README.md
- Producto Mirai: https://trymirai.com/
- Assets de la model card: https://assets.trymirai.com/images/logo/ml_small_logo.svg
- Paper de cuantizacion citado (Mirai Quantization): no disponible como enlace en la informacion proporcionada
