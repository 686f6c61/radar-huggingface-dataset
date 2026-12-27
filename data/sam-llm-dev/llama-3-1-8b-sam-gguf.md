# sam-llm-dev/Llama-3.1-8B-SAM-GGUF

## Resumen

Llama-3.1-8B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo base Llama-3.1-8B-Instruct de Meta, desarrollado por el usuario sam-llm-dev. Su objetivo es ofrecer explicaciones educativas densas en hechos, claras y concisas para estudiantes y docentes, manteniendo una huella de memoria reducida apta para hardware de consumo modesto.

Se distribuye en formato GGUF (la variante instructiva original de Llama 3.1 es un transformer denso de 8.000 millones de parámetros con ventana de contexto de 128.000 tokens), lo que facilita su ejecución con llama.cpp y Ollama, entre otras herramientas. La model card menciona una cuantización Q4_K_M como referencia principal en el script de ejemplo.

El modelo resulta relevante para entornos de bajo VRAM y para desarrolladores que buscan un asistente conversacional especializado en explicaciones conceptuales sin levantar infraestructura de servidor. La model card indica que hay una v2.0 en desarrollo con un pipeline RAG y una herramienta calculadora en Python para verificar hechos y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B Instruct, ajustado con QLoRA) |
| Parametros totales | 8.000 millones (modelo base Llama-3.1-8B-Instruct; tamaño sin verificar según nota del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama-3.1-8B-Instruct; la model card no lo explicita) |
| Tipos de cuantizacion | GGUF, con Q4_K_M mencionada explicitamente en el ejemplo (el repo mide 123 GB, lo que sugiere multiples cuantizaciones) |
| Idiomas soportados | Ingles (según la model card; Llama 3.1 base soporta varios idiomas, pero la ficha declara solo `en`) |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA de Llama-3.1-8B-Instruct. QLoRA cuantiza a 4 bits los pesos del modelo base congelado y entrena adaptadores de bajo rango, lo que reduce significativamente los requisitos de memoria durante el ajuste y permite obtener un derivado especializado sin recurrir a infraestructura de gran escala. La arquitectura subyacente es la de Llama 3.1 8B: un transformer denso autorregresivo con atención mejorada para manejar secuencias largas y un vocabulario extendido respecto a versiones anteriores.

El entrenamiento se realizó sobre el dataset `sam-llm-dev/SAM-Family-Dataset`, orientado a explicaciones educativas. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. El perfil declarado es "low-vram" y "education", con foco en explicaciones conceptuales y de hechos claras. La hoja de ruta v2.0 contempla añadir un pipeline RAG (asociado al dataset `sam-llm-dev/SAM_RAG`, con 20 temas JSONL según el script) y una calculadora en Python ejecutada mediante evaluación segura de AST.

## Capacidades

- Generación de texto conversacional en inglés, orientada a explicaciones educativas claras y concisas.
- Desglose y explicación de conceptos y definiciones para estudiantes y docentes.
- Conversaciones multi-turno con contexto largo heredado del modelo base.
- Integración con llamadas a herramientas mediante código externo provisto por el usuario (por ejemplo, la calculadora en Python del script de ejemplo), si bien el propio checkpoint no trae tool calling entrenado explícitamente.
- Razonamiento matemático standalone limitado: la model card reporta un 74 % de precisión en evaluaciones matemáticas de varios pasos sin herramientas.
- Capacidad de ejecución en CPU y GPU consumer mediante GGUF y llama.cpp.
- No se documentan capacidades de visión, audio, agentes ni modo de reflexión en la información disponible.

## Casos de uso

- Tutoría académica de bajo coste: el modelo genera explicaciones concisas para asignaturas de ciencias, historia o matemáticas; su perfil educativo permite integrarlo en aplicaciones de repaso para estudiantes con hardware modesto.
- Ayuda académica en portátiles sin GPU dedicada: gracias a su formato GGUF y su cuantización Q4_K_M, se puede ejecutar en CPU con llama.cpp o en portátiles consumer, lo que lo hace apto para tutoría offline.
- Generación de exámenes y resúmenes de contenidos: la orientación a "explicaciones densas en hechos" permite generar resúmenes de capítulos o preguntas de repaso a partir de apuntes, siempre con revisión humana por riesgo de alucinación.
- Prototipado de chatbots conversacionales con contexto extenso: el modelo hereda una ventana de contexto de 128.000 tokens (según el modelo base), útil para conversaciones largas en un demo local sin servidor dedicado.
- Enseñanza de programación con apoyo a cálculo: el script de ejemplo integra una calculadora segura en Python, lo que permite usar el modelo como asistente en ejercicios numéricos o en prototipos con verificación de operaciones.
- Uso en pipelines internos de bajo presupuesto: con GGUF y llama.cpp se puede desplegar en entornos con GPU de 8-12 GB o incluso solo CPU, para tareas de explicación y generación de material formativo interno.
- Preparación de contenido didáctico en inglés: la model card indica solo inglés; sirve para elaborar borradores de explicaciones en inglés que luego se revisan o traducen.

