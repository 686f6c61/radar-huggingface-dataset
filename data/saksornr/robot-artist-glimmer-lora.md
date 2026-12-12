# saksornr/robot-artist-glimmer-lora

## Resumen

Robot Artist · Glimmer in oils es un adaptador LoRA de rango 16 que se aplica sobre el modelo multimodal Muse Glimmer 30B (de meta-models) para convertir instrucciones de texto libre en pinturas simuladas mediante un brazo robótico UR5e. Lo desarrolla el usuario saksornr como experimento para la White Circle Halo Competition y combina tres piezas: el adaptador LoRA sobre las capas 48-51 del backbone lingüístico, un decodificador aprendido que transforma features de tokens en un lienzo de 192 × 192 píxeles y una cabeza de pincel que asigna geometría de trazo y mezclas de pigmento (rojo, amarillo, azul, blanco y negro).

El interés técnico del proyecto no está en la generación de imágenes al uso, sino en el puente entre lenguaje y control motor: cada pintura se materializa como 7.056 trazos simulados, con los seis ángulos articulares del UR5e calculados por un simulador que deposita pintura en el punto de contacto del pincel. El adaptador se entrenó con un único H100 de 80 GB y el dataset `saksornr/robot-artist-ur5e-v1`, y el repositorio incluye 18 pares de adaptador y decodificador guardados (paso 8.000 en la raíz y checkpoints intermedios cada 500 pasos).

Es relevante ahora porque demuestra un caso poco habitual de LoRA sobre un modelo de 30B: no para ajustar estilo lingüístico, sino para alinear representaciones internas con una salida estructurada de bajo nivel (geometría de trazo y mezcla de color) que un robot puede ejecutar. La model card reporta una mejora media de 3,98 puntos sobre el modelo base sin adaptador en un conjunto de 53 prompts no vistos, con un intervalo bootstrap del 95 % de 2,21 a 5,91.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Muse Glimmer 30B; decodificador de canvas aprendido + cabeza de pincel + simulador UR5e |
| Parámetros totales | No disponible para el adaptador (rango 16 sobre 20 proyecciones en capas 48-51); modelo base de 30B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la model card menciona inferencia en BF16 en CPU y builds CUDA 13.0 en GPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); bundle de inferencia en ZIP con `brush.pt` y decodificador compañero |
| Rango LoRA | 16 |
| Capas adaptadas | 48-51 (20 proyecciones) |
| Resolución de salida | Canvas de 192 × 192 píxeles |
| Trazos por pintura | 7.056 trazos simulados |
| Hardware de entrenamiento | 1 × H100 de 80 GB |
| Tamaño del repo | 2,0 GB |
| Checkpoints incluidos | 18 pares adaptador/decodificador (paso 8.000 + 100, 250 y cada 500 hasta 7.500) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que modifica 20 proyecciones en las capas 48-51 del backbone lingüístico de Muse Glimmer 30B. Sobre las features de tokens resultantes se aplica un decodificador entrenado de forma separada que produce el canvas de 192 × 192, y opcionalmente una red de detalle que lo refina (solo disponible en el checkpoint del paso 8.000). La cabeza de pincel traduce la representación del canvas en geometría de trazo y mezclas de los cinco pigmentos. Finalmente, un simulador del UR5e calcula los seis ángulos articulares y deposita la pintura en el punto de contacto del pincel.

El entrenamiento se realizó con un único H100 de 80 GB sobre el dataset `saksornr/robot-artist-ur5e-v1`. La model card no detalla el número de tokens ni la composición exacta del dataset, pero sí indica que el modelo vio repetidamente las pinturas de referencia durante el entrenamiento y puede reproducir detalles de esas obras; no se proporciona imagen de referencia en inferencia por texto. El proyecto incluye además una ruta alternativa de reconstrucción solo de imagen que usa la torre de visión de Glimmer y el mismo pincel, saltándose el LoRA lingüístico. La evaluación se hizo con un juez basado en la misma familia Glimmer con LoRA desactivado, con una recompensa de 100 puntos ponderada al 90 % por el juez, 3 % por estructura y 7 % por paleta.

## Capacidades

- Generación de pinturas simuladas a partir de prompts de texto libre, sin lista fija de sujetos.
- Producción de trayectorias de pincel ejecutables por un UR5e: geometría de trazo y seis ángulos articulares por trazo.
- Mezcla de pigmentos limitada a cinco colores base (rojo, amarillo, azul, blanco y negro).
- Red de detalle opcional para refinar el canvas (solo en el checkpoint del paso 8.000).
- Reconstrucción solo de imagen mediante la torre de visión de Glimmer y el pincel entrenado, sin pasar por el LoRA.
- Control de aspecto de salida: cuadrado, retrato, alargado o apaisado.
- Modo comparativo con `--disable-adapter` para evaluar el modelo base sin adaptador.
- Procesamiento por lotes de prompts mediante `--batch` con un JSON de entrada.
- Ejecución en CPU (BF16, seis hilos en un Xeon con 80 GiB asignados) además de GPU.

## Casos de uso

