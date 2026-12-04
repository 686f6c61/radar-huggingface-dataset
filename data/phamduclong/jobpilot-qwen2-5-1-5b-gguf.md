# phamduclong/jobpilot-qwen2.5-1.5b-GGUF

## Resumen

jobpilot-qwen2.5-1.5b-GGUF es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, empaquetado en formato GGUF por el usuario phamduclong. El nombre sugiere un propósito orientado a tareas de búsqueda de empleo ("jobpilot"), aunque la model card no documenta el dataset de entrenamiento ni el objetivo concreto del ajuste. El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parámetros desarrollado por el equipo Qwen de Alibaba.

La relevancia de esta ficha es limitada: se trata de un modelo derivado con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. Su interés práctico reside en que hereda la arquitectura y el tokenizador de Qwen2.5-1.5B, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama. El repositorio ocupa 1,0 GB y contiene una única cuantización Q4_K_M.

Dado que la model card es mínima y no aporta información sobre el proceso de ajuste, esta ficha se apoya en las características conocidas del modelo base Qwen2.5-1.5B-Instruct y marca explícitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5 soporta hasta 32.768 tokens nativos, ampliable; no confirmado para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | no disponibles (el modelo base es multilingue, pero el ajuste no lo declara) |
| Licencia | no disponible |
| Formato de pesos | GGUF (para llama.cpp / llama-cpp / Ollama) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), RoPE y tokenizador BPE de Qwen. El ajuste fino se realizó, según la model card, con Unsloth, una librería de entrenamiento optimizado que acelera el fine-tuning y la conversión a GGUF. La model card indica que el modelo "fue entrenado 2x más rápido con Unsloth", pero no especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni hiperparámetros.

No se documenta ninguna innovación técnica propia más allá del ajuste fino y la conversión a GGUF. No hay información sobre decodificación especulativa, atención lineal ni modificaciones arquitectónicas. Tampoco se detalla si el ajuste fue supervisado (SFT) o con preferencias. La única evidencia del proceso es la mención a Unsloth y la inclusión de un Modelfile para Ollama.

## Capacidades

- Generación de texto conversacional: hereda la capacidad de instrucción del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento y matemáticas básicas: el modelo base rinde de forma modesta en tareas de razonamiento a este tamaño; no hay datos del ajuste.
- Generación de código: el modelo base Qwen2.5 tiene competencia limitada en código a 1,5B parámetros; no confirmado tras el ajuste.
- Soporte de tool calling / function calling: el modelo base Qwen2.5-Instruct lo soporta; no confirmado para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamaño de 1,5B limita la fiabilidad en cadenas largas.
- Capacidades multilingües: el modelo base es multilingüe, pero el ajuste no declara idiomas.
- Modo thinking: no disponible.
- Visión o audio: no disponible (la model card menciona `llama-mtmd-cli` como ejemplo genérico, pero el modelo es solo texto).

## Casos de uso

- Prototipado rápido de asistentes conversacionales en local: al ser un GGUF de 1,0 GB en Q4_K_M, puede cargarse con llama.cpp u Ollama en portátiles sin GPU dedicada, lo que lo hace útil para validar flujos de conversación antes de invertir en modelos mayores.
- Clasificación y extracción de información en textos de empleo: dado el nombre "jobpilot", podría emplearse para etiquetar ofertas de trabajo, extraer requisitos o resumir descripciones de puestos, siempre que se valide su calidad con un conjunto de prueba propio.
- Generación de borradores de cartas de presentación o respuestas a ofertas: el ajuste podría estar orientado a este dominio, aunque no hay evidencia documentada; se usaría como generador de borradores sujeto a revisión humana.
- Chatbot de soporte en aplicaciones de escritorio: su tamaño permite empaquetarlo dentro de una aplicación local con Ollama, sin depender de APIs externas, para tareas de FAQ o guiado paso a paso.
- Filtrado y enrutamiento de candidaturas: integrado en un pipeline, podría clasificar currículos o mensajes entrantes por categoría, usando el modo conversacional con plantillas de prompt fijas.
- Educación y experimentación: sirve como banco de pruebas para estudiar el efecto de un fine-tuning ligero sobre un modelo base pequeño, comparando respuestas antes y después del ajuste.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local vía llama.cpp, permite procesar textos sensibles (CV, datos personales) sin enviarlos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base. Tampoco se documenta una evaluación cualitativa del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 1,0 GB; con overhead de contexto y KV cache, se estiman entre 1,5 y 2,5 GB de memoria para contextos moderados.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli -hf phamduclong/jobpilot-qwen2.5-1.5b-GGUF --jinja`), Ollama (la model card incluye un Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; a 1,5B parámetros en Q4_K_M sobre CPU moderna se esperan decenas de tokens por segundo, y sobre GPU consumer cientos, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jobpilot-qwen2.5-1.5b-GGUF | 1,54B | no disponible | no disponible | GGUF (Q4_K_M) | Ajuste comunitario sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (nativo) | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo base oficial, con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con contexto largo |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Alternativa pequeña orientada a eficiencia |

La comparación directa con el modelo base es la más relevante: este ajuste no documenta mejoras medibles frente a Qwen2.5-1.5B-Instruct, por lo que en ausencia de benchmarks conviene tratar el modelo base oficial como referencia por defecto.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor o asumir la licencia del modelo base (Apache 2.0 para Qwen2.5-1.5B-Instruct) con cautela.
- Sin benchmarks ni evaluación: no hay evidencia de que el ajuste mejore al modelo base en ninguna tarea; podría degradarlo.
- Dataset de entrenamiento no documentado: se desconoce la composición, el volumen y los posibles sesgos introducidos.
- Riesgo de alucinación: a 1,5B parámetros el riesgo es alto, especialmente en tareas factuales o de razonamiento multi-paso.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, el ajuste no declara la longitud efectiva; los GGUF pueden recortar el contexto según configuración.
- Idiomas no declarados: no se garantiza un rendimiento multilingüe tras el ajuste.
- Madurez del repositorio: cero descargas y cero likes, creado y actualizado en la misma fecha, sin historial de mantenimiento.
- Una sola cuantización: solo se publica Q4_K_M; no hay opciones Q5, Q8 o FP16 para evaluar pérdida de calidad.
- Advertencia sobre el nombre: "jobpilot" sugiere un dominio concreto, pero no hay documentación que confirme el alcance real del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phamduclong/jobpilot-qwen2.5-1.5b-GGUF
- Unsloth (librería de entrenamiento y conversión): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
