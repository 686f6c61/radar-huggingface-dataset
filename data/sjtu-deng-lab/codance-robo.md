# SJTU-DENG-Lab/CoDance-robo

## Resumen

CoDance-robo es un modelo de generación de vídeo condicionado por imagen (image-to-video) especializado en robótica, desarrollado por SJTU-DENG-Lab (Shanghai Jiao Tong University) en colaboración con investigadores de la Huazhong University of Science and Technology, East China Normal University y Hong Kong Polytechnic University. El modelo parte de nvidia/Cosmos3-Nano y se afina mediante CoDanceRL, un esquema de aprendizaje por refuerzo acoplado que entrena conjuntamente un razonador visión-lenguaje y un generador de vídeo usando como señal de recompensa el movimiento filmado real (regiones de movimiento y trayectorias de puntos). Dado un fotograma inicial y una instrucción, genera un vídeo del robot ejecutando la acción descrita.

El modelo resuelve el problema de la coherencia física en la generación de vídeo para robótica: en lugar de optimizar solo la fidelidad visual, alinea el razonamiento físico del planificador con la dinámica del generador. Es relevante porque demuestra que las características congeladas del generador pueden servir como representación para controladores específicos de tarea, con un 41,5 % de éxito medio en tareas simuladas de RoboTwin 2.0.

Con 15.750.057.456 parámetros (aproximadamente 15,75 mil millones) y un repositorio de 48,8 GB, se distribuye en formato safetensors bajo licencia OpenMDW-1.1, con la librería diffusers y un pipeline de image-to-video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Cosmos3-Nano (generador de vídeo) con razonador visión-lenguaje acoplado; detalles internos no disponibles |
| Parametros totales | 15.750.057.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (incluye shard indices y base_encoder.safetensors) |

## Arquitectura y entrenamiento

CoDance-robo se construye sobre nvidia/Cosmos3-Nano, un modelo de generación de vídeo, al que se añade un razonador visión-lenguaje entrenado de forma acoplada. El entrenamiento (CoDanceRL) muestrea varias descripciones de lo que podría ocurrir tras un fotograma dado y genera varios vídeos por descripción. Cada vídeo se compara con la continuación real filmada usando regiones de movimiento y trayectorias de puntos: la varianza entre vídeos de una misma descripción guía al generador, mientras que la recompensa media por descripción guía al razonador. Es un esquema de aprendizaje por refuerzo con recompensa derivada de datos reales de movimiento, no de preferencias humanas.

La innovación técnica destacable es el acoplamiento bidireccional entre razonamiento físico y generación: el razonador aprende a proponer descripciones que el generador puede materializar de forma físicamente plausible, y el generador se ajusta para maximizar la fidelidad física y de trayectoria. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO clásico.

## Capacidades

- Generación de vídeo image-to-video: dado un fotograma inicial y una instrucción textual, produce un vídeo del robot ejecutando la acción (evaluado a 1280 × 720, 24 fps, clips de 5 segundos, 50 pasos de denoising).
- Razonamiento físico: predice descripciones de evolución de la escena coherentes con la dinámica real (p. ej., apagar una lámpara al pulsar el interruptor, inclinar una botella para verter y volver a enderezarla).
- Generación guiada por instrucción en tareas de manipulación, espaciales, multi-entidad, horizonte largo y razonamiento.
- Extracción de características congeladas para control robótico: las features del generador alimentan un modelo de dinámica inversa que mapea a secuencias de acciones.
- Soporte multi-embodiment: evaluado en robots de un brazo, dos brazos, cuadrúpedos y humanoides.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad de texto general; el razonamiento es específico de física y vídeo.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Generación de datos sintéticos para entrenamiento de políticas robóticas: el modelo produce vídeos de un robot ejecutando instrucciones, útiles para aumentar demostraciones en dominios con pocos datos filmados, aprovechando su coherencia física y de trayectoria.
- Planificación y verificación de manipulación: dado un fotograma inicial y una instrucción (p. ej., verter en un vaso), genera el vídeo de la acción para validar visualmente la plausibilidad antes de ejecutarla en el robot real.
- Control robótico por características congeladas: usar las features del generador como entrada a un modelo de dinámica inversa entrenado con pocas demostraciones (40 en RoboTwin 2.0), alcanzando un 41,5 % de éxito medio en tareas simuladas.
- Simulación de escenarios de horizonte largo: generar secuencias de varios pasos (multi-entity, long-horizon) para probar la robustez de controladores ante situaciones compuestas.
- Evaluación comparativa de generadores de vídeo físicos: emplear RBench y WorldArena como referencia para medir fidelidad física y coherencia de trayectoria en modelos de vídeo para robótica.
- Investigación en aprendizaje por refuerzo acoplado: servir como caso de estudio reproducible de CoDanceRL para experimentar con recompensas basadas en movimiento real en lugar de preferencias humanas.

