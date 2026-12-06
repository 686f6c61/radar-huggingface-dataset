# zgcagi/ZGCM-1-7B

## Resumen

ZGCM-1-7B es un modelo de lenguaje denso de 7.394.832.384 parámetros entrenado desde cero por Zhongguancun Academy (Zhongguancun Institute of Artificial Intelligence), con un objetivo claro: razonamiento matemático y búsqueda asistida por herramientas. Combina razonamiento interno deliberado con recogida activa de información externa, y soporta una ventana de contexto de 256K tokens junto con dos modos de operación (pensamiento y respuesta directa) dentro de un mismo modelo.

Su relevancia actual radica en que ofrece, a escala 7B, resultados de razonamiento matemático que compiten con modelos notablemente mayores o más especializados: 97,13% en MATH-500, 75,00% en AIME 2026 y 70,42% en HMMT 2025. Además, el proyecto publica la receta completa (procesamiento de datos, preentrenamiento, mid-training y SFT) bajo licencia MIT, lo que lo convierte en una referencia útil para investigación reproducible en modelos pequeños con capacidades agénticas.

Técnicamente destaca por una arquitectura de atención híbrida (sliding-window con compuertas más atención global), entrenamiento en FP8 con el optimizador Muon y mid-training progresivo de contexto largo. El modelo está publicado en Hugging Face con código de modelado propio, por lo que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding-window con compuertas + atención global) |
| Parametros totales | 7.394.832.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se desconoce si hay GGUF oficial) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 16,5 GB) |

## Arquitectura y entrenamiento

ZGCM-1 es un transformer denso entrenado desde cero con una arquitectura de atención híbrida que combina ventanas deslizantes con compuertas (gated sliding-window attention) y atención global. Según las pruebas de arquitectura del informe técnico, este diseño ofrece 3,94 veces más throughput de entrenamiento a 256K tokens en comparación con atención completa. El entrenamiento se realizó en FP8 y empleó el optimizador Muon; el informe estima una mejora de aproximadamente 4,2 veces en el tiempo hasta alcanzar una pérdida dada durante el preentrenamiento a 16K, combinando las ganancias de arquitectura, precisión, optimizador y normalización.

El pipeline incluye preentrenamiento, mid-training progresivo de contexto largo (hasta 256K) y SFT agéntico general. El autor indica que agentes de IA dirigidos por investigadores contribuyeron al desarrollo en tareas de curación de datos, operación de clústeres, evaluación y despliegue. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, aunque se publica un dataset asociado (ZGCM-1-Data) y los registros de entrenamiento en Weights & Biases.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático de alto nivel (MATH-500, AIME, HMMT).
- Modo de pensamiento explícito y modo de respuesta directa en un mismo modelo (se activan mediante plantilla de chat, con etiquetas think).
- Uso de herramientas en múltiples pasos (agentic search): búsqueda web iterativa y búsqueda de funciones binarias.
- Razonamiento agéntico multi-paso orientado a la recogida activa de información.
- Contexto largo de 256K tokens para documentos extensos y conversaciones prolongadas.
- Soporte de plantilla de chat con `apply_chat_template` y parámetro `enable_thinking`.
- No se documentan capacidades de visión, audio ni tool calling genérico más allá del entorno de búsqueda descrito.

## Casos de uso

- Resolución de problemas matemáticos competitivos: el modelo puede abordar problemas de olimpiada (AIME, HMMT) activando el modo de pensamiento, con cadenas de razonamiento largas y verificación interna, gracias a sus resultados de referencia en estos benchmarks.
- Tutoría matemática interactiva: con 256K de contexto puede mantener conversaciones multi-turno extensas, recordar el historial de un alumno y adaptar explicaciones paso a paso en inglés o chino.
- Búsqueda agéntica sobre documentación técnica: usando el modo de búsqueda multi-paso puede formular consultas, leer resultados y sintetizar respuestas citando fuentes, adecuado para asistentes de investigación internos.
- Análisis de documentos largos: informes, tesis o bases de código de hasta 256K tokens pueden procesarse en una sola pasada sin truncado, útil para extracción de datos y resumen.
- Automatización de pipelines de evaluación matemática: al ser MIT y con código de entrenamiento publicado, se puede integrar como modelo de referencia o generador de soluciones en suites de evaluación reproducibles.
- Investigación en eficiencia de entrenamiento: el repositorio de entrenamiento permite reproducir y estudiar las técnicas de FP8, Muon y atención híbrida sobre un modelo de 7B, sirviendo como banco de pruebas académico.
- Asistente de razonamiento en producción con requisitos de coste moderado: al ser denso de 7B, se puede desplegar en una sola GPU de 80 GB o en GPUs de consumo con cuantización, manteniendo el modo de pensamiento para tareas complejas.

