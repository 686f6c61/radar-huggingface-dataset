# Qualzz20/atlas-mini-h

## Resumen

atlas-mini-h es un modelo de segmentación 3D especializado en la predicción de la superficie recto de los papiros de Herculano a partir de escaneos de tomografía computarizada (CT). Lo desarrolla Qualzz20 como demostración de las capacidades del conjunto de datos ATLAS-15k, un corpus de 15 000 bloques de CT etiquetados para el reto Vesuvius. El modelo no es un modelo de lenguaje: es un modelo denso de predicción por vóxel que, para cada bloque de 128³ vóxeles, estima la banda de superficie recto (de unos 3 vóxeles de ancho, separada entre láminas en contacto) y la normal a la superficie.

Técnicamente se construye sobre el backbone DINOvol del Vesuvius Challenge, `scrollprize/g256_compassrope_qknorm_step_781000`, del que se ajustan finamente los últimos 4 bloques, y añade un decodificador 3D U-Net de aproximadamente 2 millones de parámetros. El repositorio solo contiene las partes entrenadas (decodificador y bloques ajustados); el backbone base se descarga desde su propio repositorio, lo que explica el reducido tamaño del repo (0,1 GB).

Su relevancia es acotada pero concreta: la segmentación de superficies en papiros carbonizados es el paso previo a la lectura virtual de textos antiguos, y este modelo ofrece una alternativa ligera (fine-tuning parcial) frente a los modelos de segmentación completos publicados por el Vesuvius Challenge, con un Dice de 0,867 en validación sobre teselas reservadas de ATLAS-15k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOvol (Vesuvius Challenge) con 4 bloques finales ajustados + decodificador 3D U-Net (~2 M parametros) |
| Parametros totales | no disponible (solo se especifica el decodificador: ~2 M; el backbone base no se cuantifica en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de bloques CT de 128x128x128 voxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos del decodificador y bloques ajustados; el backbone se descarga aparte) |

## Arquitectura y entrenamiento

El modelo parte del backbone DINOvol del Vesuvius Challenge (`scrollprize/g256_compassrope_qknorm_step_781000`), un transformer de vision 3D preentrenado con aprendizaje autosupervisado sobre volúmenes de CT de papiros. Sobre él se ajustan finamente los últimos 4 bloques y se acopla un decodificador 3D U-Net de aproximadamente 2 millones de parámetros que produce dos salidas por vóxel: la banda de superficie recto y la normal a la superficie. La entrada es un bloque de CT de 128³ vóxeles en formato uint8 con orden z, y, x.

El entrenamiento se realiza sobre ATLAS-15k, un conjunto de 15 000 bloques etiquetados derivados de escaneos de papiros de Herculano. La validación se hizo sobre teselas de 1024³ reservadas, evaluadas en ventanas de 128³, y reporta un Dice de 0,867 en la banda de superficie. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo etapas de refinamiento adicionales más allá del fine-tuning supervisado.

## Capacidades

- Segmentación densa 3D por vóxel de la superficie recto en escaneos CT de papiros carbonizados.
- Predicción de la normal a la superficie, útil para el aplanado y la reconstrucción geométrica de las láminas.
- Separación de láminas en contacto: la banda de ~3 vóxeles se mantiene apartada entre hojas adyacentes.
- Funciona sobre bloques de 128³ vóxeles, lo que permite procesar volúmenes grandes por teselado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión 3D.
- No dispone de modo thinking ni de entrada de texto.

## Casos de uso

