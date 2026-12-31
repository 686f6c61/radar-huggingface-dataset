# yieldspace/chibi-tts-kiri

## Resumen

`chibi-tts-kiri` es una compilación comprimida del modelo japonés de text-to-speech `simulacra-inc/chibi-tts` (4,53 M de parámetros, salida de audio a 24 kHz con las voces `yamato` y `mio`), publicada por el usuario yieldspace. El artefacto principal ocupa 0,967 MB en formato checkpoint KIRI (1,60 MB como bundle Multi-Function Graph IR v2), lo que supone una reducción de 18,8 veces respecto al baseline FP32 (18,14 MB) y un 69 % menos que el `int4.gguf` oficial de 3,10 MB.

El modelo está diseñado para ejecución sin asignaciones dinámicas (zero-allocation) en navegadores mediante Core WebGPU o WASM32+SIMD128, y en entornos nativos con C/C++20, Rust o Python (runtime NumPy puro). La compresión se consigue con cuantización de red E8 pura (1,0 y 1,5 bits por peso, alineación completa a 64) sin sobrecarga de LRQ, acompañada de un ajuste de escalas, normas y cabezas durante 800 pasos sobre 1.071 enunciados disjuntos.

Su relevancia actual radica en que permite síntesis de voz japonesa de calidad utilizable en menos de 1 MB de pesos, un régimen que habilita TTS en cliente (navegador, dispositivos embebidos) sin servidor ni GPU dedicada, manteniendo una tasa de error de caracteres (CER) de 5,10 % frente al 4,96 % del modelo en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con encoder de texto, decoder de prosodia, pila acústica con atención y FFN, y vocoder (detalle exacto de capas no disponible) |
| Parametros totales | 4,53 M en el modelo base; 912.064 parámetros de pesos completos declarados en los metadatos del Hub para este repo |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización de red E8 (`e8_1p5` a 1,5 bpw en `prosody_stack.*` y `acoustic_stack.*.attention.*`; `e8_1p0` a 1,0 bpw en `acoustic_stack.*.ffn` y `encoder.*`), `scale_quant="uint8_row"` con `group_size=64` y sign-FWHT automático, `w4` en `duration.conv1/conv2`, `int8` en `tokens`, FP16 en cabezas pequeñas (`vocoder.*`, `prosody_head`, `prosody_projection`, `frame_position`, `duration.out`); etiquetado como 8-bit a nivel de bundle |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (bundle `kiri-runtime` v2 de 1,60 MB y checkpoint KIRI PyTorch de 0,967 MB), más `kiri_graph.json` (Graph IR v2) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `simulacra-inc/chibi-tts`: un pipeline de síntesis que incluye un encoder de texto, un decoder de prosodia, una pila acústica con bloques de atención y FFN y un vocoder que produce audio a 24 kHz con las voces `yamato` y `mio`. Sobre este grafo, `chibi-tts-kiri` aplica una cuantización de red E8 pura con asignación de precisión por módulo (1,5 bpw en prosodia y atención acústica; 1,0 bpw en FFN y encoder), escalas cuantizadas en `uint8_row` por grupos de 64 y FWHT de signo automático. El grafo de ejecución se describe en `kiri_graph.json` como Multi-Function Graph IR v2, con funciones `text_encoder`, `prosody_decoder` y `acoustic_stack` y backend preferente `webgpu`.

Tras la cuantización, el autor aplica un pulido con códigos congelados (*teacher-forced*) de 800 pasos sobre 1.071 enunciados estrictamente disjuntos, con ponderación cepstral por `SourceFilter` (lifter weighting) sobre escalas, normas y cabezas, manteniendo el 100 % de los códigos enteros congelados. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni el uso de RLHF o DPO. El bundle declara paridad numérica verificada con `max_diff <= 4,8e-6` en las cabezas de prosodia, acústica y vocoder.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a 24 kHz.
- Dos voces incorporadas: `yamato` y `mio`, seleccionables mediante `voice_id`.
- Control de prosodia: el pipeline recibe `tokens` y `stress` además del identificador de voz, y el módulo de duración estima la duración de los fonemas (el benchmark reporta un error medio absoluto de duración de 4,50 ms en la versión cuantizada).
- Ejecución en navegador mediante WebGPU y WASM32+SIMD128, y en nativo mediante C/C++20, Rust o Python (runtime `kiri-runtime`, incluida una ruta solo con NumPy).
- Ejecución sin asignaciones dinámicas (zero-allocation), adecuada para entornos con memoria restringida.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni multilingüismo más allá del japonés.

## Casos de uso

