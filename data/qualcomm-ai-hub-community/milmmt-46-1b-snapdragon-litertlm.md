# qualcomm-ai-hub-community/milmmt-46-1b-snapdragon-litertlm

## Resumen

MiLMMT-46-1B-v1.0 es un modelo de traducción multilingüe de 1.000 millones de parámetros derivado de Gemma-3 1B y desarrollado originalmente por Xiaomi Research. Esta ficha corresponde a la redistribución empaquetada por `qualcomm-ai-hub-community` en formato `.litertlm` para ejecución en dispositivos Snapdragon, con dos variantes: una de producción en CPU con cuantización INT8 dinámica y otra experimental para la NPU Hexagon (HTP v81) del Snapdragon 8 Elite Gen 5.

El modelo cubre 46 idiomas de traducción, aunque la evaluación publicada se centra en seis direcciones entre vietnamita, inglés, chino y coreano. Su relevancia radica en que demuestra traducción de calidad (COMET-22 de 85,10) ejecutándose íntegramente en un móvil en modo avión, con latencias de primer token de 144,5 ms en NPU y 240,6 ms en CPU, lo que habilita traducción offline en dispositivo sin depender de la nube.

La ficha documenta además hallazgos técnicos concretos sobre el desbordamiento FP16 en las capas 14 a 23 del decodificador de Gemma-3, con activaciones residuales que alcanzan 77.406 frente al máximo FP16 de 65.504, y las soluciones de escalado aplicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-3 1B) |
| Parametros totales | 1B (aproximadamente 1.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | KV cache configurado a 1024 tokens en el bundle CPU; no se especifica la ventana máxima del modelo base |
| Tipos de cuantizacion | INT8 dinámico (CPU); a16w8 SRQ con `range_scale=1.25` (NPU experimental); FP16 puro (2,01 GB, solo como referencia de investigación) |
| Idiomas soportados | 46 idiomas de traducción; evaluados vi, en, zh, ko |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma-3 1B) |
| Formato de pesos | `.litertlm` (LiteRT-LM 0.18.1) |

## Arquitectura y entrenamiento

El modelo base es `xiaomi-research/MiLMMT-46-1B-v1.0`, un traductor multilingüe construido sobre Gemma-3 1B. La arquitectura es un transformer decoder-only estándar de Gemma-3 con 1.000 millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO en el modelo base.

La contribución de este paquete es la adaptación al runtime LiteRT-LM de Qualcomm. El bundle CPU emplea cuantización INT8 dinámica con multi-prefill de `[32, 64, 128]` y una KV cache de 1024, lo que reduce el TTFT un 18 % respecto a un único prefill de 128 manteniendo salidas idénticas bit a bit en 768 de 768 casos. El bundle NPU experimental usa SRQ a16w8 calibrado con 512 prompts ricos en contenido numérico, `range_scale=1.25` y logits en coma flotante. Se documenta además un problema de desbordamiento FP16 en `Gemma3DecoderLayer_14..23`, donde las activaciones residuales alcanzan 66.625 a 77.406, por encima del máximo FP16 de 65.504; se corrige con un escalado residual equivalente a `s = 1/32` en `embed_tokens`, `post_attention_layernorm` y `post_feedforward_layernorm`, compensado con `1/s` en `model.norm`, lo que elimina los NaN y mantiene un `top1_match` del 100,00 %.

## Capacidades

- Traducción multilingüe en 46 idiomas, con evaluación específica en seis direcciones `VI ↔ EN · ZH · KO`.
- Preservación de contenido numérico en la traducción: la métrica `number_acc` mide la exactitud de dígitos traducidos, con 0 errores reales en 212 tokens numéricos en la variante FP16 y 2 errores reales en 31 dígitos en la variante `v3d_b`.
- Inferencia offline en dispositivo en modo avión, sin conexión a red.
- Ejecución dual: CPU INT8 (producción verificada) y NPU HTP v81 (experimental).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción offline en dispositivos móviles: el bundle CPU INT8 de 999 MB permite traducir entre vietnamita, inglés, chino y coreano sin conexión, con TTFT de 240,6 ms y 47,7 tokens por segundo, adecuado para aplicaciones de viaje o entornos con conectividad intermitente.
- Subtitulado y doblaje en tiempo real: la latencia de primer token de 144,5 ms en NPU y el MT p95 de 1.303,9 ms permiten encadenar un ASR en cascada con traducción y síntesis de voz en el mismo dispositivo, como demuestra la evaluación sobre `hexavoice-dev-v1`.
- Atención al cliente multilingüe en el dispositivo: la ventana de 1024 tokens de KV cache y la preservación numérica de la traducción lo hacen apto para conversaciones con importes, fechas y referencias, aunque la ventana es limitada para hilos muy largos.
- Traducción de documentos con contenido numérico: la métrica `number_acc` y el control de errores en dígitos lo orientan a facturas, formularios o informes donde un dígito mal traducido es crítico; la variante experimental advierte de 2 errores reales en `vi-en` y `vi-zh`.
- Integración en pipelines de aplicaciones Android: el formato `.litertlm` con LiteRT-LM 0.18.1 y QNN 2.50 se integra en el stack de Qualcomm para apps nativas en Snapdragon 8 Gen 3 y 8 Elite Gen 5.
- Investigación en cuantización en NPU: los hallazgos sobre `a16w8`, el escalado residual FP16 y las contribuciones a `litert-torch#1577` y `PR #1594` sirven como referencia reproducible para otros modelos Gemma-3 en HTP v81.
- Traducción en dispositivos de bajo consumo: el bundle CPU de 999 MB cabe en memoria de un móvil de gama alta sin depender de la NPU, lo que simplifica el despliegue en dispositivos con HTP no compatible.

