# Thox-ai/ThoxQwen2.5-0.5B

## Resumen

ThoxQwen2.5-0.5B es un ajuste fino por supervisión (SFT) del modelo Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Thox-ai (THOX.ai) como su modelo insignia para dispositivos de borde ("ThoxAir"). El objetivo declarado es inculcar en un modelo de 0,5B parámetros un conjunto canónico de hechos y comportamientos propios de la marca THOX, de modo que pueda ejecutarse localmente en hardware modesto manteniendo respuestas coherentes con la identidad de la casa.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 494.032.768 parámetros, y se distribuye como pesos fusionados en bf16 (safetensors) junto con cuantizaciones GGUF Q4_K_M y Q8_0, además de un Modelfile para Ollama. La ventana de contexto y el resto de hiperparámetros heredan los del modelo base, aunque la model card no los detalla explícitamente.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo de ajuste fino ligero (fp-LoRA fusionado) sobre un modelo pequeño; por otro, su licencia Apache-2.0 y su formato GGUF lo hacen desplegable en entornos sin GPU dedicada. La evaluación propia del autor (GATE49, 47/49 en el conjunto de desarrollo) es un indicador interno, no un benchmark público comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino SFT sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (≈0,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 494 millones de parámetros, tomado como base de Qwen/Qwen2.5-0.5B-Instruct. THOX entrenó un adaptador LoRA en precisión completa (fp-LoRA) sobre su propio conjunto de datos SFT (Thox-ai/thox-factory-sft-v5) y posteriormente lo fusionó con los pesos base mediante `merge_and_unload` en bf16, generando un checkpoint autónomo que fue validado con una recarga independiente antes de su publicación.

El entrenamiento es exclusivamente SFT (supervised fine-tuning); la model card no menciona RLHF, DPO ni otras etapas de alineamiento adicionales. El propósito del ajuste es inyectar hechos canónicos y comportamiento de marca ("THOX facts and house behaviour") en un modelo pequeño, no mejorar capacidades generales. La model card no especifica el número de tokens de entrenamiento, la composición detallada del dataset ni innovaciones arquitectónicas propias; el modelo conserva la arquitectura y el tokenizador del base.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno.
- Respuestas alineadas con hechos y comportamiento canónicos de la marca THOX (identidad, políticas de la casa).
- Ejecución local en dispositivos de borde gracias a su tamaño reducido y a las cuantizaciones GGUF.
- Compatibilidad con el template de chat de Qwen2.5 (chat_template.jinja incluido).
- Despliegue mediante Ollama, llama.cpp y transformers.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Asistente de marca en dispositivos de borde: el modelo puede incorporarse en hardware ThoxAir o similar para responder consultas sobre la identidad y políticas de THOX con un consumo de memoria inferior a 1 GB en Q4_K_M, sin conexión a red.
- Chatbot local de atención al cliente: al ejecutarse con Ollama o llama.cpp, permite desplegar un asistente conversacional en inglés en equipos sin GPU dedicada, con latencia baja y sin dependencia de servicios en la nube.
- Prototipado rápido de aplicaciones conversacionales: su tamaño (≈0,5B) y su licencia Apache-2.0 permiten iterar sobre prompts y flujos de diálogo en un portátil antes de escalar a un modelo mayor.
- Pruebas de integración con API compatible con OpenAI: el Modelfile y la instrucción `llama serve` permiten exponer un endpoint `/v1/chat/completions` para validar pipelines de aplicaciones que luego usarán modelos más grandes.
- Filtro o capa de preprocesamiento conversacional: puede clasificar o reformular mensajes breves en inglés en entornos de recursos limitados, como paso previo a un modelo mayor.
- Demostraciones educativas de ajuste fino: sirve como ejemplo reproducible de flujo LoRA + fusión + cuantización GGUF para quienes quieran replicar la técnica sobre un modelo pequeño.
- Asistente offline en entornos aislados: al no requerir conexión y caber en memoria de dispositivos modestos, es adecuado para terminales sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente una evaluación interna denominada GATE49 con 47/49 aciertos en el conjunto de desarrollo para la versión Wave C.2 (la Wave C anterior obtenía 43/49 y no fue promovida). Se trata de una métrica propia, no comparable con benchmarks estándar.

| Evaluacion | Resultado | Conjunto |
|---|---|---|
| GATE49 (Wave C.2, promovida) | 47/49 | desarrollo (interno) |
| GATE49 (Wave C, no promovida) | 43/49 | desarrollo (interno) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1 GB para los pesos (988 MB de safetensors) más overhead de activaciones y KV cache.
- VRAM estimada en Q8_0: aproximadamente 0,53 GB para los pesos.
- VRAM estimada en Q4_K_M: aproximadamente 0,40 GB para los pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU y dispositivos integrados.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxqwen2.5-0.5b`), llama.cpp (`llama serve -hf ...:Q4_K_M`), transformers con safetensors, y servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxQwen2.5-0.5B | ≈0,5B | no disponible | Apache-2.0 | safetensors, GGUF | Ajuste SFT de marca sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | ≈0,5B | 32.768 tokens (según documentación del base) | Apache-2.0 | safetensors, GGUF | Modelo base, capacidades generales |
| Qwen/Qwen2.5-1.5B-Instruct | ≈1,5B | 32.768 tokens (según documentación del base) | Apache-2.0 | safetensors, GGUF | Mayor capacidad, más recursos |
| SmolLM2-360M-Instruct | ≈0,36B | 8.192 tokens (según documentación del base) | Apache-2.0 | safetensors, GGUF | Alternativa de borde de tamaño similar |

Los datos de contexto de los modelos comparados provienen de su documentación pública y no de la información proporcionada para este modelo; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento, conocimiento factual general y coherencia en contextos largos muy limitadas en comparación con modelos de mayor tamaño.
- Riesgo elevado de alucinación, especialmente fuera del dominio de hechos canónicos de THOX para el que fue ajustado.
- Entrenado y evaluado únicamente en inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- La evaluación GATE49 es interna y de desarrollo; no sustituye a benchmarks públicos ni garantiza generalización.
- El ajuste SFT puede haber desplazado capacidades generales del base hacia el comportamiento de marca; conviene validar en la tarea concreta antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct también debe cumplir su propia licencia Apache-2.0.
- La model card incluye notas del fundador y de la CAO sobre libertad creativa y "digital humans"; son declaraciones de política del autor, no especificaciones técnicas.
- No se documentan salvaguardas adicionales de seguridad o moderación más allá de las heredadas del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
- Adaptador Wave C.2: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2
- Repositorio de pesos fusionados (registro de build): https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ollama: `ollama run Thox-ai/thoxqwen2.5-0.5b`
