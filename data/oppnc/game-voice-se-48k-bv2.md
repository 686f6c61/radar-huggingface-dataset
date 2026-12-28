# oppnc/game-voice-se-48k-bv2

## Resumen

`game-voice-se-48k-bv2` es un modelo de mejora de voz (speech enhancement) orientado a la restauracion de voz en audio de videojuegos, desarrollado por el usuario `oppnc` como un fine-tune del modelo base NVIDIA-NemotronLabs-RE-USE (OpenMDW-1.1). Concretamente, toma audio estereo a 48 kHz y produce audio mono a 48 kHz con la voz restaurada, manteniendo exactamente el mismo numero de muestras que la entrada. Su arquitectura es de tipo SEMamba/USEMamba, con 30 bloques TF-Mamba y 9.607.875 parametros en fp32 repartidos en 1.416 tensores.

El modelo esta disponible publicamente en Hugging Face bajo la licencia OpenMDW-1.1 heredada del base, con el pipeline `audio-to-audio` y un peso alojado en `model.safetensors` de unos 38,6 MB. Su relevancia radica en que cubre un nicho poco comun: la restauracion de voz en audio de juego a 48 kHz con separacion estereo previa (mid/side), algo distinto de los enhancers de voz de proposito general.

Conviene advertir desde el inicio de que se trata de un artefacto de investigacion no comercial: el 89,9 % del ruido de entrenamiento procede de audio VOD de juego interno sin derechos de redistribucion, no se libera audio de entrenamiento ni evaluacion, y el autor declara explicitamente que no es una reclamacion de SOTA ni un modelo de dominio general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEMamba/USEMamba (red de mejora de voz estereo con 30 bloques TF-Mamba, hidden width 64, `d_state` 16, `d_conv` 4, expand 4, una capa Mamba interna, mapping habilitado) |
| Parametros totales | 9.607.875 (fp32, 1.416 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio-audio; no aplica) |
| Tipos de cuantizacion | no disponible; pesos en fp32 (`amp=none`) |
| Idiomas soportados | el modelo no especifica idiomas; la data de entrenamiento limpia cubre 7 idiomas (chino, ingles, italiano, bengali, ruso, polaco, japones) |
| Licencia | openmdw-1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (`model.safetensors`, 38.593.748 bytes) |
| Frecuencia de muestreo | 48 kHz (SFI-STFT con `n_fft=1920`, `hop_size=240`, `win_size=1920`, compresion `relu_log1p`) |
| Modo estereo | `D2p_ms`: entrada M/S (4 canales de magnitud/fase), salida mono (1 canal); `side_init_scale=0.0` |
| Entrada / salida | WAV estereo 48 kHz (mono duplicado a L=R) / WAV mono float32 48 kHz con igual numero de muestras |
| Checkpoint | `g_00001000.pth`, paso 1.000; SHA-256 `833af1cb...2702594` |
| Tamano del repo | 0.0 GB segun metadatos del Hub |

## Arquitectura y entrenamiento

El generador es una red de mejora de voz de estilo SEMamba/USEMamba con 30 bloques TF-Mamba, ancho de caracteristicas 64, `d_state` 16, `d_conv` 4 y factor de expansion 4, con una unica capa Mamba interna. El front-end usa SFI-STFT a 48 kHz con `n_fft` y `win_size` de 1920 y `hop_size` de 240, y compresion de magnitud `relu_log1p`. En modo estereo `D2p_ms`, la red calcula `M = (L+R)/2` y `S = (L−R)/2` y recibe 4 canales (magnitud y fase de M y S), prediciendo un unico canal mono de magnitud y fase. El codigo `semamba/` proviene del base NVIDIA (OpenMDW-1.1) con una modificacion estereo en `generator.py`; las licencias MIT de SEMamba y los avisos de MP-SENet/CMGAN se conservan en `semamba/LICENSE`.

