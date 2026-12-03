# Softsasi/Neural-1-Verify-Q4_K_M-GGUF

## Resumen

Neural-1-Verify-Q4_K_M-GGUF es una compilación cuantizada en formato GGUF del modelo Softsasi/Neural-1-Verify, un ajuste fino de Qwen2.5-1.5B-Instruct orientado a la verificación de afirmaciones (claim verification) y la detección de alucinaciones. Lo desarrolla Softsasi, empresa de IA open weight con sede en Bangladés, y está pensado para ejecutarse en CPU o GPU de gama baja mediante llama.cpp, Ollama o LM Studio, con un único archivo de 986 MB.

El modelo resuelve un problema concreto: dado un enunciado y, opcionalmente, evidencia, emitir un veredicto de verificación con tres clases objetivo, siguiendo el esquema del dataset FEVER (v1.0 y v2.0). Al estar construido sobre un transformer denso de 1.500 millones de parámetros con una ventana de contexto de 4.096 tokens (según la configuración de ejemplo del autor), es adecuado para pipelines de fact-checking de bajo coste y despliegue local.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache-2.0 y disponibilidad en formato GGUF listo para Ollama, lo que facilita integrar un verificador de afirmaciones en aplicaciones de moderación de contenido, asistentes RAG o sistemas de control de calidad sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (valor usado en el ejemplo de `llama-server` de la model card; no se declara un máximo oficial distinto) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base se distribuye en FP16 (3,09 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`neural-1-verify-q4_k_m.gguf`, 986 MB); el base en safetensors FP16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2, y se ha ajustado mediante fine-tuning supervisado sobre el dataset Softsasi/Neural-1-Verify-Dataset, construido a partir de FEVER v1.0 y v2.0 en formato Parquet. El proceso de entrenamiento se realizó con Unsloth sobre la variante `unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit`, y posteriormente los pesos se fusionaron en FP16 y se cuantizaron a Q4_K_M con llama.cpp mediante `ggml-org/gguf-my-repo`.

La tarea modelada es de clasificación de texto con tres clases de veredicto (el model-index declara `Target Verdict Classes = 3` sobre el split de validación de FEVER). No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de FEVER, ni si se aplicaron etapas de RLHF o DPO. Tampoco se describen innovaciones arquitectónicas propias: se trata de un ajuste fino estándar sobre una arquitectura Qwen2 existente.

## Capacidades

