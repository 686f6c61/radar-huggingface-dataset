# x-square-robot/wall-wm-2.0

## Resumen

WALL-WM 2.0 es una familia de cuatro modelos del mundo (world models) de tipo vídeo-acción para robótica, publicada por x-square-robot en Hugging Face el 15 de diciembre de 2026. Dados una instrucción de tarea y las vistas de cámara frontal, muñeca izquierda y muñeca derecha, cada variante (Uni, VAP, VGA y VGA-35B) predice secuencias de acciones para manipulación bimanual: Uni y VAP generan 32 pasos de acción, mientras que VGA-35B predice primero un vídeo de 64 fotogramas y después 126 pasos de acción.

La familia cubre un rango amplio de escalas: desde modelos de aproximadamente 5B de parámetros con planes de vídeo cortos hasta VGA-35B, que combina MiniMax-H3 (33B, modelo fundacional de vídeo) con un experto de acción de 2B que lee capa a capa las claves y valores del modelo de vídeo. El repositorio ocupa 81,5 GB y cada variante requiere descargar pesos adicionales de terceros (Wan2.2-TI2V-5B, Qwen3.5-9B o MiniMax-H3), con tamaños por modelo entre 38,3 GB y 152,3 GB.

Es relevante ahora porque representa un enfoque emergente en robótica: usar modelos de difusión de vídeo como "planificadores" del entorno que condicionan un experto de acción, en lugar de políticas puramente reactivas. La librería de inferencia propia (`wm-infer`) y los ejemplos de código facilitan la reproducción, aunque la licencia no está declarada y el modelo acaba de publicarse, sin adopción ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion de video-accion (world models); VGA-35B acopla MiniMax-H3 (video) con un experto de accion de 2B; VAP usa atencion conjunta sobre instruccion, historial visual y acciones |
| Parametros totales | No disponible de forma agregada; VGA-35B: 35B (33B video + 2B experto de accion); Uni y VGA comparten 14,2 GB de pesos Wan2.2-TI2V-5B; VAP usa Qwen3.5-9B como codificador de instruccion |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ejemplos usan BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria wm-infer, PyTorch) |

## Arquitectura y entrenamiento

WALL-WM 2.0 agrupa cuatro variantes con filosofias distintas de uso del vídeo para predecir acciones. **Uni** emplea redes separadas de vídeo y acción que predicen conjuntamente un vídeo de nueve fotogramas y 32 pasos de acción. **VAP** aplica atención conjunta sobre la instrucción, el historial visual y las acciones, y permite actualizar la predicción con una segunda observación que incluye nuevas imágenes y las poses medidas de los brazos. **VGA** predice primero la evolución de la escena, reutiliza ese plan de vídeo para tres predicciones de acción y luego construye un plan nuevo. **VGA-35B** lleva la idea del experto de acción de VGA a MiniMax-H3 (33B), leyendo las capas K/V del modelo de vídeo capa a capa, y predice un evento completo por llamada: primero un vídeo de 64 fotogramas y después 126 pasos de acción.

La familia se apoya en modelos fundacionales abiertos de terceros: Wan2.2-TI2V-5B para las ramas de vídeo de Uni y VGA, Qwen3.5-9B para codificar la instrucción en VAP y MiniMax-H3 (con su codificador de texto Qwen3-VL-32B) en VGA-35B. La documentación del repositorio incluye una guía de entrenamiento, pero no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en el material consultado. Las salidas de acción son crudas (32 filas × 26 valores en Uni, por ejemplo) y el propio autor advierte de que hay que verificar definiciones y unidades para cada robot.

## Capacidades

- Predicción de acciones robóticas bimanuales a partir de instrucciones en lenguaje natural y tres vistas de cámara (frontal, muñeca izquierda, muñeca derecha).
- Generación de vídeo predictivo del entorno: Uni genera 9 fotogramas; VGA-35B genera 64 fotogramas antes de las acciones.
- Planificación por eventos: VGA construye un plan de vídeo, lo reutiliza para varias predicciones de acción y lo renueva.
- Actualización en línea con nuevas observaciones: VAP incorpora imágenes nuevas y poses medidas de los brazos para recalcular la predicción.
- Salidas numéricas de acción en arrays NumPy (por ejemplo, 32 × 26 en Uni; 126 pasos en VGA-35B).
- Inferencia local con la libreria `wm-infer` y soporte de offload a CPU en GPUs de 32 GB para VGA.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni visión general fuera del ámbito robótico.

## Casos de uso

