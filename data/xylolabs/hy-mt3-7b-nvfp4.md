# Xylolabs/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es una cuantización de precisión FP4 (NVFP4) del modelo Tencent Hy-MT3-7B, publicada por Xylolabs. El modelo base es un transformer denso de 7.504.568.320 parámetros (7,5 mil millones) orientado a generación de texto y conversación, identificado con la arquitectura `hunyuan_v1_dense` en la librería transformers. Esta versión cuantizada reduce el peso del repositorio a 5,0 GB y está pensada para servir el modelo en hardware NVIDIA con aceleración FP4.

La cuantización se ha construido con ModelOpt empleando Full-Hessian Block-OBS e intra-block GPTQ con grupos de 16 pesos. El resultado son pesos de 4 bits con escalas calibradas que permiten dos modos de ejecución: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4). El modo W4A4 nativo requiere NVIDIA Blackwell, mientras que en Hopper se ejecuta mediante el kernel `HummingNvFp4LinearKernel` de vLLM con activaciones BF16.

La relevancia de esta ficha radica en que documenta una de las primeras distribuciones NVFP4 de un modelo de 7B con métricas de fidelidad publicadas (KL frente a BF16 y acuerdo top-1). Es un artefacto de despliegue, no un modelo nuevo: hereda las capacidades y limitaciones del modelo base de Tencent, y su utilidad depende de disponer de GPUs compatibles con FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (4 bits), en variantes W4A16 y W4A4; grupos de 16 pesos; escalas calibradas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-7B es un transformer denso de la familia Hunyuan (arquitectura `hunyuan_v1_dense`), con 7,5 mil millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de atención o decodificación específicas del modelo base.

La contribución técnica de esta versión es exclusivamente la cuantización. Xylolabs aplica ModelOpt con Full-Hessian Block-OBS (optimización de bloques basada en la matriz de Hessiana completa) combinada con GPTQ intra-bloque y agrupación de 16 pesos. Se generan dos configuraciones: W4A16, con pesos cuantizados a FP4 y activaciones en BF16, y W4A4, con activaciones también en FP4 usando escalas de entrada calibradas. El checkpoint fue validado en vLLM 0.34.0 sobre NVIDIA Hopper con el kernel `HummingNvFp4LinearKernel`; la aceleración W4A4 nativa exige Blackwell. La generación greedy reprodujo los dos primeros token IDs del modelo BF16 en ambas prompts de prueba.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Tencent Hy-MT3-7B.
- Ejecución cuantizada en FP4 con fidelidad medida frente a BF16 (KL y acuerdo top-1 publicados).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue vía vLLM con `--quantization modelopt_fp4`.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline declarado es solo texto.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Despliegue de bajo coste en GPUs Blackwell: servir el modelo en W4A4 aprovechando la aceleración FP4 nativa para reducir el coste por token en cargas de generación de texto a gran escala.
- Inferencia en Hopper con pesos FP4: usar la variante W4A16 con el kernel de vLLM para reducir el espacio de pesos a ~5 GB manteniendo activaciones BF16 y una fidelidad alta (KL medio 0,0577).
- Chat conversacional con presupuesto de memoria ajustado: el tamaño de 5 GB del checkpoint permite alojar el modelo en GPUs con menos VRAM que la versión BF16, útil para prototipos y entornos de desarrollo.
- Evaluación de pipelines de cuantización: servir como referencia para comparar la degradación de NVFP4 frente a BF16 o GGUF en tareas propias, usando las métricas de KL y top-1 publicadas como línea base.
- Sustitución directa en aplicaciones existentes sobre transformers: al mantener la arquitectura `hunyuan_v1_dense` y el pipeline de texto, puede integrarse en código que ya consuma el modelo base, cambiando únicamente el identificador del checkpoint.
- Pruebas de integración con vLLM: validar el soporte de `modelopt_fp4` y del kernel `HummingNvFp4LinearKernel` en infraestructura propia antes de migrar cargas de producción.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16 publicadas en la model card (KL menor es mejor; top-1 mayor es mejor):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 4,976 GB | 0,055471 | 91,75% | 0,018960 | 95,06% | 0,098618 | 90,76% | 0,057683 | 28/33 |
| NVFP4 W4A4 | 4,976 GB | 0,187537 | 85,62% | 0,055345 | 91,68% | 0,223572 | 85,56% | 0,155485 | 28/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 4,976 GB en disco; en inferencia hay que sumar activaciones y caché KV. Con `--max-model-len 1024` el consumo adicional es moderado, pero no se publican cifras exactas de VRAM pico.
- GPU recomendadas: NVIDIA Blackwell para W4A4 con aceleración FP4 nativa; NVIDIA Hopper para W4A16 con el kernel `HummingNvFp4LinearKernel` de vLLM.
- GPU de consumo: no se documenta soporte en RTX 4090 u otras consumer; el kernel validado es específico de Hopper y la aceleración nativa exige Blackwell.
- Despliegue: vLLM 0.34.0 con `vllm serve Xylolabs/Hy-MT3-7B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-NVFP4 | 7,5B | NVFP4 W4A16/W4A4 | No disponible | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-7B (base) | 7,5B | BF16 | No disponible | Apache 2.0 | Hugging Face |
| Versión GGUF de Xylolabs del mismo modelo | 7,5B | GGUF (cuantizacion variable) | No disponible | Apache 2.0 | Hugging Face (referenciada en la model card) |

La model card menciona una comparación con GGUF en `BENCHMARKS.md`, pero los datos no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantización: hereda íntegramente los sesgos, el riesgo de alucinación y las limitaciones idiomáticas del modelo base Tencent Hy-MT3-7B, que no se documentan aquí.
- La variante W4A4 degrada notablemente la fidelidad: KL medio 0,1555 frente a 0,0577 en W4A16, y acuerdo top-1 de 85,56% frente a 90,76% en held-out.
- La aceleración FP4 nativa solo está disponible en NVIDIA Blackwell; en Hopper se ejecuta con activaciones BF16, por lo que la ventaja de rendimiento es menor.
- El soporte depende de vLLM 0.34.0 y del kernel `HummingNvFp4LinearKernel`; otros runtimes o versiones anteriores pueden no cargar el checkpoint.
- El ejemplo de servicio limita la longitud a 1024 tokens; la longitud de contexto real del modelo base no se especifica en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los avisos heredados del modelo base y de la release GGUF de la que proceden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Revisión concreta del modelo base: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae
- Model card del modelo base: https://huggingface.co/tencent/Hy-MT3-7B/blob/769b1a2c00af445807aa1b623a43f21549b9feae/README.md
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado, no incluido en la información): https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4/blob/main/BENCHMARKS.md
