# utmRobotics/ROBO_ARM_v8_smoke

## Resumen
ROBO_ARM_v8_smoke es una política de imitación (policy) para robótica entrenada con el método ACT (Action Chunking with Transformers) y distribuida en formato LeRobot. La publica el usuario utmRobotics y está pensada para controlar un brazo robótico `so101_follower` equipado con una cámara de muñeca, realizando la tarea de clasificar cubos de colores (rojo coral, verde azulado y azul real) en sus zonas correspondientes. Recibe como entrada el estado articular de 9 dimensiones y una imagen RGB de 480x640, y produce una acción de 6 dimensiones. Con 51.671.686 parámetros totales y un repositorio de unos 0,2 GB, es un modelo pequeño orientado a inferencia en tiempo real sobre hardware de robótica de bajo coste. Es relevante porque muestra el flujo estándar de entrenamiento y despliegue de ACT en LeRobot 0.7.1, aunque se trata de un entrenamiento reducido con tan solo 30 episodios y 3000 pasos, por lo que su valor es principalmente como referencia o reproducibilidad de un pipeline más que como política lista para producción.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con CVAE y decodificador de trozos de acción |
| Parametros totales | 51.671.686 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el sentido de LLM; ventana de observación por trozo de acción según configuración ACT de LeRobot |
| Tipos de cuantizacion | no disponible; pesos en safetensors de precisión completa/flotante |
| Idiomas soportados | no aplica (política de robótica, sin capacidad de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento
Se emplea ACT (Action Chunking with Transformers), método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, con una arquitectura Transformer que incorpora un codificador de imagen y un mecanismo CVAE para modelar la multimodalidad de las demostraciones. Las entradas son `observation.state` de forma `(9,)` y `observation.images.wrist` de forma `(3, 480, 640)`; la salida es `action` de forma `(6,)`. El entrenamiento se realizó con LeRobot 0.7.1, 3000 pasos, batch de 32, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `utmRobotics/so101_color_sort_v8_smoke` (30 episodios, 2210 frames, 30 FPS).

La tarea entrenada es literalmente "Sort the coral red, teal, and royal blue cubes into their matching colored zones". El volumen de datos (30 episodios y 2210 frames) es muy reducido para un entrenamiento robusto de manipulación, y el número de pasos (3000) también es bajo, lo que sugiere un entrenamiento de tipo smoke test o validación de pipeline más que un modelo optimizado. No se han documentado técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal, que no tienen sentido en este tipo de política.

## Capacidades
- Política de manipulación visual: mapea observación de estado y imagen de muñeca a acciones de 6 dimensiones para el brazo `so101_follower`.
- Clasificación de objetos por color en zonas, limitada a los tres colores y zonas de la tarea del dataset.
- Ejecución de trayectorias por chunks de acción, lo que reduce el efecto de errores de acumulación en acciones individuales.
- Inferencia en tiempo real en bucle cerrado sobre el robot mediante `lerobot-rollout`.
- No tiene capacidad de lenguaje natural, generación de texto, razonamiento simbólico, tool calling ni diálogo multilingüe.
- Capacidades de visión, pero únicamente como entrada de imagen única de muñeca para el control; no dispone de grounding semántico genérico.

## Casos de uso
- Reproducción de un pipeline de imitación ACT de extremo a extremo: sirve como referencia para validar la instalación de LeRobot, el formato del dataset y el entrenamiento con `lerobot-train` antes de escalar a más episodios.
- Punto de partida para fine-tuning en una tarea de clasificación de colores con un brazo SO-101: al partir de una política ya entrenada, se puede continuar el ajuste añadiendo más episodios y variaciones de iluminación o posiciones.
- Banco de pruebas (smoke test) en CI para comprobar la compatibilidad de una versión de LeRobot con el formato de pesos safetensors y la API de rollout.
- Demostración educativa de ACT en cursos o talleres: el modelo es pequeño (unos 0,2 GB) y se ejecuta en GPU consumer, lo que facilita mostrar la inferencia en hardware modesto.
- Evaluación de la sensibilidad de ACT al número de episodios: al estar entrenado con solo 30 episodios, permite comparar el rendimiento frente a versiones con más datos.
- Validación de integración entre hardware `so101_follower`, cámara OpenCV a 640x480 y LeRobot, comprobando la coincidencia de claves de observación y el pipeline de inferencia.
- Base para comparativas de interpretabilidad de políticas en robótica: al tener licencia no definida y un tamaño manejable, se puede abrir el modelo y analizar activaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Por tamaño (unos 51,7 M de parámetros y 0,2 GB en safetensors en FP32), la inferencia requiere en torno a 1-2 GB de VRAM incluyendo el procesamiento de imágenes, aunque no se han publicado cifras oficiales.
- GPU recomendadas: presumiblemente cualquier GPU con CUDA es suficiente dado el tamaño, incluidas RTX 3060, RTX 4090, A100 o H100; no hay datos de throughput específicos.
- Cabida en GPU consumer: por tamaño cabe en GPUs consumer, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), que usa PyTorch; el modelo carga con `--policy.path=utmRobotics/ROBO_ARM_v8_smoke`. No se ha documentado soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROBO_ARM_v8_smoke (ACT) | 51,7 M | no disponible | sin evaluación publicada | no disponible | Hub: utmRobotics/ROBO_ARM_v8_smoke |
| Otros policies ACT en LeRobot Hub | no disponible | no disponible | no disponibles | variable según autor | Hub (búsqueda por tag `act`) |
| Políticas Diffusion Policy en LeRobot | no disponible | no disponible | no disponibles | variable según autor | Hub (búsqueda por tag `diffusion`) |
| Políticas SmolVLA en LeRobot | no disponible | no disponible | no disponibles | no disponible | Hub (LeRobot) |

