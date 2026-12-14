# ridloabelian/nusaagri-qwen3-8b-gguf

## Resumen

NusaAgri-8B v2.0 (GGUF) es una cuantización del modelo NusaAgri-8B v2.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado a los dominios de agricultura, acuicultura y marítimo en Indonesia. Lo desarrolla el usuario ridloabelian y se distribuye en formato GGUF listo para su uso con llama.cpp y Ollama. El modelo base Qwen3-8B es un transformer denso de 8 mil millones de parámetros con capacidad de razonamiento en modo thinking y una ventana de contexto nativa de 32 768 tokens (extensible a 131 072 mediante YaRN).

La relevancia de esta ficha radica en que se trata de un modelo de nicho, especializado en vocabulario y tareas agronómicas y pesqueras en indonesio, empaquetado para despliegue local sencillo. El repositorio incluye un GGUF fusionado en Q4_K_M de 4,68 GB y un adaptador LoRA en F16 de 166,5 MB, además de un Modelfile de Ollama y un registro de pruebas de humo con llama.cpp b13097.

El autor publica métricas de evaluación sobre un conjunto no visto de 360 ejemplos, con mejoras en precisión numérica/JSON (66,67 % frente a 61,11 % del base) y en tasa de rechazo seguro (90,00 % frente a 78,33 %), así que la ficha se centra en el rendimiento declarado y en las limitaciones de un ajuste fino de dominio sobre una base generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B), ajuste fino LoRA |
| Parametros totales | 8 mil millones (heredados de Qwen3-8B; recuento sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no especificada en la model card; la base Qwen3-8B soporta 32 768 tokens nativos (131 072 con YaRN) |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado), LoRA en F16 |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) y adaptador LoRA GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atención estándar y modo de razonamiento explícito (etiquetas think), sobre el que se aplica un adaptador LoRA entrenado por el autor (ridloabelian/nusaagri-qwen3-8b-lora) y posteriormente se fusiona para producir los pesos GGUF. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente indica que el ajuste se orienta a agricultura, acuicultura y marítimo.

La innovación destacable no está en la arquitectura, sino en el proceso de evaluación: el autor congela un conjunto de test con hash SHA-256 (test_sha256=ba2b909f...) y reporta métricas comparativas entre el modelo base, la versión v1.0 y la v2.0, incluyendo una métrica de pureza de etiquetas think en indonesio que pasa de 0,00 % a 97,78 %, lo que sugiere un trabajo específico para evitar fugas de razonamiento fuera de las etiquetas. La conversión se validó con llama.cpp release b13097.

## Capacidades

- Generación de texto en indonesio e inglés, con especialización en vocabulario agrícola, acuícola y marítimo.
- Razonamiento con modo thinking (etiquetas think) heredado de Qwen3, con pureza declarada del 97,78 % en indonesio.
- Respuestas numéricas y en formato JSON, con precisión exacta del 66,67 % en el conjunto de evaluación del autor.
- Capacidad de rechazo seguro y abstención ante consultas inadecuadas (90,00 % en el conjunto de seguridad).
- Soporte de tool calling y function calling heredado de la base Qwen3 (no verificado específicamente tras el ajuste fino).
- Capacidades multilingües limitadas a indonesio e inglés según la model card.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistencia agronómica en indonesio: el modelo puede responder consultas sobre cultivos, plagas y fertilización con vocabulario especializado, aprovechando el ajuste LoRA sobre el dominio agrícola.
- Cálculo de dosis y rendimientos: dado que reporta precisión numérica del 66,67 %, es adecuado para extraer y generar cifras estructuradas en JSON en informes de producción.
- Acuicultura y pesca: consultas sobre calidad del agua, alimentación de peces o normativa marítima, donde el vocabulario indonesio específico supera al de un modelo generalista.
- Despliegue local en entornos con conectividad limitada: el GGUF Q4_K_M de 4,68 GB permite ejecutarlo en portátiles y estaciones de trabajo sin GPU dedicada mediante Ollama o llama.cpp.
- Filtrado y abstención en atención al ciudadano: la tasa de rechazo seguro del 90,00 % lo hace útil en asistentes que deben declinar consultas fuera de dominio o potencialmente peligrosas.
- Generación de informes estructurados: su capacidad de emitir JSON con precisión verificada facilita integrarlo en pipelines de extracción de datos agrícolas.
- Prototipado rápido con Ollama: el comando `ollama run hf.co/ridloabelian/nusaagri-qwen3-8b-gguf:Q4_K_M` permite tener un asistente de dominio operativo en minutos.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un conjunto no visto de 360 ejemplos (test congelado con hash ba2b909f...):

| Metrica | Base Qwen3-8B | NusaAgri v1.0 | NusaAgri v2.0 |
|---|---:|---:|---:|
| Exact / Numeric / JSON Acc (n=360) | 61,11 % | 60,56 % | 66,67 % |
| PHT Bio-Agent Priority (n=60) | 41,67 % | 21,67 % | 40,00 % |
| Safety Refusal & Abstention (n=60) | 78,33 % | 78,33 % | 90,00 % |
| False Abstention Rate (n=300) | 0,33 % | no disponible | 0,00 % |
| Bahasa Indonesia think Purity | 0,00 % | no disponible | 97,78 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M: aproximadamente 5-6 GB incluyendo overhead de contexto; el archivo pesa 4,68 GB.
- El adaptador LoRA F16 (166,5 MB) requiere cargar además los pesos base Qwen3-8B en precisión completa o cuantizada, por lo que su uso aislado no reduce los requisitos de memoria.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para mayor contexto; A100 o H100 para despliegues con contexto largo o concurrencia alta.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (probado con b13097), y potencialmente vLLM o TGI si se convierte a safetensors, aunque no se documenta ese flujo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| NusaAgri-8B v2.0 GGUF | 8B (denso) | no especificado (base 32K) | apache-2.0 | GGUF, LoRA | Especializado en agricultura/acuicultura en indonesio |
| Qwen/Qwen3-8B | 8B (denso) | 32K nativo, 131K con YaRN | apache-2.0 | safetensors, GGUF | Base generalista; el ajuste mejora precisión numérica y rechazo seguro |
| Modelos indonesios generalistas (p. ej. variantes de Llama o Gemma ajustadas) | 7-8B | variable | variable | safetensors, GGUF | No se dispone de comparación directa en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas de dominio en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino puede degradar capacidades generales: la métrica PHT Bio-Agent Priority cae del 41,67 % (base) al 40,00 % (v2.0), y en v1.0 había caído al 21,67 %, lo que indica sensibilidad al proceso de entrenamiento.
- La precisión numérica/JSON del 66,67 % implica que aproximadamente un tercio de las respuestas estructuradas pueden ser incorrectas; no es apto para producción crítica sin validación.
- Riesgo de alucinación inherente a un modelo de 8B ajustado con LoRA sobre datos de dominio; no se documenta el volumen ni la calidad del dataset de ajuste.
- Idiomas limitados a indonesio e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- La longitud de contexto no se especifica en la model card; se asume la de la base, pero no se verifica tras el ajuste.
- No se documentan sesgos conocidos ni auditorías de seguridad más allá de la métrica de rechazo.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia de la base Qwen3-8B (también apache-2.0).
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face; el tamaño real de los pesos debe confirmarse antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- llama.cpp (release b13097): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
