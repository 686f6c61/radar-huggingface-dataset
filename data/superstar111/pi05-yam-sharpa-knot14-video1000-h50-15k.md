# Superstar111/pi05-yam-sharpa-knot14-video1000-h50-15k

## Resumen

π0.5 two-arm knot student es un checkpoint de política robótica (vision-language-action, VLA) obtenido mediante fine-tuning del modelo base π0.5 de Physical Intelligence con el framework openpi. Lo publica el usuario Superstar111 en Hugging Face y está especializado en una única tarea: atar un nudo de as de guía (overhand knot) con una cuerda que parte de una posición en arco sobre la mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total).

El modelo resuelve el problema de mapear observaciones visuales multimodales (tres vistas de cámara) y estado discreto de las articulaciones a secuencias de comandos motrices de 50 pasos a 10 Hz. Es relevante como ejemplo de fine-tuning de un VLA generalista a una tarea de manipulación diestra muy específica, y por documentar con transparencia un resultado modesto en simulación: 1 nudo real de 33 inicios evaluados.

El checkpoint presentado es el final del tercer tramo de entrenamiento (15.000 pasos totales), con decaimiento de learning rate. Todo el entrenamiento y la evaluación se han realizado exclusivamente en simulación (MuJoCo-Warp); no se ha probado en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer con entrada de estado discreta y horizonte de acción |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens máximos para la entrada de estado discreta (no se especifica la ventana del componente lingüístico) |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento, pesos EMA) |
| Idiomas soportados | no disponible (comandos en inglés en los ejemplos de la model card) |
| Licencia | no disponible (sujeta a los términos del modelo base pi05_base de Physical Intelligence) |
| Formato de pesos | parámetros openpi (checkpoint/params) con norm_stats.json y SHA256SUMS; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de π0.5 (pi05_base) de Physical Intelligence y se ajusta con la configuración `pi05_knot_h50` de openpi: π0.5 con entrada de estado discreta (máximo 512 tokens), horizonte de acción de 50 pasos a 10 Hz y anchura de acción de 56 (las proyecciones de acción del modelo base se ampliaron de 32 a 56 conservando sus valores). El entrenamiento usa AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64.

Los datos son 1.000 trayectorias simuladas exitosas de la tarea. 300 fueron generadas por un agente de programación autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, trabajando con vídeos humanos de atado de nudos; las otras 700 se recogieron después con el controlador final del agente desde nuevos inicios de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas (trazado de rayos sobre fotografías de la mesa) en tres vistas: cámara de cabeza y una cámara en cada muñeca, con imágenes de 284 x 160 en JPEG calidad 95. En total, 892.265 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos articulares. El entrenamiento se dividió en tres tramos con reinicio de warm-up y decaimiento coseno propio: 6.000 pasos (5e-5 a 5e-6, 500 de warm-up, 4 GPU H200), 4.000 pasos (3e-5 a 3e-6, 200 de warm-up) y 5.000 pasos (2e-5 a 2e-6, 100 de warm-up), siempre partiendo del checkpoint final del tramo anterior.

## Capacidades

- Generación de acciones motoras de 50 pasos a 10 Hz para dos brazos YAM con manos Sharpa Wave (56 articulaciones).
- Percepción visual multimodal con tres cámaras (cabeza y dos muñecas) a resolución 284 x 160.
- Condicionamiento por comando lingüístico: una única instrucción para todo el episodio ("tie an overhand knot in the rope").
- Entrada de estado discreta de las articulaciones (hasta 512 tokens).
- Ejecución en bucle cerrado: el modelo se consulta cada 50 pasos y se ejecutan las 50 filas predichas sin recorte.
- Especialización en una tarea de manipulación diestra con deformables (cuerda), incluyendo cruces y liberación final.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación de deformables: reproducir el protocolo de evaluación en MuJoCo-Warp para estudiar el atado de nudos con dos brazos y comparar variantes de checkpoint.
- Fine-tuning de VLAs generalistas: usar este checkpoint como referencia de cómo adaptar pi05_base a una tarea concreta con openpi (configuración `pi05_knot_h50`, horizonte 50, anchura 56).
- Generación de datos sintéticos: el pipeline de re-renderizado (trazado de rayos sobre fotografías de la mesa, tres vistas) sirve como plantilla para aumentar datasets de robótica.
- Estudio de controladores autónomos: analizar las 1.000 trayectorias generadas por el agente de programación y su controlador para tareas de manipulación con una descripción de una frase.
- Benchmark de evaluación de nudos: reutilizar el criterio de nudo real (10 pasos finales, al menos 3 cruces vistos desde arriba, sin mano sujetando la cuerda) como métrica objetiva.
- Docencia y divulgación: ejemplo reproducible de entrenamiento por tramos con decaimiento coseno y EMA en 4 GPU H200 para políticas VLA pequeñas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Nudos reales en simulación | 1 de 33 inicios evaluados (de 50 en cola; 17 no evaluados) |
| Protocolo | Bucle cerrado en MuJoCo-Warp, 3 vistas renderizadas con el mismo código que las imágenes de entrenamiento, consulta cada 50 pasos, máximo 2.000 pasos (200 s) |
| Criterio de éxito | Nudo de as de guía sostenido en los últimos 10 pasos, al menos 3 cruces vistos desde arriba al final, ninguna mano sujetando la cuerda y que el inicio no fuese ya un nudo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior orientativa del espacio en disco de los pesos.
- GPU recomendadas: no se especifican para inferencia; el entrenamiento usó 4 GPU H200 por tramo.
- ¿Cabe en GPU de consumo? No disponible; no se indica el tamaño de parámetros ni requisitos de memoria.
- Opciones de despliegue: openpi (framework oficial de Physical Intelligence) con el checkpoint `checkpoint/params` y `norm_stats.json`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control opera a 10 Hz con consultas cada 50 pasos, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | 512 tokens de estado | 1 nudo real de 33 en simulación | no disponible (términos de pi05_base) | Hugging Face, 0 descargas |
| pi05_base (Physical Intelligence) | no disponible | no disponible | no disponible | términos de openpi | openpi / Physical Intelligence |
| Otros checkpoints openpi de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulación; no se ha ejecutado en un robot real.
- Rendimiento muy bajo en la tarea: 1 nudo real de 33 inicios evaluados; 17 de los 50 inicios en cola ni siquiera se evaluaron.
- Especialización extrema: solo ata un nudo de as de guía desde una posición en arco concreta; no generaliza a otras tareas ni a otras configuraciones de cuerda.
- Dependencia del simulador: las cámaras se renderizan con el mismo código que generó las imágenes de entrenamiento, lo que puede inflar el rendimiento respecto a un entorno real.
- La cámara de muñeca izquierda se sitúa en la imagen especular de la derecha y no se ha medido en un robot, lo que introduce incertidumbre en la correspondencia real.
- Licencia no disponible: el uso comercial queda sujeto a los términos de pi05_base y openpi, que deben consultarse.
- Riesgo de alucinación motora: al ejecutar las 50 filas predichas sin recorte, una predicción errónea puede producir movimientos no seguros.
- Sin datos de sesgos, idiomas ni cuantizaciones; no apto para producción sin validación adicional.
- Repositorio sin descargas ni likes; sin garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video1000-h50-15k
- openpi (framework): https://github.com/Physical-Intelligence/openpi
- Physical Intelligence (modelo base pi05_base): https://www.physicalintelligence.company/
