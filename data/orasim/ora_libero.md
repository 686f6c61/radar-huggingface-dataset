# OraSim/ora_libero

## Resumen
OraSim/ora_libero es un checkpoint de politica vision-language-action (VLA) para robótica, desarrollado por OraSim a partir del modelo Ora de Amazon FAR (9B parámetros, construido sobre Qwen3.5-9B). Está especializado en el benchmark LIBERO, un conjunto de tareas de manipulación robótica de sobremesa con cámaras 256x256 y acciones de efector final de 7 dimensiones.

El modelo se distribuye como checkpoint estándar de LeRobot con arquitectura `ora`: pesos en safetensors, configuración, procesadores y tokenizador. Su relevancia radica en el resultado declarado en LIBERO (96,5 % de media en los cuatro suites) y su disponibilidad como base preentrenada afinada para escenarios robóticos concretos, con licencia Apache-2.0.

Se trata de una política de inferencia para control robótico, no de un LLM conversacional: consume observaciones (dos cámaras y estado 8-D) y produce chunks de 10 acciones de 7-D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de la familia Ora, construida sobre Qwen3.5-9B; checkpoint LeRobot `ora` |
| Parametros totales | 9.466.647.836 (~9,47B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de acción robótica; hereda el tokenizador de Qwen3.5) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio de 19,0 GB) |

## Arquitectura y entrenamiento
Ora es un modelo VLA de 9B parámetros construido sobre Qwen3.5-9B y entrenado por Amazon FAR. La política utiliza un códec de acciones OraSim/ora_libero_codec (tipo `ora_fsq`, entrenado sobre acciones de LIBERO) que codifica 10 acciones en 10 tokens. La entrada son las dos cámaras de LIBERO (`observation.images.image` y `observation.images.image2`) y un estado 8-D; la salida es una acción 7-D (delta de efector final y pinza), con chunks de 10 acciones.

El fine-tuning se realizó sobre el dataset `lerobot/libero` (cuatro suites, 1.693 demostraciones), con todos los parámetros ajustados. El entrenamiento empleó una conversación por paso (`n_history_steps: 1`), aumento de imágenes de openpi, batch global de 448 en 7 GPUs de 80 GB con FSDP2, 6.000 pasos y learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6. Los pesos de los pasos 5.000, 5.500 y 6.000 se promediaron. La evaluación declarada utiliza muestreo de 8 chunks de acción a temperatura 1,0 y ejecución de la primera acción.

## Capacidades
- Control robótico de manipulación: genera trayectorias de efector final y apertura de pinza desde observaciones visuales, estado 8-D y contexto de la tarea.
- Procesamiento de dos cámaras RGB de 256x256 y estado propioceptivo 8-D.
- Generación de chunks de 10 acciones de 7-D por paso de inferencia.
- Integración con LeRobot mediante `OraPolicy.from_pretrained("OraSim/ora_libero")`.
- Soporte de tool calling y agentes: no disponible; es una política robótica, no un asistente general.
- Capacidades multilingües: no disponible.
- Capacidad especial: codificación discreta de acciones mediante códec FSQ (`ora_fsq`).

## Casos de uso
- Evaluación de I+D en LIBERO: usar el checkpoint para reproducir resultados declarados de los cuatro suites (Spatial, Object, Goal, LIBERO-10) con 50 episodios por tarea.
- Benchmarking de políticas VLA: comparar inferencia con distintos esquemas de muestreo (8 muestras, temperatura 1,0) frente a otros modelos para medir robustez.
- Prototipado de control con cámaras de bajo coste: el modelo asume dos entradas visuales de 256x256, compatibles con configuraciones de captura sencillas.
- Investigación en codificación de acciones: el códec `ora_fsq` (10 acciones en 10 tokens) sirve como base para experimentar con discretización de acciones.
- Fine-tuning adicional: al ser Apache-2.0 y safetensors, se puede adaptar a nuevas tareas de manipulación con el flujo de LeRobot/OraSim.
- Integración en pipelines de evaluación reproducibles: los evaluadores de OraSim permiten lanzar campañas masivas (2.000 episodios o LIBERO-Plus con 10.030 episodios) desde CLI.
- Uso en simulación para generación de datos: como política base para extraer rollouts y construir datasets de imitación.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LIBERO Spatial | 97,6 % |
| LIBERO Object | 99,6 % |
| LIBERO Goal | 96,4 % |
| LIBERO-10 | 92,4 % |
| Media LIBERO | 96,5 % |
| LIBERO-MAX (8.000 casos) | Base 69,0 / Dynamic 52,9 |
| LIBERO-MAX Lite (800 casos) | Base 68,6 / Dynamic 52,6 |
| LIBERO-PRO (1.600 episodios) | 45,4 % |
| LIBERO-Plus (10.030 episodios) | 79,6 % |

