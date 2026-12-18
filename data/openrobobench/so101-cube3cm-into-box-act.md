# openrobobench/so101-cube3cm-into-box-act

## Resumen
`so101-cube3cm-into-box-act` es una política robótica baseline publicada por OpenRoboBench para la misión pública `so101_sim.cube3cm_into_box` (misión M002) del banco de pruebas OpenRoboBench. Se trata de un modelo de imitación entrenado con LeRobot ACT (Action Chunking with Transformers) sobre el entorno simulado SO-101, que recibe imágenes de cámara (frontal y de muñeca) junto con las 6 posiciones articulares del robot y produce 6 objetivos articulares como salida.

No es un modelo de lenguaje ni un modelo fundacional: es una política de control robótico de ~51,7 millones de parámetros, con backbone visual ResNet-18 y predicción de chunks de 100 acciones. Su relevancia es práctica: sirve como referencia oficial para validar que el servidor de políticas, la conexión con la plataforma y el pipeline de evaluación funcionan antes de sustituirlo por una política propia. El entrenamiento se realizó con 50 demostraciones (11.080 fotogramas a 30 fps) durante 20.000 pasos con batch 16 y AdamW a learning rate 1e-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeRobot ACT (Action Chunking with Transformers) con backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por fotograma, chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (config.json, model.safetensors, pre/postprocesadores) |

## Arquitectura y entrenamiento
La política sigue la arquitectura ACT de LeRobot: un codificador visual ResNet-18 (inicializado desde pesos ImageNet de torchvision, BSD-3-Clause) procesa las imágenes de cámara frontal y de muñeca, que se combinan con las 6 posiciones articulares del robot SO-101. El transformer predice un chunk de 100 acciones (6 objetivos articulares por paso), técnica que reduce el error de acumulación en tareas de manipulación de precisión. Los pesos del backbone visual entrenado están embebidos en `model.safetensors`, de modo que `pretrained_backbone_weights` está vacío y no se descarga nada adicional al cargar.

El entrenamiento se realizó sobre el dataset `openrobobench/so101-cube3cm-into-box`, compuesto por 50 demostraciones de la misión registradas en simulación (11.080 fotogramas a 30 fps). Se ejecutaron 20.000 pasos con batch 16 y optimizador AdamW con learning rate 1e-05. No se menciona RLHF, DPO ni ajuste por refuerzo: es un modelo de imitación supervisada puro. El modelo se carga con LeRobot v0.7.0 mediante `lerobot-policy-server --model.repo_or_path=<carpeta>`.

## Capacidades
- Control robótico por imitación para la tarea de introducir un cubo de 3 cm en una caja dentro del entorno simulado SO-101.
- Entrada multimodal: imágenes de cámara frontal y de muñeca más 6 posiciones articulares.
- Salida de 6 objetivos articulares por paso, en chunks de 100 acciones.
- Ejecución como servidor de políticas LeRobot (`lerobot-policy-server`).
- Integración con la plataforma OpenRoboBench para evaluación de prácticas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües: es una política específica de una única misión.

## Casos de uso
- Validación de infraestructura de evaluación: usar esta política como referencia para comprobar que el servidor de políticas, la conexión con OpenRoboBench y el pipeline de evaluación de prácticas funcionan correctamente antes de desplegar un modelo propio.
- Punto de partida para fine-tuning: servir como inicialización para entrenar políticas propias en la misión M002 o en misiones similares del banco, aprovechando el backbone visual ya entrenado.
- Benchmark de comparación: emplear sus resultados como línea base frente a la que medir mejoras de nuevas políticas en la misma tarea.
- Reproducción de experimentos: replicar el entrenamiento (50 demos, 20.000 pasos, batch 16, lr 1e-05) para verificar reproducibilidad del pipeline LeRobot ACT.
- Pruebas de integración de LeRobot v0.7.0: verificar la carga de configuraciones, preprocesadores y postprocesadores (normalizadores/desnormalizadores) en un entorno de desarrollo.
- Docencia y formación en robótica: demostrar el flujo completo de una política de imitación con ACT, desde el dataset hasta el servidor de inferencia, en un caso de manipulación de precisión.
- Evaluación de latencia y throughput del servidor de políticas: medir el rendimiento de `lerobot-policy-server` con un modelo de tamaño conocido (~51,7 M de parámetros) antes de escalar a políticas mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que es un baseline de referencia y no un modelo optimizado para ganar; no incluye métricas de éxito de la misión ni comparativas numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en precisión completa (FP32) el peso ronda los ~207 MB, y el repositorio completo ocupa 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos ~1-2 GB de VRAM libre es suficiente (RTX 3060, RTX 4090, A100, H100, etc.).
- Cabe en GPU consumer: sí, con margen amplio, dado el reducido tamaño del modelo.
- Opciones de despliegue: `lerobot-policy-server` de LeRobot v0.7.0 (comando indicado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, otras políticas de imitación de la familia LeRobot (p. ej. Diffusion Policy o variantes de ACT) comparten el mismo pipeline de carga y despliegue, pero no se dispone de cifras de parámetros, contexto ni rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias
- Modelo específico de una única misión (`so101_sim.cube3cm_into_box`); no generaliza a otras tareas sin reentrenamiento.
- Baseline de referencia: la model card advierte que no está ajustado para ganar y que debe sustituirse por una política propia tras validar la infraestructura.
- Entrenado únicamente en simulación con 50 demostraciones; el rendimiento en el mundo real (sim-to-real) no está garantizado ni documentado.
- Riesgo de sobreajuste a las condiciones de la simulación (iluminación, texturas, posiciones iniciales) no cuantificado.
- Sin métricas de éxito publicadas: no es posible evaluar su rendimiento absoluto a partir de la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria ("OpenRoboBench baseline (so101_m002_act)"). LeRobot (Apache-2.0) no está incluido en el repositorio; el backbone ResNet-18 original es BSD-3-Clause.
- No dispone de cuantizaciones publicadas ni de soporte multilingüe (no aplica).
- Dependencia de LeRobot v0.7.0 para la carga; versiones distintas pueden requerir ajustes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/openrobobench/so101-cube3cm-into-box-act
- Plataforma OpenRoboBench: https://openrobobench.org
- Página de envío: https://openrobobench.org/submit
- Guía paso a paso: https://openrobobench.org/guide
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset asociado: openrobobench/so101-cube3cm-into-box (referenciado en la model card; sin URL directa proporcionada)
