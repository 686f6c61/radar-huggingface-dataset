# SlayerLab/TokAB250M-B-superbpe-v11.1-32k

## Resumen

TOK-AB-250M arm B (eqbytes) es un checkpoint de investigación de 252.028.048 parámetros desarrollado por SlayerLab. Forma parte del experimento TOK-AB-250M, en el que se entrenaron tres modelos de lenguaje de aproximadamente 252M de parámetros que difieren únicamente en el tokenizador utilizado (todos con un vocabulario de 32.768 tokens). El objetivo del experimento es medir el impacto aislado del tokenizador en la calidad del modelo, comparando bits por byte (BPB) sobre texto reservado.

Este modelo concreto (arm B) emplea el tokenizador SuperBPE v11.1-32k y se entrenó con un presupuesto de bytes igualado (eqbytes): los tres brazos vieron los mismos 8,60 GB de texto. La arquitectura es un transformer decoder-only de 17 capas, d_model 1024, 16 cabezas y contexto de 2048 tokens, con SwiGLU, RMSNorm, RoPE, qk-norm, value residual y embeddings de entrada/salida atados.

Es relevante como artefacto de investigación sobre tokenización, no como modelo de producción. El propio autor indica que no es un modelo de instrucciones ni está pensado para uso downstream, y que los benchmarks a esta escala están mayoritariamente a nivel de azar. El resultado del experimento es que el brazo con mayor compresión (arm A) obtiene menor BPB que arm B en inglés y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SwiGLU, RMSNorm, RoPE theta 1e5, qk-norm, value residual, embeddings atados) |
| Parametros totales | 252.028.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (state dict fp32), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 17 capas con d_model 1024 y 16 cabezas de atención, contexto de 2048 tokens y vocabulario de 32.768. Incorpora SwiGLU en las capas feed-forward, RMSNorm, RoPE con theta 1e5, qk-norm, value residual y embeddings de entrada/salida atados. El token de fin de documento tiene id 32512.

El entrenamiento se realizó desde cero con la misma semilla (1337) que los otros dos brazos del experimento, usando el optimizador Muon 0.02 junto con AdamW de 6e-4 a 6e-5, schedule WSD (warmup de 500 pasos, decay del 20% de los 7051 pasos), weight decay 0.1, batch de 128 x 2048 tokens y precisión bf16. Este brazo se entrenó durante 7297 pasos con 1.912.898.178 tokens (4,494 bytes/token), dentro de un presupuesto eqbytes de 8,60 GB de texto. Los datos provienen de la selección Slayer 1.09 (deduplicada y filtrada de PII): fineweb-edu, gollem-web, finepdfs-edu-pol y FineWeb2-pol, con una composición del 79% en inglés y 21% en polaco medida en tokens del brazo A. El trainer es `train_gpt_ref_r7.py` (sha256 6741124f).

## Capacidades

- Generación de texto autoregresiva básica a escala de 252M de parámetros.
- Modelado de lenguaje en inglés y polaco, con contexto de 2048 tokens.
- No es un modelo de instrucciones: no está ajustado con RLHF, DPO ni SFT para seguir instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de pensamiento.
- Los benchmarks publicados (9 tareas) están mayoritariamente a nivel de azar a esta escala.

## Casos de uso

- Investigación sobre tokenización: sirve como brazo de control en experimentos que aíslan el efecto del tokenizador sobre el BPB, comparándolo con arm A y arm C bajo el mismo presupuesto de bytes.
- Reproducción de experimentos de ablación: el repositorio incluye trainer, configuración y sumas de verificación que permiten reconstruir el entrenamiento con la misma semilla y datos.
- Estudio de eficiencia de compresión de vocabulario: permite analizar la relación entre bytes/token (4,494 en este brazo) y calidad medida en BPB sobre texto reservado.
- Evaluación de arquitecturas pequeñas: útil como referencia de un transformer de 252M con qk-norm y value residual para comparar con otras variantes arquitectónicas.
- Análisis de dominio lingüístico EN/PL: el modelo permite estudiar el comportamiento en un corpus bilingüe con desbalance 79/21.
- Docencia y experimentación académica: por su tamaño reducido y licencia Apache-2.0, es viable para prácticas de entrenamiento y evaluación de modelos desde cero.
- No se recomienda su uso en aplicaciones de producción, atención al cliente, generación de código ni tareas downstream, según indica el propio autor.

## Benchmarks y rendimiento

Resultados de BPB sobre texto reservado (menor es mejor), presupuesto eqbytes. Texto de validación: 4019 documentos (en 520, pl 718, code 1417, agent 1364), filtrado por solapamiento de 13-gramas con el entrenamiento; ventana deslizante de 2048 con stride 1024.

| Brazo | en | pl | code | agent |
|---|---|---|---|---|
| A | 0.9660 | 1.0014 | 1.2743 | 1.1623 |
| B (este modelo) | 0.9868 | 1.0217 | 1.4703 | 1.2704 |
| C | 0.9828 | 1.0187 | 1.3333 | 1.2267 |

Regla de veredicto del experimento: efecto significativo si |efecto| > 1,13% y el IC del 95% queda fuera de ±0,30%. Arm A presenta menor BPB que arm B en en y pl tanto a bytes iguales como a FLOP iguales. Los benchmarks de 9 tareas están mayoritariamente a nivel de azar a esta escala y no se detallan cifras por tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,0 GB solo para pesos (252M parámetros x 4 bytes), más memoria para activaciones y KV cache con contexto de 2048.
- Al no publicarse pesos cuantizados, no hay estimaciones oficiales para fp16, int8 o int4; una conversión a fp16 rondaría los 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para fp32 a contexto completo; una RTX 4090 o A100 no son necesarias por tamaño, pero aceleran la experimentación.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el reducido tamaño del modelo.
- Opciones de despliegue: carga directa con safetensors y el trainer incluido (`train_gpt_ref_r7.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es desplegable directamente en esas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TOK-AB-250M arm B (este) | 252M | 2048 | Apache-2.0 | Hugging Face | Checkpoint de investigación, no instruido |
| TOK-AB-250M arm A | ~252M | 2048 | Apache-2.0 (presumible) | Hugging Face (SlayerLab) | Mismo experimento, tokenizador Slayer1B; menor BPB en en y pl |
| TOK-AB-250M arm C | ~252M | 2048 | Apache-2.0 (presumible) | Hugging Face (SlayerLab) | Mismo experimento, BPE v10; BPB intermedio |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de instrucciones: no sigue instrucciones ni está alineado; no debe usarse en aplicaciones conversacionales.
- El autor indica explícitamente que no está pensado para uso downstream.
- Resultado exploratorio de una sola semilla y 252M de parámetros; el propio autor señala que la conclusión es preliminar.
- Los benchmarks de 9 tareas están mayoritariamente a nivel de azar a esta escala, por lo que no sirven para evaluar capacidad real.
- Caveat del experimento: el tokenizador del arm A se ajustó a la misma familia de datos que el texto de entrenamiento, lo que puede favorecerlo frente a los otros brazos.
- Dominio lingüístico limitado a inglés y polaco; no se documenta comportamiento en castellano.
- Contexto corto (2048 tokens), insuficiente para tareas de contexto largo.
- Riesgo de alucinación y sesgos no evaluados ni documentados en la información disponible.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la calidad del modelo a esta escala y su naturaleza de investigación desaconsejan su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/TokAB250M-B-superbpe-v11.1-32k
- Tokenizador de referencia del arm A: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-08.12
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
