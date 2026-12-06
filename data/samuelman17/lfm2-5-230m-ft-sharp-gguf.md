# SamuelMan17/LFM2.5-230M-ft-sharp-GGUF

## Resumen

LFM2.5-230M-ft-sharp-GGUF es una adaptación del modelo base LiquidAI/LFM2.5-230M, desarrollada por SamuelMan17 como proyecto de curso (UT Austin ECE382M, Team 9). El modelo base es un transformer compacto de 229,7 millones de parámetros creado por Liquid AI bajo su familia LFM2.5. Esta variante concreta aplica un ajuste fino completo (full fine-tune) orientado a tareas de elección múltiple y una transformación de "sharpening" sobre la normalización final, y se distribuye exclusivamente en formato GGUF cuantizado en Q4_0 puro.

El propósito declarado del autor es ejecutar el modelo sobre un acelerador FPGA Ultra96 que decodifica Q4_0, por lo que la cuantización no es opcional sino parte del diseño. El ajuste fino se realizó sobre las particiones de entrenamiento de varios benchmarks de sentido común y conocimiento científico (HellaSwag, ARC-Easy, ARC-Challenge, OpenBookQA, SciQ y CommonsenseQA), formateados como respuestas de elección múltiple de una sola letra.

Es relevante como ejemplo de adaptación de un modelo pequeño a un dominio muy concreto (clasificación de opciones) y de despliegue en hardware no convencional. No obstante, el sharpening multiplica todos los logits por 32, lo que hace que las probabilidades de respuesta sean prácticamente one-hot y limita su uso como generador de texto generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5, detalles completos no disponibles) |
| Parámetros totales | 229.693.184 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 puro (única variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (archivo `LFM2.5-230M-ft-sharp-Q4_0-pure.gguf`, 131,8 MB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-230M, un transformer de 229,7 millones de parámetros. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención concreto), por lo que esos datos no están disponibles en la información proporcionada.

El ajuste fino fue completo (no LoRA), de una sola época, sobre las particiones de entrenamiento de HellaSwag, ARC-Easy, ARC-Challenge (más la validación de ARC), OpenBookQA, SciQ y CommonsenseQA, formateadas como respuestas de elección múltiple de una sola letra. Se añadieron además respuestas de instrucciones del propio modelo que pasaron comprobaciones de formato (replay) para preservar la capacidad de seguir instrucciones. No se usaron datos de validación de HellaSwag ni del split de test de ARC-Easy.

La innovación técnica destacable es el "sharpening": el peso final de RMSNorm (`token_embd_norm.weight`) se multiplica por 32, lo que multiplica cada logit por 32 (temperatura de softmax 1/32). La decodificación greedy no cambia, pero las probabilidades de respuesta se vuelven casi one-hot. La cuantización se aplicó a todas las matrices de pesos, incluidos el embedding de tokens y la salida, mediante `llama-quantize --pure`. Los valores por defecto de generación de HF (penalización por repetición, top-k, temperatura) no están embebidos en el archivo.

## Capacidades

- Clasificación de elección múltiple: el modelo está optimizado para responder con una sola letra entre varias opciones, sobre todo en dominios de sentido común y conocimiento científico.
- Razonamiento de sentido común y científico: entrenado sobre HellaSwag, ARC, OpenBookQA, SciQ y CommonsenseQA.
- Seguimiento de instrucciones: preservado parcialmente mediante el replay de respuestas propias que pasaron comprobaciones de formato.
- Generación de texto: posible en teoría, pero degradada por el sharpening (distribuciones casi one-hot).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales: decodificación greedy estable; pensado para ejecución en FPGA que decodifica Q4_0.

## Casos de uso

- Evaluación de benchmarks de elección múltiple: el modelo puede usarse para obtener respuestas de una letra en HellaSwag, ARC, OpenBookQA, SciQ o CommonsenseQA, que es exactamente el formato para el que fue ajustado.
- Despliegue en hardware embebido o FPGA: su cuantización Q4_0 pura y su tamaño de 131,8 MB lo hacen adecuado para ejecutarse en aceleradores como el Ultra96 que decodifican Q4_0, con huella de memoria mínima.
- Clasificación de preguntas de conocimiento científico: en pipelines educativos o de quiz automático, el modelo puede seleccionar la opción correcta entre varias alternativas con alta confianza.
- Prototipado de pipelines de evaluación de modelos pequeños: sirve como referencia para comparar el efecto del ajuste fino y el sharpening sobre el modelo base en tareas de opción múltiple.
- Investigación sobre calibración y temperatura: el sharpening documentado permite estudiar cómo afecta la multiplicación de logits a las probabilidades de salida y a las métricas de confianza.
- Pruebas de integración con llama.cpp / GGUF: al ser un GGUF Q4_0 puro, es útil para validar toolchains de cuantización y decodificación en entornos de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB para los pesos en Q4_0; el consumo real depende del contexto y de las estructuras de KV cache, no especificadas.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de memoria libre; cabe en GPU de consumo muy básicas e incluso en CPU.
- ¿Cabe en consumer GPU? Sí, en cualquier GPU de consumo moderna (RTX 3050, RTX 4060, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF Q4_0. El autor lo destina además a un acelerador FPGA Ultra96.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-ft-sharp-GGUF (este) | 229,7 M | no disponible | lfm1.0 | GGUF Q4_0 | Ajuste fino a elección múltiple con sharpening |
| LiquidAI/LFM2.5-230M (base) | 229,7 M | no disponible | lfm1.0 | safetensors (presumiblemente) | Modelo base sin ajuste ni sharpening |
| Otros modelos de ~230M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El sharpening (multiplicación de logits por 32) hace que las probabilidades de salida sean casi one-hot; esto degrada la generación de texto libre y la diversidad de muestreo.
- El ajuste fino se centró en elección múltiple de una letra; el rendimiento en otras tareas puede ser limitado.
- No se embeben los valores por defecto de generación de HF (penalización por repetición, top-k, temperatura), por lo que el comportamiento de muestreo debe configurarse manualmente.
- No se especifican los idiomas soportados; se desconoce el rendimiento multilingüe.
- La licencia lfm1.0 (LFM Open License v1.0) impone restricciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Solo se publica la variante Q4_0 pura; no hay versiones en otros formatos o precisiones.
- Proyecto de curso con 0 descargas y 0 likes; no hay evidencia de validación externa ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamuelMan17/LFM2.5-230M-ft-sharp-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
