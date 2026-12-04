# sanaka87/i2vt-14b

## Resumen

I2VT-14B es un conjunto de pesos LoRA que adapta el editor de vídeo Bernini-R-14B de ByteDance para ampliar sus capacidades de edición guiada por instrucciones. Lo desarrolla el autor sanaka87 junto con los autores del artículo "Improving and Expanding Video Editing Capabilities Without Videos" (Xie et al., 2026). El modelo resuelve un problema concreto: ampliar un editor de vídeo a nuevas tareas de edición (cambio de acción, cambio de expresión, movimiento corporal y reiluminación de escena) sin necesidad de nuevos pares de vídeos etiquetados.

La técnica I2VT (Image-to-Video Transfer) aprovecha únicamente imágenes: el editor de vídeo procesa cada imagen fuente como un vídeo de un solo fotograma, mientras un editor de imágenes congelado (JoyAI-Image-Edit) guía su predicción en cada paso de la trayectoria de denoising. No requiere cambios de arquitectura ni nuevos vídeos emparejados; solo se ajusta una LoRA sobre el modelo base, que permanece congelado.

El resultado es un adaptador de rango 128 y alpha 64 aplicado sobre las capas lineales de los dos expertos de Bernini-R-14B (experto de alto ruido y de bajo ruido). En inferencia, el editor ajustado edita clips de vídeo completos. Es relevante porque demuestra que se puede expandir la capacidad de un editor de vídeo usando datos de imagen, mucho más abundantes y baratos de obtener que vídeos emparejados de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un transformer de difusion de dos expertos (Bernini-R-14B); adaptador de rango 128, alpha 64 sobre capas lineales |
| Parametros totales | 14B en el modelo base; la LoRA es un adaptador de bajo rango (tamano del repo: 2,5 GB) |
| Parametros activos | no disponible (no es MoE; son dos expertos de ruido secuenciales) |
| Longitud de contexto | no disponible (modelo de difusion; la ventana relevante es el numero de fotogramas, 81 en los experimentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de edicion se procesan mediante el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bernini_lora_step_200.safetensors`, `bernini_lora_low_step_200.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Bernini-R-14B es un transformer de difusion para edicion de video con dos expertos (alto ruido y bajo ruido), y cada uno recibe su propia LoRA: `bernini_lora_step_200.safetensors` sobre `transformer` y `bernini_lora_low_step_200.safetensors` sobre `transformer_2`. La LoRA tiene rango 128 y alpha 64 en todas las capas lineales de ambos expertos, con los backbones congelados. No hay cambios de arquitectura respecto al modelo base.

El entrenamiento se realiza sobre el dataset I2VT-17K, compuesto por imagenes, no por videos emparejados. Se usa learning rate 5e-5, batch de 48 imagenes fuente, 200 pasos y 10 pasos de rollout por imagen, con una escala de guiado del editor de imagenes entre 1 y 2 segun la tarea. La innovacion clave es el esquema I2VT: el editor de video trata cada imagen como un video de un fotograma y un editor de imagenes congelado (JoyAI-Image-Edit) guia la prediccion en cada paso de la trayectoria de denoising. En inferencia, el editor ajustado se aplica a clips completos.

## Capacidades

- Edicion de video guiada por instrucciones en lenguaje natural (video-to-video).
- Ediciones basicas: estilo global, cambio local, cambio de fondo, eliminacion local y adicion local.
- Nuevas tareas ampliadas (OpenVE++): cambio de accion, cambio de expresion, movimiento corporal y reiluminacion de escena.
- Transferencia imagen-a-video: aprende tareas de edicion a partir de imagenes y las aplica a video en inferencia.
- Edicion de clips de 81 fotogramas con el sampler UniPC y 40 pasos.
- No es un modelo de lenguaje: no soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No se documentan capacidades de audio ni de vision mas alla del procesamiento de imagen/video propio de la edicion.

## Casos de uso

- Postproduccion de video creativo: aplicar cambios de estilo global o reiluminacion a clips existentes mediante una instruccion textual, usando los 81 fotogramas por clip y el sampler UniPC configurado.
- Edicion de contenido para redes sociales: cambiar la accion o el movimiento corporal de un sujeto en un clip corto sin regrabar, gracias a las nuevas tareas de OpenVE++.
- Prototipado rapido en estudios de animacion: modificar expresiones faciales o movimientos de personajes sobre material ya rodado, reduciendo el coste de nuevas capturas.
- Limpieza y retoque de video: eliminacion o adicion local de objetos en planos concretos, usando las capacidades basicas de edicion local del modelo.
- Investigacion en edicion de video: servir como punto de partida reproducible (LoRA de rango 128, configuracion publicada) para experimentar con el esquema I2VT sobre el modelo base Bernini-R-14B.
- Evaluacion comparativa de editores de video: usar el checkpoint step-200 con la configuracion publicada (UniPC, 40 pasos, 81 fotogramas, APG text scale 4, time shift 5, seed 42) para reproducir los resultados en OpenVE-Bench y OpenVE++.
- Generacion de variantes de escena para previsualizacion: aplicar reiluminacion o cambios de fondo sobre clips de referencia para explorar opciones antes del rodaje definitivo.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada juez puntua de 1 a 5 el cumplimiento de la instruccion, la consistencia con la fuente y la calidad visual; la puntuacion de un clip es la media de las tres y la global es la media de las medias por categoria.

OpenVE-Bench (ediciones basicas, juez Gemini 2.5 Pro):

| Modelo | Global Style | Local Change | Background Change | Local Remove | Local Add | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-14B | 4,16 | 4,30 | 3,16 | 2,66 | 2,35 | 3,33 |
| I2VT-14B | 4,45 | 4,62 | 3,27 | 3,14 | 2,44 | 3,58 |

OpenVE++ (nuevas tareas):

| Modelo | Juez | Action Change | Expression Change | Body Movement | Scene Relighting | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-14B | Gemini 3.8 Flash | 2,57 | 1,31 | 2,47 | 2,84 | 2,30 |
| I2VT-14B | Gemini 3.8 Flash | 3,86 | 3,82 | 3,67 | 3,73 | 3,77 |
| Bernini-R-14B | Gemini 2.5 Pro | 2,48 | 2,21 | 2,06 | 3,02 | 2,44 |
| I2VT-14B | Gemini 2.5 Pro | 3,45 | 3,41 | 3,02 | 3,47 | 3,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de una LoRA sobre un modelo base de 14B con dos expertos, la VRAM depende del modelo base Bernini-R-14B y de su configuracion de inferencia (81 fotogramas, 40 pasos).
- GPU recomendadas: no disponible. El modelo base de 14B con dos expertos y generacion de video sugiere GPUs de datacenter (A100, H100) para ejecucion comoda, pero no se confirma.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: libreria diffusers; scripts de inferencia para el modelo de dos expertos en el repositorio de codigo (GitHub HorizonWind2004/i2v-transfer). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fotogramas | Rendimiento (OpenVE++ Overall, Gemini 2.5 Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I2VT-14B | 14B (LoRA sobre Bernini-R-14B) | 81 fotogramas | 3,34 | Apache 2.0 | Hugging Face (LoRA) |
| Bernini-R-14B | 14B | 81 fotogramas | 2,44 | Apache 2.0 | Hugging Face (modelo base) |
| JoyAI-Image-Edit | no disponible | no aplica (imagen) | no disponible | no disponible | usado como guia congelada |

La comparativa directa disponible en la informacion es con el modelo base Bernini-R-14B, sobre el que I2VT-14B mejora en todas las categorias de OpenVE-Bench y OpenVE++. No se proporcionan datos de otros editores de video comparables.

## Limitaciones y advertencias

- Riesgo de uso indebido: los pesos pueden cambiar acciones y expresiones de personas reales en videos. El autor advierte de no crear contenido enganoso sobre personas reales ni contenido sin su consentimiento, y de etiquetar los videos editados como editados.
- Dependencia del modelo base: requiere cargar Bernini-R-14B y ambas LoRA (`transformer` y `transformer_2`); no funciona de forma autonoma.
- Dependencia del editor de imagenes: el esquema I2VT usa JoyAI-Image-Edit congelado como guia durante el entrenamiento; los scripts de inferencia estan en el repositorio de codigo.
- Cobertura de tareas limitada: las nuevas capacidades se limitan a las cuatro tareas de OpenVE++ (accion, expresion, movimiento corporal y reiluminacion) mas las ediciones basicas de OpenVE-Bench.
- Idiomas soportados: no disponibles; no se documenta el rendimiento multilingue de las instrucciones.
- Alucinacion y fidelidad: no se documentan tasas de fallo ni limites de consistencia temporal mas alla de las metricas de los benchmarks.
- Configuracion de inferencia acoplada a los resultados: las puntuaciones publicadas usan una configuracion concreta (UniPC, 40 pasos, 81 fotogramas, APG text scale 4, time shift 5, seed 42); desviarse puede alterar el rendimiento.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanaka87/i2vt-14b
- Modelo base: https://huggingface.co/ByteDance/Bernini-R-Diffusers
- Pagina del proyecto: https://i2v-transfer.github.io/
- Codigo: https://github.com/HorizonWind2004/i2v-transfer
- Dataset I2VT-17K: https://huggingface.co/datasets/sanaka87/I2VT-17K
- Benchmark OpenVE++: https://huggingface.co/datasets/sanaka87/OpenVEPP-Bench
- Paper: https://arxiv.org/abs/2611.34941
- OpenVE-3M (ECCV 2026): https://eccv.ecva.net/virtual/2026/poster/3261
