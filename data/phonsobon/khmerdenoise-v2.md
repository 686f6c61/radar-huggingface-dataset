# phonsobon/KhmerDenoise-v2

## Resumen

KhmerDenoise-v2 es un modelo de mejora de voz (speech enhancement) y eliminación de ruido de fondo empaquetado en formato ONNX por el usuario phonsobon. No se trata de un modelo entrenado desde cero: los pesos corresponden al modelo de mejora de voz NemotronLabs RE-USE de NVIDIA, basado en arquitectura SEMamba con 30 bloques Mamba, convertidos de PyTorch a ONNX sin modificaciones ni ajuste fino. A pesar del nombre, no ha sido entrenado ni adaptado al jemer; funciona con cualquier idioma.

El modelo opera sobre representaciones STFT (magnitud logarítmica y fase) y devuelve magnitud y fase limpias, con dimensiones frecuencial y temporal dinámicas. Su principal valor práctico es que se ejecuta en CPU con ONNX Runtime sin dependencias de PyTorch, con un peso de solo 39 MB en float32, lo que facilita el despliegue en entornos con recursos limitados.

Es relevante para desarrolladores que necesitan un pipeline de limpieza de audio offline, ligero y portable, aunque no es apto para streaming ni para aplicaciones en tiempo real sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEMamba (30 bloques Mamba) sobre STFT, exportado a ONNX |
| Parametros totales | no disponible (peso ONNX de 39 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa en fragmentos de 5 s con 50% de solapamiento) |
| Tipos de cuantizacion | float32 (único formato publicado) |
| Idiomas soportados | independiente del idioma (no entrenado específicamente en jemer) |
| Licencia | OpenMDW License 1.1 (titular: NVIDIA Corporation & Affiliates) |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es SEMamba, una red de mejora de voz construida con 30 bloques Mamba (modelos de espacio de estados) que procesa la magnitud logarítmica `log(1 + |STFT|)` y la fase del STFT como entradas de forma `[1, F, T]`, devolviendo `mag_out` y `pha_out` con la misma forma. Las dimensiones F y T son dinámicas en el grafo ONNX. El script auxiliar `khmerdenoise_v2.py` se encarga del STFT, la ejecución del modelo, la STFT inversa y el troceado de audio largo en fragmentos de 5 s con 50% de solapamiento, unidos mediante ventana de Hann. Los ajustes de STFT (n_fft 320, hop 40 a 8 kHz) se escalan al sample rate de entrada, por lo que admite cualquier frecuencia de muestreo.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o horas de audio, ni sobre si se aplicó RLHF, DPO u otras técnicas de ajuste. El repositorio únicamente indica que los pesos de NVIDIA se convirtieron a ONNX sin cambios y que no hubo entrenamiento ni fine-tuning sobre jemer.

## Capacidades

- Eliminación de ruido de fondo en voz (denoising / speech enhancement) sobre audio mono.
- Funciona con cualquier idioma, sin dependencia del jemer pese al nombre del repositorio.
- Acepta cualquier frecuencia de muestreo (probado en 8, 16, 22,05 y 48 kHz).
- Procesamiento offline de archivos completos con troceado automático de audio largo.
- Ejecución en CPU mediante ONNX Runtime, sin PyTorch.
- Autotest incluido que verifica la conservación de longitud y una reducción de ruido blanco superior a 10 dB.
- No soporta tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Limpieza de grabaciones de voz para transcripción: preprocesar audios ruidosos antes de pasarlos a un sistema ASR mejora la calidad de la señal de entrada; el modelo reduce ruido blanco en más de 10 dB según el autotest.
- Podcasts y entrevistas: eliminar ruido ambiental de grabaciones completas en un paso offline, aprovechando el troceado automático de 5 s con solapamiento.
- Atención al cliente con grabaciones telefónicas: limpiar audio de call centers a 8 kHz, frecuencia soportada explícitamente por el escalado de STFT.
- Pipelines en servidores sin GPU: al ejecutarse solo con ONNX Runtime en CPU, encaja en entornos de procesamiento por lotes donde no hay aceleradores disponibles.
- Archivística y preservación de audio: restaurar grabaciones históricas ruidosas de forma offline, sin necesidad de infraestructura de GPU.
- Procesamiento en el borde (edge): con 39 MB de peso en float32 y dependencias mínimas (onnxruntime, librosa, numpy, soundfile), es viable en dispositivos con recursos limitados para tareas no en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el del autotest: reducción de ruido blanco superior a 10 dB y conservación de la longitud de la señal en 8, 16, 22,05 y 48 kHz.

## Requisitos de hardware

- VRAM: no aplica en el modo documentado; el modelo está pensado para CPU con ONNX Runtime.
- GPU recomendadas: no disponible; no se documenta ejecución en GPU.
- Cabe en cualquier equipo con CPU: el peso es de 39 MB en float32.
- Opciones de despliegue: ONNX Runtime (vía `khmerdenoise_v2.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: aproximadamente 1,5 s de procesamiento por cada 1 s de audio en CPU, según el autor; no es tiempo real y depende del CPU.
- Dependencias: `onnxruntime`, `librosa`, `numpy`, `soundfile`, `huggingface_hub`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de mejora de voz comparables (como Demucs, RNNoise o DeepFilterNet) ni benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es en tiempo real en CPU: alrededor de 1,5 s de cómputo por segundo de audio.
- Solo funciona en modo offline sobre archivos completos; no hay soporte de streaming.
- Sobre silencio digital exacto el modelo puede generar algo de sonido.
- El nombre "KhmerDenoise" es engañoso: no está entrenado ni ajustado para jemer; el autor lo indica explícitamente.
- Licencia OpenMDW 1.1 con titularidad de NVIDIA Corporation & Affiliates; es necesario revisar el archivo `LICENSE` y `NOTICE` antes de un uso comercial.
- El repositorio no está afiliado ni respaldado por NVIDIA, según el propio autor.
- No se documentan sesgos específicos, pero al ser un modelo de propósito general para speech enhancement, su comportamiento en ruidos no vistos o en condiciones extremas no está caracterizado.
- Riesgo de artefactos en la señal procesada no cuantificado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phonsobon/KhmerDenoise-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
