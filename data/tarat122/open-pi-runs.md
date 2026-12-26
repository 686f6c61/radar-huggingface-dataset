# tarat122/open-pi-runs

## Resumen
open-pi-runs es el repositorio de checkpoints y registros del piloto «open-π1 v1», un modelo visión-lenguaje-acción (VLA) de 2,5B parámetros desarrollado por el usuario independiente tarat122 como reconstrucción abierta, no oficial, del π1 de Physical Intelligence (sin reutilizar su código ni sus pesos). El modelo recibe una imagen de cámara y una instrucción en lenguaje natural y genera los movimientos de un brazo WidowX; está entrenado con unas 65 horas de demostraciones reales de BridgeData V2 (34.699 episodios, 1,18M de fotogramas). Su relevancia radica en que parte de un modelo de lenguaje puramente textual (Qwen3-1.7B-Base) y le añade percepción y acción propias (SigLIP 2 Large + experto de acción con flow matching), en lugar de partir de un VLM ya multimodal, y publica todos los resultados del piloto, incluidos los intentos fallidos. Es un piloto concluido: la ejecución principal (v2) no está aquí y no incluye ningún peso de la misma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrido: Qwen3-1.7B-Base (texto) + SigLIP 2 Large patch16-256 (visión) + proyector a 64 tokens de imagen (rejilla 8×8) + experto de acción por flow matching (10 pasos); etapa 3 añade un experto de predicción de vídeo de 16M parámetros |
| Parametros totales | 2,50B (etapa 2b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en .pt en float, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch .pt (weights-step027172.pt de 18,8 GB solo pesos; ckpt/latest.pt de 36,3 GB con estado del optimizador) |

Desglose de parámetros de la etapa 2b: Qwen3-1.7B-Base 1,72B; SigLIP 2 Large 0,30B; proyector 0,03B; experto de acción 0,44B; componentes auxiliares (posición del brazo, ayuda al aprendizaje de acciones) 0,01B.

## Arquitectura y entrenamiento
El diseño sigue el enfoque de π1: en lugar de adaptar un VLM ya entrenado, se parte de un modelo de lenguaje solo-texto (Qwen3-1.7B-Base) y se le enseña a ver y a actuar. SigLIP 2 Large codifica imágenes de 256×256 píxeles y un proyector las comprime a 64 tokens de imagen (rejilla 8×8); el experto de acción (0,44B) genera los movimientos siguientes mediante flow matching en 10 pasos pequeños. El modelo planifica 8 movimientos de golpe a 5 movimientos por segundo (1,6 segundos de antelación) y el robot ejecuta los 4 primeros antes de volver a mirar.

El entrenamiento se organizó en etapas con tamaño de lote 256. Etapa 2a (2.000 pasos): aprendizaje de visión, de localizar el 2% de los objetos al 69% y generar leyendas. Etapa 2b (27.172 pasos): aprendizaje de acciones sobre 34.699 episodios de BridgeData V2 (1,18M de fotogramas, ~65 horas, un solo tipo de brazo), combinando datos de robot y preguntas sobre imágenes; el modelo de lenguaje aprende movimientos como tokens FAST y el experto de acción aprende los movimientos suaves. Etapa 3 (21.200 pasos): misma receta desde el mismo checkpoint 2a más predicción de vídeo futura (1 y 2 segundos) en la representación comprimida del modelo Wan 2.1, solo usada en entrenamiento. Una etapa 4 probó razonamiento escrito y un experto de valor (juez de calidad), pero sus pesos no están en el repositorio.

## Capacidades
- Política de manipulación robótica: recibe una imagen de cámara y una instrucción para mover un brazo WidowX.
- Razonamiento visual básico adquirido en la etapa 2a: responder preguntas sobre imágenes, localizar objetos y generar leyendas.
- Planificación de acciones por flow matching (8 pasos en horizonte de 1,6 s, ejecución de los primeros 4).
- Predicción de vídeo futuro en el espacio latente de Wan 2.1 (solo etapa 3 y solo en entrenamiento).
- Tokens de acción FAST para el modelo de lenguaje.
- No soporta tool calling, agentes, audio, visión de alta resolución ni capacidades multilingües (etiqueta `en` únicamente).

## Casos de uso
- Manipulación de mesa con WidowX: evaluar políticas VLA en tareas como «poner la zanahoria en el plato» o «apilar el bloque verde sobre el amarillo»; el modelo fue diseñado específicamente para este brazo y datos.
- Validación en SimplerEnv: usar el checkpoint step 27.172 como línea base reproducible para comparar recetas de entrenamiento (con o sin predicción de vídeo, razonamiento, experto de valor) antes de lanzar entrenamientos más grandes.
- Investigación sobre premisa «texto primero»: estudiar cuánto rendimiento se obtiene añadiendo visión y acción a un LLM puro frente a partir de un VLM preexistente.
- Aprendizaje de acciones con etiquetas mixtas: reutilizar la combinación de tokens FAST (para el LLM) y flow matching (para el experto) en nuevos conjuntos de demostraciones.
- Predicción de representaciones futuras: emplear el experto de vídeo de la etapa 3 (16M parámetros) como método auxiliar de entrenamiento para otras políticas robóticas.
- Medición de generalización a datos reales: los registros de error de acción (0,238 frente a 0,263 del mapa medio) y de apertura/cierre de pinza (82,0–83,9% frente a 54,1%) sirven como referencia para nuevas variantes del modelo.

## Benchmarks y rendimiento

Evaluación en SimplerEnv (el modelo no entrenó en el simulador). El mejor checkpoint, etapa 2b paso 27.172, con 24 configuraciones por tarea y 3 semillas (288 intentos):

| Tarea | Aciertos | Éxito |
|---|---:|---:|
| Poner la zanahoria en el plato | 36 de 72 | 50,0% |
| Poner la cuchara en la toalla | 31 de 72 | 43,1% |
| Apilar el bloque verde sobre el amarillo | 29 de 72 | 40,3% |
| Meter la berenjena en la cesta | 11 de 72 | 15,3% |
| **Total cuatro tareas** | **107 de 288** | **37,2%** (rango 95%: 30%–44%) |

Evolución de las versiones del piloto:

| Versión | Paso | Aciertos | Éxito | ¿En el repo? |
|---|---:|---:|---:|---|
| Etapa 2b | 5.000 | 8 de 96 | 8,3% | sí |
| Etapa 2b | 10.000 | 25 de 96 | 26,0% | sí |
| Etapa 2b | 15.000 | 26 de 96 | 27,1% | sí |
| Etapa 2b | 20.000 | 33 de 96 | 34,4% | sí |
| **Etapa 2b** | **27.172** | **107 de 288** | **37,2%** | **sí (el mejor)** |
| Etapa 3 | 5.000 | 9 de 96 | 9,4% | sí |
| Etapa 3 | 10.000 | 22 de 96 | 22,9% | sí |
| Etapa 3 | 15.000 | 31 de 96 | 32,3% | sí |
| Etapa 3 | 20.000 | 30 de 96 | 31,2% | sí |
| Etapa 4 (con razonamiento y experto de valor) | 30.000 | 98 de 288 | 34,0% | no |
| Repetición corregida (etapa 3 + razonamiento y correcciones) | 23.542 | 96 de 288 | 33,3% | no |
| Repetición corregida | 26.042 | 95 de 288 | 33,0% | no |

Las filas con 96 intentos usan una sola semilla y son ruidosas. Con un truco de suavizado en test, la etapa 3 alcanzó 36 de 96 (37,5%) en el paso 20.000.

Evaluación sobre demostraciones reales de Bridge no vistas en entrenamiento:

| Métrica | Media constante | Etapa 2b, paso 20.000 | Etapa 2b, paso 27.000 | Etapa 3, paso 20.000 |
|---|---:|---:|---:|---:|
| Error de acción (menor es mejor) | 0,263 | 0,238 | 0,239 | 0,225 |
| Pinza abierta/cerrada correcta | 54,1% | 82,5% | 82,0% | 83,9% |

## Requisitos de hardware
- Pesos publicados: `s2b-qwen3-1/out/weights-step027172.pt` ocupa 18,8 GB; `ckpt/latest.pt` (con optimizador) 36,3 GB; el repositorio completo ocupa 447,5 GB.
- VRAM para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, 2,50B parámetros en fp32 (~10 GB) o bf16 (~5 GB), más el estado del entorno de simulación y el bucle de control a 5 Hz.
- GPU recomendadas: no disponible. Por tamaño de modelo, una GPU con 16–24 GB de VRAM debería alojar los pesos en bf16, pero el autor no publica requisitos ni pruebas.
- Opciones de despliegue: no disponible (no hay integraciones con vLLM, llama.cpp, Ollama ni TGI; solo checkpoints PyTorch).
- Latencia y throughput: planifica 8 movimientos por bloque a 5 movimientos por segundo, 1,6 s de horizonte, con 10 pasos de flow matching por bloque y 4 movimientos ejecutados antes de volver a capturar imagen.

## Comparativa con modelos similares

| Criterio | open-π1 v1 (este repo) | π1 de Physical Intelligence | Modelos VLA de gran tamaño tipo OpenVLA (referencia general) |
|---|---|---|---|
| Parámetros | 2,50B | no disponible en la información dada | no disponible en la información dada |
| Modelo base | Qwen3-1.7B-Base + SigLIP 2 Large | no disponible | no disponible |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Rendimiento | 37,2% en 4 tareas de SimplerEnv (288 intentos) | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible (oficial, pesos no publicados) | depende del modelo |
| Disponibilidad | Abierto, con pesos y registro | No abierto | variable |

El autor indica explícitamente que open-π1 es una reconstrucción no oficial y no usa código ni pesos de Physical Intelligence; no se han facilitado cifras comparativas con modelos de la misma categoría.

## Limitaciones y advertencias
- Es un piloto de estudio de diseño, no el modelo principal: la ejecución v2 no está publicada.
- `final.pt` de las etapas 2b y 3 corresponde al paso 5.000 y rinde menos de 1 intento de cada 10; no debe usarse.
- Las diferencias entre las mejores versiones del piloto están dentro del margen de suerte; añadir vídeo, razonamiento o experto de valor no produjo mejoras claras a este tamaño.
- Evaluación con una sola semilla en muchas filas (96 intentos), por lo que las cifras intermedias son ruidosas.
- Solo se ha entrenado con un tipo de brazo (WidowX) y datos de BridgeData V2; la transferencia a otros robots no está demostrada.
- Tarea más difícil con éxito muy bajo: meter la berenjena en la cesta (15,3%).
- El modelo no incluye pesos con razonamiento ni etapa 4; no hay capacidades de tool calling ni agentes.
- Riesgo de alucinación y sesgos: no se publican análisis sobre ellos; las preguntas sobre imágenes de la etapa 2a no se evaluaron fuera del simulador.
- Licencia Apache 2.0, sin cláusulas restrictivas conocidas para uso comercial, aunque el proyecto es experimental y no se han descrito garantías.
- El repositorio de 447,5 GB incluye checkpoints y registros parciales; conviene descargar solo el fichero recomendado.

## Enlaces
- Hugging Face: https://huggingface.co/tarat122/open-pi-runs
- Pesos recomendados: https://huggingface.co/tarat122/open-pi-runs/blob/main/s2b-qwen3-1/out/weights-step027172.pt
- Código: https://github.com/TarunTomar122/open-pi
- Resultados y artículo: https://taruntomar122.github.io/open-pi/run.html
- Página del proyecto: https://taruntomar122.github.io/open-pi/
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo base de visión: https://huggingface.co/google/siglip2-large-patch16-256
- Simulador de evaluación: https://github.com/simpler-env/SimplerEnv
- Dataset de referencia: https://rail-berkeley.github.io/bridgedata/
- Datasets propios: https://huggingface.co/datasets/tarat122/open-pi-bridge-frames, https://huggingface.co/datasets/tarat122/open-pi-bridge-grounding, https://huggingface.co/datasets/tarat122/open-pi-robot-scenes, https://huggingface.co/datasets/tarat122/open-pi-bridge-latents
