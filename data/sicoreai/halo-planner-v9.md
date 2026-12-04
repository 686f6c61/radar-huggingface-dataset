# SicoreAI/halo-planner-v9

## Resumen

HALO-v9 planner es un modelo de planificación motora para manipulación robótica desarrollado por SicoreAI. Se trata de un diffusion-transformer de 66,7 millones de parámetros que predice los próximos 2 segundos (60 ticks a 30 Hz) de objetivos articulares de brazo y pinza, condicionado por un flujo de tokens de un codificador Qwen3.5-2B congelado, un prompt de texto, un vector de objetivo de tarea de 16 dimensiones y la propiocepción actual del robot.

La arquitectura combina un transformer de difusión con muestreo por rectified flow: el plan se genera mediante 15 pasos de Euler sobre un campo de flujo, partiendo de ruido gaussiano y condicionado por un prefijo de ticks ya comprometidos (el mecanismo de condicionamiento en contexto que el autor denomina HALO). El modelo se distribuye en formato ONNX con la normalización y la integración de los 15 pasos embebidas en el grafo, lo que simplifica su integración en un controlador cliente.

La relevancia de esta versión (v9) frente a la anterior (v8) radica en el cambio de vista de entrada: v8 consumía RGB de muñeca, mientras que v9 consume una cámara egocéntrica fija del espacio de trabajo. El modelo está pensado exclusivamente para investigación en simulación y no ha sido validado en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-transformer con muestreo por rectified flow (15 pasos de Euler) |
| Parametros totales | 66,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de tokens T variable; 64 tokens de imagen por frame más tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado por texto mediante Qwen3.5-2B) |
| Licencia | MIT |
| Formato de pesos | ONNX (`halo_gen_ema.onnx`, ~272 MB) y PyTorch (`halo_gen_ema.pt`, 267 MB) |

## Arquitectura y entrenamiento

El modelo es un diffusion-transformer de 66,7 M de parámetros que genera planes de acción mediante rectified flow. La entrada combina un vector de objetivo de 16 dimensiones (one-hot de habilidad más geometría del objeto en el marco de aparición), propiocepción de 8 dimensiones (7 articulaciones del brazo más comando de pinza), un prefijo de plan de 60x8 con máscara de compromiso, ruido inicial de 60x8 y un flujo de tokens de dimensión 2048 procedente de las últimas capas ocultas de un Qwen3.5-2B congelado. Cada frame aporta 64 tokens de imagen; los tokens de texto preceden a los de imagen. La salida es un plan de 60x8 con objetivos articulares absolutos en unidades crudas a 30 Hz.

El entrenamiento se realizó sobre 5.476 episodios exitosos (4.736 de entrenamiento y 740 de validación) del corpus v9, que cubre seis habilidades, 22 objetos y 15 presets de apariencia (dos reservados para validación). Se entrenaron 12 épocas y se liberan los pesos EMA con decay 0,999, que fueron los evaluados en bucle cerrado. El mejor checkpoint por pérdida de validación offline (época 11, L1 de plan 0,05513) resultó peor en bucle cerrado que el EMA (8:3 en episodios pareados), lo que indica que la pérdida L1 offline no ordena el rendimiento en ejecución. La normalización de acciones y objetivos, así como la integración de los 15 pasos de Euler, están embebidas en el grafo ONNX. Los pesos del codificador Qwen no se incluyen en el repositorio.

## Capacidades

- Generación de planes de manipulación robótica: predice 60 ticks (2 s a 30 Hz) de objetivos articulares de brazo y pinza.
- Condicionamiento multimodal: combina tokens de imagen egocéntrica (224x224) procesados por Qwen3.5-2B, prompt de texto, vector de objetivo de tarea y propiocepción.
- Condicionamiento en contexto (HALO): permite fijar un prefijo de ticks ya comprometidos y completar el resto del plan de forma coherente.
- Muestreo por rectified flow con 15 pasos de Euler, con ruido inicial proporcionado por el llamador.
- Soporte de seis habilidades de manipulación: stack_on, put_in_container, put_on_mat, take_out_container, take_off_mat y unstack_from.
- Integración a 30 Hz mediante ONNX para controladores cliente.
- No soporta tool calling, agentes multi-paso ni capacidades multilingües en el sentido de un LLM conversacional.

## Casos de uso

