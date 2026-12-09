# rayruiyang/GeoUG-Spatial

## Resumen

GeoUG-Spatial es un modelo de razonamiento espacial adaptativo desarrollado por el autor rayruiyang (con contacto en la Universidad de Hong Kong), presentado en el trabajo *GeoUG: Learning and Reasoning with Geometry — How Generation Helps Spatial Understanding?*. El modelo resuelve problemas de comprensión espacial sobre imágenes: dada una imagen y una pregunta con puntos anclados, la política puede responder directamente o, si lo considera útil, generar un mapa de profundidad métrica, consultar herramientas geométricas y revisar su respuesta antes de emitir el veredicto final.

Se trata del checkpoint final de la familia GeoUG, obtenido mediante aprendizaje por refuerzo sobre una política espacial inicializada desde GeoUG-ColdStart (un modelo de ajuste supervisado). La arquitectura subyacente es BAGEL/MoT (Mixture of Transformers), que combina componentes de visión, un LLM y un generador de profundidad, con pesos en BF16 EMA de aproximadamente 27,21 GiB. El repositorio ocupa 29,5 GB.

La relevancia del modelo radica en su enfoque de "generar geometría cuando ayuda, luego razonar con ella": el modelo aprende a decidir de forma adaptativa cuándo merece la pena invocar la generación de profundidad, equilibrando precisión y coste computacional mediante una penalización explícita sobre el uso de la herramienta. Está pensado para investigación en razonamiento espacial multimodal, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BAGEL/MoT (Mixture of Transformers) con componentes de visión, LLM y generador de profundidad |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | other (licencia mixta; restricciones CC BY-NC en archivos derivados de BAGEL/DiT) |
| Formato de pesos | safetensors (ema.safetensors BF16, ae.safetensors VAE) |

## Arquitectura y entrenamiento

GeoUG-Spatial se construye sobre la arquitectura BAGEL/MoT, que integra un codificador visual (ViT), un modelo de lenguaje y un generador de profundidad métrica dentro de un mismo marco de mezcla de transformadores. El checkpoint publicado corresponde a una política espacial entrenada con aprendizaje por refuerzo (etapa "spatial-policy RL") a partir de GeoUG-ColdStart, el modelo de ajuste supervisado que sirve de inicialización. Los pesos son la media móvil exponencial (EMA) fusionada de la política espacial, en precisión BF16.

La innovación central es el objetivo de recompensa `spatial_gate_draft_v3`, que combina la corrección de la respuesta con el coste de generar profundidad: `reward = answer_correct - 0.1 * used_depth`. Con un factor λ = 0,1, el modelo aprende a activar la generación de profundidad solo cuando la ganancia esperada en precisión supera el coste. No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el autor publica los datos de entrenamiento en un repositorio separado (GeoUG_data). El modelo requiere un runtime personalizado (cargador BAGEL/MoT de GeoUG) y no es compatible con `AutoModel.from_pretrained` genérico; además, es necesario activar los tokens de razonamiento mediante la variable de entorno `BAGEL_REASONING_TOKENS=1` en runners personalizados.

## Capacidades

- Razonamiento espacial sobre imágenes: comparación de distancias, posiciones relativas y relaciones geométricas entre puntos anclados.
- Generación de profundidad métrica bajo demanda como herramienta intermedia de razonamiento.
- Política adaptativa: decide entre respuesta directa y razonamiento con geometría generada.
- Modos de inspección `force_depth` y `force_answer` para forzar cada extremo de la política, además del modo `adaptive`.
- Entrada image-text-to-text con preguntas de opción múltiple que incluyen coordenadas de puntos normalizadas (convención x, y en 0–1000).
- Consulta de herramientas geométricas durante el razonamiento multi-paso.
- Capacidad de revisión de respuesta tras el análisis geométrico.
- Soporte de tool calling interno (herramientas de geometría y profundidad), no expuesto como API de function calling estándar.
- Idiomas: únicamente inglés.

## Casos de uso

- Evaluación de razonamiento espacial en investigación: el modelo sirve como referencia para medir cómo la generación de geometría intermedia mejora la comprensión espacial, comparando los modos `adaptive`, `force_depth` y `force_answer`.
- Robótica y percepción 3D: dado un par de puntos anclados en una imagen, determinar cuál está más cerca de la cámara o su relación de profundidad, útil para validar módulos de percepción.
- Análisis de escenas para conducción autónoma: responder preguntas textuales sobre posiciones relativas de objetos en imágenes de tráfico (benchmark CV-Bench-3D Textual), apoyándose en el mapa de profundidad generado.
- Anotación y control de calidad de datasets espaciales: verificar etiquetas de profundidad y relaciones geométricas en conjuntos de datos de visión 3D mediante las predicciones del modelo.
- Investigación en aprendizaje por refuerzo multimodal: el checkpoint y su función de recompensa documentada permiten reproducir y extender experimentos de RL con coste de herramienta explícito.
- Prototipado de asistentes visuales con razonamiento geométrico: integración en pipelines de investigación que necesiten respuestas justificadas con profundidad métrica, siempre que se use el runtime GeoUG.
- Estudio de eficiencia de herramientas: analizar la tasa de activación de profundidad (63,4 % de media) para entender en qué tipos de pregunta la geometría aporta valor.

