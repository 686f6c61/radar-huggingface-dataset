# OpenExplorer/Fun-CosyVoice3-0.5B

## Resumen

OpenExplorer/Fun-CosyVoice3-0.5B es un paquete de despliegue optimizado del modelo de texto-a-voz Fun-CosyVoice3-0.5B-2512 de FunAudioLLM, compilado específicamente para el SoC Horizon Matrix6P (J6P / nash-p) de Horizon Robotics. El paquete contiene el backbone Speech LM de 24 capas basado en Qwen2-0.5B (hidden=896, intermediate=4864, GQA 14Q/2KV, head_dim=64, vocabulario de voz de 6761 tokens), junto con las cabeceras de prefill y decode y los embeddings auxiliares necesarios para la inferencia.

La relevancia de este lanzamiento radica en que demuestra la ejecución nativa del modelo completo en la BPU cuádruple del Matrix6P a 1,5 GHz, con 0 operadores en CPU, mediante compilación con hbdk4 4.16.1 (prepacked merge_layer) y un motor fusionado que invoca directamente libhbrt4.so y libbpu.so. Se ofrecen tres modos verificados: W4A8 de alto rendimiento (superbloque 3×8L, 274,89 TPS), W4A8 con verificación especulativa/batch-4 (4×6L, hasta 1.037,7 tok/s) y W8A8 de alta precisión (24×1L, 214,14 TPS, cosine de logits 0,9846 frente a FP32).

