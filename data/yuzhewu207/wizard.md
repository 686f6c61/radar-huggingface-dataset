# yuzhewu207/Wizard

## Resumen

Wizard es un modelo generativo de vídeo desarrollado por Yuzhe Wu, Zijun Lin y Yeying Jin, orientado a la síntesis en tiempo real de imágenes de videojuego controlables a partir de representaciones geométricas explícitas. Se construye como un fine-tuning del modelo base Wan-AI/Wan2.2-TI2V-5B, un transformer de difusión (DiT) de 5 000 millones de parámetros para generación de vídeo imagen-a-vídeo, al que se añade control causal por streaming con caché KV y condicionamiento por proxies visuales.

El modelo aborda el problema de generar vídeo de gameplay coherente y controlable sin modelar explícitamente la física del mundo: en lugar de ello, separa el estado del juego (geometría de escena, esqueletos articulados, reglas de interacción) del renderizado, y utiliza un generador de vídeo causal para convertir un proxy visual en fotogramas finales. La innovación principal es que la inferencia se realiza en dos pasos de denoising mediante un estudiante DMD (Distribution Matching Distillation), lo que permite renderizado interactivo en tiempo real.

El repositorio publicado contiene únicamente el generador de vídeo (checkpoint `causal_dmd/ema_step400.safetensors`); los agentes que construyen y manipulan el proxy (rigging, retargeting de movimiento, simulación de combate y front-end interactivo) no forman parte de la release de código. La licencia es de tipo "research only", lo que restringe el uso comercial. El modelo se publicó en noviembre de 2026 y cuenta con 92 descargas y 3 likes en Hugging Face en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT de vídeo causal con streaming y caché KV, basado en Wan2.2-TI2V-5B |
| Parámetros totales | 5 000 millones (heredados del modelo base Wan2.2-TI2V-5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de vídeo no especificada en la información proporcionada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | wizard-research-only (research only, uso comercial restringido) |
| Formato de pesos | safetensors (`weights/causal_dmd/ema_step400.safetensors`) |
| Pipeline | image-to-video |
| Tamaño del repositorio | 20,0 GB |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B |
| Modos de inferencia | `causal`, `world` (dos pasos, dos niveles de consistencia `1000,500`, CFG 1) |
| Hardware de referencia | NVIDIA H200, Python 3.12, PyTorch 2.11 (CUDA 12.8) |

## Arquitectura y entrenamiento

Wizard emplea un generador de vídeo DiT causal con streaming y caché KV, derivado de Wan2.2-TI2V-5B. La entrada de control es un vídeo proxy que codifica la geometría de la escena con distintos niveles de certeza por píxel (exacto, aproximado o desconocido), esqueletos articulados de personajes y, opcionalmente, coordenadas de mundo por píxel. Este proxy se concatena con los latentes de vídeo para proporcionar control preciso de cámara y movimiento. El modelo incorpora enmascaramiento adaptativo por personaje: cada imagen de referencia atiende únicamente a la región del personaje correspondiente, lo que reduce la fuga de apariencia entre personajes. El condicionamiento espacial anclado al mundo (world-anchored spatial conditioning) permite memoria espacial y re-renderizado desde nuevos puntos de vista.

El entrenamiento sigue una cadena de cuatro etapas: (1) un teacher bidireccional entrenado con 35 000 pasos y muestreo a 30 pasos con CFG 3; (2) un teacher causal (11 000 pasos) obtenido mediante teacher forcing con auto-aumentación de historial; (3) un estudiante causal destilado por consistencia (10 000 pasos); y (4) un estudiante DMD entrenado sobre rollouts del estudiante con destilación por coincidencia de distribución (500 pasos). El checkpoint recomendado es el paso 400 de la etapa 4, seleccionado frente a los pasos 300, 350, 450 y 500 por nitidez, costuras entre chunks, identidad de personaje y consistencia en revisitas. La inferencia recomendada usa dos pasos de consistencia con CFG 1, lo que habilita el renderizado interactivo en tiempo real. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de vídeo imagen-a-vídeo con control explícito de cámara y movimiento de personajes mediante proxies geométricos.
- Control por geometría de escena con tres niveles de certeza por píxel (exacto, aproximado, desconocido), lo que permite seguir la geometría conocida y sintetizar las regiones desconocidas.
- Control de movimiento articulado mediante esqueletos de personajes renderizados en el proxy.
- Enmascaramiento adaptativo por personaje para evitar mezcla de apariencias entre múltiples personajes de referencia.
- Memoria espacial anclada al mundo con coordenadas por píxel, que permite re-renderizar desde nuevos puntos de vista.
- Generación causal en streaming con caché KV, adecuada para inferencia interactiva continua.
- Inferencia en dos pasos de denoising (estudiante DMD) con dos niveles de consistencia (`1000,500`) y CFG 1.
- Modos de muestreo `causal` y `world`; el checkpoint bidireccional de la etapa 1 admite muestreo a 30 pasos con CFG 3.
- No se documentan capacidades de tool calling, agentes de texto, razonamiento multi-step, matemáticas ni audio; el modelo es exclusivamente generativo de vídeo.

## Casos de uso

- Prototipado de videojuegos: el modelo permite generar gameplay visual a partir de un estado de juego simbólico (geometría y esqueletos) en dos pasos de denoising, lo que facilita iterar sobre estilos visuales y mecánicas sin un motor de renderizado tradicional.
- Renderizado interactivo en tiempo real: gracias al generador causal con caché KV y a la destilación DMD de dos pasos, puede integrarse en un bucle de interacción donde la entrada del usuario actualiza el proxy y el modelo produce el siguiente chunk de vídeo con baja latencia.
- Investigación en world models: sirve como banco de pruebas para estudiar la separación entre estado explícito del mundo y renderizado neuronal, así como para evaluar consistencia de revisitas y memoria espacial.
- Generación de datos sintéticos para entrenamiento: puede producir secuencias de vídeo controladas con cámara y movimiento conocidos, útiles para aumentar datasets de visión por computador con anotaciones geométricas precisas.
- Re-renderizado desde nuevos puntos de vista: el condicionamiento por coordenadas de mundo por píxel permite generar vistas alternativas de una escena previamente renderizada, útil en previsualización y efectos.
- Control de personajes múltiples: el enmascaramiento adaptativo por personaje permite generar escenas con varios personajes de referencia sin que sus apariencias se mezclen, aplicable a demos de combate o narrativa interactiva.
- Evaluación de pipelines de destilación: la cadena de cuatro etapas (teacher bidireccional, teacher causal, estudiante CD, estudiante DMD) constituye un caso de estudio reproducible para investigar destilación de modelos de difusión de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el checkpoint paso 400 fue seleccionado frente a los pasos 300, 350, 450 y 500 según criterios cualitativos de nitidez, costuras entre chunks, identidad de personaje y consistencia en revisitas, sin cifras numéricas.

## Requisitos de hardware

- GPU NVIDIA con CUDA; la release oficial se probó en GPUs H200 con Python 3.12 y PyTorch 2.11 (CUDA 12.8).
- El repositorio ocupa 20,0 GB, lo que da una idea del espacio en disco necesario para los pesos en safetensors.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo base (5 000 millones de parámetros) y el tamaño del repo, se requiere una GPU de datacenter o de gama alta con memoria amplia, pero no se confirma una cifra concreta.
- No se confirma que quepa en GPUs de consumo (RTX 4090 y similares); no disponible.
- Dependencia adicional: `ffmpeg` en el `PATH` y MapAnything para el mantenimiento online del mundo.
- Opciones de despliegue: los comandos oficiales del repositorio de código (GitHub YeyingLab/Wizard); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente).
- Latencia y throughput: no se publican cifras; la model card afirma inferencia en dos pasos orientada a tiempo real, pero sin números medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wizard (este modelo) | 5 000 M (base Wan2.2-TI2V-5B) | no disponible | Proxy geométrico, esqueletos, coordenadas de mundo | Research only | Hugging Face (92 descargas) |
| Wan-AI/Wan2.2-TI2V-5B | 5 000 M | no disponible | Imagen-a-vídeo estándar | Según modelo base (no disponible en la información) | Hugging Face |
| LTX-2.5 LoRA (variante Wizard) | no disponible | no disponible | LoRA sobre LTX-2 | LTX-2.x Community License | Dataset YeyingLab/wizard |