- Manipulación bimanual en laboratorio: usar Uni o VAP para generar 32 pasos de acción a partir de una instrucción como "Place the cup on the tray" y las tres vistas de cámara, sustituyendo las imágenes sintéticas de ejemplo por observaciones grabadas.
- Control en bucle cerrado con VAP: alimentar dos observaciones consecutivas (`window-0.npz`, `window-1.npz`) para comparar cómo cambia la predicción al incorporar nuevas imágenes y poses medidas, útil en tareas donde el estado del brazo debe corregirse.
- Planificación a largo horizonte con VGA-35B: generar un vídeo de 64 fotogramas como plan de la escena y derivar 126 pasos de acción en una sola llamada, adecuado para tareas de varios eventos encadenados.
- Reutilización de planes con VGA: construir un plan de vídeo y reutilizarlo para tres predicciones de acción antes de renovarlo, lo que reduce el coste de regenerar vídeo en cada paso de control.
- Evaluación de políticas robóticas en simulación o banco de pruebas: generar observaciones sintéticas con `examples/generate_observations.py` y medir la coherencia de las acciones predichas antes de desplegar en hardware.
- Investigación en world models: comparar las cuatro variantes (redes separadas en Uni, atención conjunta en VAP, plan de vídeo reutilizable en VGA y experto de acción sobre MiniMax-H3 en VGA-35B) bajo la misma instrucción y observaciones.
- Prototipado con hardware de consumo: ejecutar VGA en una GPU de 32 GB con `--cpu-offload` para validar el pipeline antes de escalar a VGA-35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU CUDA obligatoria y Python 3.10 o superior; Uni requiere soporte de BF16 en hardware.
- Tamaño de descarga por variante (aproximado, excluyendo el entorno Python): Uni 38,3 GB, VAP 43,5 GB, VGA 39,2 GB, VGA-35B 152,3 GB; Uni y VGA comparten 14,2 GB de Wan2.2-TI2V-5B y VGA-35B incluye 144,1 GB de MiniMax-H3.
- VGA puede ejecutarse en una GPU de 32 GB añadiendo `--cpu-offload` a `wm-infer run`; la guía de VGA detalla los requisitos de memoria del sistema.
- VRAM estimada para VGA-35B: no disponible explícitamente, pero los 152,3 GB de pesos en BF16 implican múltiples GPUs o descarga a CPU.
- GPUs recomendadas: no disponibles en la documentación; por tamaño de pesos, VGA-35B requiere GPUs de centro de datos (A100/H100 de 80 GB en configuración multi-GPU), mientras que Uni, VAP y VGA apuntan a GPUs de 32 GB o superiores.
- Opciones de despliegue: libreria propia `wm-infer` con configuración por variante (`--config uni`, `--config vap/ar`, `--config vga`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WALL-WM 2.0 (Uni, VAP, VGA) | Base Wan2.2-TI2V-5B / Qwen3.5-9B | No disponible | No disponible | No disponible | Hugging Face, 81,5 GB de repo |
| WALL-WM 2.0 (VGA-35B) | 35B (33B + 2B) | No disponible | No disponible | No disponible | Hugging Face, 152,3 GB con dependencias |
| Modelos comparables de world models robóticos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en el material consultado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Idiomas soportados no disponibles; los ejemplos usan instrucciones en inglés.
- Las acciones de salida son crudas: el autor advierte explícitamente de que hay que comprobar definiciones y unidades para cada robot antes de usarlas.
- Los ejemplos de VAP, VGA y VGA-35B usan imágenes sintéticas y poses simuladas; solo verifican que la inferencia funciona, no la calidad de la política.
- El repositorio exige autenticación (`hf auth login`) antes de la primera descarga.
- Dependencias pesadas de terceros: Wan2.2-TI2V-5B, Qwen3.5-9B y MiniMax-H3 deben descargarse por separado con revisiones fijadas.
- Modelo recién publicado (0 descargas, 4 likes a fecha de la ficha): sin validación de la comunidad ni benchmarks públicos.
- Riesgo de alucinación en la generación de vídeo y en la planificación de acciones no evaluado en la documentación.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/x-square-robot/wall-wm-2.0
- GitHub: https://github.com/X-Square-Robot/wall-wm-2.0
- Quickstart: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/quickstart.md
- Guía de entrenamiento: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/docs/training.md
- README en chino: https://huggingface.co/x-square-robot/wall-wm-2.0/blob/main/README.zh-CN.md
- Guía de Uni: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/uni.md
- Guía de VAP: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/vap.md
- Guía de VGA: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/vga.md
- Guía de VGA-35B: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/vga-35b.md
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