- TTS en cliente web sin servidor: cargar `kiri_graph.json` y `model.safetensors` (1,60 MB) con `KiriBundleSession` y el backend `auto` para sintetizar japonés en el navegador vía WebGPU o WASM, evitando latencia de red y costes de inferencia en la nube.
- Aplicaciones offline de aprendizaje de japonés: integración del bundle en una PWA o app de escritorio para pronunciar vocabulario y frases con las voces `yamato` y `mio`, con un peso total inferior a 2 MB en el paquete de instalación.
- Dispositivos embebidos y sistemas con memoria limitada: el checkpoint PyTorch de 0,967 MB cabe en microcontroladores de gama alta o SoCs con menos de 1 MB de almacenamiento reservado a modelos, permitiendo avisos de voz localizados sin conectividad.
- Accesibilidad y lectores de pantalla: síntesis de avisos y notificaciones en japonés en aplicaciones de escritorio mediante `kiri-runtime` en Rust o C++20, con probabilidad de ejecución en CPU al no requerir GPU dedicada.
- Prototipado de pipelines TTS en Python: la ruta solo NumPy (`BundleSession.load`) permite validar el modelo sin instalar PyTorch, útil en entornos CI o de experimentación ligera.
- Evaluación de técnicas de cuantización extrema: el repositorio sirve como referencia reproducible de cuantización E8 con pulido de códigos congelados y métricas asociadas (CER, MCD, RMSE de F0, MAE de duración), útil para investigación en compresión de modelos de voz.

## Benchmarks y rendimiento

Los datos proceden de 48 enunciados reservados evaluados con un roundtrip FP32 de `chibi-asr`.

| Variante | Tamano fisico | vs FP32 | vs `int4.gguf` oficial (3,10 MB) | CER RT (vs GT) | MCD (dB) | RMSE F0 (cents) | MAE duracion |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline FP32 | 18,14 MB | 1,0x | — | 4,96 % | 0,00 | 0,0 | 0,00 ms |
| Baseline FP16 | 9,07 MB | 2,0x | — | 4,88 % | 0,58 | 10,9 | 0,05 ms |
| `chibi-tts-kiri` | 0,967 MB (checkpoint) / 1,60 MB (bundle) | 18,8x | -69 % | 5,10 % (+0,14 pt) | 2,09 | 218,7 | 4,50 ms |

La métrica de prosodia (RMSE de F0 de 218,7 cents) empeora notablemente respecto al baseline (10,9 cents en FP16), mientras que la inteligibilidad (CER de 5,10 % frente a 4,96 %) y la duración (4,50 ms de MAE) se mantienen cerca del modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por los tamaños declarados, el modelo completo en FP16 ocuparía unos 9,07 MB de pesos y el bundle comprimido 1,60 MB, por lo que la memoria requerida es de pocos megabytes a decenas de megabytes incluyendo buffers de activación.
- GPU recomendadas: no se indica ninguna; el backend declarado es WebGPU (navegador) con preferencia `webgpu` en el grafo, y el runtime también soporta ejecución nativa en CPU.
- GPU de consumo: cabe previsiblemente en cualquier GPU con soporte de WebGPU (integradas modernas incluidas); no se especifica compatibilidad con modelos concretos.
- Opciones de despliegue: `kiri-runtime` en navegador (WebGPU/WASM32+SIMD128) y en nativo (C/C++20, Rust, Python); ruta Python solo con NumPy (`BundleSession`); ruta PyTorch con `kiri.runtime.load` sobre `checkpoint/`. No se menciona integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles; el benchmark solo reporta el error medio absoluto de duración (4,50 ms), no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER RT) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `chibi-tts-kiri` (este) | 4,53 M (base); 0,967 MB checkpoint | No disponible | 5,10 % | Apache-2.0 | Hugging Face y `kiri-runtime` (WebGPU/WASM/nativo) |
| `simulacra-inc/chibi-tts` FP32 | 4,53 M | No disponible | 4,96 % | Apache-2.0 (heredada) | Hugging Face |
| `simulacra-inc/chibi-tts` FP16 | 4,53 M | No disponible | 4,88 % | Apache-2.0 | Hugging Face |
| `chibi-tts` `int4.gguf` oficial | 4,53 M | No disponible | No disponible | Apache-2.0 | GGUF (3,10 MB) |

No se dispone en la información proporcionada de otros modelos TTS en japonés comparables por tamaño y licencia.

## Limitaciones y advertencias

- El RMSE de F0 sube a 218,7 cents (frente a 10,9 en FP16), de modo que la entonación puede degradarse de forma perceptible aunque la inteligibilidad se conserve.
- Solo soporta japonés; no hay evidencia de comportamiento multilingüe.
- Riesgo de alucinación acústica y artefactos propios de la cuantización extrema (1,0 y 1,5 bpw): el MCD sube de 0,00 dB (FP32) a 2,09 dB.
- La cuantización se realizó por módulo y requiere `kiri-runtime` o el cargador `kiri.runtime`; no se garantiza compatibilidad directa con `transformers`, `llama.cpp` u otros runtimes estándar.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial con las obligaciones típicas de notificación y atribución, incluida la derivación de `simulacra-inc/chibi-tts`.
- Los metadatos del Hub difieren de la model card en el recuento de parámetros (912.064 pesos completos frente a 4,53 M del base); conviene verificar qué artefacto corresponde a cada cifra antes de integrarlo.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de creación (2026-12-31), por lo que carece de validación comunitaria.
- No hay datos sobre sesgos accentuales o de hablantes, ni sobre robustez ante texto japonés fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yieldspace/chibi-tts-kiri
- Modelo base: https://huggingface.co/simulacra-inc/chibi-tts
- Runtime `kiri-runtime`: https://github.com/yieldspace/kiri-runtime
