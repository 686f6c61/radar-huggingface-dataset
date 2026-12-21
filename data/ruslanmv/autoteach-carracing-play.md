# ruslanmv/autoteach-carracing-play

## Resumen

`ruslanmv/autoteach-carracing-play` es un modelo de clasificación de imágenes orientado a control de videojuegos, publicado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI. Su tarea concreta es conducir el entorno CarRacing de Gymnasium (juego de carreras cenital en 2D) eligiendo la dirección de giro (de giro máximo a la izquierda a giro máximo a la derecha) a partir únicamente de la imagen del juego, a 50 decisiones por segundo. El acelerador y el freno no los decide el modelo, sino una regla de velocidad compartida con los conductores de comparación, por lo que el sistema es un conductor híbrido.

El modelo se entrenó con un enfoque de destilación maestro-alumno: un conductor maestro que lee el estado del circuito muestra el camino, y una red pequeña aprende a imitar el giro usando solo píxeles. La evaluación se realizó en bucle cerrado sobre 10 circuitos nuevos predeclarados, con 20 segundos por circuito, obteniendo una cobertura media del 58 % y un 0 % de tiempo sobre la hierba.

Es relevante como ejemplo reproducible de pipeline completo de IA para juegos (demostración, entrenamiento, empaquetado con manifiestos verificables y evaluación en bucle cerrado), más que como modelo de propósito general. El repositorio tiene 0 descargas y 0 likes, y el propio autor lo etiqueta como "test world", no como modelo recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal pequeña de clasificación de imágenes; detalles de capas no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: fotograma del juego; sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en `model.pth`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pth`) con manifiesto `student_manifest.json` con verificación de hash y carga segura |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, canales, resolución de entrada ni función de pérdida). Se sabe que es una red de clasificación de imágenes entrenada con PyTorch que recibe el fotograma del juego y produce una de las acciones discretas de giro, con una frecuencia de 50 Hz. El pipeline se construyó con BOT-MMORPG-AI: un conductor maestro (que lee el estado del circuito, no los píxeles) genera las demostraciones y un modelo alumno aprende a imitar el giro a partir de la imagen.

No se indica el número de tokens ni de fotogramas de entrenamiento, la composición del dataset, ni si se emplearon técnicas de refuerzo o ajuste fino posteriores. La evaluación se hizo en bucle cerrado sobre 10 circuitos nuevos con una regla predeclarada (cobertura mínima de 40 %, al menos 25 puntos por encima de conducir recto y como máximo 25 % de tiempo sobre hierba), y el veredicto fue PASS. El paquete incluye `play_manifest.json` (controles, límites de seguridad, evidencia y comando de reejecución) y ficheros `play-events-<track>.jsonl` con cada decisión, la confianza del modelo, la acción enviada y el progreso en el circuito.

## Capacidades

- Clasificación de imágenes en tiempo real: selecciona la acción de giro a partir del fotograma del juego a 50 decisiones por segundo.
- Conducción en bucle cerrado: el modelo controla el vehículo de forma autónoma dentro del entorno CarRacing de Gymnasium.
- Control híbrido: el giro lo decide el modelo; el acelerador y el freno provienen de una regla de velocidad compartida.
- Trazabilidad de decisiones: registra confianza y acción en ficheros JSONL por circuito.
- Empaquetado reproducible: manifiestos con límites de seguridad, evidencia y comando de reejecución.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Investigación en imitación para videojuegos: usar el paquete como referencia reproducible de destilación maestro-alumno en un entorno de control continuo, comparando la política aprendida con las líneas base de conductor recto y giro aleatorio.
- Evaluación de políticas en bucle cerrado: ejecutar el comando `devtools/play/carracing_play.py run` con semillas nuevas y registrar cobertura y tiempo sobre hierba para medir generalización a circuitos no vistos.
- Docencia y divulgación de IA para juegos: el modelo y los vídeos de evidencia sirven para explicar el ciclo completo de observación, acción y evaluación en un entorno Gymnasium estándar.
- Desarrollo de la app BOT-MMORPG-AI: el paquete funciona como caso de prueba del runtime de reproducción (Model Store, sección Runnable, botón Play) antes de publicar modelos recomendados.
- Auditoría de decisiones de un agente: los ficheros `play-events.v1` permiten analizar en qué fotogramas el modelo tiene baja confianza o comete errores de giro, útil para depurar el pipeline de entrenamiento.
- Pruebas de integración de carga segura de pesos: el manifiesto con verificación de hash y carga segura permite validar el flujo de distribución de modelos del proyecto sin riesgo de pesos manipulados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (10 circuitos nuevos, 20 segundos cada uno, bucle cerrado):

| Conductor | Cobertura del circuito | Tiempo sobre hierba |
|---|---|---|
| Este modelo (giro desde la imagen) | 58 % | 0 % |
| Conducir recto | 8 % | 70 % |
| Giro aleatorio | 5 % | 79 % |
| Maestro (lee el circuito, no se distribuye) | 79 % | 0 % |

Veredicto: PASS según la regla predeclarada (al menos 25 puntos por encima de conducir recto, cobertura mínima del 40 % y como máximo 25 % sobre hierba). El autor señala que el modelo es más lento que el maestro y que ningún conductor completa una vuelta en 20 segundos. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo es una red pequeña de clasificación de imágenes, por lo que se espera que quepa en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponible; al ser un modelo pequeño de visión para un entorno 2D, no requiere aceleradores de datacenter (A100, H100).
- GPU consumer: previsiblemente compatible con cualquier GPU con soporte PyTorch, incluida una RTX 4090 o inferiores; no se especifica el mínimo.
- Opciones de despliegue: ejecución mediante el script del proyecto `devtools/play/carracing_play.py` y, según la model card, desde el runtime de reproducción de BOT-MMORPG-AI (Model Store → Runnable → Play, "coming in the app's Play runtime"). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el modelo decide 50 veces por segundo en el bucle de juego, lo que implica una latencia por decisión inferior a 20 ms en el entorno de evaluación; no se publican mediciones de hardware concretas.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con las mismas características (clasificador de imágenes para CarRacing con evaluación en bucle cerrado y licencia MIT). La comparación disponible es contra las líneas base del propio autor incluidas en la tabla de benchmarks: conductor recto (8 % de cobertura, 70 % sobre hierba), giro aleatorio (5 %, 79 %) y el maestro no distribuido (79 %, 0 %). Frente a ellos, el modelo multiplica por más de siete la cobertura del conductor recto y elimina el tiempo sobre hierba, a costa de quedar 21 puntos por debajo del maestro.

## Limitaciones y advertencias

- El autor lo clasifica explícitamente como "test world": un mundo de prueba sencillo, no un modelo recomendado para producción.
- El control es híbrido: el modelo solo decide el giro; el acelerador y el freno dependen de una regla externa, por lo que no es un agente completamente aprendido.
- Rendimiento limitado: 58 % de cobertura frente al 79 % del maestro y ningún conductor completa una vuelta en los 20 segundos de evaluación.
- Generalización acotada: la evaluación se hizo sobre 10 circuitos nuevos, pero dentro del mismo entorno CarRacing de Gymnasium; no hay evidencia fuera de ese dominio.
- Sin datos sobre sesgos, alucinación o idiomas porque el modelo no procesa texto; estas categorías no aplican.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el modelo depende del entorno CarRacing de Gymnasium (también MIT) y de la app BOT-MMORPG-AI para su reproducción práctica.
- El runtime de reproducción en la app BOT-MMORPG-AI estaba anunciado como "coming", por lo que la ejecución desde la interfaz puede no estar disponible en el momento de la consulta.
- Repositorio sin tracción: 0 descargas y 0 likes, sin revisión externa conocida.
- No se publican detalles de arquitectura ni del dataset de entrenamiento, lo que dificulta la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-carracing-play
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Entorno CarRacing de Gymnasium: https://gymnasium.farama.org/environments/box2d/car_racing/
- Vídeo de evidencia (referenciado en la model card): `evidence.mp4` dentro del repositorio del modelo