La comparativa con otros world models de vídeo no está disponible en la información proporcionada. El propio autor incluye una variante previa basada en un LoRA sobre LTX-2.5 con un pipeline de inferencia distinto, que no puede cargarse con los comandos de Wizard y requiere el directorio `ltx/` del repositorio de código.

## Limitaciones y advertencias

- Licencia "wizard-research-only": el uso comercial está restringido; es imprescindible revisar `LICENSE.md` antes de cualquier despliegue en producción.
- La release de código cubre únicamente el generador de vídeo; los agentes que construyen y manipulan el proxy (rigging, retargeting, simulación de combate, front-end interactivo) no están incluidos, lo que limita la reproducibilidad completa del sistema.
- El checkpoint recomendado es un estudiante DMD de dos pasos; la calidad puede degradarse en comparación con el teacher bidireccional de 30 pasos, especialmente en escenas complejas.
- Riesgo de artefactos visuales en costuras entre chunks, identidad de personaje y consistencia en revisitas; el propio autor usa estos criterios para seleccionar el checkpoint, lo que indica que son puntos débiles conocidos.
- Dependencia de proxies de alta calidad: sin geometría y esqueletos correctos, el control puede ser impreciso; los proxies listos para usar solo están en el repositorio de dataset.
- Requiere MapAnything para el mantenimiento online del mundo, lo que añade una dependencia externa.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre datos de videojuegos, puede reflejar sesgos de los estilos visuales y personajes presentes en el dataset.
- Riesgo de alucinación visual: el modelo sintetiza regiones marcadas como desconocidas en el proxy, por lo que puede generar geometría o detalles no presentes en el estado real del juego.
- No se especifican limitaciones de idioma porque el modelo no procesa texto; no aplica.
- El tamaño del repositorio (20,0 GB) y la necesidad de GPUs H200 para la release oficial sugieren un coste de infraestructura elevado para pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/yuzhewu207/Wizard
- Página del proyecto: https://wyzardwu.github.io/wizard/
- Repositorio de código: https://github.com/YeyingLab/Wizard
- Paper (arXiv): https://arxiv.org/abs/2610.40339
- Dataset: https://huggingface.co/datasets/YeyingLab/wizard
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia: https://huggingface.co/yuzhewu207/Wizard/blob/main/LICENSE.md
- Guía de inferencia oficial: https://github.com/YeyingLab/Wizard/blob/main/d
