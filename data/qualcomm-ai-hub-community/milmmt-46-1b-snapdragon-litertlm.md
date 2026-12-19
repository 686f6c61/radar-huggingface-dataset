# qualcomm-ai-hub-community/milmmt-46-1b-snapdragon-litertlm

## Resumen

MiLMMT-46-1B Snapdragon LiteRT-LM es un paquete de modelos precompilados en formato `.litertlm` para ejecución en dispositivos con procesadores Qualcomm Snapdragon, derivado del modelo de traducción `xiaomi-research/MiLMMT-46-1B-v1.0` (arquitectura Gemma-3 de 1.000 millones de parámetros). Lo publica la comunidad `qualcomm-ai-hub-community` a partir del trabajo de Team HexaVoice (Pham Van Ngoan), que compiló y midió los bundles en hardware real: Snapdragon 8 Elite Gen 5 (SM8850, HTP v81, QNN 2.50) y Snapdragon 8 Gen 3 (SM8650).

El modelo resuelve traducción automática multilingüe en el dispositivo (VI, EN, ZH y KO) sin conexión a la nube, con variantes optimizadas para CPU (INT8 dinámico) y para la NPU Hexagon (a16w8 y FP16 puro). La relevancia de este paquete reside en las optimizaciones de ingeniería documentadas: una corrección de desbordamiento FP16 mediante escalado exacto `s = 1/32` en las capas 14-23, y una poda del vocabulario de 262.144 a 131.072 tokens (`v128k`) que reduce el tamaño del bundle y mejora la latencia.

