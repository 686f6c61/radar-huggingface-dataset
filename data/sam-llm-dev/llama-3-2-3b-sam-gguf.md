# sam-llm-dev/Llama-3.2-3B-SAM-GGUF

## Resumen
Llama-3.2-3B-SAM (Small Assistant Model) es un derivado de `meta-llama/Llama-3.2-3B-Instruct` ajustado mediante QLoRA por el usuario `sam-llm-dev` con el objetivo de ofrecer explicaciones educativas densas en datos con un consumo de VRAM reducido. El modelo está publicado tanto como adaptador LoRA (biblioteca `transformers`) como en formato GGUF cuantizado, e incluye una variante orientada a ejecutarse en hardware consumer modesto y dispositivos edge. Se presenta como una herramienta de apoyo a estudiantes y docentes, no como un modelo generalista de propósito amplio.

El ajuste se realizó sobre el dataset propio `sam-llm-dev/SAM-Family-Dataset` y el autor documenta además una tubería RAG con un dataset adicional (`sam-llm-dev/SAM_RAG`) que cubre unas 20 temáticas (matemáticas, física, biología, historia, filosofía, ingeniería, medicina, etc.). La relevancia actual del modelo radica en su tamaño reducido (base de 3B), su disponibilidad en cuantizaciones ligeras y la licencia heredada de Llama 3.2, que permite uso comercial bajo las condiciones del acuerdo de Meta.

No obstante, el propio autor advierte en la model card que los resultados en matemáticas aún no son fiables y que las puntuaciones documentadas son bajas; el modelo debe considerarse una versión experimental orientada a experimentación educativa y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Llama 3.2 3B Instruct, ajuste LoRA/QLoRA) |
| Parametros totales | 3B (heredados de la base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del modelo base Llama 3.2 3B (128k en la versión oficial, no confirmada aquí) |
| Tipos de cuantizacion | GGUF: FP16, Q8_0, Q4_K_M; también adaptador LoRA original en `transformers` |
| Idiomas soportados | en (inglés, según la model card; el resto no disponible) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (cuantizaciones) |

Nota: el tamaño del repositorio es de 49,5 GB, coherente con un repositorio que agrupa múltiples cuantizaciones GGUF y el adaptador LoRA. El dato de "parámetros activos" no aplica por no tratarse de un modelo Mixture of Experts.

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención agrupada (GQA), normalización RMSNorm y activación SwiGLU, que el autor adapta mediante QLoRA (LoRA con cuantización de 4 bits) para reducir el coste de entrenamiento. Sobre el modelo base se aplica un adaptador LoRA entrenado con el dataset propio `sam-llm-dev/SAM-Family-Dataset`, orientado a generar explicaciones educativas breves y factuales.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO tras el ajuste LoRA. El autor menciona como trabajo futuro (v2.0) la incorporación de una tubería RAG junto con una herramienta de calculadora en Python para verificar hechos y mejorar el rendimiento en matemáticas. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal ni mecanismos híbridos SSM.

## Capacidades
- Generación de texto conversacional en inglés, con foco en explicaciones educativas densas en datos.
- Descomposición de conceptos para estudiantes y formadores (estilo didáctico).
- Ejecución en hardware con poca VRAM gracias a las cuantizaciones GGUF ligeras (Q4_K_M, Q8_0, FP16).
- Integración con `llama-cpp-python` y la biblioteca `transformers` (bibliotecas y formatos estándar).
- Capacidad de acoplarse a una calculadora Python externa para evaluar expresiones matemáticas (según el script de ejemplo de la model card, con evaluación segura basada en AST).
- Soporte previsto de RAG sobre el dataset `sam-llm-dev/SAM_RAG` con ~20 temáticas (algoritmos, astronomía, biología, química, ciberseguridad, clima, economía, ingeniería eléctrica, referencia general, geografía, historia, cultura, ML, matemáticas, robótica, medicina, filosofía, física, materia condensada, estadística).
- Tool calling / function calling: no disponible como capacidad nativa documentada; la calculadora del script se orquesta fuera del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.
- Multilingüe: no disponible; la model card declara únicamente inglés (`en`).
- Capacidades especiales (visión, audio, modo pensamiento): no disponibles.

## Casos de uso
- Tutor educativo en ciencias exactas: el modelo descompone conceptos de matemáticas, física, química y biología en pasos cortos, adecuado para consultas de estudiantes en un chat de una asignatura concreta; su contexto reducido y su entrenamiento orientado a explicaciones breves encajan con este escenario.
- Apoyo en el aula con hardware de bajo coste: al caber en cuantización Q4_K_M (~2,5-3 GB de VRAM), es viable ejecutarlo en portátiles con GPU integrada o en mini-PCs, permitiendo que un centro educativo despliegue un asistente local sin servicios en la nube.
- Generación de resúmenes didácticos a partir de fragmentos de apuntes: combinado con la tubería RAG propuesta (`sam-llm-dev/SAM_RAG`), el modelo puede responder preguntas ancladas en documentos de texto seleccionados por tema.
- Integración en un cuaderno interactivo con calculadora Python: el script de ejemplo de la model card orquesta el modelo con una calculadora basada en AST para operaciones aritméticas y trigonométricas, evitando depender del cálculo interno del modelo.
- Prototipado rápido de asistentes conversacionales en inglés: su formato GGUF y su compatibilidad con `llama-cpp-python` y `transformers` permiten levantar demos con Gradio en minutos.
- Evaluación académica del efecto de QLoRA sobre modelos de 3B: el adaptador LoRA y los GGUF resultantes son un caso de estudio reproducible para investigar cuánta capacidad educativa se gana o se pierde al ajustar un modelo base pequeño.

## Benchmarks y rendimiento
Los únicos datos disponibles proceden de la model card y consisten en una evaluación interna de 20 preguntas (posiblemente de matemáticas) con y sin intérprete de código:

| Variante | Sin Python (estándar) | Con Python (code interpreter) |
|---|---|---|
| `Llama-3.2-3B-SAM-v1.0-Q4_K_M.gguf` | 50,0 % (10/20) | 45,0 % (9/20) |
| `Llama-3.2-3B-SAM-v1.0-F16.gguf` | 55,0 % (11/20) | 40,0 % (8/20) |
| `Llama-3.2-3B-SAM-v1.0-Q8_0.gguf` | 25,0 % (5/20) | 35,0 % (7/20) |

El autor reconoce explícitamente que las puntuaciones no son óptimas y que el modelo no es fiable para matemáticas en su estado actual. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/RAM aproximadas según la model card:
  - FP16: ~7,0-7,5 GB.
  - Q8_0: ~4,0-4,5 GB.
  - Q4_K_M: ~2,5-3,0 GB.
- Las cifras incluyen overhead de la ventana de contexto; sin offload a GPU el modelo se ejecuta sobre RAM del sistema.
- GPU consumer compatibles: la cuantización Q4_K_M cabe en GPUs con 4 GB o más (por ejemplo GTX 1650 4 GB, RTX 3050 6/8 GB, RTX 4060 8 GB); Q8_0 requiere 6-8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB); FP16 encaja en GPUs de 8 GB o más.
- GPU de datacenter recomendadas para producción: A100 40/80 GB, H100 80 GB, L40S, L4; el modelo es de pequeño tamaño y no requiere estas GPU para uso individual.
- Opciones de despliegue: `llama.cpp` / `llama-cpp-python` (formato GGUF), `transformers` (adaptador LoRA), integración con Gradio según el script de ejemplo, y en general cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., siempre que se cargue el `.gguf` del repositorio).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-SAM | 3B | no disponible (base oficial 128k) | Explicaciones educativas en inglés, QLoRA | llama3.2 | Hugging Face (`sam-llm-dev/Llama-3.2-3B-SAM-GGUF`) |
| Llama-3.2-3B-Instruct | 3B | 128k (según Meta) | Asistente generalista multilingüe | llama3.2 | Hugging Face (`meta-llama/Llama-3.2-3B-Instruct`) |
| Qwen2.5-3B-Instruct | ~3B | 32k (versión Instruct) | Asistente multilingüe, código | Apache 2.0 (según release del autor) | Hugging Face (`Qwen/Qwen2.5-3B-Instruct`) |
| Phi-3-mini (3.8B) | 3,8B | 128k (versión mini) | Razonamiento y educación | MIT (según Microsoft) | Hugging Face (`microsoft/Phi-3-mini-4k-instruct`) |

