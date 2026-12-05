# Yuxuan224284/rby1-pi05-baselines-1204

## Resumen

RBY1 pi05 baselines 1204 es un repositorio de checkpoints de política robótica (vision-language-action, VLA) desarrollado por Yuxuan224284 para el robot humanoide RBY1. No es un modelo de lenguaje general, sino un conjunto de seis políticas fine-tuneadas sobre pi05_base (la arquitectura pi0.5 de Physical Intelligence) que mapean observaciones visuales y de estado del robot a acciones de brazo y pinza. El repositorio empaqueta tres variantes de baseline (Phantom con acciones propias, Phantom con acciones del autor y estilo EgoMimic) sobre dos tareas de manipulación: colocar un vaso sobre un posavasos y barrer una bola de papel a un recogedor.

La relevancia es metodológica: el autor publica estos seis modelos como líneas base de comparación para su propio método de "traducción de tokens", de modo que la comunidad pueda reproducir la evaluación en robot real. El repositorio incluye el pipeline completo de generación de imágenes de entrenamiento (eliminación de manos con E2FGVI-HQ, superposición de un render del robot) y el código de despliegue (servidor de política openpi, IK, comprobación de equivalencia).

El tamaño del repo es de 74,7 GB, con checkpoints orbax de aproximadamente 12 GB por modelo. No se dispone de información sobre licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action de Physical Intelligence), fine-tune completo de pi05_base con codificador visual congelado |
| Parametros totales | no disponible (checkpoint orbax de ~12 GB por modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos orbax sin cuantizar) |
| Idiomas soportados | no disponible (prompts de tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | orbax checkpoint (directorio `params/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se basa en pi05_base, una política VLA que combina un codificador visual con un transformer de política que predice bloques de acciones. El fine-tune es completo (todos los parámetros salvo el codificador visual, que permanece congelado) durante 2000 pasos con batch 32, learning rate pico de 2,5e-5, EMA de 0,99 y semilla 0. Se publican los pesos EMA del paso 2000.

Los datos de entrenamiento son demostraciones humanas procesadas de dos formas. En la variante Phantom, se eliminan las manos del operador con E2FGVI-HQ (ventana de 11 fotogramas, referencia cada 20 fotogramas, dilatación de máscara 4 veces, resolución 384×240 reducida a 320×200) y se superpone un render del robot en la pose correspondiente a la etiqueta de acción. En la variante EgoMimic se oscurecen los píxeles de brazos y se dibuja una línea roja de 3 px desde el codo hasta la punta de los dedos. El número de muestras varía por modelo: 10 897 para las tareas de vaso (25 demostraciones) y 2209 para barrido (5 demostraciones), con versiones Phantom propias reducidas a 3846 y 564 muestras respectivamente.

La entrada es una imagen de cámara de cabeza izquierda de 800×500 reducida a 320×200 más un vector de estado de 10 dimensiones (posición y dos columnas de la matriz de rotación del efector final en el marco base, más apertura de un dedo en metros). La salida es un bloque de 50 pasos de pose absoluta del efector final con señal de cierre de pinza, a 15 Hz.

## Capacidades

- Manipulación robótica de brazo único: colocación de objetos (vaso sobre posavasos) y barrido (bola de papel a recogedor) sobre el robot RBY1.
- Predicción de trayectorias de efector final en espacio cartesiano con control de pinza.
- Política condicionada por prompt de lenguaje (`pick up the cup and place it on the coaster`, `sweep the paper ball into the dustpan`).
- Procesamiento de imagen con preprocesado específico: en los modelos EgoMimic es obligatorio oscurecer el robot real y dibujar la línea roja antes de inferir.
- No soporta tool calling, agentes multi-paso, visión general, audio ni razonamiento de texto.
- Capacidades multilingües: no disponibles; los prompts de entrenamiento están en inglés.

## Casos de uso

- Evaluación comparativa de métodos de aumento de datos en robótica: los seis checkpoints sirven como líneas base para medir si una técnica nueva (por ejemplo, traducción de tokens) supera a Phantom o EgoMimic en las mismas tareas.
- Reproducción de experimentos de imitación con pocas demostraciones: con 5 demostraciones para barrido y 25 para vaso, el modelo permite estudiar regímenes de bajo dato.
- Despliegue en robot real RBY1 para tareas de pick-and-place: el servidor `serve_rby1.py` expone la política por puerto y el cliente envía imagen y estado a 15 Hz.
- Estudio de la brecha sim-to-real: el autor entrena con renders y evalúa con cámara real, de modo que el repo sirve para medir degradación por dominio visual.
- Investigación en preprocesado de imágenes para VLA: el código `egomimic/em_common.py` y el pipeline de eliminación de manos son reutilizables para otros robots.
- Docencia y prototipado de políticas VLA: los scripts de reset, verificación de equivalencia (`verify_equiv.py`) y ejemplos de cliente facilitan montar un banco de pruebas.

## Benchmarks y rendimiento

Resultados en simulación con la colocación de entrenamiento, semilla 0, ejecutando los primeros 10 de 50 pasos por consulta.

Tarea de vaso (25 colocaciones):

| Modelo | Sim. cerrado éxito (laxo) / elevación > 2 cm | Fondo real elevación > 2 cm | Error de posición en bucle abierto |
|---|---|---|---|
| `ph_ours_ee` | 4 / 8 | 17/25 | 0,52 cm |
| `em_ee` | 0 / – | 10/25 | – |
| `ph_phantom_ee` | 0 / 5 | 9/25 | 8,44 cm (referencia no comparable) |
| v7 (`ik_v7_ee`) | 0 / 3 | 9/25 | 0,70 cm |
| raw (`ik_raw_ee`) | 3 / 8 | 20/25 | 0,87 cm |

Tarea de barrido (5 colocaciones), formato completo / bola en recogedor / agarre del cepillo:

| Modelo | Sim. cerrado | Fondo real |
|---|---|---|
| `swap_ph_ours_ee` | 3 / 3 / 3 | 5 / 5 / 5 |
| `swap_em_ee` | 2 / 2 / 3 | 3 / 3 / 3 |
| `swap_ph_phantom_ee` | 0 / 0 / 0 | 0 / 0 / 0 |
| v7 (`swap_ik_tr_v7`) | 2 / 2 / 2 | 2 / 3 / 4 |
| raw (`swap_ik_raw`) | 3 / 3 / 3 | 2 / 3 / 4 |

El autor advierte que las pruebas de fondo real y bucle abierto usan imágenes con el mismo aspecto que las de entrenamiento Phantom, lo que favorece a esa variante, y que en fondo real la imagen deja de actualizarse tras el agarre.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada checkpoint orbax ocupa unos 12 GB, por lo que la inferencia requiere al menos esa cantidad más overhead de activaciones y codificador visual.
- GPU recomendadas: no especificadas por el autor; por tamaño de checkpoint, una GPU con 24 GB o más (RTX 4090, A100, H100) es el mínimo razonable.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) si el runtime de openpi lo permite; no confirmado en la información disponible.
- Opciones de despliegue: servidor propio `deploy/serve_rby1.py` sobre el stack openpi, con cliente que envía imagen y estado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: salida a 15 Hz (bloques de 50 pasos, ejecutando 10 por consulta en la evaluación); latencia real no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RBY1 pi05 baselines 1204 | no disponible (~12 GB checkpoint) | no disponible | VLA brazo único RBY1 | no disponible | Hugging Face |
| pi05_base (Physical Intelligence) | no disponible | no disponible | VLA base | no disponible | Referenciado como base |
| EgoMimic (Kareer et al. 2024) | no disponible | no disponible | Imitación con imágenes aumentadas | no disponible | Referencia metodológica |
| Phantom (baseline del autor) | no disponible | no disponible | Imitación con render de robot | no disponible | Referenciado en el repo |

No se dispone de datos de parámetros ni de benchmarks públicos de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha evaluado en dos tareas muy concretas (vaso y barrido) sobre el robot RBY1; no generaliza a otras tareas sin reentrenamiento.
- Las imágenes de entrenamiento contienen un robot renderizado, mientras que en real se ve el brazo físico; la brecha sim-to-real es el objeto del baseline y puede degradar el rendimiento.
- Las variantes Phantom no han visto la secuencia de aproximación desde la postura de reset, por lo que pueden no saber acercarse al objeto al arrancar.
- El modelo de barrido no suelta el cepillo solo: requiere parada manual tras introducir la bola en el recogedor.
- Los modelos EgoMimic exigen preprocesar cada fotograma en real (oscurecer el robot y dibujar la línea roja); alimentarlos con imagen cruda produce inferencias incorrectas.
- Los ficheros de normalización son específicos de cada modelo y no son intercambiables entre variantes Phantom y el resto.
- Riesgo de alucinación de acciones no evaluado; no hay datos de sesgos.
- Licencia no declarada en los metadatos: verificar términos antes de uso comercial.
- El repositorio no publica idiomas soportados ni pipeline; la integración requiere adaptar el cliente al protocolo de openpi.

## Enlaces

- Hugging Face: https://huggingface.co/Yuxuan224284/rby1-pi05-baselines-1204
- Repositorio relacionado (Phantom baseline): https://huggingface.co/Yuxuan224284/rby1-pi05-phantom-baseline-1203
- Repositorio relacionado (vaso v2): https://huggingface.co/Yuxuan224284/rby1-pi05-cup-coaster-v2-1129
- Repositorio relacionado (vaso sin hover): https://huggingface.co/Yuxuan224284/rby1-pi05-cup-nohover-1130
- Repositorio relacionado (vaso v7): https://huggingface.co/Yuxuan224284/rby1-pi05-cup-v7-1202
- Repositorio relacionado (barrido): https://huggingface.co/Yuxuan224284/rby1-pi05-swap-ee-1201