## Benchmarks y rendimiento

| Evaluación | Resultado | Notas |
|---|---|---|
| Matemáticas multi-paso sin herramientas | 74 % de precisión | Dato reportado en la model card por el autor; sin benchmark detallado ni conjunto especificado |
| Otras evaluaciones (MMLU, HumanEval, GSM8K, etc.) | No disponible | La model card no publica más cifras |

## Requisitos de hardware

- VRAM estimada para inferencia (cuantización Q4_K_M): aproximadamente 5-6 GB para los pesos; el total depende de la ventana de contexto y del tamaño del KV cache. Al ser un modelo de 8B, el KV cache escala con la longitud del prompt.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 (holgada), A10G, L4; también funciona en A100/H100 aunque el modelo no los aprovecha al máximo.
- Cabe en GPU consumer modernas de 8-12 GB con cuantizaciones Q4/Q5; con Q8 puede requerir ~9-10 GB solo para pesos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y clientes compatibles con GGUF. Para servidores con GPU, vLLM requiere formato safetensors, no GGUF; TGI tambien optimiza sobre safetensors. La model card propone un script con Gradio y `llama_cpp`.
- Latencia y throughput: no disponibles en la información proporcionada. En CPU la generación será notablemente más lenta que en GPU; con cuantización Q4_K_M en GPU consumer se espera un throughput razonable para un 8B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-SAM (GGUF) | 8B | 128k heredados (según base) | Llama 3.1 | Hugging Face (sam-llm-dev) | Derivado QLoRA educativo, GGUF, foco low-VRAM e inglés |
| Llama-3.1-8B-Instruct (original) | 8B | 128k | Llama 3.1 | Hugging Face (meta-llama) | Modelo base generalista, safetensors y GGUF de terceros |
| Mistral-7B-Instruct | 7B | 32k | Apache 2.0 | Hugging Face | Licencia permisiva para uso comercial; no-GGUF de origen |
| Gemma 2 9B Instruct | 9B | 8k | Gemma Terms | Hugging Face (Google) | Buena calidad generalista; contexto menor |

No hay datos de benchmarks comparativos publicados en la información disponible para posicionar Llama-3.1-8B-SAM frente a estos alternativas; la única cifra es el 74 % en matemáticas standalone.

## Limitaciones y advertencias

- Riesgo de alucinación en hechos y matemáticas: la propia model card advierte que no se use para cálculos numéricos no verificados; el 74 % de precisión en matemáticas multi-paso sin herramientas es insuficiente para uso crítico.
- El modelo está declarado solo para inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La licencia Llama 3.1 Community License impone restricciones (uso comercial permitido con condiciones, límite de usuarios mensuales para algunos supuestos, obligationes de atribución y política de uso aceptable); es necesario revisar los términos antes de producción.
- Al tratarse de un QLoRA sobre Llama-3.1-8B-Instruct, hereda sesgos del modelo base y de los datos de ajuste.
- La especialización educativa puede degradar el rendimiento en tareas generales (código, agentes) comparado con el Instruct original.
- La model card no documenta un sistema de tool calling nativo; la calculadora del script se gestiona en la capa de aplicación.
- La longitud de contexto efectiva no está verificada en este checkpoint: aunque el base admite 128k, la ventana práctica y el KV cache a cuantización GGUF pueden limitarla.
- El repositorio pesa 123 GB, lo que implica múltiples archivos de cuantización; conviene descargar solo la variante necesaria.
- No hay benchmarks completos (MMLU, HumanEval, GSM8K) ni evaluación de seguridad publicados.

## Enlaces

- Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Dataset RAG referenciado: https://huggingface.co/datasets/sam-llm-dev/SAM_RAG
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