## Benchmarks y rendimiento

Resultados en RBench (generación de vídeo embodied; media de nueve categorías, 650 pares imagen-instrucción):

| Categoria RBench | Cosmos3-Nano | Cosmos3-Nano + SFT | PF-Cosmos | Seedance 2.0 | CoDance-robo |
|---|---:|---:|---:|---:|---:|
| **Media** | 58.7 | 61.5 | 63.8 | 66.3 | **67.9** |
| Manipulation | 48.5 | 62.7 | 58.9 | 63.4 | **67.2** |
| Spatial | 57.1 | 53.6 | 69.7 | 59.0 | **72.6** |
| Multi-entity | 45.0 | 43.0 | 51.3 | 54.7 | **56.2** |
| Long-horizon | 57.9 | 56.6 | 60.8 | 66.5 | **67.7** |
| Reasoning | 45.3 | 47.5 | 53.0 | 54.5 | **56.7** |
| Single-arm | 64.5 | 71.8 | 69.3 | **72.8** | 70.0 |
| Dual-arm | 65.8 | 71.5 | 70.0 | **73.4** | 71.8 |
| Quadruped | 75.0 | 74.2 | 72.2 | **78.2** | 76.6 |
| Humanoid | 69.2 | 72.2 | 69.0 | **73.8** | 72.3 |

En WorldArena (control en bucle cerrado), las features de CoDance-robo alcanzan un 41,5 % de éxito medio en dos tareas simuladas, con razonador y generador congelados y un modelo de dinámica inversa entrenado con 40 demostraciones de RoboTwin 2.0 por tarea. La información proporcionada no incluye resultados de Physics-IQ Verified más allá de la mención en la figura del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 15,75 mil millones de parámetros en safetensors y un repo de 48,8 GB, la inferencia en precisión completa requiere del orden de 30-40 GB de VRAM, y en fp16/bf16 alrededor de 32 GB, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible; por tamaño, se sitúa en el rango de A100 (40/80 GB) o H100 para inferencia cómoda en precisión nativa.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; con cuantización agresiva podría intentarse en RTX 4090 (24 GB), pero no hay datos publicados de cuantizaciones soportadas.
- Opciones de despliegue: librería diffusers (pipeline image-to-video); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la evaluación usa 50 pasos de denoising a 1280 × 720 y 24 fps, lo que implica un coste computacional elevado por clip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RBench (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoDance-robo | 15,75 B | no disponible | 67.9 | OpenMDW-1.1 | Hugging Face |
| Cosmos3-Nano (base) | no disponible | no disponible | 58.7 | no disponible | Hugging Face (nvidia) |
| PF-Cosmos | no disponible | no disponible | 63.8 | no disponible | no disponible |
| Seedance 2.0 | no disponible | no disponible | 66.3 | no disponible | no disponible |

CoDance-robo supera a su base Cosmos3-Nano en 9,2 puntos de media en RBench y a PF-Cosmos y Seedance 2.0 en la media global, aunque Seedance 2.0 le supera en las categorías por embodiment (single-arm, dual-arm, quadruped, humanoid).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con movimiento filmado real, puede heredar sesgos de los datasets de captura (entornos, morfologías y tareas sobrerrepresentadas).
- Riesgo de alucinación física: aunque el objetivo es alinear el razonamiento con la dinámica real, la generación de vídeo puede producir evoluciones plausibles pero incorrectas en escenarios novedosos.
- Limitaciones de contexto e idioma: no se especifican ventana de contexto ni idiomas soportados; las instrucciones se han evaluado presumiblemente en inglés.
- Restricciones de licencia: OpenMDW-1.1; es necesario revisar los términos del archivo LICENSE para uso comercial, ya que la licencia es de tipo "other" con nombre propio.
- Dependencia del modelo base: requiere descargar la configuración y tokenizer de nvidia/Cosmos3-Nano y colocar los pesos de CoDance-robo en el mismo directorio; no es un checkpoint autónomo.
- Uso previsto acotado: orientado a robótica y generación de vídeo embodied; no es un modelo de texto general ni soporta tool calling.
- Caveat para producción: el éxito del 41,5 % en control en bucle cerrado se obtiene con un modelo de dinámica inversa entrenado con solo 40 demostraciones por tarea en simulación; la transferencia a robots reales no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/SJTU-DENG-Lab/CoDance-robo
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia: https://huggingface.co/SJTU-DENG-Lab/CoDance-robo/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2611.36916
- Repositorio de código: https://github.com/SJTU-DENG-Lab/CoDance
- Página del proyecto: https://alexhu-1215.github.io/CoDance-Page/
- Colección de modelos: https://huggingface.co/collections/SJTU-DENG-Lab/codance
- Dataset RBench: https://huggingface.co/datasets/DAGroup-PKU/RBench