- Investigación en políticas de manipulación aprendidas: el modelo sirve como generador de planes en entornos simulados para estudiar la viabilidad de planes generados frente a planes expertos, con un control de referencia que ejecuta al 58,1 % y el generador al 56,3 %.
- Integración en un stack de control a 30 Hz: el ONNX con normalización y pasos de Euler embebidos permite conectarlo a un controlador cliente que consuma el plan de 60x8 y lo reenvíe al tracker (`SicoreAI/halo-tracker-v9`).
- Evaluación de técnicas de condicionamiento en contexto: el mecanismo HALO de prefijo comprometido permite experimentar con distintos grados de condicionamiento y medir su impacto en la precisión de colocación terminal.
- Estudio de la brecha entre métricas offline y rendimiento en bucle cerrado: el modelo documenta explícitamente que la pérdida L1 de validación no predice el éxito en ejecución, lo que lo hace útil como caso de estudio metodológico.
- Benchmarking de diffusion-transformers pequeños en robótica: con 66,7 M de parámetros y 272 MB en ONNX, es adecuado para comparar arquitecturas de flow-matching en tareas de manipulación con recursos limitados.
- Desarrollo de pipelines de sustitución de cámara: la migración de vista de muñeca (v8) a vista egocéntrica (v9) sirve como referencia para adaptar contratos de entrada de tokens entre versiones.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre 167 episodios retenidos (escenas de validación con presets de apariencia no vistos en entrenamiento), con el tracker v9:

| Celda | Resultado |
|---|---|
| Generador puro + tracker (checkpoint EMA liberado) | 94/167 (56,3 %) |
| Generador puro + tracker, mejor checkpoint crudo (época 11) | 90/167 (53,9 %) |
| Plan experto grabado + mismo tracker (control) | 97/167 (58,1 %) |
| Generador + primitivas de handover scriptadas (stack mixto) | 167/167 (100 %)* |

*Los episodios de evaluación son intentos de generación exitosos, por lo que la celda mixta reejecuta en gran medida geometría experta grabada; valida el stack, no el rendimiento en tareas no vistas.

Rendimiento por habilidad (celda pura): stack_on 79 %, put_in_container 78 %, put_on_mat 72 %, take_out_container 54 %, take_off_mat 31 %, unstack_from 28 %. Los fallos se concentran en la precisión de colocación terminal y en el timing del handover, no en la infactibilidad del plan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ONNX ocupa ~272 MB y los pesos PyTorch 267 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna.
- El cuello de botella real es el codificador Qwen3.5-2B congelado, cuyos pesos no se incluyen en el repositorio y que debe ejecutarse para producir los tokens de entrada.
- GPU recomendadas: no disponible; por tamaño, una RTX 4090 o superior es suficiente para el generador, y la carga del codificador determina los requisitos reales.
- Cabe en GPU consumer: sí, el generador por sí solo ocupa menos de 1 GB.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; el contrato de ejecución es a 30 Hz con planes de 2 s de horizonte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HALO-v9 planner | 66,7 M | 60 ticks (2 s a 30 Hz) | Cámara egocéntrica + texto + goal + proprio | MIT | Hugging Face (ONNX + PyTorch) |
| HALO-v8 planner (`SicoreAI/halo-planner`) | no disponible | no disponible | RGB de muñeca | no disponible | Hugging Face |
| Otros diffusion policies para manipulación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la única comparación documentada es interna (v8 frente a v9 por cambio de vista de cámara, no intercambiables a nivel de tokens).

## Limitaciones y advertencias

- No validado en hardware real; no ofrece garantías de seguridad.
- La pose de cámara y el pipeline de profundidad deben coincidir exactamente con el contrato de entrenamiento.
- El condicionamiento por tokens es obligatorio para un comportamiento real; tokens a cero solo validan la interfaz.
- Los planes son lookaheads de 2 s y asumen un seguidor (tracker) que consume el contrato de observación de 69 dimensiones más profundidad de muñeca.
- v9 no es intercambiable con v8: los tokens deben provenir de la cámara correspondiente (egocéntrica frente a muñeca).
- Los pesos del codificador Qwen3.5-2B no se incluyen en el repositorio.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí de planes inviables o imprecisos en colocación terminal (peor rendimiento en take_off_mat y unstack_from, 31 % y 28 %).
- Sesgos conocidos: no documentados.
- La licencia MIT cubre los pesos y el código de ejemplo, no los activos de simulación no publicados con los que se entrenó.
- La pérdida L1 offline no ordena el rendimiento en bucle cerrado; no debe usarse como criterio único de selección de checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicoreAI/halo-planner-v9
- Versión anterior (v8): https://huggingface.co/SicoreAI/halo-planner
- Tracker v9: https://huggingface.co/SicoreAI/halo-tracker-v9
