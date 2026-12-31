# oppnc/game-voice-se-48k-bv2

## Resumen

`game-voice-se-48k-bv2` es un modelo de mejora de voz (speech enhancement) desarrollado por `oppnc` y afinado a partir de `nvidia/NVIDIA-NemotronLabs-RE-USE`. Su función concreta es restaurar la voz en audio de videojuegos: recibe WAV estéreo a 48 kHz y devuelve WAV mono a 48 kHz con el mismo número de muestras que la entrada. Está pensado como un modelo de dominio específico (game audio), no como un enhancer de propósito general.

Técnicamente se apoya en una red del estilo SEMamba/USEMamba con 30 bloques TF-Mamba, anchura oculta de 64 y `d_state` 16, con 9.607.875 parámetros en fp32 empaquetados en un `model.safetensors` de unos 38,6 MB. El modelo usa transformada STFT con `n_fft` 1920 y `hop_size` 240, y trabaja en dominio tiempo-frecuencia separando las componentes M (mid) y S (side) de la señal estéreo para predecir el magnitud/fase mono.

La relevancia es acotada pero clara: es un checkpoint pequeño, desplegable en una GPU de consumo, orientado a pipelines de limpieza de voz en grabaciones de partidas o streams, con benchmarks públicos (URGENT 2026, 1.022 ítems) que lo sitúan a la par del modelo comercial RE-USE en OWSM CAcc y DNSMOS y por encima en PESQ/ESTOI/SDR. Ahora bien, la propia model card advierte de que no es una afirmación de estado del arte y de que la licencia y los datos de entrenamiento impiden considerarlo un artefacto comercialmente liberado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generativa tipo SEMamba/USEMamba (Mamba selectivo con 30 bloques TF-Mamba, ancho oculto 64, `d_state` 16, `d_conv` 4, expand 4, 1 capa Mamba interna) con front-end SFI-STFT (`n_fft` 1920, `hop_size` 240, `win_size` 1920) y compresión de magnitud `relu_log1p` |
| Parametros totales | 9.607.875 (fp32, 1.416 tensores) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio-to-audio a nivel de ventana STFT; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | No especificado por el autor en metadatos; la card indica 7 idiomas de datos limpios de entrenamiento: chino, inglés, italiano, bengalí, ruso, polaco y japonés |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | `model.safetensors` (~38,6 MB), más `config.json` e `inference.py` |

## Arquitectura y entrenamiento

El generador es una red de mejora de voz estéreo al estilo SEMamba/USEMamba con 30 bloques TF-Mamba, anchura de 64 y `d_state` 16. La entrada se transforma con una STFT a 48 kHz (`n_fft` 1920, `hop_size` 240) y compresión de magnitud `relu_log1p`. El modo estéreo `D2p_ms` calcula `M = (L+R)/2` y `S = (L−R)/2`; la red recibe magnitud y fase de M y S (4 canales de entrada) y predice magnitud y fase mono (1 canal de salida), con `side_init_scale=0.0`. La entrada mono se duplica a L=R y la salida es WAV mono float32 con el mismo conteo de muestras.

La cadena de fine-tuning es `NVIDIA-NemotronLabs-RE-USE` → ancla `Step0` → `orig15k` (cleanline 15k) → `A63-02` (uncut 1k) → `B-v2`. En esta iteración solo se añade una loss de "quiet-core upper-cap" con `λ_q = 0.015`, con objetivo `U_t = clamp(d_clean + 3 dB, −48 dB, −33 dB)` sobre ventanas de 40 ms y hop de 10 ms, umbral de −30 dB a 100 ms de nivel activo y protección de bordes de 70 ms. El entrenamiento consume 8.000 filas de un plan de 16.000 (pasos 0–999), con batch 8 y learning rate 3e-5 tras warmup lineal de 50 pasos. Los datos de ruido son ~90 % (89,9 %) VOD de videojuegos internos y ~10 % (10,1 %) ruido genérico (DNS5, MUSAN, MS-SNSD), perfil `u26_components_v1`, con 7 idiomas limpios y 0 filas TTS. No se documenta RLHF ni DPO.

## Capacidades

