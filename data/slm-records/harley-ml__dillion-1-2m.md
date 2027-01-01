# SLM-Records/Harley-ml__Dillion-1.2M

## Resumen

Dillion-1.2M es un modelo de lenguaje de generación de texto extremadamente pequeño, con 1.281.384 parámetros, desarrollado por Paul Courneya bajo el alias Harley-ml y publicado en el repositorio SLM-Records. Emplea la arquitectura Qwen3.5 en su variante de texto, con 12 capas, un tamaño oculto de 72 dimensiones y un vocabulario de 3.076 tokens. Su objetivo declarado es construir uno de los mejores modelos por debajo de 1,5M de parámetros apostando por profundidad (12 capas) y un sobreentrenamiento masivo frente a su tamaño.

El modelo se entrenó durante aproximadamente 2,5 días sobre unos 9.000 millones de tokens del corpus FineWeb-edu (0,71 épocas de un total de 14B), lo que supone una ratio de aproximadamente 8.900 tokens por parámetro. Todo el entrenamiento se realizó en una única GPU RTX 2060 de 6 GB. La ventana de contexto es de 384 tokens, y los pesos se distribuyen en formato safetensors con licencia MIT.

Su relevancia es experimental y de investigación: sirve como referencia para estudiar regímenes de sobreentrenamiento extremo en modelos sub-1,5M y para comparar curvas de pérdida y perplejidad en escalas tan reducidas. No es un modelo apto para generación de texto coherente en producción. El autor ha publicado una versión posterior, Harley-ml/Dillionv2-1.3M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3.5 (full_attention en todas las capas) |
| Parametros totales | 1.281.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, PyTorch) |

Detalles adicionales de configuración: `num_hidden_layers` = 12, `hidden_size` = 72, `num_attention_heads` = 3, `num_key_value_heads` = 3, `intermediate_size` = 288, `vocab_size` = 3.076, `rope_theta` = 10000.0.

## Arquitectura y entrenamiento

Dillion-1.2M sigue la arquitectura Qwen3.5 en configuración de texto puro, con atención completa en las 12 capas, 3 cabezas de atención y 3 cabezas de clave-valor (atención multi-cabeza estándar, sin GQA reducida). El tamaño oculto es de solo 72 dimensiones y la dimensión intermedia de la capa feed-forward es de 288, lo que da un modelo muy estrecho y profundo. El vocabulario es minúsculo (3.076 tokens), lo que reduce el coste de la capa de embeddings y explica que el modelo sea viable con tan pocos parámetros.

El entrenamiento se realizó sobre el dataset HuggingFaceFW/fineweb-edu, un corpus filtrado por calidad educativa. El autor indica 0,71 épocas sobre 14B tokens, de los que el modelo vio aproximadamente 9.000 millones, con batch size de 72 y acumulación de gradientes de 4 en una RTX 2060 de 6 GB, durante unas 2,5 jornadas. La tabla de entrenamiento publicada muestra una pérdida de entrenamiento que desciende de 4,553 a 3,397 (perplejidad de 94,917 a 29,874) y una pérdida de evaluación de 4,492 a 3,401 (perplejidad de 89,300 a 29,994). No se documenta uso de RLHF, DPO, SFT ni ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva a partir de prompts cortos, con salidas de baja coherencia léxica y sintáctica.
- Modelado de lenguaje y estimación de probabilidades (perplejidad y bits por byte) sobre texto en inglés.
- Capacidad limitada de continuar contextos cuando se le proporciona un prefijo; los ejemplos de generación publicados muestran continuaciones gramaticalmente erráticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés.
- Capacidades de visión, audio, modo de pensamiento (etiquetas think) o matemáticas avanzadas: no disponibles.

## Casos de uso

- Investigación sobre leyes de escalado en modelos sub-1,5M: utilizar Dillion-1.2M como punto de datos reproducible para estudiar cómo varía la perplejidad con la profundidad y la ratio de tokens por parámetro en un régimen de sobreentrenamiento extremo (~8.900 tokens/parámetro).
- Estudio de curvas de sobreentrenamiento: la tabla de 29 checkpoints con pérdida, perplejidad y bits por byte permite analizar la saturación de la pérdida en inglés a escalas mínimas sin coste de cómputo relevante.
- Validación de pipelines de entrenamiento en hardware doméstico: sirve como modelo de juguete para comprobar que un pipeline de PyTorch y transformers converge en una RTX 2060 de 6 GB con batch size 72 y acumulación 4 en condiciones reales.
- Evaluación comparativa con LM Harness: al publicarse la salida cruda de LM Harness, permite verificar la configuración de tareas (ARC Easy, BLiMP, PiQA, SWAG, WikiText) en modelos de muy baja escala.
- Referencia didáctica de arquitectura Qwen3.5: es un caso práctico de una configuración Qwen3.5 completa de 12 capas con todos los hiperparámetros documentados, útil para formación de investigadores en arquitecturas transformer.
- Demostración de tokenizadores de vocabulario reducido: con 3.076 tokens, permite experimentar con tokenizadores de corpus muy comprimidos y observar su impacto en la perplejidad y en los bits por byte (1,6161 en WikiText).
- Pruebas de integración de extremo a extremo en entornos de despliegue: comprobar la carga de un modelo safetensors de unos pocos megabytes con la librería transformers y su incorporación a un endpoint compatible antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor con LM Harness:

