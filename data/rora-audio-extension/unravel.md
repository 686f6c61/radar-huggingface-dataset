# RORA-AUDIO-EXTENSION/unravel

## Resumen

RORA Unravel es una exportación a ONNX del modelo HT-Demucs (`htdemucs`, checkpoint `955717e8-8726e21a.th`) de Meta AI Research, publicada por el usuario RORA-AUDIO-EXTENSION para separar pistas de música en cuatro stems (batería, bajo, otros y voz) dentro de la extensión de Chrome RORA. No es un modelo de lenguaje: es un modelo de separación de fuentes musicales, y su relevancia radica en que lleva al navegador un sistema de calidad Demucs sin depender de un backend Python.

El grafo exportado contiene la red HT-Demucs sin las etapas STFT e ISTFT: la persona que lo invoca debe calcular el espectrograma (n_fft 4096, hop 1024, ventana Hann periódica normalizada, tal como hace `HTDemucs._spec`) y sumar la transformada inversa de `spec_out` sobre `time_out`. Los pesos se almacenan en fp16, como en el checkpoint original, y se convierten a fp32 al cargar. El repositorio ocupa 0,1 GB y se distribuye con licencia MIT.

La salida coincide con el modelo PyTorch de Meta con un SDR de 43,7 dB o mejor en todos los stems de las canciones de prueba, por lo que la calidad de separación es la de HT-Demucs. El modelo procesa bloques de 7,8 s de audio estéreo a 44,1 kHz.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (HT-Demucs): red híbrida convolucional y transformer para separación de fuentes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de 7,8 s de audio estéreo a 44,1 kHz (forma (1, 2, 343980)) |
| Tipos de cuantizacion | pesos almacenados en fp16 y convertidos a fp32 al cargar; no se ofrecen variantes cuantizadas |
| Idiomas soportados | no disponible (modelo de audio, no multilingüe) |
| Licencia | MIT (código Demucs 4.0.1 de Meta Platforms; pesos de `htdemucs` publicados por Meta AI Research) |
| Formato de pesos | ONNX (grafo sin STFT/ISTFT) |

Entradas y salidas del grafo:

| Tensor | Forma | Descripción |
|---|---|---|
| `mix` (entrada) | (1, 2, 343980) float32 | 7,8 s de audio estéreo a 44,1 kHz |
| `spec` (entrada) | (1, 4, 2048, 336) float32 | Espectrograma del bloque: real/imag izquierda, real/imag derecha |
| `spec_out` (salida) | (1, 4, 4, 2048, 336) | Rama espectral por fuente (4 stems) |
| `time_out` (salida) | (1, 4, 2, 343980) | Rama temporal por fuente (4 stems) |

## Arquitectura y entrenamiento

El modelo subyacente es HT-Demucs, presentado en el paper "Hybrid Transformers for Music Source Separation" (Rouard, Massa y Défossez, ICASSP 2023). Se trata de una arquitectura híbrida que combina una rama temporal (convolucional) y una rama espectral (transformer) para predecir las cuatro fuentes. La exportación ONNX mantiene únicamente la red, de modo que el cálculo del espectrograma y de su inversa queda en manos de quien invoca el modelo.

Los pesos corresponden al checkpoint `955717e8` de `htdemucs`, entrenado y publicado por Meta AI Research; RORA solo los ha convertido a ONNX sin reentrenarlos ni modificarlos. No se dispone de información sobre el número de tokens o datos de entrenamiento, la composición del dataset, ni sobre usos de RLHF/DPO (no aplicables a un modelo de separación de audio). El código que construye el grafo procede de Demucs 4.0.1 bajo licencia MIT.

## Capacidades

- Separación de música en cuatro stems: batería, bajo, otros y voz.
- Procesamiento de audio estéreo a 44,1 kHz en bloques de 7,8 s.
- Ejecución en navegador mediante ONNX (caso de uso principal: extensión Chrome de RORA), sin backend Python.
- Predicción dual: rama espectral (`spec_out`) y rama temporal (`time_out`), que el llamador recombina con la ISTFT.
- Coincidencia con el modelo PyTorch de referencia a 43,7 dB SDR o mejor en todos los stems de las canciones de prueba.
- No incluye capacidades de texto, código, visión ni tool calling: no es un LLM.

## Casos de uso

- Separación de karaoke en el navegador: el modelo aísla la voz (y el resto de stems) en bloques de 7,8 s, de modo que una extensión como RORA puede generar pistas instrumentales sin servidor ni Python.
- Edición y remezcla de audio: al disponer de stems separados se pueden ajustar volúmenes, silenciar una fuente o reconstruir la mezcla; la calidad es la de HT-Demucs con 43,7 dB SDR respecto al original.
- Creación de muestras y bases musicales: los artistas pueden extraer batería o bajo limpios de una mezcla para samplear o reutilizar en producción.
- Aplicaciones de accesibilidad y reducción de ruido: aislar la voz para transcripción o subtitulado, reduciendo la interferencia de la instrumentación antes de pasar el audio a un ASR.
- Práctica de instrumentos: extraer la pista de bajo o batería para ensayar sobre una grabación, ejecutando todo en local con ONNX.
- Herramientas web autoalojadas: integrar el grafo en un pipeline onnxruntime en el cliente para procesar audio con privacidad (el audio no sale del dispositivo), dado el tamaño reducido del repositorio (0,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a un modelo de separación de audio. El único dato cuantitativo proporcionado es la fidelidad respecto al modelo PyTorch de Meta: SDR de 43,7 dB o mejor en todos los stems de las canciones de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB con pesos en fp16, por lo que la inferencia en CPU o GPU de gama media es viable.
- GPU recomendadas: no disponible específicamente; al ser un modelo exportado a ONNX puede ejecutarse en CPU vía onnxruntime, pero no se documentan GPU concretas.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de los pesos, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime en navegador (caso previsto, extensión Chrome de RORA) y en servidor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RORA Unravel (HT-Demucs ONNX) | Separación de fuentes (4 stems) | Bloque de 7,8 s a 44,1 kHz | MIT | ONNX, 0,1 GB |
| HT-Demucs (`htdemucs`, PyTorch) | Separación de fuentes (4 stems) | Bloques con STFT/ISTFT integrados | MIT (código) | GitHub / PyTorch Hub |
| Demucs v3 | Separación de fuentes | Inferior en la literatura frente a HT-Demucs | MIT | GitHub |

No se dispone de datos comparativos de benchmarks entre las alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece respuestas, razonamiento ni tool calling.
- El grafo no incluye STFT/ISTFT; quien lo invoque debe implementar correctamente la ventana Hann periódica normalizada (n_fft 4096, hop 1024) y la ISTFT para evitar artefactos.
- Solo procesa bloques de 7,8 s a 44,1 kHz; el manejo de solapamientos y la reconstrucción de pistas largas es responsabilidad del llamador.
- Sesgos y comportamiento en casos límite (géneros poco representados, grabaciones poco comunes) no están documentados en la información disponible.
- El repo no registra descargas ni likes; no hay evidencia pública de uso en producción.
- Se recomienda verificar la licencia de los pesos originales de Meta y mantener la atribución exigida por los términos de Demucs.
- No se detalla el esquema de cuantización más allá de fp16 almacenado y cast a fp32 al cargar; no hay variantes cuantizadas disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RORA-AUDIO-EXTENSION/unravel
- Código Demucs (Meta): https://github.com/facebookresearch/demucs
- Paper: Simon Rouard, Francisco Massa, Alexandre Défossez, "Hybrid Transformers for Music Source Separation", ICASSP 2023.