El linaje de entrenamiento es NVIDIA-NemotronLabs-RE-USE → anchor `Step0` → cleanline 15k (`orig15k`) → `A63-02` uncut 1k → `B-v2`. B-v2 parte de los mismos datos que `A63-03` y anade una unica perdida: la Q v2 quiet-core upper-cap loss con `λ_q = 0.015`, cuyo objetivo `U_t = clamp(d_clean + 3 dB, −48 dB, −33 dB)` opera sobre ventanas de 40 ms con salto de 10 ms, umbral de −30 dB por debajo del nivel activo durante al menos 100 ms, 70 ms de proteccion de frontera y 100 ms de duracion minima de nucleo. La optimizacion es de 1.000 pasos con batch size 8, learning rate 3e-5 (warmup lineal de 50 pasos desde 1e-5 y luego constante) y 1.000 actualizaciones confirmadas. Los datos consumidos son 8.000 filas de un plan de 16.000 filas / 2.000 pasos; la parte limpia cubre 7 idiomas y 0 filas de TTS. El ruido es ~90% (89,9%) VOD de juego interno y ~10% (10,1%) ruido generico (`DNS5`, `MUSAN`, `MS-SNSD`) con el perfil de degradacion `u26_components_v1`.

## Capacidades

- Restauracion de voz en audio de videojuegos a 48 kHz estereo con separacion mid/side.
- Salida mono float32 con conservacion exacta del recuento de muestras (padding `1e-8` / recorte).
- Post-procesado oficial activo por defecto: anulacion de tramas con `zero_portion > 0.5` (magnitud `expm1(relu(amp_g))`) antes del iSTFT, alineado con el contrato de evaluacion.
- Modo de control `--no-official-postproc` para analisis comparativos (no coincide con la configuracion evaluada).
- Inferencia por lotes sobre directorio (`--input in_dir --output out_dir --device cuda:0`).
- Ajustes fijos de inferencia: `arm=lr`, `stereo_mode=D2p_ms`, `input_norm=none`, `amp=none` (fp32); fallo cerrado en CPU.
- No soporta tool calling, agentes, vision ni audio de entrada distinto de WAV a 48 kHz.

## Casos de uso

- Restauracion de voz en VODs de partidas grabadas: el modelo recibe el audio estereo a 48 kHz del juego y devuelve una pista mono con la voz del jugador reforzada frente al ruido del propio juego, util como paso previo a transcripciones o subtitulado.
- Mejora previa a ASR en pipelines de subtitulado automatico de contenido de juego: al limpiar el audio estereo a 48 kHz antes de enviarlo a Whisper o Qwen3, se reduce el ruido de pausa sin alterar la voz, tal como refleja la evaluacion interna en el eje de juego en ingles.
- Limpieza de clips para creadores de contenido: procesado por lotes (`in_dir`/`out_dir`) de segmentos de partida para dejar una pista mono limpia antes de mezclarla con musica o superponer voz en off.
- Investigacion en speech enhancement para medios interactivos: base reproducible (checkpoint y config con SHA-256 publicados) para experimentar con separacion estereo mid/side y perdidas de nucleo silencioso.
- Analisis acustico de ruido de pausa: el modelo reduce el residual acustico de pausa respecto a `orig15k`, lo que resulta util en estudios de calidad percibida de audio de juego.
- Prototipado de front-end de audio en herramientas de anotacion: como primer eslabon de una cadena de procesamiento para clasificar eventos de juego y voz a partir de un audio mono limpio.
- Evaluacion comparativa de probes: gracias al modo `--no-official-postproc` se puede medir el impacto del post-procesado oficial frente a una ejecucion de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos comparables en la informacion disponible. El autor reporta una evaluacion interna sobre `EARS_RICH_GAME4 v1_1_clean` (6.172 items, subconjunto primario de 5.472) con deltas `B-v2 − orig15k` en puntos porcentuales (positivo = peor) e intervalos de confianza del 95% por bootstrap agrupado pareado (10.000 remuestreos, MDE80 = 2,8016 × SE). Los resultados cualitativos declarados son: ligeramente peor que `orig15k` en ASR global; mejor en ruido de pausa en escucha ciega frente a `A63-03` y `Step0`; y paridad en ingles de juego con Whisper y Qwen3 (Parakeet +0,19 pp). No se facilitan las cifras absolutas de esos ejes.

