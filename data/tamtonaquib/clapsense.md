# tamtonaquib/clapsense

## Resumen

ClapSense es un modelo de estimación acústica de salas publicado por tamtonaquib que, a partir de una grabación de 4 segundos y 16 kHz mono de una sola palmada o chasquido, predice el tiempo de reverberación RT60 en las bandas de 500 Hz, 1 kHz y 2 kHz (además del promedio de banda media), la clase de escala de la sala (5 clases), el estilo de superficie (4 clases) y la relación señal-ruido del evento. El modelo se distribuye como ONNX de 15,97 MB en FP32 y está pensado para ejecutarse en CPU, en Hugging Face Spaces o en un portátil.

Técnicamente es un ensemble de 3 miembros de una red multitarea compacta de CNN 2D más BiGRU, con 1.326.703 parámetros por miembro. El entrenamiento se hizo con 48.000 salas y clips sintéticos generados con pyroomacoustics, y la evaluación final se realizó sobre respuestas al impulso reales medidas en MIT IR Survey (268 salas) y OpenAIR (21 salas), nunca usadas en entrenamiento.

Es relevante ahora porque demuestra que una tarea de análisis acústico normalmente reservada a instrumentación especializada y estimadores T30 de Schroeder puede resolverse con un modelo de bolsillo, licencia Apache-2.0 y coste de entrenamiento de aproximadamente 2,31 dólares en créditos de una única instancia AWS g6e.2xlarge durante unos 62 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2D (4 bloques convolucionales, 32/64/128/192 canales, BatchNorm + SiLU) + BiGRU de 2 capas (96 ocultas) con pooling por atención, media y máximo, seguido de MLP compartido y cinco cabezas multitarea; ensemble de 3 miembros |
| Parametros totales | 1.326.703 por miembro; 3.980.109 en el ensemble de 3 miembros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; ventana de audio de 4 segundos (251 tramas con hop 256 a 16 kHz, n_fft 1024) |
| Tipos de cuantizacion | no disponible; se publican pesos ONNX en FP32 (15,97 MB) |
| Idiomas soportados | no aplicable (modelo de audio); no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

La entrada se procesa como espectrograma log-mel de 64 bins con n_fft 1024, hop 256, ventana de 4 segundos a 16 kHz, 251 tramas, dB normalizado por pico, recortado a -80 dB y dividido entre 20. Sobre esa representación actúan cuatro bloques convolucionales 2D (32, 64, 128 y 192 canales) con BatchNorm y activación SiLU; la dimensión frecuencial se colapsa mediante pooling y la secuencia temporal pasa por un BiGRU de 2 capas con 96 unidades ocultas. La agregación temporal combina atención, media y máximo antes de un MLP compartido que alimenta cinco cabezas: RT60 por bandas y banda media, clase de escala de la sala, clase de estilo de superficie y SNR. El ensemble promedia 3 semillas en el espacio de log-RT60 y en el espacio de probabilidades.

El entrenamiento empleó 48.000 clips y salas sintéticas, 4.000 de validación y 4.000 de test. Las salas se generaron con pyroomacoustics mediante el método de fuentes imagen a partir de 46 tablas de absorción de materiales y dimensiones aleatorias repartidas en cinco clases de escala; las fuentes de palmada fueron sintéticas (clap, snap, knock, pop) con ruido coloreado, zumbido, ecualización de micrófono de teléfono, saturación suave y ganancia aleatoria. Las etiquetas son T30 de banda media medido con el método de Schroeder sobre cada RIR, junto con la clase de escala, la clase de superficie derivada de la absorción y la SNR conocida. Se usó AdamW, 32 épocas por semilla, calendario coseno, SpecAugment y pesos EMA.

## Capacidades

- Estimación de RT60 en las bandas de 500 Hz, 1 kHz y 2 kHz, más el promedio de banda media, a partir de una sola palmada o chasquido.
- Clasificación de escala de sala en 5 clases y clasificación de estilo de superficie en 4 clases.
- Estimación de la SNR entre la palmada y el ruido de fondo.
- Intervalos de confianza calibrados mediante conformal split sobre 4.000 clips de validación: coberturas empíricas del 79,6 % (80 %), 89,8 % (90 %) y 94,4 % (95 %) con anchuras medianas de 0,065 s, 0,096 s y 0,126 s.
- Robustez declarada ante ruido: MAE de RT60 de 0,0531 s con SNR 0-10 dB, 0,0285 s con 10-20 dB, 0,0233 s con 20-30 dB y 0,0202 s con 30-60 dB.
- Inferencia en CPU mediante onnxruntime; el repositorio incluye `clapsense.py` con carga de audio, extracción de características log-mel y predicción, y `clapsense.json` con la receta exacta de características.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, modo de pensamiento ni capacidades de agente.

## Casos de uso

- Exploración rápida de acústica de salas: grabar una palmada en un aula, oficina o estudio y obtener RT60 por bandas con intervalo del 90 % para decidir si hace falta tratamiento acústico, sin instrumentación dedicada.
- Comparación de salas o plantas de un edificio: ejecutar el modelo sobre clips de distintos espacios y ordenarlos por RT60 y clase de escala para identificar zonas con reverberación problemática.
- Pruebas de calidad de micrófono y de llamadas: combinar la estimación de SNR y de RT60 para detectar micrófonos o rutas de audio que degradan la inteligencia de voz en entornos reverberantes.
- Docencia sobre reverberación y curvas de decaimiento: usar las predicciones con intervalos calibrados para ilustrar la relación entre absorción, volumen y RT60 en prácticas de acústica.
- Demos en vivo con micrófono de teléfono o portátil: el modelo ONNX en CPU y el Space `clapsense-demo` permiten demostraciones interactivas sin GPU.
- Filtrado previo en pipelines de audio: usar el RT60 estimado como señal de entrada para activar o ajustar desreverberación, cancelación de eco o mejora de voz en una etapa posterior.
- Selección de escenas para grabación o monitorización: clasificar automáticamente clips de campo por escala de sala y estilo de superficie antes de un análisis más costoso.

