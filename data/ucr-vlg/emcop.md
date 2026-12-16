# UCR-VLG/EMCoP

## Resumen

EMCoP (Efficient Multi-Task Cooperative Perception) es un conjunto de cinco modelos entrenados para percepción cooperativa entre vehículos (V2X) y planificación de trayectorias. Lo desarrolla el grupo UCR Vision and Learning Group y se publica bajo licencia Apache 2.0 en Hugging Face. El problema que aborda es el coste de comunicación en sistemas cooperativos: en lugar de compartir todas las características perceptivas entre vehículos, EMCoP aprende una política conjunta que decide qué información debe transmitirse para mantener la calidad de la planificación de trayectoria mientras se reduce el ancho de banda consumido.

El repositorio contiene cinco componentes en formato Safetensors: una política conjunta de comunicación (`policy.safetensors`), un planificador de trayectorias (`planner.safetensors`), un detector de objetos DiscoNet (`detection.safetensors`), un modelo de segmentación DiscoNet (`segmentation.safetensors`) y un predictor de movimiento CMP (`motion.safetensors`). Está pensado para evaluarse sobre el conjunto de datos V2X-Sim 2.0 y se distribuye como pipeline de reinforcement learning.

Es relevante ahora porque la percepción cooperativa es una línea activa de investigación en conducción autónoma, y la eficiencia comunicativa es uno de sus cuellos de botella prácticos. El modelo está orientado exclusivamente a investigación sobre datos grabados, no al control de vehículos en vía pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de cinco componentes: política de comunicación, planificador de trayectorias, detector DiscoNet, segmentación DiscoNet y predictor de movimiento CMP) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

La model card describe EMCoP como una política conjunta que aprende qué deben compartir los vehículos entre múltiples tareas de percepción, con el objetivo de preservar la calidad de la planificación de trayectorias mientras se reduce la comunicación. El sistema se compone de cinco módulos empaquetados por separado: la política de comunicación conjunta, el planificador de trayectorias, un detector de objetos DiscoNet, un modelo de segmentación DiscoNet y un predictor de movimiento CMP.

El entrenamiento se enmarca en aprendizaje por refuerzo (etiqueta `reinforcement-learning` del repositorio) y se evalúa sobre V2X-Sim 2.0, un conjunto de datos de simulación de percepción cooperativa. La model card menciona una variante EMCoP-RL evaluable con `--policy-only`, que corresponde a EMCoP sin omisión de actualizaciones (update skipping). No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Percepción cooperativa multi-tarea: detección de objetos, segmentación y predicción de movimiento mediante los módulos DiscoNet y CMP.
- Planificación de trayectorias a partir de la información perceptiva compartida entre vehículos.
- Política de comunicación aprendida: decide qué características transmitir entre vehículos para reducir el coste comunicativo.
- Evaluación en el simulador V2X-Sim 2.0 con el pipeline de reinforcement learning del repositorio.
- Modo de evaluación `--policy-only` para EMCoP-RL sin omisión de actualizaciones.
- No se documentan capacidades de generación de texto, tool calling, agentes conversacionales ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en percepción cooperativa V2X: evaluar cómo distintas políticas de comunicación afectan a la precisión de detección y segmentación sobre V2X-Sim 2.0, usando los módulos DiscoNet incluidos.
- Estudio de eficiencia comunicativa: comparar el rendimiento de EMCoP frente a esquemas de compartición completa, midiendo la reducción de ancho de banda frente a la degradación de la planificación de trayectorias.
- Predicción de movimiento en entornos simulados: emplear `motion.safetensors` (CMP) para predecir trayectorias de agentes en escenarios cooperativos grabados.
- Planificación de trayectorias en simulación: usar `planner.safetensors` junto con la política para generar trayectorias a partir de representaciones compartidas entre vehículos.
- Reproducción de experimentos académicos: el repositorio incluye instrucciones de instalación y evaluación (`python -m emcop.run evaluate`) para replicar los resultados del artículo.
- Desarrollo de nuevas políticas de comunicación: servir como línea base entrenada sobre la que comparar variantes de compartición selectiva de características en investigación.
- Análisis de compromiso precisión-comunicación: estudiar el efecto de la omisión de actualizaciones (update skipping) comparando la ejecución estándar con `--policy-only`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, pero no se infiere de él el tamaño de los pesos ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado es la ejecución mediante el paquete Python del repositorio (`python -m emcop.run evaluate`), que descarga y verifica los pesos automáticamente en el primer uso. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de percepción cooperativa ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Uso restringido a investigación: la model card indica explícitamente que los modelos están pensados para investigación sobre datos de conducción cooperativa grabados, no para controlar vehículos en vía pública.
- Dependencia del simulador: la evaluación está ligada a V2X-Sim 2.0; el comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero no hay datos sobre fiabilidad de detección, segmentación o predicción fuera de los escenarios de evaluación.
- Idiomas: solo inglés en los metadatos; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución, pero la advertencia de la model card limita el uso a investigación y prohíbe el control de vehículos en vía pública.
- Datos no verificados: el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- Repositorio con muy poca adopción (0 descargas, 1 like en el momento de la consulta), lo que limita la evidencia comunitaria sobre su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/UCR-VLG/EMCoP
- Artículo (referencia en la model card, identificador placeholder): https://arxiv.org/abs/YYMM.NNNNN
- Página del proyecto: https://ucr-vision-and-learning-group.github.io/EMCoP/
- Código y configuración: https://github.com/UCR-Vision-and-Learning-Group/EMCoP
- Dataset V2X-Sim 2.0: https://huggingface.co/datasets/ai4ce-drive/V2X-Sim-2.0
