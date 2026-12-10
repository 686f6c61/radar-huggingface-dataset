# nerdados/nerbot-sentinel-lite

## Resumen

Nerbot Sentinel Lite es un modelo multimodal de ciberseguridad desarrollado por Nerdados a partir de `google/gemma-4-E2B-it`. Está diseñado para triaje autónomo de defensa, síntesis de reglas defensivas, remediación de postura de seguridad en hosts y análisis de seguridad, con capacidad de operar en modo local (edge) o en la nube. Se distribuye como un modelo de la familia Gemma 4 E2B (Edge Dense Multimodal) con 5.104.297.539 parámetros totales y una ventana de contexto de 131.072 tokens.

El modelo hereda de Gemma 4 la capacidad multimodal nativa (texto, imagen, vídeo, audio y documento) y un control binario de razonamiento (thinking on/off) integrado en la plantilla de chat. Su enfoque principal es el uso defensivo y la validación de seguridad autorizada, gobernada por sensores deterministas, RBAC y reglas de enfrentamiento (RoE) firmadas criptográficamente dentro de la plataforma Nerbot Security.

Es relevante ahora porque ofrece un modelo de ciberseguridad de código abierto (con licencia comunitaria) que cabe en hardware de consumo (6 GB de VRAM en cuantización Q4_K_M) y soporta despliegue tanto en llama.cpp/LM Studio como en vLLM/SGLang en la nube, lo que facilita su adopción en entornos de investigación y defensa no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (Edge Dense Multimodal) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (4-bit), GGUF Q8_0 (8-bit), Safetensors BF16, FP8 (via vLLM en GPUs Ada/Hopper) |
| Idiomas soportados | en (en_US), pt (pt_BR), es (es_419), fr (fr_CA), he (he_IL), el (el_GR) |
| Licencia | nerdados-community-license (other) |
| Formato de pesos | safetensors, GGUF (incluye mmproj-F16 para visión/audio) |

## Arquitectura y entrenamiento

Nerbot Sentinel Lite se construye sobre `google/gemma-4-E2B-it`, un transformer denso multimodal de la familia Gemma 4 en su variante Edge (E2B). El modelo base es de tipo denso (no MoE) y soporta de forma nativa las modalidades de texto, imagen, vídeo, audio y documento, con un codificador de audio nativo (`native_audio_encoder`) y un proyector multimodal (`mmproj`) distribuido en formato F16 para los despliegues GGUF.

El modelo incorpora un control binario de razonamiento (thinking off/on) embebido en la plantilla de chat del tokenizador, tanto en GGUF como en Safetensors. Cuando se activa, inyecta etiquetas think y emite razonamiento estructurado dentro de canales de pensamiento antes de la respuesta final o la llamada a herramienta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste realizado por Nerdados. El modelo se declara como "clean-room verified" y se distribuye con avisos de licencia Apache-2.0 del modelo base.

## Capacidades

- Generación de texto y razonamiento estructurado, con modo thinking binario (off por defecto, on para triaje profundo).
- Capacidades multimodales nativas: texto, imagen, vídeo, audio y documento.
- Soporte de tool calling / function calling (parser `gemma4` en vLLM, `--enable-auto-tool-choice`).
- Ejecución estricta de JSON y llamadas a herramientas en modo thinking off, orientada a agentes automatizados en tiempo real.
- Razonamiento multi-paso para análisis de incidentes y validación de seguridad autorizada.
- Capacidades multilingües en en, pt, es, fr, he y el.
- Enfoque específico en ciberseguridad: triaje de defensa autónoma, síntesis de reglas defensivas, remediación de postura de seguridad y analítica de seguridad.
- Integración con la plataforma Nerbot Security mediante sensores deterministas, Model Armor, RBAC y RoE firmadas.

## Casos de uso