- Verificación de afirmaciones (claim verification) con tres clases de veredicto, siguiendo el esquema FEVER.
- Detección de alucinaciones y comprobación de hechos frente a evidencia proporcionada.
- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Formato conversacional (`conversational`) compatible con plantillas de chat vía `--jinja` en llama.cpp.
- Ejecución local en CPU y GPU mediante llama.cpp, Ollama y LM Studio.
- Exposición como API compatible con OpenAI a través de `llama-server` (`/v1/chat/completions`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación de afirmaciones en pipelines de moderación de contenido: el modelo recibe un enunciado y evidencia y emite un veredicto de tres clases, integrándose en un servicio local vía `llama-server` sin coste por token.
- Control de alucinaciones en sistemas RAG: tras generar una respuesta, se pasa cada afirmación junto con los fragmentos recuperados al modelo para validar su respaldo factual antes de mostrarla al usuario.
- Fact-checking periodístico asistido: revisión por lotes de afirmaciones extraídas de artículos o discursos, con clasificación automática y revisión humana posterior en los casos dudosos.
- Filtrado de desinformación en foros y redes: clasificación de publicaciones entrantes contra una base de evidencia y marcado para revisión cuando el veredicto indique falta de respaldo.
- Evaluación de calidad de datasets: comprobación de que las respuestas de un corpus sintético están sustentadas por las fuentes citadas, usando el modelo como juez local de bajo coste.
- Despliegue en entornos con recursos limitados o air-gapped: al ocupar 986 MB en Q4_K_M, puede ejecutarse en portátiles y servidores sin GPU, algo relevante para organizaciones que no pueden enviar datos a APIs externas.
- Prototipado rápido con Ollama: `ollama run hf.co/Softsasi/Neural-1-Verify-Q4_K_M-GGUF` permite disponer de un verificador funcional en minutos para pruebas de concepto.

## Benchmarks y rendimiento

El model-index del autor declara únicamente el número de clases objetivo de la tarea de verificación sobre el split de validación de FEVER v1.0 y v2.0. No se publican métricas de precisión, F1 ni exactitud.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Claim Verification (FEVER) | Softsasi/Neural-1-Verify-Dataset (FEVER v1.0 & v2.0), validation | Target Verdict Classes | 3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1,5 GB con Q4_K_M, incluyendo overhead de contexto; el archivo GGUF pesa 986 MB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe holgadamente en GPU consumer; el modelo base FP16 de 3,09 GB requiere aproximadamente 3,5-4 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/Softsasi/Neural-1-Verify-Q4_K_M-GGUF`), llama.cpp (`llama-server`), LM Studio y cualquier runtime compatible con GGUF.
- Configuración de referencia del autor: `llama-server -hf Softsasi/Neural-1-Verify-Q4_K_M-GGUF --jinja -c 4096 --temp 0.1 --port 8080`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Neural-1-Verify-Q4_K_M-GGUF | 1.543.714.304 | 4.096 (config. de ejemplo) | Verificación de afirmaciones (3 clases) | Apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-1.5B-Instruct | 1.500 millones aprox. | 32.768 tokens (según especificaciones de la familia Qwen2.5) | Generación de texto general | Apache-2.0 | safetensors, GGUF |
| Modelos especializados en FEVER de mayor tamaño | No disponible | No disponible | Clasificación FEVER | No disponible | No disponible |

La comparación con alternativas especializadas en verificación de hechos no puede completarse con los datos disponibles; el contraste más directo es con el modelo base Qwen2.5-1.5B-Instruct, del que hereda arquitectura y licencia pero no la especialización en veredictos de tres clases.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está validado.
- La ventana de contexto de 4.096 tokens corresponde a la configuración de ejemplo del autor; evidencia o afirmaciones más largas pueden truncarse.
- Riesgo de alucinación inherente al modelo base: los veredictos pueden ser incorrectos, especialmente con evidencia ambigua o contradictoria, por lo que se recomienda revisión humana en decisiones críticas.
- No se publican métricas de precisión o F1 sobre FEVER, solo el número de clases objetivo, lo que impide evaluar su calidad real frente a alternativas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de Qwen2.5, puede heredar sesgos del corpus de entrenamiento original.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El tamaño reducido (1.500 millones de parámetros) limita su capacidad de razonamiento complejo frente a modelos mayores en tareas de verificación que requieran inferencia multi-paso.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Softsasi/Neural-1-Verify-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Softsasi/Neural-1-Verify
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Neural-1-Verify-Dataset
- Dataset FEVER: https://huggingface.co/datasets/fever/fever
- Demo interactiva (Space): https://huggingface.co/spaces/Softsasi/Neural-1-Verify-Demo
- Demo directa: https://softsasi-neural-1-verify-demo.static.hf.space/index.html
- Colección Softsasi Enterprise AI Suite: https://huggingface.co/collections/Softsasi/softsasi-enterprise-ai-suite
- Aplicación en producción (VerdictAI): https://verdictai.softsasi.com/
- GitHub: https://github.com/Softsasi/Neural-1-Verify
- GitHub (suite unificada): https://github.com/Softsasi/-Softsasi-AI-Suite
- Ollama: https://ollama.com/Softsasi/neural-1-verify
- Kaggle (modelo): https://www.kaggle.com/models/shakilanowersamrat/neural-1-verify
- Kaggle (notebook): https://www.kaggle.com/code/shakilanowersamrat/neural-1-verify-1-5b-verification-quickstart
- Web del autor: https://www.softsasi.com
- Directorio del autor: https://www.softsasi.com/sitemap
- GitHub del autor: https://github.com/Softsasi
- Ollama del autor: https://ollama.com/Softsasi
- Kaggle del autor: https://www.kaggle.com/shakilanowersamrat
- Colección en Kaggle: https://www.kaggle.com/work/collections/19710065
- LinkedIn: https://linkedin.com/company/softsasi
- YouTube: https://www.youtube.com/@softsasillc
- X: https://x.com/Softsasillc
- Facebook: https://www.facebook.com/softsasi
