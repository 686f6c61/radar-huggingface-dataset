# Superstar111/pi05-yam-sharpa-knot14-video1000-h50-10k

## Resumen

π0.5 two-arm knot student es una política de visión-lenguaje-acción (VLA) derivada de π0.5, el modelo base desarrollado por Physical Intelligence, y afinada mediante el framework openpi por el usuario Superstar111. El modelo está especializado en una única tarea robótica: atar un nudo de as de guía en una cuerda que parte de una posición en arco sobre la mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total).

El checkpoint corresponde al paso 10.000 de entrenamiento, resultado de dos tramos consecutivos sobre el modelo `pi05_base` de openpi. Se entrenó exclusivamente en simulación con 1.000 trayectorias exitosas de la tarea y no se ha ejecutado en un robot real. Su relevancia es acotada: sirve como referencia de cómo se comporta una política VLA de horizonte largo en una tarea de manipulación diestra con dos brazos y manos de muchos grados de libertad, y como evidencia negativa sobre la dificultad de transferir políticas de nudos desde simulación.

El resultado publicado en la propia model card es contundente: cero nudos reales de 33 inicios evaluados en simulación. La ficha describe, por tanto, un experimento reproducible más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer multimodal con entrada de estado discreta y salida de acciones en chunks |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el estado discreto se limita a 512 tokens según la config de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la tarea se define con un único comando en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible en el repositorio; el modelo base remite a los términos de openpi / Physical Intelligence |
| Formato de pesos | parámetros de openpi (checkpoint `params/`, pesos EMA), más `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se entrena con la config `pi05_knot_h50`: π0.5 con entrada de estado discreta (máximo 512 tokens), horizonte de acción de 50 pasos a 10 Hz y anchura de acción de 56. Las proyecciones de acción del modelo base se ensancharon de 32 a 56 conservando sus valores, para acomodar las 56 articulaciones de los dos brazos con manos Sharpa Wave. El entrenamiento usa AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64, repartido en cuatro GPU H200.

El entrenamiento se dividió en dos tramos con reinicio de warm-up y decaimiento coseno propio. El tramo 1 cubrió 6.000 pasos desde `pi05_base` con tasa de aprendizaje de 5e-5 a 5e-6 y 500 pasos de warm-up. El tramo 2 cubrió 4.000 pasos adicionales desde el paso 5.999 del tramo 1, con tasa de 3e-5 a 3e-6 y 200 pasos de warm-up, hasta el total de 10.000.

Los datos son 1.000 trayectorias simuladas exitosas. 300 las generó un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, apoyándose en vídeos humanos de atado de nudos para los datos "video". Las otras 700 se recogieron después con el controlador final del agente desde nuevos inicios de cuerda, aceptadas por el mismo chequeo de nudo. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas, con trazado de rayos de ambos robots y la cuerda sobre fotografías de la mesa del laboratorio, en tres vistas (cámara de cabeza y una por muñeca), a 284 x 160 píxeles y JPEG de calidad 95. En total, 892.265 filas de entrenamiento, cada una con un chunk de 50 filas de objetivos articulares.

## Capacidades

- Generación de acciones motoras para dos brazos YAM con manos Sharpa Wave de 56 articulaciones en total, a partir de observaciones visuales de tres cámaras y del estado articular.
- Ejecución de una única instrucción de lenguaje fija durante todo el episodio: "tie an overhand knot in the rope".
- Política de horizonte largo: predice chunks de 50 acciones a 10 Hz y se consulta cada 50 pasos.
- Entrada de estado discreta tokenizada (hasta 512 tokens).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, diálogo multilingüe ni modo thinking.
- No se documentan capacidades de visión general más allá de las tres vistas de cámara del entorno simulado.

## Casos de uso

- Investigación en manipulación diestra con dos brazos: el checkpoint sirve como punto de partida para estudiar por qué una política VLA entrenada con 1.000 trayectorias no generaliza a nudos reales en simulación, y para diagnosticar fallos de contacto y agarre.
- Reproducción de experimentos VLA: el repositorio incluye `RUN_INFO.txt`, `norm_stats.json` y `SHA256SUMS`, lo que permite reproducir el pipeline de openpi con la config `pi05_knot_h50` y verificar la integridad de los pesos.
- Evaluación de pipelines de datos sintéticos: permite medir el impacto de re-renderizar trayectorias con trazado de rayos sobre fotografías reales frente a otros esquemas de aumento, comparando con los modelos "clean" entrenados en paralelo.
- Estudio de controladores autónomos como generadores de datos: los datos provienen de un agente de código que construyó un controlador desde una descripción de una frase, lo que convierte el checkpoint en material para evaluar la calidad de datos generados automáticamente.
- Referencia para tareas de deformables: el protocolo de evaluación (chequeo de nudo con al menos 3 cruces vistos desde arriba, sin mano sujetando la cuerda al final, 10 pasos finales estables) es reutilizable para comparar políticas en tareas de cuerdas.
- Base para experimentos de transferencia sim-a-real: aunque el modelo no se ha probado en un robot real, su arquitectura y normalización son un punto de partida para estudiar qué falla al trasladar políticas de nudos a hardware físico.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Nudos reales en simulación | 0 de 33 inicios evaluados |
| Inicios de evaluación | 50 planificados; 33 juzgados, 17 no evaluados |
| Protocolo | Bucle cerrado en MuJoCo-Warp con los dos robots y la cuerda, 2.000 pasos máximos (200 s), consulta cada 50 pasos, acciones sin recortar |
| Criterio de nudo | Nudo de as de guía estable en los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final, inicio sin nudo |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del tamaño de los pesos en el formato de openpi.
- GPU de entrenamiento: 4 x H200 por tramo, según la model card.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint, se requiere al menos una GPU con memoria suficiente para los pesos más el estado de inferencia del modelo VLA, pero no se especifica.
- ¿Cabe en GPU de consumo? No disponible. El tamaño de 12,4 GB sugiere que podría caber en GPUs de 24 GB o más si el runtime lo permite, pero no hay confirmación.
- Opciones de despliegue: openpi (framework oficial); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un VLA de robótica.
- Latencia y throughput: no disponibles; el control se ejecuta a 10 Hz con consultas cada 50 pasos, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible | 0/33 nudos en simulación | no disponible (base openpi) | Hugging Face, 0 descargas |
| π0.5 base (openpi, Physical Intelligence) | no disponible | no disponible | Modelo generalista, sin resultados específicos de nudos publicados aquí | términos de openpi | openpi |
| Modelos "clean" del mismo autor (otra ejecución del agente) | no disponible | no disponible | No disponible | no disponible | No referenciados con enlace en la información disponible |

No hay datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Resultado principal: cero nudos reales de 33 inicios evaluados en simulación; el modelo no completa la tarea en el protocolo publicado.
- Solo simulación: no se ha ejecutado en un robot real; la propia model card lo indica.
- Evaluación incompleta: 17 de los 50 inicios planificados no se evaluaron, por lo que la muestra es parcial.
- Una única tarea y un único comando en inglés; no hay evidencia de generalización a otras instrucciones, objetos o entornos.
- Datos de entrenamiento generados por un controlador autónomo, no por demostraciones humanas directas; la calidad y diversidad de las trayectorias depende de ese controlador.
- La cámara de muñeca izquierda se colocó en la imagen especular de la derecha y no se ha medido en un robot, lo que introduce un posible desajuste visual en hardware real.
- Licencia no declarada en el repositorio; el uso comercial queda sujeto a los términos del modelo base openpi de Physical Intelligence, que deben consultarse por separado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser una política de acción, el riesgo relevante es de fallo de contacto y agarre, no de texto.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video1000-h50-10k
- openpi (framework de entrenamiento): https://github.com/Physical-Intelligence/openpi