- Restauración de voz en audio estéreo a 48 kHz, con salida mono a 48 kHz y el mismo número de muestras que la entrada.
- Manejo de ruido de grabaciones de videojuegos y streams (ruido VOD interno) y ruido genérico de entorno.
- Postprocesado oficial activado por defecto para alinearse con la configuración evaluada (zeroing de frames con `zero_portion > 0.5` antes de la iSTFT).
- Inferencia con ajustes fijos (`arm=lr`, `stereo_mode=D2p_ms`, `input_norm=none`, `amp=none`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües explícitas de output ni formatos más allá del audio.

## Casos de uso

- Limpieza de grabaciones de partidas para reutilización en contenido: el modelo elimina ruido de juego de fondo y entrega voz mono a 48 kHz apta para remezclado o para mejorar la inteligibilidad en directos.
- Transcripción automática en pipelines de análisis de VOD: aplicar el modelo antes de un ASR puede mejorar la tasa de transcripción en audio de juego ruidoso, según los resultados internos de la card.
- Aislamiento de voz en streams de creadores: el paso a mono simplifica el flujo si no se necesita imagen estéreo del habla.
- Montaje de voz para vídeo: dado que el modelo conserva el número de muestras, la señal mejorada queda alineada temporalmente con el vídeo sin resincronización.
- Investigación en speech enhancement de dominio: el checkpoint es pequeño (~38,6 MB) y reproducible, útil como punto de partida o línea base en este dominio.
- Pruebas de robustness en entornos de ruido de juego: permite evaluar cómo se comporta una red Mamba en condiciones de audio de videojuegos.
- Procesado por lotes de datasets de audio de partidas (entrada de directorio y salida a directorio con `inference.py`).

## Benchmarks y rendimiento

Resultados mencionados en la card (URGENT 2026, benchmark público no ciego, 1.022 ítems) comparados con el modelo comercial RE-USE:

| Métrica | Relación con RE-USE comercial |
|---|---|
| OWSM CAcc | A la par |
| DNSMOS | A la par |
| PESQ | Superior |
| ESTOI | Superior |
| SDR | Superior |
| NISQA | Inferior |

Evaluación interna (`EARS_RICH_GAME4 v1_1_clean`, 6.172 ítems, subconjunto principal 5.472): en ASR global el modelo es ligeramente peor que `orig15k`; mejor en ruido de pausa en escucha ciega frente a `A63-03` y `Step0`; residual acústico de pausa inferior a `orig15k`; a la par en game-English con Whisper y Qwen3; Parakeet +0,19 pp. No hay cifras absolutas publicadas en la información disponible.

## Requisitos de hardware

- GPU CUDA obligatoria: `mamba_ssm` no tiene fallback en CPU; `inference.py` falla cerrado en CPU con un error explícito.
- VRAM estimada: no publicada; con 9,6 M parámetros en fp32 el footprint de pesos es ~38,6 MB, por lo que cabe con holgura en cualquier GPU consumer moderna (RTX 3060/4060 y superiores); el consumo real dependerá de buffers y del batch.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y `mamba_ssm>=2.2`; no se recomienda hardware específico en la card.
- Despliegue: `inference.py` propio con `torch>=2.4`, `mamba_ssm>=2.2`, `safetensors>=0.4`, `soundfile>=0.12`, `numpy>=1.24`, `einops>=0.7`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son para LLM y no aplican a este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oppnc/game-voice-se-48k-bv2` | 9,6 M | STFT a 48 kHz (n_fft 1920) | Paridad en OWSM CAcc/DNSMOS y mejor en PESQ/ESTOI/SDR frente a RE-USE comercial (URGENT 2026); NISQA inferior | OpenMDW-1.1 + caveats de datos | HF (94 descargas, 1 like) |
| NVIDIA-NemotronLabs-RE-USE (base) | No disponible | No disponible | Referencia de comparación; comercial según la card | OpenMDW-1.1 | HF, vía NVIDIA |
| `orig15k` (checkpoint intermedio de la misma línea) | No disponible | No disponible | ASR global mejor que B-v2; peor en pausa; peor en residual acústico de pausa | OpenMDW-1.1 | No publicada como release independiente |
| `A63-03` (checkpoint hermano) | No disponible | No disponible | Peor en escucha ciega en ruido de pausa que B-v2 según la card | OpenMDW-1.1 | No publicada |

No se han identificado en la información disponible otros modelos comparables de dominio específico con datos cuantitativos suficientes; las comparativas se limitan a la familia de checkpoints del mismo autor y al modelo base.

## Limitaciones y advertencias

- No es un enhancer de voz de propósito general: está entrenado específicamente para audio de videojuegos y la card lo declara explícitamente.
- Es un artefacto de investigación no comercial: no hay clearance comercial y la licencia es OpenMDW-1.1 heredada del base model, aplicándose también los avisos de datos.
- Datos de entrenamiento con problemas legales: ~90 % del ruido proviene de audio VOD de juego interno sin derecho de redistribución y sin aclarar términos de plataforma o derechos de terceros; algunas fuentes limpias son CC BY-SA 4.0 (SLR37, JVNV).
- No se publica ningún audio de entrenamiento ni de evaluación: únicamente pesos, código de inferencia, config y documentación.
- Riesgo de alucinación acústica no cuantificado en la card; los datos disponibles indican residuales de pausa medidos pero no tasas de artefactos generativos.
- Dependencia obligatoria de GPU CUDA y de `mamba_ssm`, lo que complica despliegues en entornos solo CPU o no NVIDIA.
- El postprocesado oficial está activado por defecto; usar `--no-official-postproc` produce una configuración distinta a la evaluada.
- El modelo requiere que la entrada sea audio con derechos de uso legítimos (ver `USAGE_POLICY.md`).
- Sesgos conocidos no documentados; la lista de idiomas de datos limpios no implica igual calidad en todos ellos.

## Enlaces

- Hugging Face: https://huggingface.co/oppnc/game-voice-se-48k-bv2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Repositorio del autor: no disponible
- Paper o blog técnico: no disponible
- Demos: no disponible