Los porcentajes corresponden a tasas de éxito con 50 episodios por tarea (2.000 episodios). La inferencia usó 8 chunks de acción a temperatura 1,0 promediados y ejecución de la primera acción (`--samples 8 --temperature 1.0 --adaptive 0 --execute 1 --ensemble 0`).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 9,47B parámetros en safetensors de precisión completa el repositorio ocupa 19,0 GB, por lo que la inferencia sin cuantizar requiere aproximadamente 19-20 GB de VRAM más activaciones.
- GPU recomendadas: el entrenamiento se realizó en 7 GPU de 80 GB (FSDP2), por lo que A100/H100 de 80 GB son adecuadas para entrenamiento; para inferencia se espera necesidad de GPUs con al menos ~24 GB, aunque no se especifica.
- Cabida en GPU consumer: no disponible de forma explícita; con 19 GB de pesos sin cuantizar no cabe en GPUs de 16 GB sin cuantización adicional, que no está documentada.
- Opciones de despliegue: LeRobot (`lerobot.policies.ora.modeling_ora.OraPolicy`), evaluadores de OraSim (`ora_ft.eval_libero`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OraSim/ora_libero | 9,47B | No disponible | 96,5 % media | Apache-2.0 | Hugging Face (62 descargas) |
| lerobot/ora (base) | 9B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Otras políticas VLA (p. ej. OpenVLA, pi0) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No comparado |

No se dispone de datos comparativos publicados en la información proporcionada para modelos alternativos de la misma categoría.

## Limitaciones y advertencias
- Es una política específica de LIBERO: asume dos cámaras de 256x256, estado 8-D y acciones 7-D de LIBERO; no es un modelo general.
- El checkpoint se entrenó con una conversación por paso (`n_history_steps: 1`); LeRobot `OraPolicy` mantiene una conversación por episodio y extrae un único chunk, lo que puede degradar el rendimiento si no se sigue el protocolo de evaluación del autor.
- Los resultados publicados dependen de una configuración concreta de inferencia (8 muestras, temperatura 1,0, primera acción); otros esquemas pueden dar resultados distintos.
- Riesgo de alucinación y sesgos: no documentados, aunque en políticas VLA se espera degradación ante cambios de dominio (evidenciado por los resultados más bajos en LIBERO-PRO, 45,4 %, y LIBERO-MAX Dynamic, 52,9 %).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `lerobot/ora` y el códec también deben ser compatibles; no se documentan restricciones adicionales.
- Requisitos de hardware elevados para un modelo de 9,47B en inferencia robótica en tiempo real; no hay datos de latencia.
- Idiomas no disponibles: no aplica como modelo conversacional.

## Enlaces
- Hugging Face: https://huggingface.co/OraSim/ora_libero
- Modelo base: https://huggingface.co/lerobot/ora
- Códec de acciones: https://huggingface.co/OraSim/ora_libero_codec
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Repositorio OraSim: https://github.com/yunbeiz/OraSim
- Repositorio Ora (Amazon FAR): https://github.com/amazon-far/Ora
- Curvas de entrenamiento: https://wandb.ai/yunbei-zhang/OraSim
- Configuración: https://github.com/yunbeiz/OraSim/blob/main/benchmarks/libero/configs/full_delta7_c10_h1_aug.yaml