El alcance del paquete se limita al backbone Speech LM: no incluye el vocoder Flow/HiFT ni el servidor HTTP, por lo que su uso en producción requiere completar la tubería con esos componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Qwen2-0.5B (24 capas, 14Q/2KV GQA, head_dim=64) como Speech LM; empaquetado para BPU Horizon Matrix6P |
| Parametros totales | 0,5B (modelo base Fun-CosyVoice3-0.5B-2512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | kv_len configurado a 1024 en los benchmarks |
| Tipos de cuantizacion | W4A8 (3×8L y 4×6L, int8-KV), W8A8 (24×1L); pesos prepacked para BPU |
| Idiomas soportados | zh, en, ja, ko, de, es, fr, it, ru |
| Licencia | openexplorer-llm (licencia "other" según metadatos de Hugging Face) |
| Formato de pesos | Prepacked BPU DDR (181,73 MB en W4A8 3×8L; 352,35 MB en W8A8 24×1L); HBM de instrucciones de 0,61 a 6,22 MiB |

## Arquitectura y entrenamiento

El modelo es un Speech LM de 24 capas con backbone Qwen2-0.5B, dimensiones ocultas de 896, dimensión intermedia de 4864, atención GQA con 14 cabezas de consulta y 2 de clave/valor, y head_dim de 64. El vocabulario de voz tiene 6761 tokens. El paquete incluye las etapas de Prefill, Decode, RMSNorm final, SpeechHead y los embeddings y tokenizador auxiliares. No se incluye el vocoder Flow/HiFT.

La compilación se realizó con hbdk4 4.16.1 usando prepacked merge_layer para compartir instrucciones entre capas y un motor de pipeline único que invoca libhbrt4.so y libbpu.so directamente, con 0 operadores de respaldo en CPU. Se despliegan tres configuraciones: superbloque 3×8L en W4A8 para máxima velocidad en flujo único, superbloque 4×6L en W4A8 para verificación especulativa o batch-4, y 24×1L en W8A8 para precisión cercana a FP32 (cosine de logits 0,9846). Los pesos reales de las 24 capas residen en la DDR de la BPU.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición de datos ni si se aplicaron técnicas de RLHF o DPO para el modelo original.

## Capacidades

- Generación de voz (text-to-speech) en nueve idiomas: chino, inglés, japonés, coreano, alemán, español, francés, italiano y ruso.
- Inferencia de Speech LM: prefill y decode autorregresivo con vocabulario de voz de 6761 tokens.
- Ejecución nativa en BPU Horizon Matrix6P con cuatro núcleos a 1,5 GHz, sin operadores en CPU.
- Modo W4A8 de alto rendimiento para latencia mínima en flujo único (274,89 TPS end-to-end).
- Modo W4A8 con verificación especulativa o batch-4 para hasta 1.037,7 tok/s en pico.
- Modo W8A8 de alta precisión con cosine de logits de 0,9846 frente a FP32.
- Soporte de contexto variable hasta kv_len=1024 con degradación controlada (250,79 TPS en posición 900 frente a 274,89 TPS en posición 33).
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento explícito.
- La salida es de tokens de voz; la síntesis de audio requiere añadir el vocoder Flow/HiFT no incluido en el paquete.

## Casos de uso

- Asistentes de voz embebidos en vehículo: el modelo puede ejecutarse íntegramente en la BPU del Horizon Matrix6P con 0 operadores en CPU, lo que permite integrar TTS en sistemas de infoentretenimiento con latencia de 3,64 ms por token y real-time factor de 0,091 en la etapa LLM.
- Síntesis de voz multilingüe en dispositivos edge: con soporte para nueve idiomas y un Speech LM de 0,5B en W4A8 (181,73 MB de pesos), es adecuado para dispositivos con memoria limitada que necesitan alternar entre chino, inglés, español u otros idiomas sin cambiar de modelo.
- Sistemas de navegación con indicaciones habladas: el modo W4A8 de alto rendimiento (274,89 TPS) permite generar indicaciones cortas con muy baja latencia, incluso con ventanas de contexto de hasta 1024 posiciones para mantener coherencia en frases largas.
- Generación de voz en batch para servicios de accesibilidad: el modo de verificación especulativa o batch-4 alcanza 1.037,7 tok/s en pico, útil para pregenerar audios de interfaz o menús en sistemas empotrados con hardware de bajo consumo.
- Locución de avisos en sistemas industriales o de logística: el paquete incluye scripts de despliegue (bench.sh, run.sh) y motores precompilados para aarch64, lo que simplifica la integración en equipos con Horizon Matrix6P ya desplegados.
- Evaluación de la cuantización W8A8 para aplicaciones sensibles a la calidad de voz: con cosine de logits de 0,9846 frente a FP32 y 214,14 TPS, sirve para comparar el impacto de la cuantización en la prosodia antes de fijar la configuración de producción.
- Investigación sobre decodificación especulativa en acceleradores no convencionales: las tres configuraciones (3×8L, 4×6L, 24×1L) permiten estudiar el compromiso entre precisión, latencia y throughput en BPUs de bajo consumo.

## Benchmarks y rendimiento

Condiciones de medida: Horizon Matrix6P (J6P nash-p, 4 núcleos BPU a 1,5 GHz, 18 núcleos Cortex-A78AE a 2,1 GHz, BPULib 2.2.11, kv_len=1024, pesos de las 24 capas residentes en DDR de la BPU).

| Modo | Precision | Logit Cosine vs FP32 | HBM | Prefill (S=256, 4C) | BPU puro 24L+Head | Decode E2E |
|---|---|---:|---:|---:|---:|---:|
| 3×8L Superblock + BPU Head | W4A8 | 0,9060 (Top-1 100%) | 4,17 + 6,22 MiB | 7,92 ms (32.320 tok/s) | 3,56 ms (280,8 TPS) | 274,89 TPS (3,64 ms/tok) |
| S=4 Verify (4×6L) | W4A8 | 0,9060 (Top-1 100%) | 3,68 MiB | 7,92 ms (32.320 tok/s) | 3,85 ms / 4 tok | 1.037,7 tok/s pico |
| 24×1L Fused + BPU Head | W8A8 | 0,9846 (Top-1 100%) | 0,61 + 6,22 MiB | 7,92 ms (32.320 tok/s) | 4,59 ms (217,9 TPS) | 214,14 TPS (4,67 ms/tok) |
| 4×6L BPU + 16×A78AE NEON FP16 Head | W4A8+FP16 | 0,9060 | 3,16 MiB | 7,92 ms | 3,60 ms (24L) | 244,08 TPS (Head 0,30 ms) |
| Mali-G78AE OpenCL FP16 Head (4CU) | FP16 | — | — | — | — | Head 1,11 ms (E2E 1,26 ms) |

Escalado con la longitud de contexto (W4A8 3×8L, kv_len=1024, 12 hilos, KV sin caché):

| Posicion | Prep (ms) | BPU puro 24L+Head (ms) | KV Shift (ms) | Argmax (ms) | E2E (ms/tok) | E2E TPS |
|---:|---:|---:|---:|---:|---:|---:|
| 33 | 0,004 | 3,561 | 0,064 | 0,009 | 3,638 | 274,89 |
| 256 | 0,005 | 3,654 | 0,168 | 0,011 | 3,837 | 260,59 |
| 512 | 0,004 | 3,584 | 0,240 | 0,009 | 3,837 | 260,61 |
| 900 | 0,004 | 3,585 | 0,388 | 0,010 | 3,987 | 250,79 |

RTF equivalente solo del LLM (a 25 Hz de tokens de voz): 0,091 en W4A8 y 0,117 en W8A8. Huella de memoria: 181,73 MB en DDR (W4A8 3×8L) y 352,35 MB (W8A8 24×1L); SRAM L2M en chip de 4 × 3 MiB.

No se publican benchmarks de calidad de voz (MOS, WER) en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: placa de desarrollo Horizon Matrix6P (J6P / nash-p) con 4 núcleos BPU a 1,5 GHz y 18 núcleos Cortex-A78AE a 2,1 GHz.
- Software del sistema: /usr/hobot/lib/libbpu.so (BPULib 2.2.11 probada); se incluyen libhbrt4.so y libhbtl.so compatibles con hbdk4 4.16.1, además de un motor precompilado para aarch64.
- Memoria: 181,73 MB de pesos en DDR de la BPU (W4A8 3×8L) o 352,35 MB (W8A8 24×1L); HBM de instrucciones de 0,61 a 6,22 MiB; SRAM L2M de 12 MiB (4 × 3 MiB).
- No requiere GPU: los cálculos se ejecutan en la BPU. Los modos de comparación con CPU A78AE o GPU Mali-G78AE dieron peores resultados (Head en CPU 0,30 ms frente a la fusión integral en BPU).
- No hay datos de despliegue en vLLM, llama.cpp, Ollama ni TGI; el paquete usa los scripts sh bench.sh y sh run.sh con el motor cosyvoice3_hbrt4_engine.
- Latencia y throughput: 3,64 ms/tok (274,89 TPS) en W4A8 3×8L; 4,67 ms/tok (214,14 TPS) en W8A8; 3,85 ms por 4 tokens en S=4 verify; prefill de 7,92 ms para S=256.
- Reproducción: sh bench.sh ejecuta las tres configuraciones; run.sh acepta argumentos como --gen-tokens 200 --threads 12 --ras --cpu-head --dump-logits.
- No se dispone de datos sobre requisitos en hardware distinto del Horizon Matrix6P.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mediciion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenExplorer/Fun-CosyVoice3-0.5B | 0,5B | kv_len=1024 | 274,89 TPS en Matrix6P (W4A8 3×8L) | openexplorer-llm | Hugging Face, paquete BPU |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 | 0,5B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| 4×6L BPU + 16×A78AE NEON FP16 Head (modo de comparación dentro del mismo paquete) | 0,5B | kv_len=1024 | 244,08 TPS | openexplorer-llm | Incluido en el paquete |
| Mali-G78AE OpenCL FP16 Head (modo de comparación dentro del mismo paquete) | 0,5B | kv_len=1024 | Head 1,11 ms (E2E 1,26 ms) | openexplorer-llm | Incluido en el paquete |

No se han proporcionado datos de otros modelos TTS de 0,5B para establecer una comparativa externa.

## Limitaciones y advertencias

- El paquete solo incluye el backbone Speech LM (Prefill, Decode, RMSNorm final, SpeechHead, embeddings y tokenizador); no contiene el vocoder Flow/HiFT ni un servidor HTTP, por lo que no genera audio de forma autónoma.
- La cuantización W4A8 reduce el cosine de logits a 0,9060 frente a FP32; la configuración W8A8 (cosine 0,9846) es la indicada si la calidad de la voz es prioritaria, a costa de un rendimiento menor (214,14 TPS frente a 274,89 TPS) y mayor huella de memoria.
- Requiere hardware Horizon Matrix6P (J6P nash-p) y la biblioteca libbpu.so del sistema; no es ejecutable directamente en GPU ni en servidores x86.
- La licencia openexplorer-llm ("other") debe revisarse antes de un uso comercial; no se detallan en la información disponible las condiciones concretas.
- El modelo base no documenta en esta información los datos de entrenamiento, por lo que no se puede evaluar el sesgo del conjunto original.
- No se han publicado métricas de calidad de síntesis (MOS, WER) en el paquete, solo métricas de latencia y fidelidad de logits.
- El rendimiento depende de kv_len=1024 y de mantener los pesos de las 24 capas en DDR de la BPU; el contexto máximo no está documentado más allá de ese valor.
- Los archivos descargados de Hugging Face pueden carecer de permisos de ejecución; los scripts incluidos gestionan chmod +x y LD_LIBRARY_PATH.

## Enlaces

- Hugging Face (paquete): https://huggingface.co/OpenExplorer/Fun-CosyVoice3-0.5B
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
