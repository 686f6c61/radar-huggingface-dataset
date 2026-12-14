# oursship/Oursship-4B

## Resumen

Oursship-4B Open es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,21B) desarrollado por Oursship Inc. (アワーズシップ株式会社) mediante ajuste fino con LoRA sobre `Qwen/Qwen3.5-4B`. Su única finalidad es convertir correos electrónicos comerciales del sector SES japonés (SES, *System Engineering Service*, el modelo de subcontratación de personal IT en Japón) en un JSON estructurado de 31 campos, incluyendo citas de evidencia extraídas del texto original. No es un modelo de propósito general: es un extractor de información especializado.

La relevancia de esta ficha radica en que el autor publica una comparación directa contra modelos frontera (Claude Opus 5.5, DeepSeek V4.1 Flash, Gemini 4 Neon, GPT-6.2 Astra) sobre un conjunto de evaluación propio de 500 correos reales no vistos durante el entrenamiento, reportando un macro-F1 de 0,9238 en BF16 y 93,8 en la versión cuantizada Q6_K distribuida. El modelo se publica como GGUF Q6_K de 3,46 GB bajo licencia Apache 2.0, ejecutable en una GPU consumer de 8 GB de VRAM con llama.cpp.

Se trata de la versión inicial gratuita ("Open") de un producto comercial; el autor mantiene una versión "Turbo" de pago, más rápida (2,29 s frente a 12,89 s por correo en una RTX 3070), con ligeramente menor precisión (91,8 frente a 93,8) y con soporte y actualizaciones. El modelo base Qwen3.5-4B, la arquitectura concreta (transformer denso, MoE o híbrida) y los detalles del dataset de entrenamiento no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Qwen/Qwen3.5-4B; ajuste fino con LoRA) |
| Parametros totales | 4.205.751.296 (aprox. 4,21B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens recomendados en el ejemplo de despliegue (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q6_K (GGUF, generado con `llama-quantize` sin imatrix); los pesos originales del ajuste se evaluaron en BF16 |
| Idiomas soportados | Japones (con terminologia IT en ingles); etiquetas del Hub: ja, en |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | GGUF (`oursship-4b-open-Q6_K.gguf`, 3,46 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B (si es un transformer denso, MoE o híbrido), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron etapas de RLHF o DPO. Lo que sí se documenta es el procedimiento de especialización: se parte de `Qwen/Qwen3.5-4B` (revisión `851bf6e8`, Apache 2.0) y se aplica un ajuste fino con LoRA para una tarea única de extracción de información, produciendo la versión interna "v10". Los pesos resultantes se cuantizan a Q6_K sin imatrix para su distribución.

El modelo se acompaña de plantillas de prompt fijas (`prompts/system.md` y `prompts/user.md`) que deben usarse sin modificar, ya que coinciden con las empleadas durante el entrenamiento. La generación se realiza con `temperature: 0.0`, `max_tokens: 16384` y `enable_thinking: False` en los kwargs de la plantilla de chat. La salida es un único objeto JSON con las claves `schema_version`, `mail_type` y `records`, donde cada valor incluye un campo `evidence` con la cita literal del correo original que lo respalda. Esta obligación de citar la fuente es la innovación técnica más destacable del modelo, y se refleja en la métrica de "valores sin fundamento" (0,8 en Q6_K, frente a 16,5 de Claude Opus 5.5 en el mismo conjunto).

## Capacidades

- Extracción de información estructurada: convierte un correo comercial SES japonés en un JSON de 31 campos con citas de evidencia por valor.
- Cumplimiento estricto de esquema: 100,0 de tasa de conformidad con el esquema JSON en el conjunto de 300 correos evaluado con la versión Q6_K.
- Distinción de tipos de correo: clasifica el correo (`mail_type`) y separa registros cuando un mismo mensaje contiene varias ofertas de proyecto o propuestas de candidato.
- Manejo de correos de respuesta: precisión reportada de 0,9733 de macro-F1 en los 17 correos de tipo respuesta del conjunto de evaluación.
- Procesamiento de textos largos: contexto de 32K tokens recomendado, suficiente para correos extensos con múltiples bloques de requisitos.
- Inferencia local: formato GGUF compatible con llama.cpp y servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- No soporta: conversación general, resumen, traducción, generación de código, matemáticas, visión, audio ni tool calling. El autor lo restringe explícitamente al dominio SES.

## Casos de uso

- Automatización de la bandeja de entrada comercial en agencias SES: el modelo procesa cada correo entrante y devuelve un JSON de 31 campos listo para insertar en un CRM o ATS, eliminando la transcripción manual de requisitos, tarifas, ubicación y condiciones de contrato.
- Enriquecimiento de bases de datos de ofertas y candidatos: los campos extraídos (habilidades requeridas, rango de tarifa por hora, modalidad de trabajo remoto, número de intermediarios en la cadena comercial) se pueden indexar y consultar para hacer matching entre proyectos y perfiles.
- Clasificación y enrutado de correos: la clave `mail_type` permite separar ofertas de proyecto, propuestas de candidato y respuestas, y dirigir cada mensaje al equipo correspondiente sin intervención humana.
- Auditoría con trazabilidad: al incluir `evidence` con la cita literal, cada valor extraído es verificable contra el correo original, lo que facilita revisiones de calidad y el cumplimiento en procesos con requisitos de auditoría.
- Despliegue on-premise con requisitos de confidencialidad: al ejecutarse en una GPU de 8 GB con llama.cpp y licencia Apache 2.0, permite procesar correos con datos de clientes y candidatos sin enviarlos a APIs externas.
- Procesamiento por lotes de históricos: con 12,89 s por correo en una RTX 3070 en modo single, un histórico de decenas de miles de correos se puede migrar a estructura JSON durante la noche en una sola máquina.
- Generación de borradores de respuesta estructurados: los campos extraídos alimentan plantillas de respuesta comercial (confirmación de recepción, propuesta de candidato) que el equipo comercial revisa antes de enviar.

## Benchmarks y rendimiento

Evaluación de producción sobre 500 correos reales no vistos, con condiciones fijadas de antemano y medición única. Los valores del modelo propio corresponden a los mismos pesos en BF16. La diferencia se reporta con intervalo de confianza del 95 % calculado por paired bootstrap por remitente (10.000 remuestreos).

| Modelo | Global (macro-F1) | Respuesta (17) | Multi-registro (17) | Conteo correcto (multi-registro) |
|---|---:|---:|---:|---:|
| Oursship-4B (v10, BF16) | 0,9238 | 0,9733 | 0,8427 | 14/17 |
| Claude Opus 5.5 | 0,9081 | 0,9224 | 0,9060 | 14/17 |
| DeepSeek V4.1 Flash (sin razonamiento) | 0,8163 | 0,7746 | 0,6906 | 9/17 |
| Qwen3.5-4B (sin ajuste) | 0,4118 | 0,1164 | 0,3379 | 3/17 |

Diferencias reportadas: frente a Claude Opus 5.5, +1,57 puntos (IC 95 % [-0,77, +3,58], sin significación estadística); frente a DeepSeek V4.1 Flash, +10,75 puntos (IC 95 % [+7,81, +13,49]).

Evaluación del archivo Q6_K distribuido sobre 300 correos con el mismo sistema de puntuación (escala 0-100):

| Modelo | Global (macro-F1) | micro-F1 | Conformidad de esquema | Valores sin fundamento (menor es mejor) |
|---|---:|---:|---:|---:|
| Oursship-4B Open (Q6_K) | 93,8 | 94,3 | 100,0 | 0,8 |
| Oursship-4B (BF16, mismos pesos) | 93,4 | 94,3 | 100,0 | 0,3 |
| Oursship-4B Turbo (producto) | 91,8 | 93,1 | 99,3 | 0,1 |
| Claude Opus 5.5 | 93,0 | 93,1 | 100,0 | 16,5 |
| Gemini 4 Neon | 91,8 | 92,7 | 100,0 | 0,8 |
| GPT-6.2 Astra | 89,9 | 89,7 | 100,0 | 0,0 |
| DeepSeek V4.1 Flash | 84,8 | 86,9 | 100,0 | 3,4 |
| Qwen3.5-4B (sin ajuste) | 47,5 | 55,4 | 57,7 | 30,0 |

Medición del Q6_K realizada en NVIDIA L4 con llama.cpp y caché KV en f16. No se han publicado resultados en benchmarks públicos (MMLU, HumanEval, GSM8K, etc.); el autor indica explícitamente que la evaluación es un benchmark interno propio.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB es suficiente para el archivo Q6_K de 3,46 GB con contexto de 32K y caché KV en f16, según el autor.
- GPU recomendadas: NVIDIA L4 (empleada para las mediciones de precisión) y RTX 3070 (empleada para las mediciones de latencia). Cualquier GPU consumer con 8 GB o más de VRAM es apta.
- Cabe en GPU consumer: sí, en RTX 3070, RTX 4060 Ti 8 GB, RTX 4070 y superiores; también en GPUs de 8 GB de generaciones anteriores con margen ajustado.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `-ngl 99 -fa on -c 32768 --jinja`, exponiendo una API compatible con OpenAI. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: 12,89 s por correo en RTX 3070 (single); la versión Turbo del mismo producto logra 2,29 s por correo y 1,76 s por correo con 2 ejecuciones en paralelo. No se proporcionan cifras de throughput agregado para la versión Open.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oursship-4B Open | 4,21B | 32K recomendado | 93,8 (Q6_K) / 0,9238 (BF16) | Apache 2.0 | GGUF gratuito en Hugging Face |
| Oursship-4B Turbo | No disponible | No disponible | 91,8 | Comercial (suscripción) | Cloud / Local / AI Box de pago |
| Claude Opus 5.5 | No disponible | No disponible | 90,81 / 93,0 | Propietaria | API comercial |
| DeepSeek V4.1 Flash | No disponible | No disponible | 81,63 / 84,8 | No disponible en la información | API comercial |
| Qwen3.5-4B (base) | 4,21B | No disponible | 41,18 / 47,5 | Apache 2.0 | Pesos abiertos |

La comparación es únicamente válida para la tarea de extracción de correos SES japoneses y con el benchmark interno del autor; no implica un rendimiento equivalente en capacidades generales, donde los modelos frontera superan ampliamente a un modelo de 4B especializado.

## Limitaciones y advertencias

- Especialización extrema: solo funciona con correos comerciales SES japoneses. No sirve para conversación general, resumen, traducción ni otros sectores; el autor lo declara explícitamente.
- Correos con múltiples ofertas o candidatos: el modelo queda por debajo de los mejores modelos generales (0,8427 frente a 0,9060 de Claude Opus 5.5 en macro-F1 de multi-registro), por lo que requiere revisión humana en ese caso.
- Benchmark propio: la evaluación se realizó con datos de referencia internos, no con benchmarks públicos, lo que limita la comparabilidad independiente de las cifras.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre correos comerciales reales, puede heredar sesgos de ese corpus (por ejemplo, en la interpretación de condiciones contractuales o perfiles).
- Alucinación: la métrica de valores sin fundamento es 0,8 sobre 100 en Q6_K, superior a la de la versión BF16 (0,3), lo que indica que la cuantización introduce un pequeño aumento de valores no respaldados por el texto original.
- Sin campos dedicados para datos personales: el esquema de salida no incluye campos específicos para nombres, empresas, direcciones de correo ni teléfonos, lo que puede complicar el cumplimiento de normativas de protección de datos si se necesita anonimizar o separar esa información.
- Licencia: Apache 2.0 permite uso comercial y on-premise, pero el usuario debe conservar los avisos de licencia y la atribución al modelo base y al ajuste, según los archivos `LICENSE` y `NOTICE` del repositorio.
- Dependencia de las plantillas de prompt: modificar `prompts/system.md` o `prompts/user.md` puede degradar la precisión, ya que el ajuste se realizó con esas plantillas exactas.
- Idiomas: el modelo está orientado al japonés; el rendimiento en correos en inglés u otros idiomas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oursship/Oursship-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Página del proyecto y demo: https://www.oursship.co.jp/oursship4b
- Versión de pago (Turbo) y consultas de implantación: https://www.oursship.co.jp/oursship4b#pricing
