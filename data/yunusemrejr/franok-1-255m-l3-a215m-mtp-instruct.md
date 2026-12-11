# yunusemrejr/Franok-1-255M-L3-A215M-MTP-Instruct

## Resumen

Franok-1-255M-L3-A215M-MTP-Instruct es un modelo de lenguaje instructivo de tipo híbrido desarrollado por el usuario yunusemrejr. Combina capas Mamba-2 con atención Multi-Query (MQA) dentro de una arquitectura de mezcla de expertos (MoE), e incorpora cabezas de predicción multi-token (MTP) y una cabeza escalar de incertidumbre para abstención calibrada. El modelo declara 256,3 millones de parámetros únicos, aunque el checkpoint safetensors desplegado contiene 463,6 millones de parámetros al estar las capas centrales desenrolladas en 16 capas virtuales.

La propuesta técnica es poco habitual en su rango de tamaño: un esquema de weight-tying con L=3 que itera un núcleo de cuatro capas tres veces, dando lugar a 12 capas Mamba-2 y 4 capas MQA virtuales. A esto se suma una MoE con un experto compartido SwiGLU y cuatro expertos enrutados top-1 por bloque, con 215,9 millones de parámetros activos por token. El modelo se distribuye en formato GGUF Q4_K_M compatible con llama.cpp y en un checkpoint nativo PyTorch.