- Lectura virtual de papiros de Herculano: el modelo genera la máscara de superficie recto que después se usa para desenrollar y aplanar las láminas antes de la inferencia de texto con modelos de lectura de tinta.
- Segmentación por teselado de escaneos completos: al operar sobre bloques de 128³, se puede particionar un volumen de 1024³ o mayor en ventanas solapadas y reconstruir la superficie global, lo que encaja en pipelines de procesado por lotes.
- Comparación y control de calidad frente a modelos publicados: sirve para contrastar las predicciones con `scrollprize/surface_m7_nnunet` (como muestra la figura de PHerc0358) y detectar discrepancias en zonas de láminas en contacto.
- Investigación sobre fine-tuning eficiente: al ajustar solo 4 bloques y un decodificador de ~2 M de parámetros, es un caso de estudio de adaptación de bajo coste de un backbone DINOvol a una tarea de segmentación concreta.
- Generación de datos de entrenamiento: las predicciones de banda y normal pueden usarse para preetiquetar nuevos volúmenes y ampliar ATLAS-15k con revisión humana.
- Docencia y reproducción del reto Vesuvius: el repositorio incluye script de entrenamiento y código de inferencia, lo que facilita reproducir el pipeline en entornos académicos con una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto de evaluacion |
|---|---|---|
| Dice (banda de superficie) | 0,867 | Teselas reservadas de 1024³ de ATLAS-15k, ventanas de 128³ |

No se han publicado en la información disponible resultados comparativos adicionales (por ejemplo, frente a M7 en métricas cuantitativas) más allá de la comparación cualitativa mostrada en la figura de PHerc0358.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un decodificador de ~2 M de parámetros y 4 bloques ajustados, la huella es reducida, pero el backbone DINOvol completo debe cargarse en memoria.
- GPU recomendadas: no especificadas en la información; el ejemplo de uso emplea `.cuda()`, por lo que se asume una GPU NVIDIA con CUDA.
- GPU de consumo: probablemente viable en tarjetas consumer con suficiente VRAM para el backbone, aunque no se confirma en la documentación.
- Opciones de despliegue: inferencia vía PyTorch con el código del repositorio `github.com/Qualzz/atlas-mini-h`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| atlas-mini-h | Segmentacion 3D (DINOvol + U-Net) | Decodificador ~2 M; backbone no cuantificado | Bloques 128³ | Dice 0,867 en banda | MIT |
| scrollprize/surface_m7_nnunet | Segmentacion 3D (nnU-Net) | no disponible | no disponible | no disponible en la informacion | no disponible |
| scrollprize/g256_compassrope_qknorm_step_781000 | Backbone DINOvol | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con M7 no está publicada en la información disponible; la model card solo ofrece una comparación visual sobre PHerc0358.

## Limitaciones y advertencias

- Modelo de nicho: solo es válido para segmentación de superficies en CT de papiros de Herculano; no es un modelo de propósito general.
- Entrenado y validado sobre ATLAS-15k, con PHerc0358 incluido en el conjunto de entrenamiento, lo que puede inflar la calidad aparente en esa muestra concreta.
- El Dice de 0,867 se mide solo en la banda; no se reportan métricas para la predicción de normales ni para la separación de láminas en contacto.
- No se documentan sesgos, pero al ser un modelo de visión 3D sobre un corpus limitado, su generalización a escaneos con condiciones de adquisición distintas no está validada.
- Riesgo de fallo en zonas de láminas muy próximas o con ruido de CT; la banda de 3 vóxeles puede fusionarse si la resolución efectiva es menor.
- Licencia MIT: permite uso comercial, pero el backbone base se rige por su propia licencia, que debe verificarse por separado.
- El repositorio no incluye el backbone; es necesario descargarlo aparte, lo que añade dependencia externa y posibles problemas de reproducibilidad.
- Sin información sobre cuantización ni despliegue optimizado; el uso en producción requeriría trabajo adicional de ingeniería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qualzz20/atlas-mini-h
- Dataset ATLAS-15k: https://huggingface.co/datasets/Qualzz20/ATLAS-15k
- Backbone base: https://huggingface.co/scrollprize/g256_compassrope_qknorm_step_781000
- Modelo de referencia M7: https://huggingface.co/scrollprize/surface_m7_nnunet
- Codigo, uso y script de entrenamiento: https://github.com/Qualzz/atlas-mini-h
