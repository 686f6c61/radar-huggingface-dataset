# Riasok/pi05-robot-checkpoints-20260912

## Resumen

El repositorio `Riasok/pi05-robot-checkpoints-20260912` es un archivo de investigación publicado en Hugging Face que contiene múltiples familias de checkpoints del modelo pi0.5, un modelo visión-lenguaje-acción (VLA) orientado a control robótico. Lo mantiene el usuario Riasok y se apoya en el framework RLinf/OpenPI para el entrenamiento con aprendizaje por refuerzo (PPO) sobre tareas de manipulación del benchmark LIBERO. No es un modelo listo para usar en producción, sino un conjunto de pesos intermedios y estados de entrenamiento distribuido destinados a reproducir experimentos.

El contenido principal son dos ejecuciones de PPO sobre LIBERO-Goal y LIBERO-Spatial, con 15 checkpoints cada una (pasos 10 a 150, en incrementos de 10), más familias separadas de ablaciones (LoRA, AdaRMS, Spatial 7/3, etc.). Cada checkpoint incluye `actor/model_state_dict/full_weights.pt` y un estado de entrenamiento distribuido (`actor/dcp_checkpoint`), lo que permite reanudar el entrenamiento, pero no constituye una exportación autónoma tipo Transformers o LeRobot.

Su relevancia es acotada: sirve como material de referencia para investigadores que trabajen en RL aplicado a políticas VLA y quieran comparar dinámicas de entrenamiento PPO frente a BC (behavior cloning). El tamaño del repositorio (2,3 TB) y la dependencia de código, configuración y estadísticas de normalización específicas de RLinf/OpenPI lo hacen inadecuado para inferencia directa sin ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (modelo visión-lenguaje-acción, VLM con experto de acciones); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `full_weights.pt`, sin GGUF ni safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | other (`upstream-licenses-apply`), enlace a https://github.com/RLinf/RLinf |
| Formato de pesos | PyTorch (`.pt`) y checkpoint distribuido (`dcp_checkpoint`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es pi0.5, una política VLA que combina un modelo visión-lenguaje con un experto de acciones para generar comandos motores. En estas ejecuciones, el VLM permanece congelado y solo se entrena el experto de acciones mediante PPO estándar, con cinco pasos de denoising por inferencia. Las dos ejecuciones principales corresponden a LIBERO-Goal y LIBERO-Spatial, con checkpoints guardados cada 10 pasos hasta 150.

El entrenamiento se realiza con RLinf/OpenPI y produce tanto pesos completos como estado distribuido del optimizador para reanudar. El autor advierte que los nombres de checkpoint reflejan iteraciones locales y que los conteos de iteración de BC no son necesariamente equivalentes en pasos de optimizador a los de PPO. Además de las ejecuciones principales, el archivo incluye familias de ablación (LoRA con estado completo del modelo, AdaRMS solo, AdaRMS congelado y Spatial 7/3), y excluye deliberadamente PPO+CSD. No se detallan el número de tokens, la composición del dataset ni si hubo RLHF/DPO más allá del propio PPO.

## Capacidades

- Control robótico de manipulación en entornos LIBERO (Goal y Spatial), generando acciones a partir de observaciones visuales e instrucciones.
- Entrenamiento por refuerzo con PPO sobre un experto de acciones con VLM congelado.
- Reanudación de entrenamiento mediante estado distribuido del optimizador (sujeto al runner utilizado).
- Variantes con LoRA (incluyendo el estado completo del modelo, no solo adaptadores).
- Variantes con AdaRMS (solo y congelado) para experimentación arquitectónica.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en RL para políticas VLA: usar los checkpoints de LIBERO-Goal y LIBERO-Spatial para estudiar la evolución del rendimiento de PPO a lo largo de 150 pasos y comparar con líneas base de BC.
- Reproducción de experimentos: cargar pesos y estado distribuido con RLinf/OpenPI para reanudar ejecuciones y validar resultados publicados.
- Ablaciones arquitectónicas: comparar las familias LoRA, AdaRMS y Spatial 7/3 frente a las ejecuciones principales para aislar el efecto de cada componente.
- Análisis de dinámica de entrenamiento: inspeccionar checkpoints intermedios para estudiar estabilidad, olvido catastrófico o deriva de política en tareas de manipulación.
- Desarrollo de pipelines de evaluación en robótica simulada: integrar los pesos en un entorno LIBERO para medir tasas de éxito por tarea.
- Estudio de eficiencia de ajuste fino: evaluar el coste y el rendimiento de LoRA frente a ajuste completo del experto de acciones en este dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,3 TB en total, pero el tamaño por checkpoint no se detalla.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento PPO distribuido sugiere GPUs de datacenter (A100/H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: requiere el código RLinf/OpenPI, configuración, activos base y estadísticas de normalización; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robot-checkpoints-20260912 | no disponible | no disponible | no disponible | other (upstream) | Hugging Face, pesos PyTorch |
| OpenVLA | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| RT-2 | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de benchmarks ni de especificaciones de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere RLinf/OpenPI, configuración, activos base y estadísticas de normalización para cargarse.
- No es una exportación Transformers ni LeRobot; los checkpoints LoRA incluyen el estado completo, no solo adaptadores.
- La reanudación no garantiza replicación exacta de entorno ni de RNG.
- Los nombres de checkpoint reflejan iteraciones locales; los conteos de BC no son equivalentes en pasos de optimizador a los de PPO.
- Licencia `other` con licencias upstream aplicables; es necesario revisar los términos de RLinf y de los componentes base antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no evaluado ni documentado para este archivo.
- Idiomas y cobertura lingüística: no disponibles.
- Orientado a investigación en simulación (LIBERO); no se documenta validación en robots reales.
- El repositorio es muy grande (2,3 TB), lo que complica su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Riasok/pi05-robot-checkpoints-20260912
- Repositorio RLinf (licencia upstream): https://github.com/RLinf/RLinf
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
