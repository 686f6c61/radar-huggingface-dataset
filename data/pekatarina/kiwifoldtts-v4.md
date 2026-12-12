# Pekatarina/KiwifoldTTS-v4

## Resumen

KiwifoldTTS-v4 es un modelo de síntesis de voz (text-to-speech) no autorregresivo de 34,26 millones de parámetros desarrollado por Pekatarina, que genera audio a 24 kHz a partir de texto en inglés. Su planteamiento se aleja de los modelos TTS de gran escala basados en clonación zero-shot: en lugar de un modelo grande y genérico, ofrece un modelo compacto especializado en una única voz humana de estudio (Jenny), entrenado sobre el dataset real `reach-vb/jenny_tts_dataset` en lugar de destilación sintética.

La arquitectura combina un backbone de flow matching (rectified flow) con un vocoder Vocos de iSTFT, entrenado de extremo a extremo con un ODE diferenciable de 4 pasos y entrenamiento adversario mediante discriminadores multiperiodo y multi-resolución STFT. Esta combinación permite inferencia en muy pocos pasos y un rendimiento notable en hardware modesto: 43,3× tiempo real en GPU y 5,0× en CPU de 4 hilos.

Su rasgo más diferencial es el trabajo de cuantización extrema: además de FP32, FP16 e INT8, publica variantes INT4 (18,5 MB) y BitNet ternario de 1,58 bits (8,0 MB) con QAT autodestilado, que según el autor mantienen inteligibilidad (0,70 % y 0,92 % de WER respectivamente) frente al colapso de la cuantización post-entrenamiento ingenua. Es relevante para despliegues en dispositivos con recursos muy limitados y entornos de bajas latencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS no autorregresiva con flow matching (rectified flow) y vocoder Vocos iSTFT |
| Parámetros totales | 34.261.805 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32, FP16, INT8 (W8A16), INT4 (W4A16, g=64), BitNet 1,58-bit ternario |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch); variantes empaquetadas a nivel de bit en `quantized/` |

## Arquitectura y entrenamiento

El modelo es un sistema TTS no autorregresivo de 34,26 M de parámetros. El backbone emplea flow matching con rectified flow para predecir representaciones acústicas, que se transforman en audio mediante un vocoder Vocos basado en iSTFT. El entrenamiento se realiza de extremo a extremo con un ODE diferenciable de 4 pasos, lo que permite generar audio en pocos pasos de integración (la model card menciona configuraciones de 6 pasos Euler con cfg=1,5 y noise_temp=0,667 para las muestras).

Los datos de entrenamiento proceden de habla humana real de estudio a 24 kHz (`reach-vb/jenny_tts_dataset`), a diferencia de la versión anterior (v3.5), que usaba destilación sintética. El entrenamiento incorpora un esquema adversario con `MultiPeriodDiscriminator` y `MultiResSTFTDiscriminator`. La innovación técnica más destacada es el QAT autodestilado con STE (straight-through estimator) de 2.500 pasos para las variantes INT4 y 1,58-bit: según el autor, la cuantización post-entrenamiento ingenua a 1,58 bits colapsa (99,35 % WER, 1,352 UTMOS), mientras que el QAT restaura la inteligibilidad (0,92 % WER, 3,807 UTMOS). El 97,8 % de los pesos (33.501.184 / 34.261.805) se empaqueta a nivel de bit (2 nibbles/byte en INT4, 5 trits base-3 por byte en 1,58-bit), manteniendo en FP16 proyecciones acústicas sensibles (`mu_proj`, `flow_head.out_proj`, `duration_pred`), normas, embeddings y sesgos.

## Capacidades

- Síntesis de voz en inglés a partir de texto, a 24 kHz, con timbre humano de estudio (voz Jenny).
- Generación no autorregresiva en pocos pasos de ODE (4 pasos en entrenamiento; 6 pasos Euler en las muestras publicadas).
- Alta similitud de hablante respecto a la referencia humana: 0,966–0,970 de similitud coseno WavLM.
- Manejo de texto conversacional, expresivo, con números y términos técnicos, y formato largo (según las categorías de las muestras).
- Despliegue en cuantizaciones extremas (INT4, 1,58-bit) con carga directa desde safetensors empaquetados.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistentes de voz en tiempo real en hardware de consumo: con 43,3× tiempo real en GPU y 5,0× en CPU de 4 hilos, el modelo puede alimentar agentes conversacionales locales sin GPU dedicada, manteniendo latencias p50 en torno a 100 ms en GPU.
- Sistemas de anuncios y notificaciones pregrabadas: la variante INT4 de 18,5 MB permite incluir el modelo dentro de aplicaciones móviles o firmware para generar mensajes dinámicos (pedidos, recordatorios) sin conexión.
- Audiolibros y contenido de formato largo: las muestras de categoría long-form y la similitud de timbre constante permiten narrar textos extensos con una voz coherente.
- Locución para vídeos y pódcasts: la voz de estudio Jenny con 0,97 de similitud WavLM sirve para producir locuciones de calidad sin grabación humana.
- Dispositivos embebidos y edge computing: la variante BitNet de 8,0 MB cabe en microcontroladores con memoria limitada y mantiene un WER declarado del 0,92 %.
- Pruebas A/B y prototipado de interfaces de voz: el reducido tamaño del repo (0,3 GB) y la licencia Apache 2.0 facilitan la integración en pipelines de desarrollo y CI.
- Accesibilidad: lectura de texto en voz alta para usuarios con discapacidad visual en aplicaciones de escritorio, con la variante INT8 de 33,5 MB como compromiso entre calidad y tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `PROD_SUITE_20` (5 categorías, en-US, Jenny 24 kHz), en NVIDIA L4 y CPU de 4 hilos:

