# theideaisthere/Dark-Frost-35B-MLX-Serve-8bit

## Resumen

Dark-Frost-35B-MLX-Serve-8bit es un empaquetado de cuantización en formato MLX del checkpoint experimental Dark-Frost-35B, publicado por el usuario theideaisthere y derivado a su vez del modelo base Qwen/Qwen4-35B-A3B de Alibaba. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 36.342.803.091 parámetros totales, diseñado para tareas de ciberseguridad, investigación OSINT, inteligencia de amenazas y red teaming autorizado, con capacidades multimodales de imagen a texto.

La relevancia de este empaquetado reside en su estrategia de cuantización: aplica un imatrix calibrado sobre los propios pesos BF16 del checkpoint Dark-Frost-35B, con un corpus que incluye una porción de código del 25,2 %, y cuantiza de forma uniforme a 8 bits (8,5 bits por peso) todos los tensores cuantizables, incluyendo los 256 expertos enrutados por capa. El resultado ocupa 62,10 GB en disco y requiere 39,06 GB de memoria al cargar, con la tabla ngram mapeada en memoria en lugar de residente.

El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería mlx-serve (versión 26.11.4 o superior) y se posiciona como referencia de calidad frente a su hermano de 4,9 bits por peso, no como una mejora funcional. Es un checkpoint 100 % experimental, ajustado con PLE (probablemente "preference learning enhanced" o similar, no especificado) y con menor fricción de rechazo que Cyber-Frost-35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con atención lineal gated-delta y atención completa con indexador QSA) |
| Parametros totales | 36.342.803.091 |
| Parametros activos | no disponible (top-8 routing sobre 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit g16 uniforme en 625 tensores; BF16 en routers, normas, conv1d y gates; ngram sidecar 8-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con sidecar ngram_table.bin |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas con dimensión oculta 2048, 256 expertos enrutados y enrutamiento top-8. De las 40 capas, 30 incorporan una ruta de atención lineal gated-delta (GDN) y las 10 restantes usan atención completa con un indexador QSA. Incluye además hiper-conexiones (hyper-connections), embeddings ngram y una cabeza MTP (multi-token prediction) de 70 tensores que se mantiene intacta en el empaquetado. Dispone de torre de visión con 446.571.248 valores en BF16 y un experto compartido.

El entrenamiento original corresponde a Qwen4-35B-A3B, sobre el que Blackfrost AI aplicó un ajuste PLE experimental y una fusión BF16 (113,65 GB, 33 shards). La cuantización de este pack se realizó con iQ-MLX mediante affine ponderado por imatrix: el imatrix se recolectó sobre los propios pesos BF16 del checkpoint con 402.618 tokens y una composición de agente 100.344, código 101.281, prosa 100.804 y matemáticas 100.189, con retención de cada décimo documento como holdout. Cada una de las 40 capas reporta entre 255 y 256 de 256 expertos activados. El conversor resolvió 605 tensores mediante búsqueda ponderada de escala y sesgo por mínimos cuadrados y 20 sin ponderación. No se aplicó ningún delta sobre el checkpoint fuente.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y análisis en dominios de ciberseguridad, forense digital, OSINT e inteligencia de amenazas.
- Comprensión de imagen a texto (pipeline image-text-to-text) mediante torre de visión.
- Capacidades de red teaming autorizado e investigación de seguridad, con menor fricción de rechazo que su predecesor Cyber-Frost-35B.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Razonamiento multi-paso y uso como agente: el corpus de calibración incluye una porción de agente del 24,9 %, lo que sugiere entrenamiento orientado a tráfico de agentes.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Análisis de inteligencia de amenazas: el modelo puede procesar informes y datos de fuentes abiertas para extraer indicadores de compromiso y patrones de ataque, aprovechando su ajuste específico en threat intelligence.
- Investigación OSINT: adecuado para correlacionar información de fuentes públicas y generar resúmenes estructurados, gracias a su orientación a investigación oficial y forense digital.
- Forense digital asistida: puede analizar capturas de pantalla o imágenes de evidencia junto con texto descriptivo, al soportar entrada multimodal imagen-texto.
- Red teaming autorizado: útil para generar hipótesis de ataque, revisar configuraciones y redactar informes de pruebas de penetración en entornos con autorización explícita.
- Asistencia en análisis de código malicioso: la calibración incluye un 25,2 % de código, lo que reduce el error de cuantización en canales activados por tráfico de código y tool calls, haciendo viable el análisis de scripts y binarios representados como texto.
- Automatización de investigación documental: con capacidad conversacional multi-turno, puede mantener cadenas de razonamiento largas sobre expedientes y fuentes heterogéneas.
- Despliegue local en Apple Silicon: al estar empaquetado para mlx-serve, permite ejecutar el modelo en estaciones de trabajo Mac con memoria unificada suficiente, sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria al cargar: 39,06 GB (38,16 GB de tronco en 23 shards, 0,89 GB de torre de visión y 23,04 GB de sidecar ngram mapeado en memoria, no residente).
- Espacio en disco: 62,10 GB.
- Hardware objetivo: Apple Silicon con memoria unificada; requiere mlx-serve ≥ 26.11.4.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el formato MLX está orientado a Apple Silicon; no se documenta soporte para CUDA.
- Cabe en equipos Apple con al menos 48 GB de memoria unificada para la carga indicada; no se especifica el mínimo exacto.
- Opciones de despliegue: mlx-serve (comando `mlx-serve --model theideaisthere/Dark-Frost-35B-MLX-Serve-8bit --serve`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Frost-35B-MLX-Serve-8bit | 36,3 B (MoE top-8) | no disponible | 8-bit g16 uniforme | Apache 2.0 | Hugging Face, MLX |
| Dark-Frost-35B (hermano 4,9 bpw) | 36,3 B (MoE top-8) | no disponible | ~4,9 bits por peso | Apache 2.0 | Hugging Face |
| Cyber-Frost-35B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35 B (MoE A3B) | no disponible | BF16 original | no disponible | Hugging Face |

El pack de 8 bits sacrifica 16,11 GB adicionales de disco frente al hermano de 4,9 bpw a cambio de eliminar todos los tensores de 4 bits, lo que lo convierte en la referencia de calidad de la familia.

## Limitaciones y advertencias

- Checkpoint 100 % experimental: no está validado para producción y su comportamiento puede ser inestable.
- Menor fricción de rechazo: el ajuste busca reducir negativas, lo que puede derivar en respuestas ante solicitudes sensibles; requiere supervisión en despliegues reales.
- Orientación a ciberseguridad ofensiva y OSINT: su uso debe limitarse a investigación autorizada y entornos legales.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; como todo modelo generativo, puede inventar indicadores, referencias o conclusiones.
- Idiomas soportados no documentados: no se garantiza calidad fuera del inglés.
- Longitud de contexto no especificada: no se puede planificar el truncado de documentos largos con precisión.
- Dependencia de mlx-serve ≥ 26.11.4 y de hardware Apple Silicon: no hay ruta documentada para CUDA u otros backends.
- El sidecar ngram de 23,04 GB se mapea en memoria; en equipos con memoria unificada ajustada puede provocar presión de memoria.
- Licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la temática de seguridad aconsejan revisión legal antes de integrarlo en productos.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Dark-Frost-35B-MLX-Serve-8bit
- Modelo base intermedio: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
