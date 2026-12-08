# PIGEONS-Captioner/PIGEONS

## Resumen

PIGEONS es un modelo especializado en la generación de descripciones detalladas (captioning) de vídeos largos, desarrollado por el equipo PIGEONS-Captioner. Se construye mediante fine-tuning del modelo multimodal Qwen3-Omni-30B-A3B-Instruct y aborda un problema concreto: los modelos de comprensión de vídeo actuales tienen ventanas de contexto limitadas, lo que dificulta procesar grabaciones extensas de forma coherente. La solución ingenua de describir cada segmento por separado y concatenar los resultados produce referencias inconsistentes a los sujetos y narrativas fragmentadas.

Para resolverlo, PIGEONS introduce dos mecanismos: una galería de identidades persistente (Persistent Identity Gallery) que se construye escaneando el vídeo completo antes de generar texto, y un resumen narrativo global evolutivo (Evolving Overarching Narrative Summary) que se actualiza tras cada fragmento procesado. El modelo resultante tiene 35.259.818.545 parámetros totales (arquitectura MoE heredada de Qwen3-Omni) y se distribuye bajo licencia Apache 2.0 en formato safetensors, con un repositorio de 70,5 GB.

La relevancia actual reside en que el captioning de vídeo largo es una interfaz semántica clave para pipelines multimodales de generación y búsqueda, y pocos modelos abiertos abordan la consistencia referencial a lo largo de horas de metraje. PIGEONS mantiene además un rendimiento competitivo en vídeos cortos, según declara el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen3_omni_moe, fine-tuning de Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | 35.259.818.545 |
| Parametros activos | 3B (heredado de la nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PIGEONS parte de Qwen3-Omni-30B-A3B-Instruct, un transformer multimodal con mezcla de expertos (MoE) que procesa texto, imagen, audio y vídeo. Sobre esa base, el autor añade un pipeline de captioning incremental en dos fases: primero un escaneo global del vídeo para construir la galería de identidades (sujetos clave con sus referencias visuales), y después una generación fragmento a fragmento condicionada por esa galería y por un resumen narrativo que se actualiza tras cada paso. Este diseño evita la concatenación ciega de descripciones y preserva la consistencia de referencias a lo largo de todo el metraje.

El entrenamiento sigue una estrategia de tres etapas que combina supervised fine-tuning (SFT) y aprendizaje por refuerzo (RL). La model card no detalla el volumen de tokens, la composición del dataset ni los hiperparámetros de RL, por lo que esos datos no están disponibles. Tampoco se especifican innovaciones de decodificación (especulativa, atención lineal) más allá del mecanismo de galería y resumen narrativo descrito en el paper.

## Capacidades

- Generación de descripciones detalladas de vídeo, con énfasis en vídeos de larga duración.
- Mantenimiento de consistencia referencial de sujetos mediante la galería de identidades persistente.
- Coherencia narrativa de largo alcance gracias al resumen global evolutivo.
- Procesamiento multimodal heredado de Qwen3-Omni: vídeo, imagen, audio y texto.
- Rendimiento competitivo en captioning de vídeos cortos, según el autor.
- Capacidades de razonamiento y generación de texto del modelo base (Qwen3-Omni).
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card.
- Soporte de agentes multi-paso: no confirmado explícitamente en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Indexación y búsqueda de archivos audiovisuales: generar descripciones densas de grabaciones largas (conferencias, retransmisiones, documentales) para alimentar motores de búsqueda semántica, aprovechando la consistencia de referencias entre fragmentos.
- Accesibilidad y subtitulado descriptivo: producir audiodescripciones coherentes de películas o programas extensos, donde la galería de identidades evita que un mismo personaje reciba nombres distintos a lo largo del metraje.
- Moderación y análisis de contenido en plataformas de vídeo: resumir y describir grabaciones de varias horas para revisión humana posterior, reduciendo el tiempo de visionado.
- Generación de metadatos para datasets de entrenamiento: crear captions de alta calidad sobre corpus de vídeo largo para entrenar otros modelos multimodales.
- Vigilancia y análisis de grabaciones de seguridad: describir secuencias prolongadas manteniendo la identidad de las personas y objetos detectados a lo largo del tiempo.
- Producción de resúmenes editoriales de eventos deportivos o retransmisiones: generar crónicas descriptivas con continuidad narrativa a partir de vídeos completos.
- Investigación en comprensión de vídeo: servir como baseline o componente de pipelines que requieran captioning incremental con contexto extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma mejoras en precisión, completitud y consistencia referencial frente a métodos existentes, pero no incluye cifras concretas ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 70 GB solo para pesos, más overhead de activaciones y caché KV, por lo que se requieren GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- Cuantización a 8 bits: en torno a 35-40 GB, viable en una A100 40GB o en dos RTX 4090.
- Cuantización a 4 bits: en torno a 18-22 GB, podría caber en una RTX 4090 (24 GB) con margen ajustado.
- No se especifican formatos GGUF ni cuantizaciones publicadas por el autor; habría que generarlas a partir de los safetensors.
- Opciones de despliegue: al tratarse de un modelo multimodal MoE, vLLM o TGI son las opciones más realistas; llama.cpp/Ollama requerirían conversión y soporte de la arquitectura qwen3_omni_moe, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIGEONS | 35,3B (MoE, ~3B activos) | no disponible | Captioning de vídeo largo con galería de identidades | Apache 2.0 | Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | ~30B (MoE, 3B activos) | no disponible | Modelo multimodal generalista (texto, imagen, audio, vídeo) | Apache 2.0 | Hugging Face |
| Alternativas específicas de captioning de vídeo largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su modelo base: PIGEONS añade el pipeline de galería y resumen narrativo, pero hereda las limitaciones de contexto y las capacidades generales de Qwen3-Omni. No se dispone de datos de benchmarks para comparar numéricamente con otros captioners de vídeo largo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar de Qwen3-Omni, es probable que arrastre sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: en captioning de vídeo, el modelo puede describir sujetos o eventos no presentes, especialmente cuando la galería de identidades contiene referencias ambiguas o el resumen narrativo acumula errores.
- Limitaciones de contexto: la ventana de contexto efectiva no está publicada; el diseño incremental mitiga pero no elimina los errores acumulativos en vídeos muy largos.
- Idiomas: no se especifican los idiomas soportados más allá de los del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Omni y de los datasets de entrenamiento no documentados.
- Producción: con solo 44 descargas y 1 like, el modelo es muy reciente y carece de validación comunitaria; no hay garantías de estabilidad en despliegues a gran escala.
- No se publican cuantizaciones oficiales ni recetas de despliegue detalladas en la model card; la integración requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PIGEONS-Captioner/PIGEONS
- Página del proyecto: https://pigeons-captioner.github.io/
- Repositorio GitHub: https://github.com/PIGEONS-Captioner/PIGEONS
- Paper (arXiv): https://arxiv.org/abs/2610.16066
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