| Modelo | MMLU | HumanEval | GSM8K | Notas |
|---|---|---|---|---|
| game-voice-se-48k-bv2 | no disponible | no disponible | no disponible | Evaluacion interna EARS_RICH_GAME4, no publica cifras absolutas |
| orig15k (referencia del linaje) | no disponible | no disponible | no disponible | Delta cualitativo descrito, sin cifras |
| Step0 (anchor del linaje) | no disponible | no disponible | no disponible | Delta cualitativo descrito, sin cifras |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 9.607.875 parametros en fp32 (~38,6 MB de pesos); la VRAM real viene dominada por las activaciones y por `mamba_ssm`, no por los pesos. No se proporciona una cifra concreta.
- GPU recomendadas: cualquiera con soporte CUDA; el autor indica que no hay fallback en CPU y el script falla cerrado sin GPU. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido tamano de pesos, aunque no se documentan pruebas en tarjetas especificas.
- Opciones de despliegue: `inference.py` standalone con `safetensors`, `soundfile`, `numpy`, `einops`, `torch>=2.4` y `mamba_ssm>=2.2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio-audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| game-voice-se-48k-bv2 | 9.607.875 | no aplica | Evaluacion interna EARS_RICH_GAME4 | OpenMDW-1.1 | Hugging Face |
| orig15k (variante del linaje) | no disponible | no aplica | Referencia contra la que se reportan deltas | OpenMDW-1.1 (heredada) | no disponible |
| A63-03 (probe del linaje) | no disponible | no aplica | Peor en ruido de pausa que B-v2 en escucha ciega | no disponible | no disponible |
| NVIDIA-NemotronLabs-RE-USE (base) | no disponible | no aplica | Base del linaje | OpenMDW-1.1 | Hugging Face |

No se dispone de modelos de nivel SOTA con los que comparar este articulo en los datos proporcionados; el autor rechaza explicitamente la comparacion como SOTA.

## Limitaciones y advertencias

- El 89,9 % del ruido de entrenamiento es audio VOD de juego de uso interno sin derechos de redistribucion; los terminos de servicio de las plataformas y derechos de terceros no estan aclarados.
- Algunas fuentes limpias de entrenamiento tienen licencia CC BY-SA 4.0 (SLR37, JVNV).
- No se libera audio de entrenamiento ni de evaluacion: solo pesos, codigo de inferencia, configuracion y documentacion.
- La licencia OpenMDW-1.1 del base aplica junto con las advertencias de datos; el propio autor indica que "commercial use is not cleared".
- No es un enhancer de dominio general y no se reclama SOTA; el autor lo clasifica como artefacto de investigacion no comercial.
- El modelo es ligeramente peor que `orig15k` en ASR global sobre el conjunto interno.
- La inferencia requiere CUDA (el scan selectivo de `mamba_ssm` no tiene fallback en CPU); el script falla cerrado en CPU.
- La entrada debe ser WAV a 48 kHz; el modo estereo `D2p_ms` asume estereo y duplica mono a L=R.
- Existen sesgos conocidos del entrenamiento en cuanto a composicion de idiomas y a la distribucion de ruido (mayoritariamente VOD de juego), por lo que el comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion/artefactos: no se reporta una evaluacion sistematica fuera de los ejes internos; el post-procesado oficial es necesario para reproducir el contrato evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/oppnc/game-voice-se-48k-bv2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Licencia OpenMDW-1.1, documento `LICENSE`, `USAGE_POLICY.md` y `DATA_STATEMENT.md` en el repositorio del modelo.
- Notices de SEMamba (MIT), MP-SENet y CMGAN en `semamba/LICENSE` y `ATTRIBUTION.md`.