## Benchmarks y rendimiento

Resultados reportados en el paper (precisión circular adaptativa, %):

| Benchmark | Precisión circular adaptativa (%) |
|---|---:|
| 3DCueBench | 90,75 |
| CV-Bench-3D Textual | 97,92 |
| DA-2K Textual | 94,20 |

Tasa media de activación de generación de profundidad en los tres benchmarks: 63,4 %. La precisión circular solo acredita una pregunta si todas las permutaciones del orden de las opciones de respuesta son correctas. El autor indica que la reproducción completa de la política adaptativa con el código de evaluación actual sigue pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 suman aproximadamente 27,21 GiB, por lo que se necesita al menos una GPU con 32 GB o más para cargar el modelo completo sin cuantizar; el repositorio total ocupa 29,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs profesionales con 48 GB o más. No se documentan opciones de cuantización para reducir requisitos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin técnicas de offloading no documentadas.
- Despliegue: exclusivamente mediante el runtime GeoUG personalizado (`python -m inference.spatial`), con Python 3.10/3.11, CUDA y el entorno FlashAttention documentado. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de inferencia documentados: `--num-timesteps 50`, `--cfg-text-scale 4.0`, `--cfg-img-scale 2.0`, modo `adaptive` con `--no-do-sample`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría. GeoUG-Spatial es un modelo de investigación de nicho (razonamiento espacial adaptativo con generación de profundidad) sin benchmarks comparativos publicados frente a alternativas. Los propios checkpoints de la familia GeoUG (GeoUG-Depth para profundidad métrica independiente y GeoUG-ColdStart como inicialización SFT) son los únicos comparables directos documentados.

| Modelo | Uso previsto | Licencia | Disponibilidad |
|---|---|---|---|
| GeoUG-Spatial | Política espacial adaptativa final | other (mixta) | Hugging Face, runtime GeoUG |
| GeoUG-Depth | Generación de profundidad métrica independiente | other (mixta) | Hugging Face, runtime GeoUG |
| GeoUG-ColdStart | Inicialización SFT para RL espacial | other (mixta) | Hugging Face, runtime GeoUG |

## Limitaciones y advertencias

- Licencia mixta: el checkpoint acompaña una release de código con licencia mixta; los archivos derivados de BAGEL/DiT están sujetos a restricciones CC BY-NC, lo que limita el uso comercial. Es imprescindible consultar `LICENSE` y `NOTICE` del checkout de código.
- Idiomas: solo inglés; no hay soporte multilingüe.
- Dependencia de runtime propietario: no funciona con `AutoModel.from_pretrained` ni con stacks de inferencia estándar; requiere el checkout de GeoUG y configuración manual de variables de entorno.
- Riesgo de alucinación geométrica: las profundidades y respuestas generadas son predicciones cuya precisión depende de la imagen, la interpretación de coordenadas y la calibración geométrica del modelo.
- Convención de coordenadas específica (x, y normalizadas a 0–1000) que debe respetarse; los adaptadores de benchmark convierten coordenadas en tiempo de ejecución.
- Reproducibilidad pendiente: el autor reconoce que la reproducción completa de la política adaptativa con el código de evaluación actual no está cerrada.
- Comunidad muy reducida (30 descargas, 0 likes) y fecha de creación reciente, lo que implica escasa validación externa.
- No se documentan sesgos específicos, pero al ser un modelo de investigación entrenado sobre datasets propios, puede heredar sesgos de dichas fuentes.
- No apto para producción sin validación adicional: pensado para investigación en razonamiento espacial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayruiyang/GeoUG-Spatial
- Página del proyecto: https://yangr116.github.io/geoug-project-page/
- Paper: https://yangr116.github.io/geoug-project-page/assets/geoug-paper.pdf
- Datos de entrenamiento GeoUG: https://huggingface.co/datasets/rayruiyang/GeoUG_data
- Benchmark 3DCueBench: https://huggingface.co/datasets/rayruiyang/3DCueBench
- Benchmark CV-Bench-3D Textual: https://huggingface.co/datasets/rayruiyang/CVBench3DTexutal
- Checkpoint GeoUG-Depth: https://huggingface.co/rayruiyang/GeoUG-Depth
- Checkpoint GeoUG-ColdStart: https://huggingface.co/rayruiyang/GeoUG-ColdStart
- Contacto: rayyang0116@connect.hku.hk