Su relevancia es fundamentalmente experimental: explora arquitecturas híbridas SSM-atención con MoE y decodificación especulativa en un modelo muy pequeño, desplegable en CPU. No obstante, los datos de entrenamiento son mínimos (unos 29,5 millones de tokens en pretraining) y las verificaciones publicadas muestran un rendimiento muy limitado en razonamiento y contexto largo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MQA con MoE, capas plegadas (L=3) y cabezas MTP |
| Parámetros totales | 256.264.861 únicos; 480.198.841 desenrollados (checkpoint safetensors: 463.597.560) |
| Parámetros activos | 215.871.480 por token |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | Q4_K_M (GGUF); checkpoint nativo en safetensors (sin cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (native_hf) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo organiza 16 capas virtuales a partir de 8 capas únicas: 2 capas de entrada Mamba-2, un núcleo de 4 capas con pesos compartidos (`[Mamba-2, Mamba-2, Mamba-2, MQA]`) iterado 3 veces y 2 capas de salida (`[Mamba-2, MQA]`). La atención MQA usa RoPE con base 500.000 y ventana de 16.384 tokens. Cada bloque incorpora una MoE con un experto compartido SwiGLU y cuatro expertos enrutados top-1, además de embeddings de entrada/salida atados con vocabulario BPE propio de 16.384 tokens y `d_model=960`. Las tres cabezas MTP encadenadas permiten un borrador/verificación especulativo de 4 tokens en paralelo, y una cabeza escalar de incertidumbre en la última capa sesga los logits de la etiqueta de abstención cuando se supera un umbral.

El entrenamiento se realizó en una NVIDIA A100-SXM4-40GB en cinco etapas: pretraining (321 pasos, 21,0 millones de tokens, pérdida LM final 4,1682), anneal (101 pasos, 6,6 millones de tokens), longctx (28 pasos, 1,8 millones de tokens), SFT (193 pasos, 50.992 tokens, pérdida 2,9457) y DPO (110 pasos, 64.199 tokens, pérdida 0,2339). El volumen total de datos es muy reducido, lo que condiciona las capacidades finales. Las cabezas MTP y la de abstención no forman parte del grafo `granitehybrid` del GGUF y solo se ejecutan en el checkpoint nativo PyTorch.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat mediante etiquetas de rol (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Razonamiento básico y aritmética simple (el ejemplo de la model card es `17 + 25`), con soporte declarado de etiquetas think, aunque la activación medida es de 0/3 en las pruebas de razonamiento.
- Predicción multi-token especulativa (4 tokens) para acelerar la decodificación en el backend nativo.
- Abstención calibrada mediante cabeza escalar de incertidumbre y emisión de la etiqueta de abstención por encima de umbral.
- Soporte de contexto largo nominal de 16.384 tokens, aunque el rendimiento real medido en Needle-in-a-Haystack es nulo.
- Sin soporte declarado de tool calling, function calling, visión, audio ni capacidades de agente multi-paso.
- Multilingüismo limitado al inglés.

## Casos de uso

- Experimentación con arquitecturas híbridas SSM-atención: el modelo sirve como banco de pruebas reproducible para estudiar weight-tying con L=3, MoE top-1 y su efecto en la pérdida, dado que incluye telemetría completa de entrenamiento en `metrics.json`.
- Investigación en decodificación especulativa: las cabezas MTP permiten evaluar borrador/verificación de 4 tokens en el backend nativo PyTorch, útil para medir tasas de aceptación en modelos pequeños.
- Estudio de abstención calibrada: la cabeza de incertidumbre y la etiqueta de abstención permiten investigar mecanismos de rechazo de respuesta, aunque la precisión medida a umbral 0,5 es de 0,5.
- Despliegue en entornos con recursos mínimos: el GGUF Q4_K_M de 313,82 MiB funciona en llama.cpp sobre CPU con un pico de RSS de 381,7 MiB, adecuado para demos educativas o pruebas de integración en dispositivos embebidos.
- Pruebas de integración de pipelines llama.cpp: sirve para validar flujos de carga, tokenización BPE propia y ejecución de modelos `granitehybrid` en CI sin necesidad de GPU.
- Docencia sobre entrenamiento de LLM: las cinco etapas (pretrain, anneal, longctx, SFT, DPO) con sus pasos, tokens y pérdidas documentadas permiten ilustrar un ciclo completo de entrenamiento a pequeña escala.

## Benchmarks y rendimiento

Los únicos datos publicados provienen de `verify_report.json` y de `llama-bench` en CPU:

| Prueba | Resultado |
|---|---|
| `llama-bench` pp128 (procesamiento de prompt, CPU) | 176,06 ± 54,61 tok/s |
| `llama-bench` tg64 (generación, CPU) | 55,13 ± 23,58 tok/s |
| `llama-bench` pico de RSS en contexto corto | 381,7 MiB |
| Prefill a 16K (pp16384, KV q8_0) | no medido |
| Pico de RSS a 16K de contexto | 411,8 MiB |
| Needle-in-a-Haystack a 16K | 0/3 superados (fallo en profundidades 0,1, 0,5 y 0,9) |
| Precisión en sondas de razonamiento | 1/3 |
| Activación de etiquetas think | 0/3 |
| AUC de incertidumbre para abstención | 1,0000 |
| Precisión de abstención con umbral 0,5 | 0,5000 |
| Precisión de emisión de la etiqueta de abstención | 0,5000 |
| Smoke test de `draft_verify_step` (MTP nativo) | 0 borradores aceptados, 1 emitido, probabilidad de incertidumbre 0,9734 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU en formato GGUF Q4_K_M; el checkpoint nativo en safetensors ocupa 488,80 MiB y cabe en cualquier GPU con al menos 1 GB de memoria libre.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada para el checkpoint nativo; el entrenamiento se realizó en una A100-SXM4-40GB, pero la inferencia no la necesita.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-cli`), CLI propio `franok/franok1_cli.py` con backend auto o nativo PyTorch; no hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: en CPU, 176,06 tok/s de procesamiento de prompt y 55,13 tok/s de generación con Q4_K_M; el pico de memoria es de 381,7 MiB en contexto corto y 411,8 MiB a 16K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Franok-1-255M-L3-A215M-MTP-Instruct | 256,3M únicos / 215,9M activos | 16.384 | Híbrida Mamba-2 + MQA con MoE y MTP | MIT | Experimental, datos de entrenamiento mínimos |
| Mamba-2 (referencia) | variable | variable | SSM puro | Apache 2.0 (referencia) | No comparable directamente por tamaño |
| TinyLlama-1.1B | 1.100M | 2.048 | Transformer denso | Apache 2.0 | Mucho mayor, entrenado con billones de tokens |
| SmolLM-135M | 135M | 2.048 | Transformer denso | Apache 2.0 | Menor, entrenado con datos a gran escala |

No se dispone de resultados de benchmarks comparables publicados para Franok-1 en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenamiento con datos muy escasos: unos 29,5 millones de tokens en pretraining y 50.992 tokens en SFT, lo que se traduce en pérdidas LM altas (4,1682 en pretrain) y capacidad de razonamiento limitada (1/3 en sondas).
- Contexto largo no funcional en la práctica: Needle-in-a-Haystack falla en las tres profundidades probadas a 16K, pese a la ventana nominal de 16.384 tokens.
- Abstención poco fiable: aunque el AUC es 1,0, la precisión a umbral 0,5 es de 0,5, es decir, equivalente a azar en la emisión de la etiqueta.
- MTP sin eficacia demostrada: el smoke test reporta 0 borradores aceptados, por lo que la aceleración especulativa no está validada.
- Solo inglés: no hay soporte multilingüe declarado ni evaluado.
- Riesgo de alucinación elevado por el bajo volumen de datos y la ausencia de evaluaciones de fidelidad factual.
- Sesgos desconocidos: no se documenta composición del dataset ni procesos de filtrado, por lo que no es posible evaluar sesgos.
- Restricciones de licencia: MIT permite uso comercial, pero el estado experimental del modelo desaconseja su uso en producción sin validación adicional.
- Las cabezas MTP y de abstención solo están disponibles en el checkpoint nativo PyTorch; el GGUF las omite, lo que genera una divergencia funcional entre ambos formatos.
- Sin soporte de tool calling ni de agentes, lo que limita su integración en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/yunusemrejr/Franok-1-255M-L3-A215M-MTP-Instruct
- ModelScope: https://www.modelscope.ai/models/yunusemrejr/Franok-1-255M-L3-A215M-MTP-Instruct
- Repositorio de llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