- Investigación en robótica artística: el adaptador permite estudiar cómo un modelo lingüístico de 30B puede alinearse con una salida motora estructurada (trazos y ángulos articulares), sirviendo de base para experimentos de lenguaje-a-acción en manipuladores.
- Simulación de pintura robótica en entornos educativos: con el simulador UR5e incluido se pueden reproducir las 7.056 pinceladas por lienzo y visualizar las seis articulaciones en el visor HTML, útil para docencia de cinemática y planificación de trayectorias.
- Generación de arte procedural reproducible: cada salida es determinista en estructura (canvas, trazos, mezclas) y se puede archivar y comparar entre checkpoints, lo que facilita estudios de evolución del entrenamiento.
- Evaluación de adaptadores LoRA sobre modelos grandes: los 18 checkpoints guardados permiten medir el efecto del número de pasos sobre una tarea concreta con el mismo prompt y el mismo juez.
- Prototipado de pipelines texto-a-acción: el bundle portátil (`glimmer-oils-portable.zip`) y el script `paint.sh` permiten montar un servicio de generación de instrucciones de pintura sin infraestructura propia más allá del modelo base.
- Reconstrucción de imágenes existentes: la ruta `brush_vision repaint` convierte una imagen en instrucciones de pincel con el mismo brazo, útil para digitalizar obra física en un formato ejecutable por robot.
- Comparación de estilos controlada: el modo `--disable-adapter` permite generar la misma escena con y sin LoRA para aislar el efecto del adaptador en la composición.

## Benchmarks y rendimiento

La model card reporta una comparación pareada con el mismo decodificador, etapa de detalle, pincel y 7.056 trazos por pintura, usando un juez de la familia Glimmer con LoRA desactivado. La recompensa es sobre 100 puntos.

| Conjunto de evaluación | N | LoRA off | LoRA on | Victorias |
|---|---:|---:|---:|---:|
| No vistos por LoRA ni pincel | 53 | 36,48 | 40,46 | 36 |
| Obras de museo en ese subconjunto | 26 | 30,55 | 31,03 | 13 |
| Ilustraciones en ese subconjunto | 27 | 42,19 | 49,54 | 23 |
| Todos los no vistos por LoRA | 64 | 36,47 | 40,63 | 45 |
| Obras familiares con enunciado retenido | 3 | 43,43 | 47,28 | 2 |

La ganancia estricta fue de 3,98 puntos con intervalo bootstrap pareado del 95 % de 2,21 a 5,91. El intervalo del subconjunto de museo cruza cero. Once obras habían aparecido en el entrenamiento del pincel anterior. Ambos lados truncaron los mismos 19 prompts largos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entrenamiento: una GPU H100 de 80 GB (según la model card).
- Inferencia en GPU: no se especifica VRAM exacta; el modelo base es de 30B y la model card menciona builds de PyTorch con CUDA 13.0.
- Inferencia en CPU: probada con seis hilos en un Xeon con soporte BF16 y 80 GiB de memoria asignada.
- GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras GPU consumer.
- Despliegue: scripts propios (`paint.sh`, `python -m training.brush_vision`, `python -m training.canvas_replay`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el adaptador y el bundle ocupan 2,0 GB; el modelo base Glimmer 30B se descarga por separado.
- Latencia y throughput: no disponibles.
- Entorno: Linux, Python 3.12, dependencias en `requirements.txt`, verificación de integridad con `SHA256SUMS`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para texto-a-trazo robótico sobre modelos de 30B). Como referencia interna del propio proyecto, la model card menciona dos variantes relacionadas del mismo autor: el adaptador de rejilla `saksornr/robot-artist-glimmer-grid`, que produce programas de paleta, y el controlador de tres modos `saksornr/robot-artist-atelier`.

## Limitaciones y advertencias

- Los sujetos no familiares pueden producir composiciones borrosas o incorrectas; la propia model card cita los estudios de harbor, heron y glasshouse como ejemplos.
- El modelo puede reproducir detalles de las pinturas de referencia vistas durante el entrenamiento, lo que supone un riesgo de memorización y de solapamiento con obra existente.
- La paleta está restringida a cinco pigmentos (rojo, amarillo, azul, blanco y negro), lo que limita la fidelidad cromática.
- Solo el checkpoint del paso 8.000 admite la red de detalle; los checkpoints intermedios no.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; además, el modelo base Muse Glimmer 30B tiene sus propias condiciones.
- El idioma soportado es únicamente inglés.
- La evaluación se apoya en un juez de la misma familia Glimmer con LoRA desactivado y en una ponderación heurística (90 % juez, 3 % estructura, 7 % paleta); es un proxy de preferencia humana, no una métrica objetiva.
- El intervalo de confianza del subconjunto de museo cruza cero, de modo que la mejora en ese dominio no es concluyente.
- Se truncaron 19 prompts largos en ambos lados de la comparación, lo que puede afectar a la equidad de la evaluación.
- El proyecto está pensado como experimento de competición, con 0 descargas y 0 likes en el momento de la consulta, y sin garantías de mantenimiento.
- Requiere Linux y Python 3.12; no se documenta soporte en Windows ni macOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/robot-artist-glimmer-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Dataset de entrenamiento: https://huggingface.co/datasets/saksornr/robot-artist-ur5e-v1
- Reproducciones de las seis articulaciones: https://saksornr-robot-artist-guide.static.hf.space/paintings/index.html
- Bundle de inferencia: https://huggingface.co/saksornr/robot-artist-glimmer-lora/resolve/main/glimmer-oils-portable.zip?download=true
- Colección Robot Artist: https://huggingface.co/collections/saksornr/robot-artist-with-meta-muse-glimmer-6b1d4e5e09012bdd9f175c15
- Checkpoints intermedios: https://huggingface.co/saksornr/robot-artist-glimmer-lora/tree/main/weights
- Informe de evaluación con detalle: evaluation/detail/report.md (en el repositorio)
- Informe de la ejecución inicial sin detalle: evaluation/initial/report.md (en el repositorio)
- Adaptador de rejilla: https://huggingface.co/saksornr/robot-artist-glimmer-grid
- Controlador de tres modos: https://huggingface.co/saksornr/robot-artist-atelier
