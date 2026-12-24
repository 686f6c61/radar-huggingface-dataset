# VillanovaAI/Villanova2-2B-VL

## Resumen

Villanova2-2B-VL es un modelo de lenguaje y visión (vision-language model) compacto de 2,83B de parámetros desarrollado por Villanova.AI, diseñado específicamente para la lectura, comprensión y transformación de documentos en inglés, italiano, alemán, español y francés. Construye sobre el modelo de lenguaje denso Villanova2-2B-Base (2,411B de parámetros, preentrenado desde cero con 4,7T de tokens) y le añade un codificador visual ViT de 0,306B de parámetros inicializado desde Qwen3-VL-4B-Instruct, siguiendo la arquitectura Qwen3-VL (`Qwen3VLForConditionalGeneration`).

El modelo resuelve el problema del procesamiento documental multimodal en entornos europeos con requisitos de coste y despliegue en hardware modesto. Se ha entrenado en 4 etapas con 12.552.155 ejemplos y 7.360.035 imágenes únicas, totalizando 21,3B de tokens. Su relevancia actual radica en combinar una ventana de contexto de 32.768 tokens (según la configuración de despliegue en vLLM), licencia Apache 2.0 y pesos abiertos de una familia europea, lo que facilita su uso en aplicaciones de OCR, extracción estructurada y atención al ciudadano/empresa sin depender de modelos propietarios estadounidenses.