| Tarea | Metrica | Dillion-1.2M | SupraMini-v4-2M | Tenete-8M |
|---|---|---:|---:|---:|
| ARC Easy | acc_norm | 31,36% | 31,50% | 31,94% |
| BLiMP | acc | 62,94% | 60,70% | no disponible |
| PiQA | acc_norm | 53,10% | 51,90% | 55,71% |
| SWAG | acc_norm | 30,36% | no disponible | 32,97% |
| WikiText | bits_per_byte | 1,6161 | no disponible | no disponible |
| WikiText | byte_perplexity | 3,0655 | 3,1652 | no disponible |

Tamaño de cada modelo comparado: Dillion-1.2M con 1.281.384 parámetros, SupraMini-v4-2M con 2.623.104 y Tenete-8M con 8.293.888. Según el autor, Dillion empata o supera a SupraMini-v4-2M en BLiMP, PiQA y perplejidad de WikiText, y queda por debajo de Tenete-8M en PiQA y SWAG, aunque supera a SupraMini-v4-2M en las tres tareas donde ambos publican datos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa aproximadamente 5 MB en fp32 (1.281.384 parámetros x 4 bytes) y unos 2,6 MB en fp16/bf16, además de las cachés de clave-valor, cuyo tamaño es despreciable con 384 tokens de contexto y 3 cabezas de clave-valor.
- GPU recomendadas: el autor entrenó el modelo en una NVIDIA RTX 2060 de 6 GB; la inferencia cabe en cualquier GPU con más de 1 GB de VRAM.
- Cabe en GPU de consumo, y también en CPU o incluso en microcontroladores y entornos embebidos dados los pocos megabytes de pesos.
- Opciones de despliegue: librería transformers con PyTorch (formato nativo del repo); no se han publicado pasos de conversión a GGUF ni integraciones con vLLM, Ollama o TGI, por lo que estas alternativas son compatibles solo si el usuario las genera desde los pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Dependencia | Rendimiento documentado |
|---|---:|---|---|---|---|
| Dillion-1.2M | 1.281.384 | 384 tokens | MIT | SLM-Records / Harley-ml | ARC Easy 31,36%; BLiMP 62,94%; PiQA 53,10%; SWAG 30,36%; WikiText byte_perplexity 3,0655 |
| SupraMini-v4-2M | 2.623.104 | no disponible | no disponible | SupraLabs | ARC Easy 31,50%; BLiMP 60,70%; PiQA 51,90%; WikiText byte_perplexity 3,1652 |
| Tenete-8M | 8.293.888 | no disponible | no disponible | Harley-ml | ARC Easy 31,94%; PiQA 55,71%; SWAG 32,97% |
| Dillionv2-1.3M | no disponible | no disponible | no disponible | Harley-ml (sucesor declarado) | no disponible |

Dillion-1.2M es entre dos y seis veces menor en parámetros que sus comparables directos y mantiene resultados cercanos en tareas de sentido común y gramaticalidad, con la ventaja de una licencia MIT explícita y la desventaja de un contexto de 384 tokens y un vocabulario de 3.076 tokens que limita su utilidad real fuera de la investigación.

## Limitaciones y advertencias

- Coherencia de generación muy baja: el ejemplo publicado a partir del prompt "The" produce continuaciones sintácticamente rotas ("Twitter and Freees of Brooklyn Press..."). No debe esperarse texto utilizable en producción.
- Riesgo elevado de alucinación: con 1,28M de parámetros y un vocabulario de 3.076 tokens, el modelo no retiene hechos ni puede seguir instrucciones con fiabilidad.
- Contexto limitado a 384 tokens: no admite conversaciones multi-turno largas ni documentos de cierta extensión.
- Idiomas: solo inglés; no hay evidencia de capacidad multilingüe.
- Sesgos: al entrenarse sobre FineWeb-edu filtrado por calidad educativa, el autor solo documenta la fuente y la composición no se describe; no se han publicado análisis de sesgos, toxicidad ni seguridad.
- Disponibilidad operativa muy limitada: el repositorio registra 0 descargas y 0 likes en Hugging Face, sin instalaciones ni SDK publicados (sin GGUF, sin integraciones con vLLM u Ollama) y con el modelo card en estado de publicación reciente (creado el 31 de diciembre de 2026).
- Sucesión: el propio autor indica como nueva versión Harley-ml/Dillionv2-1.3M, por lo que este modelo debe considerarse superado.
- Uso comercial: la licencia MIT lo permite sin restricciones, pero el modelo no ofrece garantías de idoneidad para ningún caso de negocio.
- Entrenamiento en una única GPU de consumo durante 2,5 días con 0,71 épocas: no hay evidencia de barrido de hiperparámetros, ablaciones ni validación independiente más allá del LM Harness reportado por el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Harley-ml__Dillion-1.2M
- Repositorio del autor (versión anterior en el mismo linaje): https://huggingface.co/Harley-ml/Dillion-1.2M
- Versión sucesora declarada: https://huggingface.co/Harley-ml/Dillionv2-1.3M
- Salida cruda de LM Harness: https://huggingface.co/Harley-ml/Dillion-1.2M/blob/main/benchmarks.txt
- Modelo comparable SupraMini-v4-2M: https://huggingface.co/SupraLabs/Supra-Mini-v4-2M
- Modelo comparable Tenete-8M: https://huggingface.co/Harley-ml/Tenete-8M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