| Variante | Disco (MB) | UTMOS | WER (%) | CER (%) | Sim. Jenny | GPU xRT | GPU p50 (ms) | CPU-4T xRT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FP32 | 130,7 | 3,669 | 1,91 | 0,88 | 0,9641 | 48,0× | 100,0 | — |
| FP16 (por defecto) | 65,4 | 3,657 | 1,91 | 0,81 | 0,9661 | 43,3× | 108,5 | 5,00× |
| INT8 PTQ | 33,54 | 3,708 | 1,61 | 0,60 | 0,9635 | 46,9× | 101,1 | 5,31× |
| INT4 g64 PTQ (backbone) | 18,46 | 3,613 | 2,18 | 0,86 | 0,9639 | 47,7× | 98,0 | — |
| INT4 g64 PTQ (todas las capas) | 17,63 | 3,641 | 0,88 | 0,55 | 0,9616 | 48,8× | 100,8 | — |
| INT4 g64 QAT | 18,46 | 3,884 | 0,70 | 0,42 | 0,9698 | 47,6× | 99,3 | 5,29× |

Comparación de similitud de hablante frente a modelos de clonación zero-shot, según el autor: F5-TTS (335 M) 0,9643; Qwen3-TTS-0.6B-Base 0,9696; Qwen3-TTS-1.7B-Base 0,9720; KiwifoldTTS-v4 0,966–0,970.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo FP16 ocupa 65,4 MB de pesos y las variantes INT4 y 1,58-bit, 18,5 MB y 8,0 MB respectivamente, por lo que la VRAM dominante es la de activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con soporte PyTorch; los benchmarks se realizaron en NVIDIA L4. Cabe en RTX 4090, RTX 3060 y GPUs de gama baja.
- Cabe en GPU de consumo: sí, en todas las gamas actuales; también en CPU de 4 hilos con 5,0–5,3× tiempo real.
- Opciones de despliegue: PyTorch nativo con `KiwifoldTTS.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son motores orientados a LLM, no a este tipo de TTS).
- Latencia y throughput: 43,3× tiempo real en GPU (p50 de 108,5 ms en FP16) y 5,0× en CPU de 4 hilos; la variante INT4 QAT alcanza 47,6× en GPU y 5,29× en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Similitud Jenny | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KiwifoldTTS-v4 | 34,26 M | TTS especializado, flow matching + Vocos | 0,966–0,970 | Apache 2.0 | Hugging Face |
| F5-TTS | 335 M | TTS zero-shot por clonación | 0,9643 | no disponible en la información | Hugging Face |
| Qwen3-TTS-0.6B-Base | 600 M | TTS zero-shot | 0,9696 | no disponible en la información | Hugging Face |
| Qwen3-TTS-1.7B-Base | 1.700 M | TTS zero-shot | 0,9720 | no disponible en la información | Hugging Face |

Según el autor, KiwifoldTTS-v4 iguala en similitud de voz a modelos entre 10 y 50 veces más grandes, con una velocidad entre 5,7 y 120 veces superior en GPU. La comparación es específica para la voz Jenny; no se aportan datos de calidad en voces arbitrarias.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Está especializado en una única voz (Jenny); no es un modelo de clonación zero-shot ni de voces múltiples.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); el conjunto `PROD_SUITE_20` es un benchmark propio y no comparable directamente con otros estándares.
- Riesgo de alucinación o artefactos en texto fuera de dominio (nombres propios, siglas, idiomas distintos del inglés), no cuantificado en la información disponible.
- La cuantización a 1,58-bit sin QAT colapsa según el autor (99,35 % WER); debe usarse la variante QAT publicada, no una PTQ casera.
- No se documentan sesgos de género, acento o prosodia más allá de la voz de referencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del dataset de origen (`reach-vb/jenny_tts_dataset`) para usos de la voz.
- No se documentan mecanismos de control de prosodia, emoción o velocidad más allá de los parámetros de muestreo (cfg, noise_temp, pasos de ODE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pekatarina/KiwifoldTTS-v4
- Versión anterior (v3.5): https://huggingface.co/Pekatarina/KiwifoldTTS
- Dataset de voz: https://huggingface.co/datasets/reach-vb/jenny_tts_dataset
- Muestras de audio: https://huggingface.co/Pekatarina/KiwifoldTTS-v4/tree/main/samples
- Pesos cuantizados: https://huggingface.co/Pekatarina/KiwifoldTTS-v4/tree/main/quantized