## Benchmarks y rendimiento

Resultados del informe técnico con el checkpoint SFT de 256K en modo de pensamiento (pass@1 medio sobre 32 ejecuciones, temperatura 1,0, top-p 1,0):

| Benchmark (%) | ZGCM-1 | DeepSeek-R1-0528-Qwen3-8B | MiniCPM4.1-8B | Qwen3-8B | Olmo 3 7B Think |
|---|---:|---:|---:|---:|---:|
| MATH-500 | **97,13** | 96,32 | 95,60 | 96,20 | 95,10 |
| AIME 2024 | 80,62 | **83,33** | **83,33** | 80,00 | 71,60 |
| AIME 2025 | 73,3 | no disponible | no disponible | no disponible | no disponible |
| AIME 2026 | **75,00** | no disponible | no disponible | no disponible | no disponible |
| HMMT 2025 | **70,42** | no disponible | no disponible | no disponible | no disponible |
| WebWalkerQA | **63,09** | no disponible | no disponible | no disponible | no disponible |
| BrowseComp | **19,43** | no disponible | no disponible | no disponible | no disponible |
| Binary Function Search | **62,00** | no disponible | no disponible | no disponible | no disponible |

El autor afirma que ZGCM-1 obtiene el mejor rango medio entre los 14 benchmarks de razonamiento del informe frente a los siete modelos de 7B–8B comparados. Los datos completos de AIME 2025 y del resto de benchmarks no están íntegramente recogidos en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 15–16 GB solo para pesos, más overhead de activaciones y caché KV; con 256K de contexto la caché KV crece de forma significativa y exige GPUs de 80 GB o más para secuencias muy largas.
- GPU recomendadas: A100 80 GB o H100 para contexto completo y modo de pensamiento; A100 40 GB o L40S para contextos moderados.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 para contextos cortos, y en GPUs de 16 GB solo con cuantización de 8 bits o inferior (no se documenta GGUF oficial).
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía oficial; no se confirma soporte de vLLM, TGI, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles; el informe solo reporta mejoras relativas de entrenamiento (3,94× a 256K frente a atención completa).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZGCM-1-7B | 7,39B denso | 256K | 97,13% | MIT | Hugging Face |
| Qwen3-8B | 8B denso | no disponible en la información | 96,20% | no disponible en la información | Hugging Face |
| DeepSeek-R1-0528-Qwen3-8B | 8B denso (destilado) | no disponible en la información | 96,32% | no disponible en la información | Hugging Face |
| MiniCPM4.1-8B | 8B denso | no disponible en la información | 95,60% | no disponible en la información | Hugging Face |
| Olmo 3 7B Think | 7B denso | no disponible en la información | 95,10% | no disponible en la información | Hugging Face |

ZGCM-1 destaca por combinar contexto de 256K, modo de pensamiento y búsqueda agéntica con licencia MIT, mientras que los comparables se centran en razonamiento general o matemático sin las mismas capacidades agénticas documentadas.

## Limitaciones y advertencias

- Solo soporta inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea limitado.
- Riesgo de alucinación en tareas de búsqueda: el 19,43% en BrowseComp indica margen amplio de mejora en navegación web compleja.
- El modo de pensamiento genera cadenas largas, lo que incrementa latencia y consumo de tokens; requiere gestión cuidadosa en producción.
- Requiere `trust_remote_code=True` por código de modelado propio, lo que implica revisar el código antes de desplegar en entornos sensibles.
- El contexto de 256K exige hardware considerable; sin cuantización oficial documentada, el despliegue en GPUs de consumo queda limitado a contextos cortos.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento publicados (ZGCM-1-Data).
- No se documentan salvaguardas específicas ni evaluaciones de seguridad; se recomienda filtrado adicional en aplicaciones de cara al usuario.
- Los benchmarks se reportan en modo de pensamiento con pass@1 medio sobre 32 ejecuciones; resultados en modo directo pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/ZGCM-1-7B
- Dataset: https://huggingface.co/datasets/zgcagi/ZGCM-1-Data
- Informe técnico (arXiv): https://arxiv.org/abs/2609.13356
- Repositorio de entrenamiento: https://github.com/zgcagi/ZGCM-1
- Repositorio ACE: https://github.com/zgcagi/ACE
- Registro de entrenamiento (Weights & Biases): https://wandb.ai/zgcagi/zgcm-1-reports/reports/ZGCM-1-Training-and-Evaluation--VmlldzoxNzk1OTMxMg
- Discusiones del modelo: https://huggingface.co/zgcagi/ZGCM-1-7B/discussions
