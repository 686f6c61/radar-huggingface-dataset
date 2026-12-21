# Xylolabs/gpt-oss-20b-MLX-6bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-6bit es una cuantización en 6 bits del modelo openai/gpt-oss-20b, realizada por Xylolabs mediante técnicas OBS/GPTQ y empaquetada en formato MLX para su ejecución en Apple Silicon con la librería mlx-lm. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por OpenAI con 21 000 millones de parámetros totales y 3 600 millones activos, diseñado para razonamiento, tareas agénticas y uso general en local.

La cuantización preserva bit a bit los pesos de los expertos en su formato nativo MXFP4 y aplica 6 bits afines (grupo de 64) a las proyecciones de atención y a lm_head, 8 bits a embeddings y routers, y mantiene los RMSNorms, biases y attention sinks en BF16. El repositorio ocupa 11,8 GB y está pensado para ejecutarse en equipos Mac mediante `mlx_lm`.

Es relevante porque permite desplegar un modelo MoE de 21B en hardware de consumo Apple con una pérdida de calidad medida (KL de 0,064 en WikiText-2 frente a la referencia), manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 21B (modelo base openai/gpt-oss-20b) |
| Parametros activos | 3.6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (gs=64) en atención y lm_head; MXFP4 nativo en expertos; 8-bit affine en embeddings y routers; BF16 en normas y biases |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b de OpenAI: un transformer con capas de mezcla de expertos (MoE) y atención con attention sinks. Los pesos de los expertos se mantienen en MXFP4 (4 bits, grupo de 32) tal como se distribuyeron en el modelo original, mientras que las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) y la cabeza de salida (lm_head) se cuantizan a 6 bits afines con grupo de 64 mediante OBS/GPTQ. Los embeddings y los routers de expertos se cuantizan a 8 bits, y los RMSNorms, biases y attention sinks permanecen en BF16 sin pérdida.

El modelo base fue entrenado por OpenAI con el formato de respuesta harmony, que debe aplicarse obligatoriamente para que el modelo funcione correctamente. Según la documentación de OpenAI, el gpt-oss-20b está orientado a baja latencia y casos de uso local o especializado, y soporta niveles de esfuerzo de razonamiento configurables (bajo, medio, alto). No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento completa accesible (etiquetas think).
- Esfuerzo de razonamiento configurable en tres niveles: bajo, medio y alto.
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas: navegación web, ejecución de código Python y salidas estructuradas.
- Soporte de conversaciones multi-turno mediante el formato harmony.
- Capacidad de ajuste fino (fine-tuning) de parámetros.
- No se dispone de información sobre capacidades de visión, audio o multilingüismo específico en la documentación proporcionada.

## Casos de uso

- Asistente local en Mac: el modelo puede ejecutarse en Apple Silicon mediante mlx-lm con 11,8 GB de pesos, lo que permite desplegar un MoE de 21B en equipos con 16 GB o más de memoria unificada sin depender de la nube.
- Automatización de agentes con tool calling: el modelo soporta function calling nativo y ejecución de código Python, lo que lo hace adecuado para pipelines agénticos que requieren invocar herramientas externas y razonar en varios pasos.
- Generación de código asistida: con 3,6B parámetros activos y soporte de salidas estructuradas, puede integrarse en editores y flujos de desarrollo para autocompletado y refactorización con latencia reducida.
- Razonamiento con esfuerzo configurable: en tareas de análisis donde la latencia no es crítica se puede activar el nivel alto de razonamiento; en tareas interactivas, el nivel bajo reduce el tiempo de respuesta.
- Procesamiento de documentos con salidas estructuradas: el soporte de Structured Outputs permite extraer información de texto no estructurado en formatos JSON validados.
- Investigación y experimentación con MoE cuantizados: la preservación bit a bit de los expertos MXFP4 y las métricas KL publicadas facilitan estudios de cuantización y comparativas de precisión en Apple Silicon.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la referencia (expertos MXFP4 nativos, capas no expertas en BF16) medidas en mlx-lm sobre WikiText-2 (80x512), chat (37x512) y held-out (40x512), además de una comprobación greedy de 7 preguntas:

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 11.772 | 0.063642 | 83.55% | 0.086693 | 84.29% | 0.065725 | 86.83% | 7/7 |
| Xylolabs MLX 8-bit | 12.076 | 0.050752 | 86.03% | 0.070100 | 85.93% | 0.051645 | 88.58% | 7/7 |
| Xylolabs MLX 4-bit | 11.468 | 0.090175 | 78.58% | 0.140215 | 77.64% | 0.098732 | 82.03% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 11,8 GB de pesos en 6 bits, más overhead de contexto y activaciones; el modelo base de OpenAI indica que gpt-oss-20b cabe en 16 GB de memoria.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 16 GB o superior, dado que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-6bit --prompt "Hello"`), con guía disponible en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-6bit | 21B totales / 3.6B activos | no disponible | apache-2.0 | MLX safetensors | Cuantización 6-bit para Apple Silicon, KL 0.064 en WikiText-2 |
| Xylolabs/gpt-oss-20b-MLX-8-bit | 21B totales / 3.6B activos | no disponible | apache-2.0 | MLX safetensors | Mayor fidelidad (KL 0.051), 12.1 GB |
| Xylolabs/gpt-oss-20b-MLX-4-bit | 21B totales / 3.6B activos | no disponible | apache-2.0 | MLX safetensors | Menor tamano (11.5 GB), mayor degradación (KL 0.090) |
| openai/gpt-oss-20b | 21B totales / 3.6B activos | no disponible | apache-2.0 | safetensors (MXFP4) | Modelo base original de OpenAI |

## Limitaciones y advertencias

- El modelo requiere obligatoriamente el formato harmony de OpenAI; usarlo sin ese formato produce resultados incorrectos.
- La cadena de pensamiento completa es accesible pero no está pensada para mostrarse a usuarios finales.
- La cuantización 6-bit introduce degradación medible frente a la referencia (KL de 0,064 en WikiText-2 y 83,55% de top-1), mayor que la versión 8-bit.
- El formato MLX limita su ejecución a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin conversión.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto en la documentación proporcionada.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de seguridad o sesgo para esta cuantización.
- La licencia Apache 2.0 permite uso comercial sin restricciones copyleft, pero el modelo base es de OpenAI y se recomienda revisar los términos del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- OpenAI blog: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Guías OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Sitio gpt-oss: https://gpt-oss.com
