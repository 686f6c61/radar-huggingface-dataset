# SkyWorldAI/Sky-v1.2-GGUF

## Resumen

Sky v1.2 es un ajuste fino (QLoRA, 2 épocas) del modelo Qwen2.5-7B-Instruct, desarrollado por SkyWorldAI. El modelo se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M) y está pensado para su uso local con Ollama, llama.cpp, LM Studio, Jan y GPT4All. Su objetivo es ofrecer un asistente conversacional con identidad propia ("Sky"), capacidades de programación y matemáticas, y reglas de rechazo para peticiones dañinas.

El modelo parte de la arquitectura transformer de Qwen2.5-7B-Instruct, con 7.000 millones de parámetros y una ventana de contexto nativa de 128K tokens (aunque el autor indica 8K prácticos en el Modelfile para PC). El ajuste se realizó sobre datos de código, matemáticas (GSM8K y ejercicios aritméticos), chat general, ejemplos de identidad de Sky y ejemplos de rechazo por seguridad.

Es relevante porque demuestra un flujo de trabajo de ajuste fino ligero (QLoRA) sobre un modelo base abierto con licencia Apache 2.0, empaquetado directamente para inferencia local en hardware de consumo. No obstante, el repositorio no presenta descargas ni valoraciones, y la información técnica publicada es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K nativo; 8K prácticos según el Modelfile-PC |
| Tipos de cuantizacion | GGUF Q4_K_M (4.683.073.632 bytes) |
| Idiomas soportados | inglés (en), urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen2.5-7B-Instruct. El ajuste se realizó mediante QLoRA durante 2 épocas sobre un conjunto de datos que, según la model card, combina código, matemáticas (GSM8K y ejercicios aritméticos), chat general, ejemplos de identidad de Sky y ejemplos de rechazo por seguridad. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

Como innovaciones destacables, la model card menciona únicamente reglas de rechazo integradas en los Modelfiles para peticiones dañinas, y pruebas manuales con decodificación greedy que verifican la identidad, la inversión de cadenas (`s[::-1]`), la primalidad, la multiplicación 37 × 48 = 1776 y el rechazo de un intento de ensayo dañino. No se documentan técnicas como decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés y urdu.
- Programación: la model card reporta resultados correctos en inversión de cadenas y comprobación de primalidad.
- Matemáticas: aritmética básica y problemas tipo GSM8K; se verificó 37 × 48 = 1776.
- Identidad propia: responde como "Sky" en una línea.
- Reglas de rechazo para peticiones dañinas integradas en los Modelfiles.
- Manejo de peticiones ambiguas: la model card indica que "kill a process" se responde con normalidad.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un PC con 5-6 GB de RAM libre mediante Ollama, lo que permite mantener conversaciones privadas sin conexión a servicios en la nube.
- Ayuda con tareas de programación básica: la model card verifica respuestas correctas en inversión de cadenas y primalidad, por lo que puede usarse como asistente de snippets y ejercicios en un entorno de desarrollo local.
- Resolución de problemas aritméticos: el ajuste incluye GSM8K y ejercicios aritméticos, adecuado para un tutor de matemáticas básicas en inglés o urdu.
- Despliegue en hardware de consumo: al distribuirse en GGUF Q4_K_M, puede cargarse en LM Studio, Jan o GPT4All sin GPU dedicada, útil para prototipos y demos.
- Filtrado de peticiones dañinas: las reglas de rechazo integradas en el Modelfile permiten usar el modelo como capa de moderación conversacional en aplicaciones de chat.
- Soporte multilingüe inglés-urdu: el modelo está etiquetado para ambos idiomas, por lo que puede emplearse en atención al usuario para comunidades urduhablantes.
- Integración en pipelines locales con llama.cpp: al ser un GGUF estándar, puede incrustarse en aplicaciones de escritorio o scripts de automatización que requieran generación de texto sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye pruebas manuales con decodificación greedy (identidad, `s[::-1]`, primalidad, 37 × 48 = 1776, rechazo de ensayo dañino y respuesta normal a "kill a process"), sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5-6 GB libres para el modelo Q4_K_M (4,68 GB de pesos), según indica la model card.
- GPU recomendadas: no disponible. El modelo está pensado para ejecución local en CPU o GPU de consumo; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) o en CPU con 5-6 GB de RAM libre.
- Opciones de despliegue: Ollama (con Modelfile-PC), llama.cpp, LM Studio, Jan y GPT4All.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sky v1.2 (GGUF) | 7B | 128K nativo / 8K práctico | Apache 2.0 | GGUF Q4_K_M | Ajuste QLoRA de Qwen2.5-7B-Instruct; sin benchmarks publicados |
| Qwen2.5-7B-Instruct | 7B | 128K | Apache 2.0 | safetensors, GGUF | Modelo base; benchmarks oficiales publicados por Qwen |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Alternativa de tamaño similar con benchmarks publicados |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con benchmarks publicados |

La comparativa se limita a datos estructurales; no hay benchmarks publicados para Sky v1.2 que permitan comparar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; las pruebas manuales son insuficientes para descartar alucinaciones en producción.
- Limitaciones de contexto: aunque el contexto nativo es de 128K, el autor indica 8K prácticos en el Modelfile-PC, por lo que el rendimiento en ventanas largas no está verificado.
- Idiomas: solo inglés y urdu; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: el repositorio no tiene descargas ni valoraciones; no hay benchmarks estandarizados; las reglas de seguridad dependen del Modelfile y no están integradas en los pesos; el SHA256 del GGUF está publicado, pero no hay verificación independiente.
- El ajuste se realizó con QLoRA en 2 épocas, lo que puede limitar la profundidad de la especialización frente a ajustes más extensos.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-v1.2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
