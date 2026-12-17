# Serveurperso/ACE-Music-V1-Flash-GGUF

## Resumen

ACE-Music-V1-Flash-GGUF es la distribucion cuantizada en formato GGUF de ACE Music V1 Flash, un sistema de generacion de musica a partir de texto desarrollado por ACE Music. El paquete lo mantiene el usuario Serveurperso y esta disenado para ejecutarse con acemusic.cpp, una implementacion portable en C++17 basada en GGML que permite sintetizar canciones estereo completas a 48 kHz tanto en CPU como en GPU (CUDA, Metal, Vulkan).

El sistema es un pipeline multimodal compuesto por tres redes principales: un modelo de lenguaje (Qwen3.5 2B con arquitectura "looped") que redacta un plan, una partitura en notacion ABC y los codigos musicales a 25 por segundo; un DiT de 2,9B con flow matching que convierte esos codigos en latentes; y un decodificador de audio que aplica prediccion espectral e ISTFT inversa para producir el audio final. El conjunto suma aproximadamente 181 millones de parametros en pesos "completos" segun metadatos del Hub, aunque las cifras de la model card para cada componente (2B del LM y 2,9B del DiT) no son coherentes con ese dato.

Su relevancia actual radica en que ofrece una alternativa local y portable a servicios cerrados de generacion musical, con cuantizaciones GGUF que van de BF16 a Q5_K_M, soporte para 30 idiomas y utilidades opcionales de transcripcion (SheetSage2 sobre MERT-v2-FullSong) y tokenizacion de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline LM (Qwen3.5 2B looped) + DiT (flow matching, 2,9B) + decodificador de audio (espectro + iSTFT) |
| Parametros totales | 181.083.522 segun metadatos del Hub (la model card indica 2B para el LM y 2,9B para el DiT, cifra no coherente) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M para LM y DiT; F32 para decodificador, encoder, tokenizer y transcriptor; Q8_0 adicional para MERT-v2-FullSong y SheetSage2 |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | GGUF (GGML) |

## Arquitectura y entrenamiento

El sistema sigue una cadena de tres etapas. Primero, un modelo de lenguaje basado en Qwen3.5 2B con arquitectura "looped" (el nucleo se ejecuta dos veces, segun la model card) genera el plan de la cancion, opcionalmente una partitura en notacion ABC y los codigos musicales a 25 Hz. Segundo, un DiT de 2,9B con flow matching transforma esos codigos en latentes; este archivo GGUF incluye ademas dos codificadores de texto y el modelo de identificacion de idioma de py3langid 0.3.0 recortado a los idiomas de entrenamiento. Tercero, un decodificador F32 realiza prediccion espectral e ISTFT inversa para producir audio estereo a 48 kHz.

El paquete incluye componentes opcionales: un encoder VAE (AceSpecEncoderV2, de romananderson) que convierte audio en latentes; un tokenizer de audio (LoRA de rango 64 sobre el LM y un proyector de latentes VAE, de HoppouAI) que aproxima los codigos que escribio el modelo original; y un transcriptor (SheetSage2 sobre MERT-v2-FullSong) que convierte audio en partitura ABC. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto a musica: produce canciones estereo completas a 48 kHz a partir de una descripcion (caption) y una letra.
- Generacion de plan y partitura: el LM redacta un plan estructurado y, si se solicita, una partitura en notacion ABC.
- Codificacion musical: emite codigos musicales a 25 por segundo que el DiT convierte en latentes.
- Continuacion de audio: mediante el encoder VAE y el tokenizer opcionales, puede iniciar una cancion desde un fragmento de audio propio y continuar desde ahi.
- Transcripcion de audio a partitura: con el transcriptor opcional (MERT-v2-FullSong + SheetSage2) convierte una grabacion en una partitura ABC que el modelo puede interpretar.
- Multilingue: 30 idiomas soportados, con identificacion automatica de idioma en el DiT.
- Ejecucion portable: CPU, CUDA, Metal y Vulkan mediante acemusic.cpp.
- Interfaz servidor y CLI: servidor web embebido en el puerto 8087 y herramienta CLI `am-synth` con esquema JSON de peticion.

## Casos de uso