El repositorio ocupa 6,0 GB e incluye cinco bundles con distintos compromisos entre precisión, tamaño y rendimiento, todos con contexto de 1.024 tokens (KV cache) y ventana de prefill configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma-3 (derivado de `xiaomi-research/MiLMMT-46-1B-v1.0`) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (KV cache); prefill configurable en bloques de 32/64/128 (CPU) o 128 (NPU) |
| Tipos de cuantizacion | CPU: `dynamic_wi8_afp32` (INT8 pesos, FP32 activaciones); NPU: `a16w8` (activaciones 16 bits, pesos 8 bits) y FP16 puro |
| Idiomas soportados | Vietnamita (vi), ingles (en), chino (zh), coreano (ko); el bundle CPU de 262K cubre 46 idiomas |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.litertlm` (LiteRT-LM, Google AI Edge) |

## Arquitectura y entrenamiento

El modelo subyacente es `xiaomi-research/MiLMMT-46-1B-v1.0`, un modelo de traducción de 1B parámetros con arquitectura Gemma-3. Los bundles publicados no modifican los pesos entrenados, sino que aplican transformaciones de exportación para LiteRT-LM: cuantización INT8 dinámica para CPU, cuantización `a16w8` para la NPU Hexagon y una variante FP16 pura sin cuantización. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si se empleó RLHF o DPO.

Las innovaciones técnicas documentadas en la model card son tres. Primero, una corrección exacta del desbordamiento FP16 de Gemma-3: las activaciones residuales de las capas 14-23 alcanzan un pico de 77.406, por encima de `FP16_MAX` (65.504), lo que provoca NaN en GPU y en Hexagon HTP; un escalado algebraicamente equivalente `s = 1/32` sobre `embed_tokens`, `post_attention_layernorm` y `post_feedforward_layernorm`, compensado con `1/s` en `model.norm`, reduce el pico de la capa 19 a 2.179 sin operaciones adicionales y con paridad top-1 del 100,00%. Segundo, una poda de vocabulario sin fugas de 262.144 a 131.072 tokens (`v128k`, `2^17`), que reduce `lm_head` y `embed_tokens` de 604 a 302 MB en FP16 con una cobertura de piezas del 99,38%-99,91% en VI/EN/ZH/KO y paridad total entre SentencePiece, HF-Fast y HF-Slow. Tercero, la separación del camino CPU (activaciones FP32, sin `s = 1/32`) del camino NPU, que recupera +0,12 COMET y +1,29 chrF en vi-ko.

## Capacidades

- Traducción automática entre vietnamita, inglés, chino y coreano en las seis direcciones del conjunto de evaluación `hexavoice-dev-v1`.
- Generación de texto en el mismo espacio multilingüe, con soporte de 46 idiomas en el bundle CPU de vocabulario completo (262K).
- Fidelidad numérica: el bundle FP16 puro alcanza un 88,21% de `number_acc` canónico sobre 212 números, con cero pérdidas de dígitos en las seis direcciones.
- Ejecución offline completa en Android (y CPU en iOS) sin conexión de red, verificado con Wi-Fi desactivado.
- Aceleración por NPU Hexagon HTP v81 en Snapdragon 8 Elite Gen 5 (SM8850) y soporte de CPU en Snapdragon 8 Gen 3 (SM8650).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción offline en aplicaciones móviles: el bundle `cpu_int8_v128k` (886,9 MB) permite traducir texto entre VI/EN/ZH/KO en el propio dispositivo sin red, con un TTFT p50 de 144,3 ms y 55,4 tok/s en SM8850, adecuado para apps de mensajería o viaje.
- Subtitulado y traducción en tiempo real en conversaciones: el bundle `sm8850_npu_v3i_v128k_a16w8` alcanza 66,0 tok/s y un MT p50 de 652,3 ms, lo que permite traducir turnos de conversación con latencia inferior al segundo en hardware de gama alta.
- Asistentes de voz integrados: el paquete está asociado a Team HexaVoice y a la app Android offline HexaVoice, por lo que encaja en pipelines de reconocimiento y síntesis de voz con traducción intermedia.
- Traducción de documentos con cifras y datos financieros: el bundle FP16 puro (`v3h`) mantiene un 88,21% de exactitud numérica y cero pérdidas de dígitos en las seis direcciones, lo que lo hace apto para facturas, extractos o formularios donde los números no pueden degradarse.
- Aplicaciones empresariales en dispositivos gestionados sin conectividad: al ejecutarse en CPU y NPU local, evita el envío de texto sensible a servicios en la nube, relevante en entornos sanitarios, legales o industriales con redes aisladas.
- Evaluación y reproducción de investigación: los bundles `sm8850_npu_a16w8_v3d_b_experimental` y los scripts de benchmark sobre las 768 turnos de `hexavoice-dev-v1` sirven para reproducir resultados con COMET-22 y chrF++ en hardware real.
- Integración en apps Android con LiteRT-LM: al usar el formato `.litertlm` y la librería `litert-lm`, se integra en el ecosistema Google AI Edge sin conversión adicional de pesos.

## Benchmarks y rendimiento

Resultados medidos de extremo a extremo en Snapdragon 8 Elite Gen 5 (SM8850, Android 16, Wi-Fi desactivado, QNN 2.50 / HTP v81) sobre los 768 turnos de `hexavoice-dev-v1` (VI/EN/ZH/KO, 6 direcciones), evaluados con `Unbabel/wmt22-comet-da` y `number_acc` canónico sobre 212 números:

| Bundle | Backend | Tamano | COMET-22 (768) | chrF++ (768) | number_acc (n=212) | TTFT p50 | MT p50 / p95 | Decode p50 | PSS / Peak RSS | Gate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `cpu_int8_p32_64_128` (v1 262K prod) | CPU INT8 | 1.047,2 MB | 85,18 | 39,92 | 87,26% (185/212) | 241,6 ms | 859 / ~1.480 ms | 47,7 tok/s | — / 3.077 MB | Baseline |
| `sm8850_npu_v3i_v128k_a16w8` | HTP v81 a16w8 | 1.033,5 MB | 85,24 (+0,05) | 40,12 (+0,20) | 87,74% (+0,47%) | 159,5 ms (-34%) | 652,3 / 1.119,7 ms (-24%) | 66,0 tok/s (+38,4%) | 1.980 / 2.319 MB (-758 MB) | PASS |
| `sm8850_npu_v3h_v128k_fp16` | HTP v81 FP16 puro | 1.700,1 MB | 85,29 (+0,11) | 40,15 (+0,23) | 88,21% (+0,94%, 0 pérdidas 6/6 dir.) | 163,3 ms (-32%) | 806,3 / 1.469,0 ms | 46,8 tok/s (+16,4% vs 262K FP16) | 2.515 / 2.779 MB (-298 MB) | PASS |
| `cpu_int8_v128k_p32_64_128` | CPU INT8 | 886,9 MB (-15,3%) | 87,92 (768 texto limpio) | 44,25 (768 texto limpio) | 6/6 exacto ±0,00 (screen103) | 144,3 ms (-40%) | 904,7 / 1.712,8 ms | 55,4 tok/s (+16,1%) | 1.976 / 2.119 MB | PASS |

Notas: el bundle CPU `v128k` se evaluó sobre texto limpio de 768 turnos, por lo que sus cifras de COMET y chrF++ no son directamente comparables con las del resto; la comparación de `number_acc` se realizó sobre el subconjunto `screen103`. El bundle `sm8850_npu_a16w8_v3d_b_experimental` (1.344,3 MB) se incluye como reproducción para el issue `litert-torch#1577` y no tiene fila de benchmark propia en la información disponible.

