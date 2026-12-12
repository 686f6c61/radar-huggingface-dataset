# WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8

## Resumen

ACE Music V1 Flash OrbitQuant W4A8 es una versión cuantizada del modelo de generación de música a partir de texto ACE Music V1 Flash, desarrollado originalmente por TimeDomain (ACE Music). Esta variante, publicada por el usuario WaveCut, sustituye el transformador de difusión (DiT) de 2 mil millones de parámetros del modelo original por una versión cuantizada a 4 bits en pesos y 8 bits en activaciones (W4A8) mediante la técnica OrbitQuant, que combina rotación de pesos, cuantización Lloyd-Max y redondeo GPTQ.

El objetivo de esta cuantización es reducir el consumo de memoria en GPU sin penalizar de forma apreciable la latencia ni la calidad de audio. Según la model card, el DiT pasa de ocupar 3,51 GiB en BF16 a 1,60 GiB en W4A8, y el pico de memoria de todo el pipeline de generación de canciones baja de 9,6-10,3 GiB a 7,5-8,2 GiB en una RTX 4090, manteniendo tiempos de generación prácticamente idénticos.

Es relevante porque permite ejecutar un pipeline completo de generación de canciones con voces en GPUs de consumo con menos VRAM, a costa de una fidelidad algo menor respecto al modelo original (la distancia log-mel L1 sube de 0,24-0,29 dB a 0,74-0,91 dB y la SNR de los latentes del DiT baja de 30-34 dB a 20,5-23 dB). El repositorio pesa 0,7 GB y solo contiene el DiT cuantizado; el modelo de lenguaje, los codificadores de texto y el decodificador de audio provienen del release original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 2B parámetros con backbone GDN y atención, dentro de un pipeline con modelo de lenguaje, codificadores de texto y decodificador de audio |
| Parámetros totales | 2B en el DiT (el pipeline completo incluye además el modelo de lenguaje y los codificadores) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8: pesos 4 bits (Lloyd-Max rotado con redondeo GPTQ), activaciones 8 bits absmax, matmul Triton fusionado; 150 proyecciones del backbone cuantizadas |
| Idiomas soportados | no disponible (la generación de voces admite letras en varios idiomas, con ejemplos en ruso e inglés) |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors (estado del DiT empaquetado, 691 MB) más ficheros JSON de configuración de OrbitQuant 0.19.1 |

## Arquitectura y entrenamiento

El artefacto es una cuantización, no un modelo entrenado desde cero. El DiT original de ACE Music V1 Flash (2B parámetros) se convierte a W4A8 mediante OrbitQuant 0.19.1: las 150 proyecciones del backbone se almacenan con pesos de 4 bits rotados y cuantización Lloyd-Max, redondeo GPTQ y activaciones de 8 bits con escala absmax, ejecutadas con un matmul de Triton fusionado. El resto del pipeline (modelo de lenguaje en bucle, codificadores de texto y decodificador de audio) se toma tal cual del release original.

La innovación destacable es el esquema de cuantización en sí: el redondeo GPTQ reduce el error medio de reconstrucción por proyección de 0,0042 (redondeo al más cercano) a 0,00076. El error residual se concentra en las proyecciones `out_proj` del GDN y `o_proj` de la atención; mantenerlas en BF16 apenas aportaba mejora, por lo que las 150 proyecciones quedan en 4 bits. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de música a partir de texto (text-to-music) y de canciones completas con letra y voces.
- Control mediante caption descriptiva (género, instrumentación, timbre vocal, BPM) y letras suministradas por el usuario.
- Generación de pistas instrumentales y de canciones con voz (ejemplos en ruso e inglés en la model card).
- Generación por streaming por ventanas, con el modelo de lenguaje produciendo tokens musicales que el DiT convierte en audio.
- Integración con el pipeline oficial de ACE Music v1 Flash (worker de audio en PyTorch).
- Modo de bajo consumo de VRAM (`ACEMUSIC_LOW_VRAM=1`) que mantiene los codificadores de texto en memoria host y alterna DiT y decodificador en la GPU.
- Soporte de cuantización del modelo de lenguaje en INT4 sobre vLLM con caché KV de 1 GiB.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de canciones completas en GPUs de consumo: con un pico de 6,0 GiB en modo low-VRAM sobre una RTX 4090, permite producir canciones de 234 s con voces en unos 36,9 s, adecuado para estudios pequeños y creadores individuales.
- Prototipado musical rápido: la generación de una instrumental de 120 s en 17-18,4 s permite iterar sobre captions, BPM y letras en cuestión de segundos para explorar ideas.
- Producción de bandas sonoras para vídeo y juegos: el control por caption (género, instrumentación, tempo) y la generación por ventanas permiten crear pistas de duración variable ajustadas a escenas concretas.
- Generación de maquetas vocales multilingües: los ejemplos en ruso e inglés muestran uso para demos con letra en distintos idiomas antes de una producción profesional.
- Servicios de generación musical bajo demanda: el menor consumo de memoria (7,5-8,2 GiB frente a 9,6-10,3 GiB) permite mayor densidad de instancias por GPU en un backend de inferencia.
- Investigación en cuantización de modelos de audio: sirve como referencia reproducible para evaluar el impacto de W4A8 con GPTQ en un DiT de difusión, con métricas de fidelidad publicadas (log-mel L1 y SNR de latentes).
- Integración en pipelines existentes de ACE Music v1 Flash: `ace_oq.install(path)` sustituye el DiT sin tocar el resto del código, útil para equipos que ya usan el release oficial y quieren reducir VRAM.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de fidelidad respecto al DiT original en BF16 y medidas de memoria y tiempo en RTX 4090.

