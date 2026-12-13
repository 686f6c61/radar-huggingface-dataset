# SanjAIWorks/Mobi-4B-GGUF

## Resumen

Mobi-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por SanjAIWorks (el equipo de investigación que la model card atribuye a ELDAEON) y distribuido en formato GGUF para ejecución local en iPhone. Se trata de un destilado del modelo base Qwen/Qwen3.5-4B, afinado específicamente para tareas agénticas en dispositivos móviles, con un foco declarado en PhoneAgentBench v1.2, matemáticas (GSM8K) y conocimiento general (MMLU). El modelo se publica bajo licencia Apache-2.0 y el repositorio ocupa 6,7 GB.

La propuesta de valor es la inferencia totalmente on-device en hardware Apple: la model card indica que funciona en iPhone con 8 GB de memoria (cuantización Q4_K_M) y con 12 GB (Q5_K_M), usando llama.cpp. Arquitectónicamente combina atención lineal Gated DeltaNet con atención completa con gating en un patrón 3:1, sobre 32 capas, con una ventana de contexto declarada de 262.000 tokens y un vocabulario de 248.000 tokens.

Es relevante ahora porque empuja el paradigma de agentes locales hacia el móvil: el modelo se acompaña de un arnés agéntico nativo (aplicación Mobi AI en la App Store), un proyector de visión en F16 y un adaptador LoRA que, según el autor, es el que produce las puntuaciones reportadas al aplicarse sobre Qwen3.5-4B en Q5_K_M. No obstante, la información pública disponible es escasa y procede casi exclusivamente de la model card del autor, sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) y atención completa con gating en patrón 3:1; 32 capas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | Q5_K_M (5 bits) y Q4_K_M (4 bits); proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye LoRA en GGUF y mmproj en GGUF) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B y conserva su arquitectura híbrida: 32 capas que alternan Gated DeltaNet (atención lineal con estado recurrente) y atención completa con gating en una proporción 3:1. Esta combinación busca reducir el coste computacional y de memoria de la atención cuadrática manteniendo la capacidad de recuperación de contexto largo, lo que explica la ventana declarada de 262.000 tokens y un vocabulario de 248.000 tokens, coherente con la familia Qwen.

El entrenamiento se describe como una destilación desde un "frontier teacher model" sobre tareas agénticas de iPhone, realizada por el equipo de investigación de ELDAEON. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El artefacto publicado como adaptador LoRA (`adapter/mobi-4b-lora-f16.gguf`) es, según el autor, el que aplicado sobre Qwen3.5-4B en Q5_K_M produce las puntuaciones reportadas, lo que sugiere que el ajuste fino se realizó mediante LoRA y se fusionó o distribuye por separado. No se documentan innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a asistentes en dispositivo.
- Razonamiento matemático y resolución de problemas tipo GSM8K.
- Conocimiento general y respuesta a preguntas tipo MMLU.
- Comportamiento agéntico en tareas de teléfono (PhoneAgentBench v1.2), presumiblemente con uso de herramientas y acciones sobre la interfaz.
- Soporte de visión mediante el proyector `mmproj-F16.gguf` (capacidad multimodal imagen-texto).
- Ejecución local en iPhone mediante llama.cpp, sin dependencia de servidores.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Asistente personal en iPhone sin conexión: el modelo se ejecuta íntegramente en el dispositivo con cuantización Q4_K_M en equipos de 8 GB, lo que permite conversaciones privadas sin enviar datos a la nube.
- Automatización de tareas en la interfaz del teléfono: gracias a su ajuste en PhoneAgentBench v1.2, puede encadenar acciones multi-paso (abrir apps, rellenar formularios, navegar menús) dentro del arnés agéntico nativo.
- Resolución de dudas matemáticas y cálculo cotidiano: con un 95,0 % declarado en GSM8K, es adecuado para asistencia educativa o verificación de cálculos en movilidad.
- Respuesta a preguntas de cultura general y consultas informativas: el 96,7 % declarado en MMLU (respuestas completadas) lo sitúa como asistente de conocimiento general offline.
- Descripción y análisis de imágenes en el dispositivo: el proyector de visión F16 permite tareas de accesibilidad (lectura de documentos, identificación de objetos) sin salir del teléfono.
- Integración en pipelines de desarrollo con llama.cpp: al ser GGUF y Apache-2.0, puede embeberse en aplicaciones iOS o prototipos de escritorio para pruebas de agentes locales.
- Prototipado de agentes con contexto largo: la ventana de 262.000 tokens permite arrastrar historiales extensos o documentos completos en una sola sesión local.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Qwen3.5-4B | Mobi-4B |
|---|---|---|
| PhoneAgentBench v1.2 | 65,5 % | 86,7 % |
| Math (GSM8K) | 92,5 % | 95,0 % |
| MMLU (respuestas completadas) | 87,9 % | 96,7 % |