El modelo se publica bajo peso abierto (open weight & data), con el entrenamiento documentado fuente por fuente, y dispone de una versión cuantizada GGUF para inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3-VL (`Qwen3VLForConditionalGeneration`): LM denso Villanova2-2B-Base + ViT Qwen3-VL de 0,306B |
| Parametros totales | 2.826.553.344 (2,83B) — LM 2,411B + ViT 0,306B + proyección |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuración `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | GGUF (versión Villanova2-2B-VL-GGUF, disponible en Q8_0 y otras variantes); soporte nativo de bfloat16 en transformers |
| Idiomas soportados | Inglés, italiano, alemán, español, francés |
| Licencia | Apache 2.0 (pesos y datos abiertos) |
| Formato de pesos | safetensors (repo 5,7 GB), GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo combina un modelo de lenguaje denso preentrenado desde cero (Villanova2-2B-Base, 2.411B parámetros, 4,7T tokens de preentrenamiento) con un codificador visual ViT de 0,306B de parámetros inicializado desde Qwen3-VL-4B-Instruct (Apache 2.0), al que se añade una proyección multimodal. El procesador codifica cada imagen en entre 2.304 y 3.328 tokens visuales (un token por cada bloque de 32×32 píxeles tras un merge 2×2), lo que permite manejar páginas de documento a alta resolución; las imágenes más pequeñas se reescalan.

El entrenamiento multimodal se realizó en 4 etapas con 12.552.155 ejemplos y 7.360.035 imágenes únicas, totalizando 21,3B de tokens. Los datos de entrenamiento están documentados fuente por fuente. La model card no detalla explícitamente el uso de RLHF o DPO, aunque el modelo es instruction-tuned y se evalúa con decodificación greedy por defecto. El chat template añade un mensaje de sistema por defecto ("You are Villanova, a helpful AI assistant built by Villanova.AI.") cuando no se proporciona uno. No se indica el uso de técnicas como decodificación especulativa o attention lineal.

## Capacidades

- Generación de texto y descripción multimodal a partir de texto e imágenes.
- Transcripción de documentos a texto o Markdown (mono y multipágina).
- OCR y extracción de claves/valores y entidades nombradas de documentos de negocio.
- Resumen y traducción de páginas y documentos en inglés, italiano, alemán, español y francés.
- Preguntas y respuestas sobre páginas, tablas y gráficos.
- Comprensión de documentos (document-understanding) con pipeline `image-text-to-text`.
- Conversación multi-turno con plantilla de chat y mensaje de sistema por defecto.
- Soporte de despliegue con vLLM, transformers y llama.cpp (vía GGUF).
- Multilingüismo limitado a los cinco idiomas europeos declarados.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede extraer número, fecha y total en formato JSON (así se muestra en el ejemplo de la model card), adecuado por su entrenamiento específico en extracción de claves/valores.
- Procesamiento de contratos y documentos legales: transcripción a Markdown y resumen de páginas multipágina, apoyado en la ventana de contexto de 32.768 tokens y el codificador de 2.304-3.328 tokens por imagen.
- Atención al ciudadano en administración pública europea: clasificación y respuesta sobre formularios e instancias en los cinco idiomas declarados, con licencia Apache 2.0 que facilita el despliegue público.
- OCR y digitalización en archivos: lectura de tablas y gráficos para extracción estructurada en bases de datos, adecuado por la resolución visual y el pipeline document-understanding.
- Traducción de documentos entre EN/IT/DE/ES/FR: el modelo traduce y resume páginas directamente, sin dependencias de modelos adicionales y con pesos abiertos.
- Asistentes de lectura de correspondencia empresarial: clasificación de correo escaneado y extracción de datos en pipelines internos, con opción de cuantización GGUF para despliegue en el borde.
- Fine-tuning domain-specific: como base para adaptar a dominios concretos (sanidad, banca, seguros) gracias a pesos y datos abiertos y licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Resultado Villanova2-2B-VL |
|---|---|
| MDU-18 | 58,5 |
| MMMU | 30,7 |
| TextVQA | 57,5 |

No se han publicado en la información disponible resultados comparativos de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni cifras de modelos alternativos en la misma tabla. Los tres valores anteriores son los únicos aportados por la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16 (pesos 2,83B): aproximadamente 5,7-7 GB, según el repo de 5,7 GB y el overhead de activaciones y KV-cache.
- VRAM con cuantización GGUF Q8_0: en torno a 3-4 GB; cuantizaciones menores (Q4) reducirían más el consumo, aunque la model card solo muestra Q8_0 como ejemplo.
- GPU recomendadas: tarjetas consumer con 8-12 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) pueden ejecutar bfloat16 o GGUF; para mayor concurrencia o contexto largo se recomienda A100/H100 o L40.
- Despliegue: transformers 4.57, 5.17, 5.19 y 5.20; vLLM 0.32 con `--max-model-len 32768 --limit-mm-per-prompt '{"image": 8}'`; llama.cpp (fuente de la versión GGUF) vía `llama cli -hf VillanovaAI/Villanova2-2B-VL-GGUF:Q8_0`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de coste visual: cada imagen consume 2.304-3.328 tokens, por lo que prompts multipágina son costosos en cómputo y memoria; reducir la resolución mínima de imagen abarata prompts largos a cambio de precisión en páginas densas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Villanova2-2B-VL | 2,83B dense | 32.768 (config vLLM) | MDU-18 58,5; MMMU 30,7; TextVQA 57,5 | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Qwen3-VL-4B-Instruct | ~4B | no disponible en la información | no disponible en la información | Apache 2.0 | Hugging Face |
| Villanova2-2B-Base | 2,411B dense | no disponible en la información | no disponible en la información | Apache 2.0 | Hugging Face |
| Villanova2-15B-A3B-VL | 15,5B total / 3,9B activos (MoE) | no disponible en la información | no disponible en la información | Apache 2.0 | Hugging Face |

La model card señala que, en lectura de texto en escenas de fotos naturales, otros modelos de 2B son claramente más fuertes (TextVQA 57,5), y que el modelo no rinde bien en razonamiento visual multietapa ni STEM de nivel universitario (MMMU 30,7). No se proporcionan cifras comparativas adicionales.

## Limitaciones y advertencias

- Riesgo de alucinación y errores en extracción de datos en documentos densos o de baja resolución.
- Limitado a inglés, italiano, alemán, español y francés; los idiomas fuera de esos cinco no tienen calidad garantizada.
- No apto para razonamiento visual multietapa ni preguntas STEM de nivel universitario (MMMU 30,7).
- No apto para lectura de texto en escenas en fotografías naturales; otros modelos de 2B son más fuertes (TextVQA 57,5).
- No soporta comprensión de vídeo.
- No debe usarse en decisiones críticas o de alto riesgo sin revisión humana.
- El coste de tokens visuales por imagen (2.304-3.328) encarece prompts multipágina.
- La licencia Apache 2.0 del modelo es permisiva, pero los datasets de entrenamiento tienen cada uno sus propios términos; el usuario debe revisar las condiciones de cada fuente de datos.
- El codificador visual proviene de Qwen3-VL-4B-Instruct (Apache 2.0), por lo que las limitaciones de ese ViT pueden heredarse.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparar con modelos de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-2B-VL
- Versión GGUF: https://huggingface.co/VillanovaAI/Villanova2-2B-VL-GGUF
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-2B-Base
- Informe técnico (arXiv 2612.35911): https://arxiv.org/abs/2612.35911
- Otros papers de la familia citados en tags: arxiv:2610.22086, arxiv:2604.18347
- Familia de modelos:
  - https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
  - https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
  - https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL
- Codificador visual base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Repositorio de assets: https://huggingface.co/spaces/VillanovaAI/README
