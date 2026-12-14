# Xylolabs/gemma-4-E2B-NVFP4

## Resumen

gemma-4-E2B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo google/gemma-4-E2B, publicada por Xylolabs. Se trata de un checkpoint de pesos cuantizados con ModelOpt en grupos de 16 pesos mediante la técnica OBS/GPTQ, pensado para reducir el tamaño de almacenamiento y acelerar la inferencia en hardware compatible con FP4. El modelo base es multimodal (etiqueta image-text-to-text) y de generación de texto, y esta versión mantiene en BF16 los pesos de visión, el proyector y las proyecciones de atención.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo peso para el modelo Gemma 4 E2B, con métricas de degradación publicadas (KL y acuerdo top-1) frente a BF16 y frente a una cuantización GGUF Q4_K_M. El repositorio ocupa 8,0 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial siempre que se respeten los avisos de atribución al modelo original.

No se dispone de información pública sobre el número exacto de parámetros del modelo base, la longitud de contexto nativa ni los idiomas soportados en la información proporcionada. Los datos de rendimiento se limitan a las métricas de fidelidad de cuantización incluidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) según el modelo base google/gemma-4-E2B; detalles no disponibles |
| Parametros totales | no disponible (el recuento del Hub está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa max-model-len 1024) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones BF16) y NVFP4 W4A4 (pesos y activaciones FP4 simuladas); grupos de 16 pesos; visión, proyector y proyecciones de atención en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, fijado en la revisión 433813a66963. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento con ModelOpt usando OBS/GPTQ en grupos de 16 pesos. Los pesos de visión, el proyector y las proyecciones de atención se mantienen en BF16 para preservar la calidad multimodal y la estabilidad numérica. El resultado son pesos NVFP4 de aproximadamente 7,969 GB.

La model card indica que el checkpoint se ejecutó en vLLM 0.34.0 sobre NVIDIA Hopper con el kernel HummingNvFp4LinearKernel para GEMM FP4 weight-only con activaciones BF16. La aceleración nativa W4A4 requiere NVIDIA Blackwell. En las pruebas de generación greedy, los dos primeros token IDs coincidieron con BF16 en ambos prompts de prueba. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que corresponden al modelo base y no se detallan aquí.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de visión y proyector en BF16.
- Cuantización NVFP4 con dos modos: W4A16 (recomendado para Hopper) y W4A4 (requiere Blackwell para aceleración nativa).
- Compatibilidad con transformers y vLLM mediante el flag `--quantization modelopt_fp4`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de bajo peso en servidores Hopper: usar W4A16 con vLLM para servir el modelo con menor huella de memoria que BF16, manteniendo activaciones en BF16 y una degradación de calidad medida (KL medio 0,033725).
- Inferencia multimodal en producción: al conservar visión y proyector en BF16, es adecuado para tareas image-text-to-text donde la fidelidad visual es crítica.
- Evaluación de cuantizaciones: sirve como referencia para comparar NVFP4 frente a GGUF Q4_K_M en pipelines de investigación, con métricas de KL y top-1 publicadas.
- Prototipado en Blackwell: permite probar W4A4 con aceleración nativa FP4 cuando el hardware lo soporte, evaluando el compromiso de calidad (KL medio 0,082891).
- Servicio de chat con contexto moderado: el ejemplo de despliegue con max-model-len 1024 encaja en escenarios de conversación corta o generación de respuestas acotadas.
- Integración en entornos con transformers: al ser un checkpoint compatible con la librería, puede cargarse en scripts de evaluación y comparación sin infraestructura adicional de serving.
- Reducción de costes de almacenamiento: los 7,969 GB del checkpoint facilitan su distribución y almacenamiento en clústeres frente a versiones de mayor precisión.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 7,969 GB | 0,032452 | 92,21% | 0,031859 | 92,10% | 0,036862 | 91,68% | 0,033725 | 21/28 |
| Xylolabs NVFP4-W4A4 | 7,969 GB | 0,079591 | 87,64% | 0,080679 | 87,74% | 0,088403 | 87,39% | 0,082891 | 21/28 |

La model card compara W4A16 (21/28 respuestas greedy, KL medio 0,033725) con llama.cpp Q4_K_M (20/28, KL medio 0,098845). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 7,969 GB en disco; la VRAM de inferencia depende de la longitud de contexto y del modo (W4A16 o W4A4), pero no se proporciona una cifra exacta.
- GPU recomendadas: NVIDIA Hopper para W4A16 con HummingNvFp4LinearKernel; NVIDIA Blackwell para aceleración nativa W4A4.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer en la información disponible.
- Despliegue: vLLM 0.34.0 con `vllm serve Xylolabs/gemma-4-E2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`; también compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-NVFP4 | no disponible | no disponible | NVFP4 W4A16 / W4A4 | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (BF16) | no disponible | no disponible | BF16 | según modelo base | Hugging Face |
| llama.cpp Q4_K_M (referencia de la model card) | no disponible | no disponible | GGUF Q4_K_M | según modelo base | llama.cpp |

La comparación se limita a las métricas de fidelidad publicadas: W4A16 obtiene KL medio 0,033725 frente a 0,098845 de Q4_K_M, con 21/28 frente a 20/28 respuestas greedy. No hay datos de benchmarks de tareas para comparar capacidades.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: el acuerdo top-1 cae al 92,21% en WikiText-2 y al 91,68% en held-out para W4A16; en W4A4 baja al 87,64% y 87,39% respectivamente.
- W4A4 solo alcanza aceleración nativa en NVIDIA Blackwell; en otras GPUs el rendimiento puede no ser óptimo.
- El recuento de parámetros del Hub está sin verificar y no debe usarse para inferir tamaño o VRAM.
- No se documentan idiomas soportados ni sesgos conocidos; deben evaluarse con el modelo base.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta ficha.
- La licencia Apache 2.0 debe verificarse contra los avisos del modelo base y las condiciones de uso de Gemma; la model card indica que la licencia proviene de la revisión upstream fijada.
- El ejemplo de despliegue usa max-model-len 1024; contextos mayores no están validados en la información disponible.
- Solo se probaron dos prompts para la coincidencia de token IDs greedy, una muestra muy reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Revisión fijada del modelo base: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Model card upstream: https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