Nota: para las filas de modelos comparables se indican datos públicos conocidos del autor original; los detalles sobre contexto y licencia de cada uno deben verificarse en sus respectivas model cards. La información proporcionada no permite confirmar el contexto efectivo del modelo SAM.

## Limitaciones y advertencias
- El propio autor indica que las puntuaciones en matemáticas son bajas y no deben usarse como referencia fiable; en particular, la variante Q8_0 obtiene un 25 % sin Python en la evaluación interna de 20 preguntas.
- Único idioma declarado: inglés (`en`); no hay evidencia de buen rendimiento en castellano.
- Riesgo de alucinación incrementado por el foco didáctico y por el entrenamiento QLoRA sobre un dataset propio de tamaño no documentado.
- Licencia `llama3.2` heredada de Meta: el uso comercial está permitido bajo las condiciones del acuerdo de licencia del modelo base, incluyendo restricciones de atribución (Built with Llama) y de redistribución.
- El ajuste LoRA puede degradar habilidades del modelo base (razonamiento, código, matemáticas), como sugieren las cifras internas.
- No hay documentación sobre sesgos del dataset de entrenamiento, número de ejemplos, mezcla de dominios ni procesos de alineación adicional.
- El tamaño del repositorio (49,5 GB) obliga a descargar selectivamente el archivo GGUF deseado con `huggingface_hub`.
- El script de ejemplo de la model card es ilustrativo; no se garantiza su comportamiento en producción sin revisión previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Modelo base instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Dataset RAG: https://huggingface.co/datasets/sam-llm-dev/SAM_RAG
- No se han encontrado en la información proporcionada papers, blogs ni repositorios adicionales distintos de las anteriores URLs.