## Requisitos de hardware

- VRAM/RAM: los bundles ocupan entre 886,9 MB y 1.700,1 MB en disco; el Peak RSS medido varía entre 2.119 MB (CPU `v128k`) y 2.779 MB (NPU FP16 puro). El bundle NPU `a16w8` reduce el Peak RSS en 758 MB respecto al baseline CPU.
- GPU/NPU recomendadas: Snapdragon 8 Elite Gen 5 (SM8850, HTP v81, QNN 2.50) para los bundles NPU; Snapdragon 8 Gen 3 (SM8650) para ejecución CPU.
- No cabe en GPU de consumo tipo RTX 4090: el formato `.litertlm` está orientado a LiteRT-LM en Android/iOS y NPU Hexagon, no a CUDA. No se documenta despliegue en GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (librería `litert-lm`) en Android e iOS; los bundles NPU requieren el runtime QNN 2.50 y HTP v81. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en SM8850: TTFT p50 de 144,3 ms (CPU `v128k`) a 241,6 ms (CPU 262K); MT p50 de 652,3 ms (NPU a16w8) a 904,7 ms (CPU `v128k`); decodificación de 46,8 a 66,0 tok/s según bundle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiLMMT-46-1B Snapdragon LiteRT-LM (este) | 1B | 1.024 tokens (KV) | Traducción VI/EN/ZH/KO en dispositivo, bundles LiteRT-LM para CPU y NPU Hexagon | Gemma Terms of Use | Hugging Face (`qualcomm-ai-hub-community`) |
| `xiaomi-research/MiLMMT-46-1B-v1.0` | 1B | No disponible | Modelo base de traducción del que deriva este paquete | Gemma Terms of Use | Hugging Face |
| NLLB-200 destilado 600M | 600M | 512 tokens | Traducción multilingüe en servidor o dispositivo | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| M2M-100 418M | 418M | 512 tokens | Traducción multilingüe many-to-many | MIT | Hugging Face |

La comparativa se limita a modelos de traducción de tamaño similar; no se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- El contexto efectivo está limitado a 1.024 tokens de KV cache, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Los bundles NPU están compilados específicamente para SM8850 (HTP v81, QNN 2.50); no son portables a otras plataformas sin recompilación.
- El bundle `v128k` reduce el vocabulario a 131.072 tokens y solo cubre VI/EN/ZH/KO; para los 46 idiomas del bundle completo hay que usar `cpu_int8_p32_64_128`.
- Los bundles marcados como `experimental` (`v3i`, `v3h`, `v3d_b`) no tienen la misma garantía de estabilidad que el bundle CPU de producción.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar el fichero `NOTICE` del repositorio antes de desplegar en producción.
- No se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinación; el modelo es de traducción y no se ha validado para generación abierta de texto.
- El repositorio tiene 37 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- Las cifras de COMET del bundle CPU `v128k` se obtuvieron sobre texto limpio y no son directamente comparables con las del resto de bundles.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/milmmt-46-1b-snapdragon-litertlm
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v1.0
- Feature request LiteRT-Torch: https://github.com/google-ai-edge/litert-torch/issues/1577
- Pull request LiteRT-Torch: https://github.com/google-ai-edge/litert-torch/pull/1594
