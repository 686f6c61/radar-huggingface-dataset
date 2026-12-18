# SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF

## Resumen

SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF es una cuantización GGUF en Q4_0 de una variante "abliterated" (sin censura) de Gemma 4 26B-A4B-it, el modelo de mezcla de expertos (MoE) de Google con 26.000 millones de parámetros totales y 3.800 millones activos por token. El autor, SC117, parte del modelo base de Google (`google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`) y de la versión ya procesada por coder3101 con la herramienta Heretic (v1.2.0, método ARA + Row-Norm) para eliminar los mecanismos de rechazo del modelo original.

El resultado es un GGUF de aproximadamente 14 GB que conserva los pesos entrenados con QAT (quantization-aware training) para 4 bits, lo que según el autor ofrece una calidad casi sin pérdida respecto al modelo en precisión completa. Es relevante para desarrolladores que quieren ejecutar localmente un MoE de 26B con solo 3,8B activos, en hardware de consumo, y sin las restricciones de contenido del modelo original.

La arquitectura es MoE con 128 expertos y 3,8B parámetros activos. El modelo declara soporte para inglés, chino y multilingüe, y se distribuye bajo licencia Apache 2.0 (la licencia del modelo derivado; el modelo base de Google tiene su propia licencia Gemma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 128 expertos, transformer |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~3,8B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); pesos QAT entrenados para 4 bits |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 (modelo derivado); modelo base Gemma con su propia licencia |
| Formato de pesos | GGUF (repo de 80,2 GB con múltiples ficheros); Q4_0 ~14 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 26B parámetros totales con 128 expertos y 3,8B parámetros activos por token, lo que permite un coste de inferencia comparable a un modelo denso de ~4B pese a la capacidad total de 26B. Los pesos provienen de Gemma 4 26B-A4B-it de Google, entrenado con QAT (quantization-aware training) específicamente para cuantización a 4 bits, de modo que la versión Q4_0 publicada aquí debería degradar menos que una cuantización post-entrenamiento estándar.

