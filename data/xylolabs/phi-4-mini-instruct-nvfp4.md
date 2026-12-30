# Xylolabs/Phi-4-mini-instruct-NVFP4

## Resumen

Phi-4-mini-instruct-NVFP4 es una versión cuantizada en NVFP4 de microsoft/Phi-4-mini-instruct, publicada por Xylolabs el 27 de diciembre de 2026. El objetivo es ofrecer el modelo base en formato de pesos de 4 bits compatible con vLLM (cuantización modelopt_fp4), reduciendo el tamaño de los pesos a aproximadamente 3,0 GB para poder desplegarlo en GPU de consumo con 12 GB de VRAM.

El modelo base pertenece a la familia Phi-4 de Microsoft y está orientado a entornos con restricciones de memoria o de latencia, con especial énfasis en razonamiento matemático y lógico. La cuantización NVFP4 mantiene las capas de atención y MLP en 4 bits (128 capas en total) mientras que los embeddings, que también actúan como capa de salida, permanecen en BF16.

Es relevante ahora porque permite ejecutar un modelo de la familia Phi-4 en hardware de gama media con vLLM, manteniendo una fidelidad razonable respecto al modelo en BF16 (KL medio de 0,06835 y acuerdo top-1 del 88,18 % en las ventanas evaluadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4, tag phi3 en Hugging Face) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (modelo base); la model card reporta 32K para la cache de ejemplo en vLLM |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos de 4 bits en 128 capas de atención y MLP, embeddings/salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 3,1 GB |
| Tamano de pesos reportado | 3,04 GB |
| Modelo base | microsoft/Phi-4-mini-instruct (commit cfbefacb) |

## Arquitectura y entrenamiento

El modelo es una cuantización NVFP4 del transformer Phi-4-mini-instruct de Microsoft. Las 128 capas de atención y MLP tienen pesos de 4 bits; los embeddings, que también sirven como capa de salida, se mantienen en BF16. La cuantización se realiza con modelopt y se sirve en vLLM con la opción `--quantization modelopt_fp4`.

El modelo base fue entrenado por Microsoft sobre datos sintéticos y webs públicas filtradas, con foco en datos de alta calidad y densidad de razonamiento. El post-entrenamiento incluyó ajuste supervisado (SFT) y optimización de preferencias directa (DPO) para mejorar el seguimiento de instrucciones y las medidas de seguridad. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset en la información proporcionada.

La cuantización de Xylolabs redondea únicamente los pesos. Con activaciones también en 4 bits, la perplejidad en DGX Spark empeoró de 14,8 a 16,3 en WikiText-2 y de 25,0 a 27,1 en el conjunto held-out.

## Capacidades

- Generación de texto conversacional e instruccional.
- Razonamiento matemático y lógico (foco declarado del modelo base).
- Soporte de function calling según las notas de la model card del base.
- Capacidades multilingües (el modelo base emplea un vocabulario ampliado para soporte multilingüe; los idiomas concretos no están listados).
- Integración con vLLM mediante `modelopt_fp4` y endpoints compatibles con Text Generation Inference.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido en esta versión cuantizada.

## Casos de uso

- Despliegue en GPU de consumo: con pesos de 3,0 GB y una caché de 4,3 GB para 32K de contexto, cabe en una GPU de 12 GB con vLLM, lo que permite servir el modelo en estaciones de trabajo o equipos domésticos.
- Asistentes conversacionales de baja latencia: el modelo base está diseñado para escenarios con límite de latencia y la cuantización reduce el ancho de banda de memoria necesario para cada token generado.
- Razonamiento matemático y lógico en entornos de recursos limitados: el modelo base prioriza este tipo de tareas y la versión NVFP4 mantiene el 88,18 % de acuerdo top-1 con BF16 en las ventanas evaluadas.
- Integración en pipelines con vLLM: la compatibilidad con `--quantization modelopt_fp4` facilita el servicio mediante endpoints compatibles con OpenAI y TGI.
- Prototipado de agentes con function calling: las notas del modelo base mencionan mejoras en function calling tras el post-entrenamiento; se puede usar en flujos de múltiples pasos siempre que el contexto se mantenga dentro de los límites de memoria.
- Experimentación académica con cuantización de 4 bits: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con mediciones de KL y perplejidad que facilitan reproducir y comparar metodologías de cuantización.
- Sustitución de BF16 en pruebas de integración: para desarrolladores que quieran validar un pipeline con el modelo base antes de desplegar en hardware más grande, esta versión ofrece una alternativa más ligera con métricas de fidelidad documentadas.

## Benchmarks y rendimiento

Métricas de fidelidad respecto a BF16 sobre 80 ventanas de WikiText-2, 38 de chat y 40 held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,04 GB | 0,06014 | 0,08676 | 0,05814 | 0,06835 | 88,18 % |

Perplejidad servida en vLLM (NVIDIA DGX Spark):

| Configuracion | Redondeo | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 14,8 | 25,0 |
| BF16 | - | 14,1 | 24,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada: 3,0 GB para pesos, 4,3 GB de caché para 32K de contexto; con buffers de vLLM se recomienda una GPU de 12 GB.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor); cualquier GPU NVIDIA con soporte para NVFP4 y vLLM 0.34.0 o superior.
- Cabe en GPU de consumo: sí, según el autor, en GPU de 12 GB o más.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Phi-4-mini-instruct-NVFP4 --quantization modelopt_fp4 --gpu-memory-utilization 0.8`); endpoints compatibles con TGI. No se documentan opciones para llama.cpp, Ollama ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-NVFP4 | no disponible | 128K (32K en cache de ejemplo) | MIT | safetensors, NVFP4 | Cuantizado para vLLM; 3,04 GB |
| microsoft/Phi-4-mini-instruct | no disponible | 128K | MIT | safetensors, BF16 | Modelo base sin cuantizar |
| microsoft/Phi-4-mini-instruct-onnx | no disponible | 128K | MIT | ONNX | Variante para inferencia con ONNX Runtime |
| microsoft/Phi-4-mini-reasoning | no disponible | no disponible | no disponible | safetensors | Variante orientada a razonamiento |

## Limitaciones y advertencias

- La cuantización introduce degradación: el acuerdo top-1 con BF16 es del 88,18 % y la perplejidad held-out sube de 24,0 a 25,0.
- Si se activa la cuantización de activaciones en 4 bits, la perplejidad empeora notablemente (16,3 en WikiText-2 y 27,1 en held-out).
- La caché para 32K de contexto consume 4,3 GB, por lo que contextos más largos exigen más VRAM.
- El modelo base no está diseñado ni evaluado para todos los usos; Microsoft recomienda evaluar sesgos, seguridad y precisión antes de desplegarlo en escenarios de alto riesgo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas en esta versión cuantizada.
- La información sobre idiomas soportados no está disponible en la ficha de esta versión.
- Funciona con vLLM 0.34.0 en DGX Spark según el autor; no se garantiza compatibilidad con otras versiones o hardware sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-NVFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Paper del modelo: https://huggingface.co/papers/2503.01743
- Blog de Microsoft: https://aka.ms/phi4-feb2025
- Informe tecnico: https://aka.ms/phi-4-multimodal/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Portal Phi: https://azure.microsoft.com/en-us/products/phi
- Demo en Azure: https://aka.ms/phi-4-mini/azure
- Demo en Hugging Face: https://huggingface.co/spaces/microsoft/phi-4-mini