- Generacion de canciones completas a partir de texto: escribir un caption y una letra para obtener una cancion estereo de 48 kHz renderizada en local, sin depender de APIs externas.
- Prototipado musical rapido: usar el plan y la partitura ABC que produce el LM para revisar la estructura armonica y melodica antes de escuchar el audio final.
- Continuacion de composiciones existentes: con el encoder VAE y el tokenizer opcionales, partir de un fragmento de grabacion y dejar que el modelo prosiga la cancion desde ese punto.
- Transcripcion de grabaciones a partitura: emplear el transcriptor SheetSage2 sobre MERT-v2-FullSong para obtener una partitura ABC de una grabacion y luego re-interpretarla con nuevos caption y letra.
- Integracion en pipelines de produccion musical: el servidor HTTP en el puerto 8087 y el esquema JSON de peticion permiten automatizar la generacion desde scripts o herramientas de DAW.
- Despliegue en entornos sin GPU dedicada: las cuantizaciones Q5_K_M y Q6_K reducen el conjunto a unos 3,7 GB (LM + DiT) y pueden ejecutarse en CPU o en GPUs de consumo mediante llama.cpp/acemusic.cpp.
- Generacion multilingue de canciones: aprovechar los 30 idiomas soportados para producir letras y voces en idiomas distintos del ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (set Q8_0 completo, ~7,5 GB segun la model card): LM 2,09 GB + DiT 3,20 GB + decodificador 724 MB + encoder 156 MB + tokenizer 285 MB + transcriptor Q8_0 (902 MB + 106 MB).
- Set minimo Q5_K_M: LM 1,45 GB + DiT 2,21 GB + decodificador 724 MB, aproximadamente 4,4 GB.
- GPU recomendadas: no disponibles de forma explicita; la model card menciona ejecucion en CPU, CUDA, Metal y Vulkan. Por tamano, cabe en GPUs de consumo como RTX 3090/4090 (24 GB) con holgura, y en GPUs de 8-12 GB con cuantizaciones Q5_K_M o Q6_K.
- Cabe en consumer GPU: si, con las cuantizaciones Q5_K_M y Q6_K.
- Opciones de despliegue: acemusic.cpp (buildcuda.sh, buildvulkan.sh, buildcpu.sh, buildall.sh), servidor web embebido en el puerto 8087, CLI `am-synth`, `am-server` con flags `--encoder`, `--tokenizer` y `--transcriber`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Music-V1-Flash-GGUF | 181M segun metadatos (LM 2B + DiT 2,9B segun model card) | No disponible | ace-music-v1-flash-community-license | GGUF en Hugging Face |
| ACE-Music/ACE-Music-V1-Flash (base) | No disponible | No disponible | No disponible | Hugging Face |
| m-a-p/SheetSage2 | No disponible | No disponible | No disponible | Hugging Face (transcriptor) |
| m-a-p/MERT-v2-FullSong | No disponible | No disponible | No disponible | Hugging Face (encoder de audio) |

No se dispone de informacion suficiente para comparar con alternativas de generacion de musica a texto de otros proveedores.

## Limitaciones y advertencias

- La model card advierte de que no existe cuantizacion Q4: por debajo de Q5 el modelo de lenguaje de codigos musicales deriva.
- El decodificador de audio nunca se cuantiza (F32), ya que sus pesos son el audio; esto incrementa el tamano del conjunto.
- El tokenizer de audio de Flash no es publico; los codigos que produce el tokenizer opcional son una aproximacion, mas cercana cuanto mas coincidan el caption y la letra con la grabacion.
- El encoder VAE no lo publica ACE Music; el incluido es AceSpecEncoderV2 de romananderson, entrenado sobre los latentes del decodificador y sin el refinador de bucle cerrado.
- La licencia ace-music-v1-flash-community-license debe revisarse antes de cualquier uso comercial; no se detallan sus restricciones en la informacion disponible.
- La discrepancia entre los parametros reportados por el Hub (181M) y los de la model card (2B + 2,9B) debe verificarse antes de planificar recursos.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card.
- Limitaciones de contexto: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Serveurperso/ACE-Music-V1-Flash-GGUF
- Repositorio acemusic.cpp: https://github.com/ServeurpersoCom/acemusic.cpp
- Sitio de ACE Music: https://acemusic.ai
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- SheetSage2: https://huggingface.co/m-a-p/SheetSage2
- MERT-v2-FullSong: https://huggingface.co/m-a-p/MERT-v2-FullSong
- Utilidades de encoder: https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- Tokenizer de audio: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer
- py3langid: https://github.com/adbar/py3langid
- Perfil de romananderson: https://huggingface.co/romananderson