## Benchmarks y rendimiento

Conjunto de test sintético retenido (4.000 clips):

| Metrica | Valor |
|---|---|
| MAE de RT60 | 0,0280 s |
| Error absoluto mediano de RT60 | 0,0146 s |
| R² de RT60 | 0,9921 |
| MAE relativo de RT60 (RT >= 0,15 s) | 4,16 % |
| Exactitud de escala de sala | 85,0 % |
| Exactitud de estilo de superficie | 85,7 % |
| MAE de SNR de la palmada | 2,02 dB |

Respuestas al impulso reales retenidas (RIR reales convolucionadas con palmadas sintéticas en cuatro condiciones: 25 dB, 40 dB, 10 dB y doble palmada a 20 dB):

| Dataset | Clips | Modelo MAE | Mediana AE | Pearson r | Línea base DSP clásica |
|---|---|---|---|---|---|
| MIT IR Survey (268 salas) | 1.072 | 0,0548 s | 0,0305 s | 0,958 | 0,4351 s en su 54,5 % de clips con éxito |
| OpenAIR (21 salas) | 84 | 0,1706 s | 0,0673 s | 0,938 | 0,3886 s en su 61,9 % de clips con éxito |

En condición típica sobre MIT IR Survey: MAE 0,0438 s, mediana 0,0249 s y Pearson r 0,971. Sobre OpenAIR, frente a la tabla oficial de RT60 medida, la mediana del error absoluto es 0,030 s y la rho de Spearman 0,942 (un IR de túnel con una entrada de tabla mal emparejada concentra la cola). En 400 clips sintéticos, la línea base T30 de Schroeder acertó en el 58 % de los clips con MAE 0,423 s, mientras que el ensemble obtuvo MAE 0,022 s sobre esos mismos clips.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo ONNX FP32 ocupa 15,97 MB por miembro (unos 48 MB los tres miembros) y trabaja sobre una ventana de 4 segundos de audio a 16 kHz.
- GPU recomendadas: no son necesarias; el autor indica explícitamente que el ONNX publicado es apto para CPU en Spaces y portátiles. Cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo pero no aporta ventaja significativa.
- Cabe en GPU consumer y también en CPU sin aceleración dedicada; el entrenamiento se realizó en una instancia AWS g6e.2xlarge efímera durante unos 62 minutos.
- Opciones de despliegue: onnxruntime (CPU) con el script `clapsense.py` incluido, y despliegue gestionado mediante el Space `clapsense-demo`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencias y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han documentado en la información disponible modelos comparables de esta misma tarea con pesos abiertos. La única referencia cuantitativa es la línea base de procesado digital de señal basada en T30 de Schroeder, incluida en los resultados del propio autor.

| Alternativa | Naturaleza | MAE RT60 (MIT IR Survey) | Cobertura de clips válidos | Licencia |
|---|---|---|---|---|
| ClapSense (ensemble ONNX) | Red neuronal CNN-BiGRU multitarea | 0,0548 s (1.072 clips) | No aplica (predice todos) | Apache-2.0 |
| Línea base DSP T30 de Schroeder | Estimador clásico sobre señal | 0,4351 s | 54,5 % de éxito | No aplica |

## Limitaciones y advertencias

- No es apto para mediciones calibradas según ISO 3382 ni para certificación acústica o legal.
- No identifica el volumen exacto de la sala ni los materiales de forma precisa: con un solo micrófono y una sola palmada, RT60 no distingue de forma unívoca tamaño y absorción (una sala pequeña con azulejos y una grande amortiguada pueden compartir RT60). La escala y el estilo de superficie son clasificadores aproximados e independientes.
- Rango fiable aproximado de 0,1 a 3,5 s; cabinas muy secas, exteriores y salas por encima de ~3,2 s quedan fuera de distribución.
- La evaluación real emplea RIR medidas reales convolucionadas con palmadas sintéticas, no palmadas grabadas con teléfonos en condiciones de campo; en grabaciones reales de teléfono el error puede ser mayor.
- Riesgo de alucinación en el sentido de predicciones confiadas fuera de rango o con audio que no contiene una palmada nítida; se recomienda usar los intervalos conformales publicados para filtrar resultados.
- Sesgos: los datos de entrenamiento son mayoritariamente sintéticos (pyroomacoustics con 46 tablas de absorción) y las fuentes de palmada son sintéticas, lo que puede introducir sesgo hacia esas características de material y de transitorio.
- La licencia Apache-2.0 cubre el modelo y el código, pero los datasets de evaluación (MIT IR Survey, OpenAIR) mantienen sus términos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamtonaquib/clapsense
- Demo Space: https://huggingface.co/spaces/tamtonaquib/clapsense-demo
- MIT IR Survey (Traer y McDermott, PNAS 2016): https://doi.org/10.1073/pnas.1515623113
- OpenAIR, University of York: https://www.openair.hosted.york.ac.uk/