## Benchmarks y rendimiento

Evaluación sobre `hexavoice-dev-v1` completo (768 turnos de ASR en cascada, 212 tokens numéricos) con `Unbabel/wmt22-comet-da`, en Snapdragon 8 Elite Gen 5 (`SM8850`, Android 16):

| Bundle | Backend | COMET-22 Macro | TTFT p50 | MT p50 / p95 | Decode | number_acc |
|---|---|---:|---:|---:|---:|---|
| `cpu_int8` (`v1`/`v2`) | CPU INT8 | 85,00 | 240,6 ms (v2: −18 %) | 859,4 / 1.489,6 ms | 47,7 tok/s | Baseline (83,9 / 87,1 / 87,1 / 81,5 / 86,5 / 65,5) |
| `v3` (baseline `a16w8`, `rs=1.0`) | SM8850 HTP | 83,42 (−1,58) | 149 ms | ~700 ms | no disponible | Cae −11,1 a −21,8 puntos en las 6 direcciones |
| `sm8850_npu_a16w8_v3d_b` | SM8850 HTP | 85,10 (+0,10) | 144,5 ms (−40 %) | 747,1 / 1.303,9 ms (−13 %) | 52,3 tok/s | 4/6 direcciones PASS (`vi-ko/en-vi/zh-vi` 0,00; `ko-vi` −1,82); −6,45 en `vi-en` y `vi-zh` (2/31 dígitos) |
| FP16 puro (referencia) | SM8850 HTP | no disponible | no disponible | no disponible | 40,2 tok/s | 0/212 errores reales de dígito |

El bundle `v3d_b` supera al CPU tanto en COMET-22 (85,10 frente a 85,00) como en latencia (−40 % TTFT, −13 % MT p95), pero no cumple el criterio estricto de seguridad industrial por 2 de 31 dígitos en `vi-en` y `vi-zh`, de los cuales solo 2 son errores reales y los otros 2 son palabras escritas con letras válidas («four years old», «五十六»).

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: 999 MB para el bundle CPU INT8; 1,34 GB para el bundle NPU `a16w8`; 2,01 GB para la variante FP16 pura de referencia.
- GPU o aceleradores recomendados: Snapdragon 8 Gen 3 (`SM8650`) y Snapdragon 8 Elite Gen 5 (`SM8850`) con NPU Hexagon HTP v81 y QNN 2.50; el bundle CPU funciona en cualquier Snapdragon compatible con LiteRT-LM 0.18.1.
- No se documenta ejecución en GPU de escritorio (A100, H100, RTX 4090) ni en GPUs de consumo; el formato `.litertlm` está orientado a dispositivos móviles.
- Opciones de despliegue: LiteRT-LM 0.18.1 con backend CPU o QNN 2.50 sobre HTP v81. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFT p50 de 240,6 ms (CPU, v2) y 144,5 ms (NPU `v3d_b`); MT p50/p95 de 859,4/1.489,6 ms (CPU) y 747,1/1.303,9 ms (NPU); decodificación de 47,7 tok/s (CPU), 52,3 tok/s (NPU `a16w8`) y 40,2 tok/s (NPU FP16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qualcomm-ai-hub-community/milmmt-46-1b-snapdragon-litertlm` | 1B | KV 1024 en bundle CPU | COMET-22 85,10 (NPU) / 85,00 (CPU) | Gemma Terms of Use | Hugging Face, formato `.litertlm` |
| `xiaomi-research/MiLMMT-46-1B-v1.0` | 1B | no disponible | no disponible en esta ficha | Gemma Terms of Use | Hugging Face (modelo base) |
| Gemma-3 1B (Google) | 1B | no disponible en esta ficha | no disponible en esta ficha | Gemma Terms of Use | Hugging Face y Vertex AI |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables ni de otras alternativas de traducción en dispositivo con las que contrastar directamente.

## Limitaciones y advertencias

- El bundle NPU `sm8850_npu_a16w8_v3d_b` está marcado como experimental y no supera el criterio de seguridad industrial: 2 de 31 dígitos con error real en `vi-en` y `vi-zh`.
- La cuantización `a16w8` con `range_scale=1.0` (variante `v3`) degrada la precisión entre 11,1 y 21,8 puntos en las seis direcciones evaluadas; solo la calibración específica `v3d_b` recupera la calidad.
- La ventana de contexto efectiva del bundle CPU está limitada a una KV cache de 1024 tokens, insuficiente para documentos o conversaciones largas.
- El desbordamiento FP16 en las capas 14 a 23 de Gemma-3 provoca NaN si no se aplica el escalado residual documentado; cualquier reempaquetado debe reproducir esa corrección.
- La evaluación publicada cubre solo seis direcciones entre vietnamita, inglés, chino y coreano, pese a que el modelo declara 46 idiomas; el rendimiento en el resto no está verificado.
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy restringen el uso comercial y ciertos usos; es obligatorio revisar el archivo `NOTICE` para atribución y divulgación de modificaciones.
- El modelo es un derivado cuantizado de un derivado de Gemma-3 1B; la cadena de licencias debe respetarse en cualquier redistribución.
- No se documentan mitigaciones de sesgo ni evaluaciones de alucinación en la información disponible.
- El throughput en NPU FP16 puro está limitado por el ancho de banda de pesos (40,2 tok/s), inferior al de las variantes cuantizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/milmmt-46-1b-snapdragon-litertlm
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v1.0
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Issue `litert-torch#1577`: https://github.com/google-ai-edge/litert-torch/issues/1577
- Pull request `litert-torch#1594`: https://github.com/google-ai-edge/litert-torch/pull/1594