No se conocen datos comparativos publicados que permitan una comparación cuantitativa. La comparativa cualitativa se limita a la familia de políticas de manipulación visual de LeRobot (ACT, Diffusion Policy, SmolVLA), todas con el mismo formato de integración.

## Limitaciones y advertencias
- Licencia no disponible: no se puede asumir uso comercial; es necesario contactar con el autor.
- Evaluación inexistente: no hay tasas de éxito publicadas en robot real; no se puede conocer su rendimiento fuera del conjunto de entrenamiento.
- Dataset muy pequeño (30 episodios y 2210 frames): alta probabilidad de sobreajuste y baja generalización a nuevas posiciones, iluminación, objetos o entornos.
- Entrenamiento corto (3000 pasos con learning rate 1e-5): probablemente en estado de smoke test, no convergido para una tarea robusta.
- Especialización extrema: solo conoce la tarea y los colores del dataset; no es un modelo de propósito general.
- Sin soporte lingüístico: no admite instrucciones en lenguaje natural más allá de la tarea fija definida en el prompt de rollout.
- Dependencia de las claves de observación `observation.state` y `observation.images.wrist` y de la configuración exacta de cámara (640x480, 30 FPS); cualquier cambio en la configuración rompe la inferencia.
- No hay información sobre sesgos ni alucinaciones en el sentido de modelos de lenguaje; el riesgo en este caso es de acciones erráticas o colisiones derivadas de la política entrenada.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/utmRobotics/ROBO_ARM_v8_smoke
- Hugging Face (dataset de entrenamiento): https://huggingface.co/datasets/utmRobotics/so101_color_sort_v8_smoke
- Dataset visualizador (LeRobot): https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v8_smoke
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guías de instalación, hardware, entrenamiento e inferencia: https://huggingface.co/docs/lerobot/main/en/installation, https://huggingface.co/docs/lerobot/main/en/hardware_guide, https://huggingface.co/docs/lerobot/en/il_robots, https://huggingface.co/docs/lerobot/main/en/cheat-sheet, https://huggingface.co/docs/lerobot/main/en/inference
