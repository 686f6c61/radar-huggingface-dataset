# romananderson/ACE-Music-V1-Flash-utils

## Resumen

ACE Music V1 Flash utils es un repositorio de utilidades y pesos para el modelo de generación musical ACE Music V1 Flash, desarrollado por el usuario romananderson. Su pieza central es `AceSpecEncoder`, un codificador de audio estéreo a 48 kHz que cubre una carencia del modelo base: ACE Music V1 Flash publicó únicamente la mitad de salida de su códec de audio (el decodificador EAR-VAE2 SpecDecoder, que convierte latentes en audio), pero no la mitad de entrada, es decir, no existía forma oficial de convertir una grabación real en el "plano" de 128 canales que consume el modelo.

Este repositorio aporta ese codificador ausente, entrenado sobre un corpus nativo de 7.424 canciones de ACE Music V1 Flash en una única RTX 4090, junto con nodos personalizados para ComfyUI que permiten encadenar audio real con los nodos nativos de ACE en ese entorno. El paquete incluye además código PyTorch independiente para cargar y ejecutar el codificador fuera de ComfyUI.

El modelo base ACE Music V1 Flash es un sistema de generación musical en tres etapas (un LM "compositor" que emite tokens musicales semánticos, un DiT "productor" que genera latentes EAR-VAE2 y un decodificador que sintetiza audio a 48 kHz). Esta ficha se centra en los artefactos publicados en este repositorio, no en el modelo generativo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional 2D de 7 etapas sobre STFT compleja, con activaciones SnakeBeta2d; alineado al espacio latente EAR-VAE2 |
| Parametros totales | 35,33 M (capas del codificador EAR_VAE2 precargadas); el checkpoint publicado `ace_spec_encoder_v1.safetensors` ocupa 67,4 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en ventanas de 2,56 s (64 frames a 25 Hz) durante entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | no disponible (procesamiento de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`ace_spec_encoder_v1.safetensors`), más código Python (`ace_spec_encoder.py`, `ear_vae2_model.py`) |

## Arquitectura y entrenamiento

`AceSpecEncoder` toma audio estéreo a 48 kHz y lo descompone mediante una STFT compleja (`n_fft=960`, `hop_length=480`), preservando el rango audible completo de 0 a 24 kHz, la anchura estéreo y la fase. Cada canal pasa por una red convolucional 2D de 7 etapas con activaciones periódicas SnakeBeta2d; los canales izquierdo y derecho se fusionan y la salida es de 128 números cada 40 ms (25 Hz, 1.920 muestras de audio por frame), coincidiendo frame a frame con el decodificador EAR-VAE2 de ACE.

El entrenamiento parte de los 104 pesos de codificador preentrenados de `earlab/EAR_VAE2` (35,33 M de parámetros) y los realinea al espacio privado de 128 canales de ACE, cuya rotación difiere de la del modelo público (similitud cero-shot de 0,0076). Se usaron 7.424 canciones nativas de ACE Music V1 Flash (46 s cada una, 2.154 estilos de artista), divididas en 7.264 pistas de entrenamiento y 160 de validación no vistas. Durante el entrenamiento, clips aleatorios de 2,56 s (64 frames) de los planos de referencia se decodificaban en vivo en la GPU a través del decodificador EAR-VAE2 congelado de ACE para generar audio a 48 kHz, que se pasaba al codificador para predecir de vuelta el plano original. La pérdida combina L1, MSE y similitud direccional (la información disponible se interrumpe aquí).

## Capacidades

- Codificación de audio estéreo real (MP3, WAV, FLAC) a latentes de 128 canales a 25 Hz compatibles con el decodificador EAR-VAE2 de ACE Music V1 Flash.
- Remuestreo automático de 44,1 kHz a 48 kHz estéreo en el nodo de ComfyUI.
- Integración con ComfyUI mediante dos nodos personalizados que producen tensores `LATENT` nativos (`{"samples": [B, 128, T_25hz], "type": "audio"}`), encadenables con `VAEDecodeAudio` y `KSampler`.
- Uso independiente en PyTorch mediante el código incluido, sin necesidad de ComfyUI.
- No realiza generación de texto, razonamiento, código ni visión: es exclusivamente un codificador de audio.
- No soporta tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Edición musical asistida por latentes: codificar una canción real a latentes de 128 canales y manipularla en el espacio latente antes de decodificarla de nuevo, aprovechando la correspondencia frame a frame con EAR-VAE2.
- Pipelines de audio-a-audio en ComfyUI: usar el nodo de codificación para inyectar grabaciones reales en flujos que ya emplean los nodos nativos de ACE Music V1 Flash, sin necesidad de scripting adicional.
- Preparación de datos para ajuste fino: convertir un corpus de canciones a latentes ACE para entrenar o adaptar componentes del sistema (por ejemplo, el DiT) sobre audio propio.
- Remezcla y transformación estilística: codificar una pista, aplicar transformaciones en el espacio latente guiadas por los códigos musicales y regenerar audio a 48 kHz con el decodificador de ACE.
- Investigación en códecs neuronales: comparar el espacio latente de ACE con el de EAR_VAE2 público gracias a la realineación documentada y al código abierto.
- Integración en herramientas de producción musical basadas en nodos: al ser un paquete de 0,2 GB con licencia Apache-2.0, puede distribuirse junto con flujos de ComfyUI para estudios pequeños.
- Evaluación de calidad de codificación: replicar el protocolo de escucha ciega mencionado (3/3 PASS) sobre nuevos conjuntos de audio.