- Triaje autónomo de incidentes de seguridad: el modelo puede analizar alertas y priorizar su gravedad en modo thinking on, aprovechando su contexto de 131.072 tokens para correlacionar múltiples eventos y registros en una sola pasada.
- Síntesis de reglas defensivas: genera reglas de detección y políticas de seguridad a partir de descripciones en lenguaje natural o de artefactos multimodales (documentos, capturas), adecuado por su especialización en dominios de defensa.
- Remediación de postura de seguridad en hosts: interpreta el estado de configuración de un host y propone acciones correctivas concretas, con salida JSON estricta en modo thinking off para integración en pipelines automatizados.
- Análisis de seguridad multimodal: procesa imágenes, vídeo y audio (por ejemplo, capturas de pantalla, grabaciones o documentos) para extraer indicadores y contexto en investigaciones autorizadas.
- Asistente de operaciones de seguridad en edge: desplegado en local con GGUF Q4_K_M (6 GB de VRAM), permite a analistas ejecutar consultas de triaje sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Validación de seguridad autorizada (blue/purple/red): sirve como motor de razonamiento dentro de evaluaciones gobernadas por RoE firmadas, generando hipótesis y pasos de validación bajo control de RBAC.
- Automatización de agentes de seguridad en la nube: desplegado con vLLM y tool calling habilitado, puede integrarse en flujos multi-paso que consultan APIs de seguridad y ejecutan acciones gobernadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - GGUF Q4_K_M: 3,42 GB de pesos + 0,98 GB de `mmproj-F16`; mínimo 6 GB de VRAM con contexto de 8192, recomendado 8 GB con contexto de 32768+ multimodal.
  - GGUF Q8_0: 4,95 GB de pesos + 0,98 GB de `mmproj-F16`; mínimo 8 GB de VRAM con contexto de 8192, recomendado 12 GB con contexto de 32768+ multimodal.
  - Safetensors BF16: 10,3 GB; mínimo 16 GB de VRAM, recomendado 24 GB para fine-tuning o contexto largo.
- GPU recomendadas: L4, L40S, H100 (con `--quantization fp8` para reducir VRAM a la mitad en GPUs Ada/Hopper); en consumo, tarjetas con 8-12 GB de VRAM para GGUF.
- Cabe en GPU de consumo: sí, en configuraciones GGUF Q4_K_M (6 GB) y Q8_0 (8 GB); también en CPU-only con 8-12 GB de RAM.
- Opciones de despliegue: llama.cpp, LM Studio, Nerbot Desktop (GGUF + mmproj), vLLM, SGLang, GPUStack, Google Cloud Vertex AI / Cloud Run GPU con contenedor vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nerbot Sentinel Lite | 5.104.297.539 | 131.072 | texto, imagen, vídeo, audio, documento | nerdados-community-license | Hugging Face (público) |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible en la informacion | multimodal (heredado) | Apache-2.0 (modelo base) | Hugging Face |
| Nerbot Sentinel (flagship) | no disponible | no disponible | no disponible | nerdados-proprietary (privado) | Privado / Enterprise |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Nerbot Sentinel Lite con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia `nerdados-community-license`: uso gratuito limitado a la plataforma Nerbot Security, investigación en ciberseguridad no comercial y evaluación académica; el uso comercial fuera de esos términos requiere revisión de la licencia.
- El modelo está diseñado exclusivamente para operaciones defensivas y validación de seguridad autorizada; su uso ofensivo no autorizado queda fuera del alcance previsto.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios técnicos de seguridad donde una recomendación incorrecta puede tener consecuencias operativas.
- El modo thinking es binario (off/on), sin niveles graduados de esfuerzo de razonamiento.
- Idiomas soportados limitados a en, pt, es, fr, he y el; no se garantiza calidad fuera de esas locales.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento frente a alternativas.
- La información sobre el proceso de entrenamiento (datos, RLHF/DPO) no está disponible, lo que dificulta evaluar sesgos y robustez.
- El modelo base es Gemma 4 E2B; las limitaciones del modelo base en cuanto a sesgos y alucinaciones pueden heredarse.

## Enlaces

- Hugging Face: https://huggingface.co/nerdados/nerbot-sentinel-lite
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia (LICENSE en el repositorio): https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE
- Aviso (NOTICE): https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/NOTICE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE-APACHE-2.0
- Manifiesto del modelo: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/model_manifest.json