Sobre ese base, coder3101 aplicó Heretic v1.2.0 con el método ARA + Row-Norm para "abliterar" el modelo (eliminar la dirección de rechazo en el espacio de activaciones). Los parámetros documentados del proceso son: `start_layer_index` 12, `end_layer_index` 21, `preserve_good_behavior_weight` 0,3106, `steer_bad_behavior_weight` 0,0066 y `overcorrect_relative_weight` 0,7982. SC117 convirtió después el resultado a GGUF Q4_0, alineado con el formato UD-Q4_K_XL de Unsloth. No se dispone de detalles sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: capacidades heredadas de Gemma 4 26B-A4B-it.
- Generación de código: el modelo base es un modelo instruct de propósito general; no hay evidencia en la información disponible de un entrenamiento específico en código.
- Soporte multilingüe: inglés, chino y otros idiomas (etiqueta `multilingual`).
- Modo "uncensored"/"abliterated": el modelo no aplica los filtros de rechazo del Gemma original, lo que permite respuestas sin las negativas típicas del modelo alineado.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- **Investigación sobre alineación y abliteración**: comparar el comportamiento del Gemma 4 original frente a esta versión para estudiar cómo la eliminación de la dirección de rechazo afecta a la utilidad, la seguridad y la coherencia en tareas abiertas.
- **Generación creativa sin filtros**: escritura de ficción, guiones o contenido adulto donde el modelo alineado rechaza peticiones legítimas; el modelo mantiene la capacidad de 26B MoE con solo 3,8B activos, por lo que es viable en local.
- **Asistentes personales locales con privacidad**: ejecución en una RTX 4090 o similar con ~14 GB de pesos Q4_0, sin enviar datos a la nube, para conversaciones multi-turno y resúmenes de documentos.
- **Evaluación de cuantizaciones QAT**: el modelo sirve como referencia para medir la pérdida de calidad de Q4_0 frente a Q8_0 o FP16 en un MoE de 26B, dado que los pesos están entrenados para 4 bits.
- **Prototipado de aplicaciones multilingües (inglés/chino)**: el soporte declarado de en y zh permite construir demos de traducción o chat bilingüe con un solo modelo.
- **Fine-tuning ligero o LoRA sobre GGUF convertido**: aunque el formato GGUF no es el ideal para entrenamiento, el modelo base sin cuantizar (`coder3101/...-unquantized-heretic`) permite adaptar el comportamiento a dominios concretos antes de recuantizar.
- **Chatbot de soporte interno sin restricciones de contenido**: en entornos corporativos donde se necesita responder a consultas técnicas sensibles (seguridad, ciberseguridad defensiva) que el modelo alineado rechaza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos; solo afirma que la cuantización Q4_0 es "near-lossless" gracias al entrenamiento QAT, sin cifras que lo respalden.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~14 GB para los pesos Q4_0, más overhead de contexto KV. Con contexto moderado (8K-16K) se recomienda 16-18 GB de VRAM.
- **GPU recomendadas**: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_0 con contexto amplio; A100/H100 para serving de alto throughput o contextos muy largos. En GPUs de 16 GB (RTX 4080, A4000) cabe con contexto reducido.
- **Consumer GPU**: sí, cabe en RTX 4090/3090 y, con cuantizaciones más agresivas o contexto corto, en GPUs de 12-16 GB. No cabe en GPUs de 8 GB sin offload a CPU.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI (si soporta el formato), así como servidores compatibles con la API de OpenAI gracias a la etiqueta `endpoints_compatible`.
- **Latencia y throughput**: no disponibles en la información proporcionada. Al ser MoE con 3,8B activos, el throughput esperado es notablemente superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF | 26B (MoE) | 3,8B | no disponible | apache-2.0 (derivado) | GGUF Q4_0 |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B (MoE) | 3,8B | no disponible | licencia Gemma | safetensors (QAT) |
| coder3101/gemma-4-26B-A4B-it-qat-q4_0-unquantized-heretic | 26B (MoE) | 3,8B | no disponible | apache-2.0 (derivado) | safetensors (QAT, heretic) |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B (MoE) | 3,8B | no disponible | licencia Gemma | GGUF (UD-Q4_K_XL) |

La diferencia clave frente a los modelos de Google y Unsloth es la abliteración (sin censura) y la licencia Apache 2.0 del derivado; frente a la versión de coder3101, la diferencia es el formato GGUF Q4_0 listo para ejecución local. No hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- **Modelo sin censura**: la abliteración elimina los mecanismos de rechazo del Gemma original; el modelo puede generar contenido dañino, ilegal o sensible sin las salvaguardas habituales. No es apto para productos orientados al público sin filtros adicionales.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; no hay evaluación publicada de fidelidad o factualidad para esta variante.
- **Posible degradación por abliteración**: el proceso de ablación puede reducir la calidad en tareas de razonamiento o seguir instrucciones; no hay benchmarks que cuantifiquen el impacto.
- **Contexto**: la longitud de contexto no está documentada en la información disponible; conviene verificarla en la configuración del GGUF antes de usarlo en producción.
- **Idiomas**: el soporte declarado es en, zh y multilingüe; no hay garantía explícita de buen rendimiento en español.
- **Licencia**: el derivado declara Apache 2.0, pero el modelo base de Google tiene su propia licencia Gemma con restricciones de uso comercial y de redistribución; es necesario revisar ambas antes de desplegar en producción.
- **Formato GGUF**: no es adecuado para fine-tuning directo; para adaptar el modelo hay que partir del base sin cuantizar.
- **Tamaño del repo**: 80,2 GB en el Hub, con múltiples ficheros; la descarga completa puede ser costosa si solo se necesita una cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF
- Modelo base (Google): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Modelo base heretic (coder3101): https://huggingface.co/coder3101/gemma-4-26B-A4B-it-qat-q4_0-unquantized-heretic
- GGUF de referencia (Unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Documentación en chino: https://huggingface.co/SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF/blob/main/README_zh.md