## Benchmarks y rendimiento

La información disponible menciona una validación de escucha ciega y calidad de audio con resultado "3/3 PASS" para `ace_spec_encoder_v1.safetensors`, pero no se publican métricas numéricas detalladas (PESQ, SI-SDR, MMLU u otras) en la información proporcionada. Como referencia cualitativa, el autor indica que su tokenizador MERT-v2 descartado lograba un 12,47 % de coincidencia top-1 exacta, frente al 22,8 % de `HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer`, que recomienda en su lugar; no se ofrece una cifra equivalente para `AceSpecEncoder`.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El entrenamiento se realizó en una única RTX 4090, lo que indica que el codificador es ligero y cabe con holgura en GPU de consumo.
- VRAM estimada para inferencia: no disponible de forma explícita; con 35,33 M de parámetros y pesos de 67,4 MB, la huella es mínima (del orden de cientos de MB incluyendo activaciones de la STFT y el decodificador si se encadena).
- GPU recomendadas: cualquier GPU con soporte CUDA razonable; una RTX 4090 es suficiente y también tarjetas de gama media. No se documentan requisitos para A100/H100.
- Cabe en GPU de consumo: sí, según el hardware de entrenamiento declarado.
- Opciones de despliegue: ComfyUI (nodos incluidos), PyTorch independiente con `ace_spec_encoder.py` y `ear_vae2_model.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codificador de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AceSpecEncoder (este repo) | Codificador audio→latentes ACE | 35,33 M | Ventanas de 2,56 s en entrenamiento | Apache-2.0 | Hugging Face, ComfyUI |
| HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer | Audio→tokens musicales (paso 1) | no disponible | no disponible | no disponible en la información | Hugging Face |
| earlab/EAR_VAE2 | Códec VAE de audio público | 35,33 M (codificador) | no disponible | no disponible en la información | Hugging Face, GitHub |

La comparación directa no es posible porque los tres artefactos cubren etapas distintas del pipeline de ACE: el tokenizador de HoppouAI convierte audio en tokens semánticos para el LM, mientras que `AceSpecEncoder` convierte audio en latentes para el DiT y el decodificador. El autor reporta que el tokenizador de HoppouAI es casi el doble de preciso que su alternativa MERT-v2 descartada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.
- La model card está incompleta: la descripción de la función de pérdida se corta a mitad de frase, lo que impide verificar el protocolo exacto de entrenamiento.
- El codificador está realineado a un espacio latente privado de ACE (similitud cero-shot de 0,0076 con el público); cualquier cambio en el decodificador oficial de ACE podría invalidar la compatibilidad.
- El resultado "3/3 PASS" en escucha ciega es una afirmación del autor sin datos numéricos ni conjunto de evaluación público.
- No se documentan sesgos, pero al entrenarse sobre 2.154 estilos de artista, la cobertura de géneros poco representados puede ser limitada.
- Riesgo de artefactos o pérdida de fidelidad en material fuera de distribución (audio no musical, grabaciones de campo, voces habladas).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base ACE Music V1 Flash y EAR_VAE2 tienen sus propias condiciones que deben revisarse por separado.
- No apto para tareas de texto, razonamiento o agentes; el uso indebido fuera del ámbito de audio no está soportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- Modelo base ACE Music V1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Códec EAR_VAE2 (Hugging Face): https://huggingface.co/earlab/EAR_VAE2
- Códec EAR_VAE2 (GitHub): https://github.com/Eps-Acoustic-Revolution-Lab/EAR_VAE2
- Tokenizador de audio recomendado: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
