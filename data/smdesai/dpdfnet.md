# smdesai/DPDFNet

## Resumen

DPDFNet (compilado en CoreML) es un paquete de modelos de mejora de voz y eliminación de ruido en tiempo real, distribuido como bundles `.mlmodelc` de CoreML (`MLProgram`) listos para ejecutarse en Apple Silicon (iOS 16+ / macOS 13+). El autor del repositorio es `smdesai`, y los pesos proceden de los checkpoints causales de 16 kHz publicados por Ceva-IP en `Ceva-IP/DPDFNet`, recompilados y optimizados para el stack de Apple manteniendo paridad numérica FP32 con los originales de PyTorch.

El paquete incluye cinco variantes con distintas arquitecturas y compromisos de precisión/rendimiento: DPDFNet-8 (8 bloques DPRNN, 15 MB), DPDFNet-baseline (8,5 MB) en versiones FP32 e híbrida GRU INT8 (2,9 MB), y configuraciones con chunk de 10 ms o 100 ms y batch de 1 a 16. La interfaz es completamente autocontenida: recibe características ERB y STFT compleja con estado recurrente empaquetado, y devuelve el STFT complejo mejorado más el estado actualizado para el siguiente chunk, con una latencia causal total de 50 ms (5 frames).

Su relevancia radica en que permite desplegar mejora de voz en tiempo real en dispositivos Apple sin dependencias de Python ni de frameworks externos, con throughputs declarados entre 8,2× y 284× tiempo real sobre CPU de Apple Silicon, y con tamaños que van de 2,9 a 15 MB, aptos para apps móviles y de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal de mejora de voz basada en bloques DPRNN (dual-path RNN) con máscara ERB y filtrado profundo; empaquetada como CoreML `MLProgram` |
| Parametros totales | No disponible (el tamaño de los bundles es de 15 MB para DPDFNet-8 y 8,5 MB para baseline en FP32; 2,9 MB en la variante GRU INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; procesa audio por chunks causales de T frames (T=10 → 100 ms; T=1 → 10 ms) con estado recurrente persistente |
| Tipos de cuantizacion | FP32 y FP32 con GRU en INT8 (variante `gru_int8`) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (MLProgram compilado) |

## Arquitectura y entrenamiento

DPDFNet es un modelo causal de mejora de voz que opera en el dominio tiempo-frecuencia. La entrada se descompone mediante STFT de 320 puntos con hop de 160 muestras (10 ms) y ventana Vorbis de análisis/síntesis. El modelo consume tres tensores: características ERB normalizadas por EMA causal (`erb_feat`, 32 bandas), STFT compleja de banda baja normalizada (`spec_feat`, 96 valores) y STFT compleja de banda completa escalada (`spec_scaled`, 161 bins × 2). La salida es el STFT complejo mejorado (`spec_e`) más el estado recurrente actualizado (`state_out`).

La arquitectura interna se organiza en bloques DPRNN (dual-path RNN) que modelan dependencias temporales y frecuenciales de forma causal, combinados con una máscara ERB y una etapa de filtrado profundo (deep filter). El estado recurrente y los buffers en anillo se empaquetan en un único vector `state_in`/`state_out` de longitud S=58828 (DPDFNet-8) o S=30156 (baseline), inicializado a ceros. La latencia causal total del pipeline es de 5 frames (800 muestras, 50 ms), correspondiente a 1 frame de STFT/OLA, 2 frames de retardo de la máscara ERB y 2 frames de centrado del filtro profundo.

No se dispone de información sobre el número de tokens o datos de entrenamiento, composición del dataset, ni sobre si se empleó RLHF, DPO u otras técnicas de ajuste. La model card indica que los builds de CoreML conservan paridad numérica FP32 con los checkpoints originales de PyTorch de `Ceva-IP/DPDFNet`, con valores de SNR de paridad entre 44 y 134 dB según la variante.

## Capacidades

- Mejora de voz y eliminación de ruido en tiempo real sobre audio mono de 16 kHz.
- Procesamiento causal por chunks con estado recurrente persistente entre chunks (streaming real).
- Dos granularidades de chunk: 10 ms (T=1) y 100 ms (T=10).
- Soporte de batch de 1 a 16 en la variante `dpdfnet_baseline_bt_t10_fp32`.
- Ejecución nativa en Apple Silicon vía CoreML, recomendada con `MLComputeUnits.cpuOnly` (AMX/BNNS FP32).
- Metadatos DSP embebidos en el propio bundle (`erb_fb_f32_b64`, `erb_norm_init`, `spec_norm_init`, `dpdfnet_format`, `dpdfnet_fixed_t`, `dpdfnet_max_batch`, `dpdfnet_packed_state_size`), lo que permite inicializar el pipeline sin ficheros auxiliares.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio a texto ni generación de texto: es un modelo puramente audio-a-audio.

## Casos de uso

- Llamadas VoIP y videollamadas en apps iOS/macOS: el modelo procesa audio en chunks de 10 o 100 ms con estado persistente, por lo que puede integrarse en el pipeline de captura del micrófono para suprimir ruido de fondo antes de codificar y enviar el audio, con una latencia causal de 50 ms.
- Asistentes de voz en dispositivo: al ejecutarse con `MLComputeUnits.cpuOnly` y ocupar entre 2,9 y 15 MB, puede embeberse en una app iOS 16+ para limpiar la señal del micrófono antes de pasarla al reconocedor de voz, sin salir del dispositivo.
- Grabación de voz y notas de audio en macOS: la variante `dpdfnet_baseline_b1_t10_fp32` con throughput de 175× tiempo real permite limpiar grabaciones offline con reflect-pad y recorte de 800 muestras para alineación sin retardo.
- Transcripción y subtitulado en tiempo real: al mejorar la relación señal-ruido antes de la etapa de ASR, se reduce la tasa de error en entornos ruidosos; el modelo es independiente del idioma y del motor de reconocimiento.
- Reuniones y conferencias en macOS: la variante con batch hasta 16 (`dpdfnet_baseline_bt_t10_fp32`, 284× tiempo real con B=8) permite procesar varios flujos de audio simultáneamente en una app de escritorio.
- Dispositivos de audio profesional y auriculares con cancelación de ruido: el tamaño reducido (2,9 MB en la variante GRU INT8) y la ejecución en CPU de Apple Silicon lo hacen apto para firmware o apps companion que aplican mejora de voz en el flujo de captura.
- Pipelines de evaluación y benchmarking de mejora de voz: la paridad numérica declarada (hasta 134 dB SNR frente a los checkpoints de PyTorch) permite usar los bundles como referencia reproducible en pruebas de regresión de calidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de mejora de voz (PESQ, STOI, SI-SDR, DNSMOS) en la información disponible. La model card únicamente reporta métricas de paridad numérica frente a los checkpoints originales de PyTorch y throughput sobre CPU de Apple Silicon:

| Variante | Tamano | Paridad vs. upstream | Throughput (CPU Apple Silicon) |
|---|---:|---:|---:|
| `dpdfnet8_b1_t10_fp32` | 15 MB | 133,2 dB SNR (max abs err = 6,6e-7) | 8,2× RT |
| `dpdfnet_baseline_b1_t10_fp32` | 8,5 MB | 129–134 dB SNR | 175× RT |
| `dpdfnet_baseline_b1_t10_fp32_gru_int8` | 2,9 MB | 44–54 dB SNR | 173× RT |
| `dpdfnet_baseline_b1_t1_fp32` | 8,4 MB | >125 dB SNR | 61,5× RT |
| `dpdfnet_baseline_bt_t10_fp32` | 8,5 MB | 129–134 dB SNR | 284× RT (B=8) |

## Requisitos de hardware

- VRAM/ memoria: no se especifica VRAM; el modelo está pensado para ejecutarse en CPU de Apple Silicon con `MLComputeUnits.cpuOnly` (AMX/BNNS FP32). El tamaño en disco de los bundles va de 2,9 MB a 15 MB.
- GPU recomendadas: no se recomienda GPU; la model card indica explícitamente `MLComputeUnits.cpuOnly` para obtener la máxima precisión FP32 y la menor latencia de dispatch por chunk, evitando la sobrecarga de sincronización con GPU.
- Compatibilidad: Apple Silicon con iOS 16+ o macOS 13+. No se indica soporte para GPU NVIDIA, AMD ni otras plataformas.
- Opciones de despliegue: CoreML nativo en Swift (`MLModel(contentsOf:configuration:)`), con descarga vía `hf download smdesai/DPDFNet --local-dir ./DPDFNet-CoreML`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: latencia causal total de 50 ms (5 frames, 800 muestras a 16 kHz). Throughput declarado entre 8,2× y 284× tiempo real según variante y batch, sobre CPU de Apple Silicon.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni benchmarks de calidad, ni contexto de otros modelos de mejora de voz). La única referencia disponible es el modelo base `Ceva-IP/DPDFNet`, del que este repositorio es una recompilación a CoreML; no se han encontrado alternativas comparables documentadas en la información suministrada.

## Limitaciones y advertencias

- Modelo específico de audio: no procesa texto, imágenes ni otras modalidades; no debe evaluarse con benchmarks de LLM.
- Solo audio mono a 16 kHz; no se indica soporte para otras frecuencias de muestreo ni multicanal.
- La variante `gru_int8` reduce la paridad numérica a 44–54 dB SNR frente a los checkpoints originales, por lo que puede introducir diferencias audibles o medibles en comparación con las variantes FP32.
- La latencia causal de 50 ms es intrínseca al pipeline; para aplicaciones que requieran alineación sin retardo es necesario aplicar reflect-pad y recorte según se describe en la model card.
- No se han publicado métricas objetivas de calidad de mejora de voz (PESQ, STOI, DNSMOS) en la información disponible, por lo que el rendimiento perceptual no está cuantificado aquí.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se indican restricciones adicionales.
- Dependencia de plataforma: los bundles `.mlmodelc` solo son ejecutables en el ecosistema Apple (iOS 16+ / macOS 13+); no son portables a otras plataformas sin reconvertir a otro formato.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-08), por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/DPDFNet
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
