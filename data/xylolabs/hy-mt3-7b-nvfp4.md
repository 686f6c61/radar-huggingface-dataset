# Xylolabs/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es una versión cuantizada en formato NVFP4 (FP4 de NVIDIA) del modelo tencent/Hy-MT3-7B, un transformer denso de aproximadamente 7.500 millones de parámetros desarrollado originalmente por Tencent. La cuantización la publica Xylolabs, que ha generado los pesos mediante ModelOpt NVFP4 con una técnica propia de cuantización (Full-Hessian Block-OBS combinada con GPTQ intra-bloque y grupos de 16 pesos). El resultado es un checkpoint de 4,976 GB que reduce el peso del modelo original a menos de la mitad manteniendo una fidelidad alta respecto al BF16 de referencia.

El modelo base emplea la arquitectura `hunyuan_v1_dense`, orientada a generación de texto y conversación, con un pipeline de text-generation estándar en `transformers`. La versión cuantizada está pensada para despliegue en producción sobre hardware NVIDIA, aprovechando aceleración nativa FP4 en Blackwell y funcionando en Hopper mediante el kernel `HummingNvFp4LinearKernel` con activaciones BF16 (weight-only FP4).

La relevancia de esta ficha radica en que permite evaluar rápidamente una alternativa de bajo coste de memoria para servir un modelo de 7B con licencia Apache 2.0, con métricas de degradación publicadas (KL y top-1 frente a BF16) y compatibilidad con vLLM 0.34.0 mediante el flag `--quantization modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 simulada), grupos de 16 pesos, ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan, identificado en los tags como `hunyuan_v1_dense`, con 7.504.568.320 parámetros. La versión publicada por Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento a los pesos de `tencent/Hy-MT3-7B` en la revisión fijada `769b1a2c00af`. El proceso combina Full-Hessian Block-OBS (optimización de bloques basada en la matriz de Hessiana completa) con GPTQ intra-bloque y agrupación de 16 pesos, generando pesos NVFP4 compatibles con ModelOpt.

La innovación técnica principal está en el formato NVFP4: pesos de 4 bits con escalas calibradas, lo que reduce el tamaño del checkpoint a 4,976 GB. Se documentan dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas con escalas de entrada calibradas). La aceleración nativa W4A4 requiere NVIDIA Blackwell; en Hopper se ejecuta mediante el kernel `HummingNvFp4LinearKernel` en modo weight-only FP4 con activaciones BF16. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Despliegue compatible con endpoints (`endpoints_compatible`) y con vLLM mediante `--quantization modelopt_fp4`.
- Inferencia cuantizada en FP4 con fidelidad medida frente al BF16 de referencia (KL y top-1 publicados).
- Ejecución en Hopper con kernel weight-only FP4 y activaciones BF16.
- Aceleración nativa W4A4 en Blackwell.
- Capacidades específicas de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat en producción con presupuesto de VRAM ajustado: el checkpoint de 4,976 GB permite servir un modelo de 7B en una sola GPU con margen para KV cache, usando vLLM con `modelopt_fp4`.
- Despliegue en GPUs Blackwell con aceleración W4A4: para maximizar throughput en inferencia de texto conversacional aprovechando la ruta nativa FP4.
- Sustitución de un despliegue BF16 de 7B en infraestructura Hopper: el modo W4A16 mantiene activaciones BF16 y reduce el peso de los pesos a la mitad, con una degradación medida de KL media 0,057683.
- Prototipado y evaluación de pipelines de generación de texto en entornos con memoria limitada, gracias a la compatibilidad con `transformers` y endpoints.
- Comparación de estrategias de cuantización: el repo incluye BENCHMARKS.md con comparación frente a llama.cpp Q4_K_M, útil para decidir formato en función de precisión y tamaño.
- Fine-tuning o evaluación downstream sobre una base cuantizada cuando el coste de almacenamiento y carga sea crítico (siempre que el pipeline lo permita; no documentado explícitamente).

## Benchmarks y rendimiento

Datos publicados en la model card (KL y top-1 frente al BF16 del mismo modelo; W4A4 con activaciones FP4 simuladas):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 4,976 GB | 0,055471 | 91,75% | 0,018960 | 95,06% | 0,098618 | 90,76% | 0,057683 | 28/33 |
| Xylolabs NVFP4-W4A4 | 4,976 GB | 0,187537 | 85,62% | 0,055345 | 91,68% | 0,223572 | 85,56% | 0,155485 | 28/33 |

Referencia comparativa citada: llama.cpp Q4_K_M obtuvo 29/33 respuestas greedy con KL medio 0,073611. El self-KL en BF16 sobre GPU completa se reporta como 0,000000 en wiki, chat y held-out. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 4,976 GB; con overhead de runtime y KV cache, se recomienda al menos 8-10 GB para contextos cortos (el ejemplo usa `--max-model-len 1024`).
- GPU recomendadas: NVIDIA Hopper (H100, H200) para el modo W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración nativa W4A4.
- GPU consumer: no se documenta soporte explícito en RTX 4090 u otras consumer; el requisito de kernel FP4 apunta a Hopper/Blackwell.
- Despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; también cargable vía `transformers` (library_name declarado). Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-NVFP4 | 7,50B | no disponible | NVFP4 (W4A16 / W4A4) | apache-2.0 | Hugging Face |
| tencent/Hy-MT3-7B (BF16) | 7,50B | no disponible | BF16 | apache-2.0 | Hugging Face |
| llama.cpp Q4_K_M del mismo base | 7,50B | no disponible | GGUF Q4_K_M | apache-2.0 | Referenciado en BENCHMARKS.md |

Comparación de rendimiento entre las tres variantes: KL medio 0,057683 (NVFP4-W4A16) frente a 0,073611 (Q4_K_M), con 28/33 y 29/33 respuestas greedy respectivamente. No se dispone de datos de benchmarks estándar para comparar con otros modelos de 7B de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio 0,057683 en W4A16 y 0,155485 en W4A4; el top-1 baja al 85-91% en WikiText-2 según variante.
- La aceleración nativa W4A4 solo está disponible en Blackwell; en Hopper se ejecuta en modo weight-only FP4 con activaciones BF16, con menor ganancia.
- El ejemplo de servicio limita `--max-model-len 1024`; la longitud de contexto real del modelo base no se documenta en esta ficha.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin consultar la model card upstream.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la versión cuantizada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las notices incluidas deben conservarse según indica la model card.
- Solo se validó la coincidencia de los dos primeros token IDs en greedy frente a BF16 en dos prompts de prueba; la validación es limitada.
- Compatibilidad verificada únicamente con vLLM 0.34.0; otras versiones o backends no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Revisión fijada del base: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-7B/blob/769b1a2c00af445807aa1b623a43f21549b9feae/README.md
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo del modelo)