El autor enlaza los ficheros de resultados (`results/phoneagentbench.jsonl`, `results/math_gsm8k.jsonl`, `results/mmlu_sample.jsonl`) como evidencia. No se han publicado resultados adicionales ni evaluaciones de terceros en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M para iPhone con 8 GB de memoria; Q5_K_M para iPhone con 12 GB. El repositorio completo ocupa 6,7 GB, pero cada cuantización individual es menor.
- GPU recomendadas: no se especifican; el objetivo declarado es Apple Silicon en iPhone mediante llama.cpp. Para escritorio, cualquier GPU con suficiente VRAM para la cuantización elegida (orientativamente, más de 4 GB para Q4_K_M y más de 5 GB para Q5_K_M, sin contar el proyector de visión).
- ¿Cabe en GPU de consumo? Sí, previsiblemente en RTX 3060/4060 y superiores por el tamaño de 4,2 B parámetros, aunque el autor no lo documenta.
- Opciones de despliegue: llama.cpp (mencionado explícitamente); otros runners compatibles con GGUF como Ollama o LM Studio son plausibles pero no confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Mobi-4B | 4,2 B | 262.000 | Apache-2.0 | Agente móvil on-device | GGUF en HF |
| Qwen3.5-4B (base) | ~4 B | no disponible | Apache-2.0 | Propósito general | HF |
| Modelos de 3-4 B para móvil (p. ej. Phi-3-mini, Gemma 2B) | 2-4 B | 4K-128K según modelo | Licencias variables | Propósito general on-device | Múltiples formatos |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; los datos de Qwen3.5-4B proceden únicamente de la tabla del autor.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- No se documentan sesgos conocidos, composición del dataset de destilación ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación inherente a modelos de 4 B; el 96,7 % en MMLU reportado es llamativamente alto para ese tamaño y conviene contrastarlo.
- Idiomas soportados no disponibles: no hay garantía de calidad fuera del inglés (o de los idiomas del dataset de destilación, no especificado).
- La ventana de 262.000 tokens es una especificación heredada del base; su eficacia real en un modelo de 4 B y en cuantización de 4-5 bits no está validada.
- La licencia Apache-2.0 permite uso comercial, pero la model card incluye promociones de una app de pago y códigos de descuento, lo que conviene separar de la licencia del modelo.
- El rendimiento agéntico está medido en un arnés propietario (PhoneAgentBench v1.2) y una app concreta; la reproducibilidad fuera de ese entorno no está garantizada.
- El adaptador LoRA se distribuye por separado; quien use solo el GGUF cuantizado debe asumir que las puntuaciones reportadas corresponden a la combinación LoRA + Q5_K_M.

## Enlaces

- Hugging Face: https://huggingface.co/SanjAIWorks/Mobi-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- App Mobi AI (App Store): https://apps.apple.com/app/id6841709510
- Ficheros de resultados citados: `results/phoneagentbench.jsonl`, `results/math_gsm8k.jsonl`, `results/mmlu_sample.jsonl` (en el repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp
