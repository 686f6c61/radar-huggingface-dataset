# NeuropathyD/arx-openwam

## Resumen

OpenWAM-α fine-tuned on ARX X5 es un checkpoint de ajuste fino del modelo fundacional OpenWAM-α, un world-action model orientado a robótica. Lo publica el usuario NeuropathyD en Hugging Face y deriva del modelo base OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model. El modelo está especializado en dos tareas bimanuales ejecutadas sobre el brazo robótico ARX X5, y su propósito es generar acciones motoras (poses absolutas del efector final) a partir de tres cámaras de entrada.

El interés de esta ficha es acotado: no se trata de un modelo de lenguaje general, sino de un checkpoint de despliegue para control robótico. El repositorio contiene un único checkpoint safetensors de 24,8 GB, la configuración de despliegue, estadísticas de normalización y dos scripts de adaptación (`arx_adapter.py` y `arx_policy.py`) que convierten entre la representación EEF14 del robot ARX y la representación EEF20/rot6d nativa de OpenWAM.

La relevancia es práctica para quien quiera reproducir o evaluar el pipeline de OpenWAM sobre hardware ARX X5. El autor advierte que el preflight de inferencia (checkpoint a acción con tres cámaras) se superó, pero que el éxito en bucle cerrado no se ha evaluado. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | world-action model (OpenWAM-α); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo checkpoint safetensors publicado) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`checkpoint_step_63300.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del fundacional OpenWAM-α, descrito por el autor como world-action model. La información disponible no detalla la arquitectura interna (tipo de transformer, atención, componentes de mundo latente, etc.); para ello remite al paper arXiv:2609.07398 y al repositorio upstream de OpenWAM.

El entrenamiento se realizó durante cinco épocas sobre una mezcla de dos tareas bimanuales con el robot ARX X5: 66.074 frames de la tarea 1 y 38.518 frames de la tarea 2, muestreados en proporción al número de frames. Las entradas son tres cámaras (`head`, `hand_left`, `hand_right`). Las acciones son poses absolutas del efector final, primero el brazo izquierdo, representadas como xyz, rotación Euler extrínseca xyz y pinza calibrada por brazo. El adaptador convierte EEF14 a EEF20 concatenando rot6d por columnas y coloca los brazos en los slots nativos de 80 dimensiones `0:10` y `34:44`. El checkpoint final corresponde al microstep 63.300. No se incluyen estados de optimizador ni datasets de entrenamiento.

## Capacidades

- Generación de acciones robóticas bimanuales en forma de poses absolutas del efector final (xyz + Euler xyz + pinza calibrada).
- Percepción multimodal a partir de tres cámaras simultáneas (cabeza y dos manos).
- Control de dos tareas específicas de manipulación sobre ARX X5, para las que fue ajustado.
- Conversión de representación mediante adaptador EEF14 ↔ EEF20/rot6d incluido en el repositorio.
- No se documentan capacidades de lenguaje, tool calling, agentes, matemáticas, visión general ni audio.

## Casos de uso

- Reproducción de investigación en world-action models: cargar el checkpoint con el código OpenWAM en el commit indicado y el adaptador ARX para replicar el preflight de inferencia con tres cámaras.
- Evaluación de transferencia sim-to-real en ARX X5: usar el checkpoint como punto de partida para medir éxito en bucle cerrado en las dos tareas entrenadas, que es justo lo que el autor deja pendiente.
- Base para ajuste fino adicional: al ser un checkpoint de 5 épocas sobre datos ARX, sirve como inicialización para nuevas tareas bimanuales con el mismo robot y misma convención de acciones.
- Integración en pipelines de robótica con ROS u orquestadores propios: el script `arx_policy.py` encapsula la política y el adaptador, lo que facilita conectarlo a un bucle de control que entregue imágenes de las tres cámaras y reciba poses EEF14.
- Validación de contratos de datos y normalización: las estadísticas `normalization_stats.npy` son específicas de esta conversión ARX, por lo que el repositorio sirve para verificar pipelines de preprocesado antes de entrenar modelos propios.
- Docencia y demostraciones de robótica bimanual: el tamaño del repo (24,8 GB) y la licencia Apache-2.0 permiten desplegarlo en laboratorios con una GPU de gama alta para demostrar control por imitación con múltiples cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el preflight checkpoint-a-acción con tres cámaras se superó, pero que el éxito en bucle cerrado no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint safetensors ocupa 24,8 GB, por lo que en FP16 se necesita al menos esa cifra más overhead, y en FP32 el doble. No se publican cuantizaciones alternativas.
- GPU recomendadas: no disponibles en la información; por tamaño del checkpoint, una A100 40/80 GB o H100 son opciones razonables, pero es una estimación, no un dato del autor.
- ¿Cabe en GPU de consumo? No confirmado. Una RTX 4090 de 24 GB queda justo en el límite del tamaño del fichero y probablemente no sea suficiente sin cuantización, que no se ofrece.
- Opciones de despliegue: código OpenWAM en el commit `74457862cd39f4f0147e99eced627931a5617ed1`, con `arx_adapter.py` y `arx_policy.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuropathyD/arx-openwam (este) | no disponible | no disponible | control bimanual ARX X5, 2 tareas | Apache-2.0 | Hugging Face, 10 descargas |
| OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model | no disponible | no disponible | world-action model fundacional | Apache-2.0 (según model card) | Hugging Face |
| Otros world-action models | no disponible | no disponible | robótica general | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El éxito en bucle cerrado no se ha evaluado; solo se confirma un preflight de inferencia. No debe asumirse que el modelo completa las tareas en producción.
- El ajuste cubre únicamente dos tareas concretas sobre ARX X5; no es un modelo general de robótica ni de lenguaje.
- Las estadísticas de normalización son específicas de la conversión ARX; sustituirlas por las de otro modelo o dataset invalida las acciones generadas.
- No se incluyen estados de optimizador ni datasets, lo que limita la reproducibilidad completa del entrenamiento.
- El repositorio tiene 10 descargas y 0 likes, sin validación externa conocida; trátese como material de investigación.
- Riesgo de alucinación y sesgos: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones incorrectas o inseguras en el robot; se recomienda validación en simulación y límites de seguridad físicos.
- Licencia Apache-2.0 heredada del modelo base; conviene verificar la model card upstream por si hubiera condiciones adicionales.
- Idiomas y contexto: no disponibles, y en la práctica irrelevantes para este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/NeuropathyD/arx-openwam
- Modelo base: https://huggingface.co/OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model
- Repositorio OpenWAM: https://github.com/OpenWAM-Official/OpenWAM
- Paper: https://arxiv.org/abs/2609.07398