| Variante | Log-mel L1 (dB, menor es mejor) | SNR de latentes (dB, mayor es mejor) |
|---|---:|---:|
| Release por defecto (DiT BF16, codificadores de texto 4 bits) | 0,24-0,29 | 30-34 |
| Este DiT, W4A8 GPTQ | 0,74-0,91 | 20,5-23 |
| W4A8 con redondeo al más cercano (no publicado) | 1,7-2,2 | 13-16 |
| DiT del release con otra semilla (escala de referencia) | 3,6-5,5 | 3,7-6,3 |

| RTX 4090, pipeline completo | Pico de memoria GPU | Canción de 234 s | Instrumental de 120 s |
|---|---:|---:|---:|
| DiT del release | 9,6-10,3 GiB | 34,3 s | 17,0 s |
| DiT del release, modo low-VRAM | 7,2-7,3 GiB | 38,4 s | 18,3 s |
| Este DiT | 7,5-8,2 GiB | 33,2 s | 17,0 s |
| Este DiT, modo low-VRAM | 6,0 GiB | 36,9 s | 18,4 s |

El pipeline está limitado por el modelo de lenguaje, por lo que el tiempo total de generación apenas cambia; el ahorro es de memoria. `ACEMUSIC_DECODER_HALF=1` sobre el modo low-VRAM no redujo más el pico.

## Requisitos de hardware

- VRAM estimada: 7,5-8,2 GiB de pico para el pipeline completo con este DiT; 6,0 GiB con `ACEMUSIC_LOW_VRAM=1`. Solo el DiT ocupa 1,60 GiB de pesos frente a 3,51 GiB en BF16.
- GPU recomendadas: RTX 4090 (medido en la model card); GPUs con al menos 8 GiB de VRAM para el pipeline completo, o 6 GiB en modo low-VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en modelos con 8 GiB o más; no se documentan pruebas en otras GPUs.
- Opciones de despliegue: código oficial de ACE Music v1 Flash en un checkout concreto (`54cc0996633b726a1d01c7cec9e05816ef9b758e`), entorno `uv` con extras `pytorch`, `vllm` y `encoder-quant`, más `orbitquant==0.19.1`. El modelo de lenguaje se ejecuta en INT4 sobre vLLM con caché KV de 1 GiB.
- Latencia y throughput: 33,2 s para una canción de 234 s con voces y 17,0 s para una instrumental de 120 s en RTX 4090; en modo low-VRAM, 36,9 s y 18,4 s respectivamente.
- Almacenamiento: el repositorio ocupa 0,7 GB; el estado del DiT empaquetado son 691 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria de pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash (release, DiT BF16) | 2B en el DiT | no disponible | 9,6-10,3 GiB (7,2-7,3 GiB low-VRAM) | ace-music-v1-flash-community-license | Hugging Face (ACE-Music/ACE-Music-V1-Flash) |
| ACE Music V1 Flash OrbitQuant W4A8 (este) | 2B en el DiT | no disponible | 7,5-8,2 GiB (6,0 GiB low-VRAM) | ace-music-v1-flash-community-license | Hugging Face (WaveCut) |
| W4A8 con redondeo al más cercano | 2B en el DiT | no disponible | no disponible | no disponible (no publicado) | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de generación de música a texto con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Fidelidad reducida: la distancia log-mel L1 sube de 0,24-0,29 dB a 0,74-0,91 dB y la SNR de los latentes baja de 30-34 dB a 20,5-23 dB respecto al DiT en BF16; el audio no es idéntico al del release.
- Dependencia de una versión concreta del código: requiere el commit `54cc0996633b726a1d01c7cec9e05816ef9b758e` y `orbitquant==0.19.1`; cambios en el código oficial pueden romper la integración.
- El artefacto solo contiene el DiT cuantizado; es necesario descargar además `config.json`, `dit/`, `decoder/` y `lm-int4/` del modelo base, y el DiT original se sigue leyendo para los codificadores de texto y las capas en BF16.
- Licencia `other` (ace-music-v1-flash-community-license): es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Idiomas soportados no documentados de forma oficial; los ejemplos de la model card solo cubren ruso e inglés.
- Sin datos publicados sobre sesgos, tasas de alucinación en las letras o calidad en idiomas distintos de los ejemplos.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- No se documentan pruebas en GPUs distintas de la RTX 4090 ni con otras configuraciones de cuantización del modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de código: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Paper de OrbitQuant: https://arxiv.org/abs/2607.02461
- Sitio de ACE Music: https://acemusic.ai
- Ejemplos de audio: https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/ru-indie-bf16.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/ru-indie-orbitquant.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/en-synthwave-bf16.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/en-synthwave-orbitquant.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/instr-neurofunk-bf16.mp3, https://huggingface.co/WaveCut/ACE-Music-V1-Flash-OrbitQuant-W4A8/resolve/main/samples/instr-neurofunk-orbitquant.mp3
