# WariHima/WavMemBERT-10m-ja-phone-ctc

## Resumen

WavMemBERT-10m-ja-phone-ctc es un modelo de reconocimiento automático del habla (ASR) en japonés, orientado a transcripción a nivel de fonemas (phone-level CTC), desarrollado por el usuario WariHima y publicado en Hugging Face bajo licencia Apache-2.0. Con un tamaño aproximado de 10 millones de parámetros y un repositorio de 0,1 GB, el modelo se posiciona como una alternativa extremadamente ligera para tareas de reconocimiento fonético en japonés, apta para entornos con recursos muy limitados.

La arquitectura, denominada "Chimera" en la documentación del autor, combina componentes de memoria y atención lineal: bloques con conexiones hiper-residuales restringidas por variedad (mHC), atención lineal basada en el kernel `chunk_cyfa` de flash-linear-attention (CyFA), memoria de estado tipo delta-rule (MemT), y un bloque de feed-forward con dos ramas (FFN-C y FFN-M) inspirado en FlashMHF y MemoryLLM. El preprocesado de audio emplea el códec FSQ congelado `l3ac` a 1 kbps o 1,5 kbps.

Su relevancia radica en la combinación de un tamaño muy reducido (10M parámetros), soporte de procesamiento en streaming por bloques con TBPTT (truncated backpropagation through time), y un enfoque de arquitectura híbrida que integra memoria explícita, lo que lo hace interesante para investigación en modelos de audio eficientes y para despliegues en dispositivos con pocos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida "Chimera": mHC + atención lineal CyFA + memoria MemT + FFN-C/FFN-M |
| Parámetros totales | ~10 millones (según nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | japonés (según nombre del modelo: `ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida denominada "Chimera" por el autor, que integra varios componentes de investigación reciente. Cada capa combina: conexiones hiper-residuales restringidas por variedad (mHC, arXiv:2512.24880) con routers en FP32, normalización Sinkhorn para la mezcla de flujos e inicialización que preserva la función; atención lineal mediante el kernel `chunk_cyfa` de flash-linear-attention (CyFA); memoria de estado basada en delta-rule (MemT); y un bloque feed-forward con dos ramas, FFN-C y FFN-M, donde FFN-M combina memoria multi-cabeza de feed-forward con entrenamiento sin contexto sobre embeddings de tokens en bruto (normalización por bloque y activaciones squared-ReLU), siguiendo FlashMHF (arXiv:2512.06989) y MemoryLLM (arXiv:2602.00398).

El diseño del encoder sigue el layout ligero de ModernBERT (RMSNorm, lineales sin sesgo, procesamiento bidireccional por bloques). Para el audio, se utiliza el códec FSQ congelado `l3ac` a 1 kbps o 1,5 kbps como preprocesado. El modelo soporta procesamiento en streaming por bloques y entrenamiento con TBPTT (truncated backpropagation through time), según se muestra en las figuras de la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en japonés a nivel de fonemas (phone-level CTC).
- Salida CTC (Connectionist Temporal Classification) para alineamiento secuencial.
- Procesamiento en streaming por bloques con TBPTT.
- Arquitectura con memoria explícita (MemT) para modelado de dependencias de largo alcance.
- Atención lineal (CyFA) para eficiencia computacional en secuencias largas.
- No se ha documentado soporte de tool calling, agentes, visión, audio generativo ni capacidades multilingües más allá del japonés.

## Casos de uso

- Transcripción fonética en japonés en dispositivos embebidos: con ~10M parámetros y 0,1 GB de pesos, el modelo puede desplegarse en microcontroladores o dispositivos de borde para reconocimiento de comandos o transcripción básica sin necesidad de GPU.
- Investigación en arquitecturas híbridas de audio: sirve como banco de pruebas para evaluar componentes como mHC, CyFA, MemT y FFN-M en tareas de ASR con presupuesto de parámetros muy reducido.
- Reconocimiento de comandos de voz en japonés: la salida a nivel de fonemas permite mapear secuencias fonéticas a comandos concretos en aplicaciones de domótica o asistentes locales.
- Procesamiento de audio en streaming: el soporte de chunked streaming con TBPTT lo hace adecuado para aplicaciones de transcripción en tiempo real con latencia baja.
- Extracción de características fonéticas para pipelines posteriores: la salida CTC a nivel de fonema puede alimentar sistemas de verificación de hablante, detección de palabras clave o análisis prosódico.
- Educación e investigación en ASR de bajo recurso: al ser un modelo pequeño con licencia Apache-2.0, es útil para experimentos académicos y para fine-tuning en dominios específicos del japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (10M parámetros ≈ 40 MB de pesos), y aún menor con cuantización.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en consumer GPU y en dispositivos de borde (Raspberry Pi, microcontroladores con suficiente RAM).
- Opciones de despliegue: inferencia directa con `transformers` y `flash-linear-attention` (según requisitos del autor: `pip install flash-linear-attention transformers`). No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WavMemBERT-10m-ja-phone-ctc | ~10M | no disponible | ASR fonético japonés (CTC) | Apache-2.0 | Hugging Face |
| Whisper tiny | 39M | 30 s (audio) | ASR multilingüe | MIT | Hugging Face / OpenAI |
| Wav2Vec2 base (japonés) | ~95M | no disponible | ASR japonés | Apache-2.0 (según checkpoint) | Hugging Face |

WavMemBERT-10m-ja-phone-ctc es aproximadamente 4 veces más pequeño que Whisper tiny y unas 10 veces más pequeño que Wav2Vec2 base, lo que lo sitúa en una categoría de ultra-baja capacidad. No se dispone de datos de rendimiento comparativo para establecer diferencias de precisión.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente al japonés; no se ha documentado soporte multilingüe.
- La salida es a nivel de fonemas (phone-level CTC), no de texto; se requiere un paso posterior de mapeo a caracteres o palabras.
- No se han publicado benchmarks ni métricas de precisión (WER/CER), por lo que su rendimiento real es desconocido.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Requiere la dependencia `flash-linear-attention`, que puede no estar disponible en todos los entornos.
- La arquitectura es experimental y basada en componentes de investigación reciente; la estabilidad en producción no está demostrada.
- Licencia Apache-2.0 permite uso comercial, pero al no haber documentación sobre el dataset de entrenamiento, no se puede garantizar el cumplimiento de derechos sobre los datos de origen.
- Riesgo de alucinación y errores de transcripción inherente a modelos de ASR pequeños; no se han documentado sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/WariHima/WavMemBERT-10m-ja-phone-ctc
- mHC: Manifold-Constrained Hyper-Connections: https://arxiv.org/abs/2512.24880
- Flash Multi-Head Feed-Forward Network (FlashMHF): https://arxiv.org/abs/2512.06989
- MemoryLLM: Plug-n-Play Interpretable Feed-Forward Memory for Transformers: https://arxiv.org/abs/2602.00398
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
