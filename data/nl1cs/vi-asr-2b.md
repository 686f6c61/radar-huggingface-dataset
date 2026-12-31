# nl1cs/vi-asr-2b

## Resumen

`nl1cs/vi-asr-2b` es un modelo de reconocimiento automático del habla (ASR) bilingüe vietnamita-inglés, con especial atención al code-switching denso entre ambos idiomas, publicado por el usuario `nl1cs` en Hugging Face. Está construido como un fine-tune de `CohereLabs/cohere-transcribe-2.0` y cuenta con 2.164.046.199 parámetros según los metadatos del Hub. La arquitectura es un encoder Conformer de 48 capas y dimensión 1280, junto a un decoder Transformer de 8 capas y dimensión 1024.

El modelo resuelve un problema concreto: la transcripción precisa de audio vietnamita con mezcla frecuente de términos en inglés, un escenario habitual en entornos técnicos, comerciales y de atención al cliente en Vietnam. La relevancia actual radica en que el repositorio distribuye tres formatos listos para producción: pesos BF16 estándar para `AutoModelForSpeechSeq2Seq`, una versión INT4 GPTQ de 1152 MB y un bundle Core ML precompilado de 698,5 MB que ejecuta el 100 % de sus operaciones en la Apple Neural Engine.

Con decodificación greedy pura (`num_beams=1`), el checkpoint BF16 reporta un WER medio del 3,50 % en el conjunto de evaluación vietnamita de Hugging Face Open ASR Leaderboard, superando a la API de referencia `speechmatics/enhanced` (3,83 %) y al modelo base `CohereLabs/cohere-transcribe-2.0` (4,44 %), según los datos publicados por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (48 capas x 1280 dim) + decoder Transformer (8 capas x 1024 dim) |
| Parametros totales | 2.164.046.199 (~2,15 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (raiz), W4 GPTQ con Hadamard-128 y embeddings ligados en 4 bits (`w4/`), Core ML precompilado (`ane/`) |
| Idiomas soportados | Vietnamita (`vi`), ingles (`en`), con code-switching denso vi-en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 e INT4) y bundle Core ML `.mlmodelc` |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder de tipo seq2seq para ASR. El encoder es un Conformer de 48 capas con dimensión oculta de 1280, que combina capas de auto-atención con convoluciones para modelar dependencias locales y globales del audio. El decoder es un Transformer autorregresivo de 8 capas y dimensión 1024, encargado de generar la transcripción token a token. El checkpoint raiz se etiqueta internamente como `v3-lm-rl`, lo que sugiere una fase final de ajuste mediante reinforcement learning orientada a modelado de lenguaje, aunque la model card no detalla la composición del dataset de entrenamiento, el numero de tokens ni los hiperparametros usados.

Las innovaciones distribuidas en el repositorio se centran en la eficiencia de despliegue. La variante `w4/` aplica cuantizacion GPTQ de 4 bits con transformada de Hadamard de bloque 128 y grupo de cuantizacion 512, con 664 capas cuantizadas y embeddings ligados en 4 bits, reduciendo el peso a 1152 MB con una perdida de WER de solo 0,18 puntos. La variante `ane/` convierte el modelo a Core ML y reparte las 9423 operaciones (100 %) en el Neural Engine, sin uso de CPU ni GPU, con 8 programas compilados (`front`, `enc_00`–`enc_40`, `dec`). Ademas, el repositorio incluye un proyecto Core ML pensado para iPhone, correspondiente al modelo hermano `nl1cs/vi-asr-nano` (citado en la model card como proyecto Core ML para iPhone; no se dispone de sus especificaciones en la informacion proporcionada).

## Capacidades

- Transcripcion de voz a texto (ASR) en vietnamita e ingles, con manejo explicito de code-switching vi-en denso.
- Deteccion automatica de idioma cuando se usa el modo `auto` de decodificacion.
- Inferencia con decodificacion greedy (`num_beams=1`), lo que simplifica el despliegue y reduce coste computacional.
- Compatibilidad drop-in con `AutoModelForSpeechSeq2Seq` de `transformers` para la variante raiz.
- Ejecucion local en dispositivos Apple mediante Core ML y Neural Engine (variante `ane/`).
- Ejecucion en CPU o GPU de bajo consumo mediante la variante cuantizada `w4/` de 1,15 GB.
- Soporte de audio degradado por telefono y de acentos regionales, segun los conjuntos de evaluacion reportados (`wild_hard_test`: 3,86 % WER con degradacion telefonica).
- Robustez en clips cortos (hasta 3,5 segundos), con 3,59 % WER en esa franja segun la model card.
- No se menciona soporte de vision, audio multimodal ni tool calling en la informacion disponible.

## Casos de uso

- Atencion al cliente en Vietnam: transcripcion de llamadas y chats de voz donde los agentes mezclan vietnamita con terminos tecnicos en ingles; el modelo maneja code-switching con 3,19 % WER en el conjunto `dense_code_switch` publicado por el autor.
- Subtitulado y transcripcion de reuniones tecnicas: con 2,15 B parametros y WER del 3,02 % en FLEURS `vi_vn`, es adecuado para generar actas o subtitulos de reuniones con terminologia en ingles sin postprocesado pesado.
- Aplicaciones moviles offline en iOS: la variante `ane/` de 698,5 MB ejecuta el 100 % de operaciones en Neural Engine y alcanza 21,99x RTFx en Apple M4, lo que permite transcripcion local sin conectividad.
- Servicios de transcripcion en produccion con GPUs de consumo: la variante `w4/` de 1152 MB cabe en tarjetas de 4-8 GB y mantiene un WER medio del 3,68 %, lo que habilita despliegues economicos frente a APIs en la nube.
- Analisis de llamadas de call center a gran escala: permite transcribir lotes masivos de audio vietnamita con acentos regionales (1,96 % WER en `regional_accents`) para analitica de calidad y deteccion de fraude.
- Pipelines de accesibilidad: generacion de subtitulos en tiempo real para contenido en vietnamita-ingles con latencia baja (6,10 ms/token en decoder sobre M4 ANE).
- Investigacion en ASR bilingue: al estar bajo Apache 2.0 y con checkpoints cuantizados documentados con SHA-256, sirve como base reproducible para estudios de code-switching.

## Benchmarks y rendimiento

### Hugging Face Open ASR Leaderboard (vietnamita, greedy `num_beams=1`)

| Modelo | Tamano | FLEURS WER | MCV WER | Media HF | Salidas vacias |
|---|---:|---:|---:|---:|---:|
| `nl1cs/vi-asr-2b` BF16 (raiz) | 4328 MB | 3,02 % | 3,99 % | 3,50 % | 0 |
| `nl1cs/vi-asr-2b` W4 GPTQ (`w4/`) | 1152 MB | 3,11 % | 4,25 % | 3,68 % | 0 |
| `nl1cs/vi-asr-2b` Core ML ANE (`ane/`) | 698,5 MB | 3,20 % | 5,10 % | 4,15 % | 0 |
| `speechmatics/enhanced` (API) | - | 4,96 % | 2,70 % | 3,83 % | - |
| `gemini/gemini-transcribe-1` (API) | - | 2,10 % | 6,64 % | 4,37 % | - |
| `CohereLabs/cohere-transcribe-2.0` (open) | 4295 MB | 2,83 % | 6,05 % | 4,44 % | - |
| `speechmatics/melia-1` (API) | - | 5,93 % | 3,94 % | 4,93 % | - |
| `Eliana-ASR-2.0-vi` (open) | 1150 MB | 5,12 % | 5,09 % | 5,11 % | - |

### Code-switching y panel de desarrollo

| Conjunto | Variante | WER |
|---|---|---:|
| `wild_hard_test` (328 clips, clean) | BF16 raiz | 3,26 % |
| `wild_hard_test` (dense_code_switch) | BF16 raiz | 3,19 % |
| `wild_hard_test` (regional_accents) | BF16 raiz | 1,96 % |
| `wild_hard_test` (noisy_realworld) | BF16 raiz | 3,35 % |
| `wild_hard_test` (phone-degraded) | BF16 raiz | 3,86 % |
| `wild_hard_test` (clean) | W4 GPTQ | 3,36 % |
| Panel 7 dominios (n=4431) | ANE | 5,57 % explicito / 5,65 % auto |
| `fleurs_vi_validation` (n=361) | ANE | 2,99 % |
| `fleurs_en_validation` (n=250) | ANE | 3,18 % |

Datos publicados por el autor en la model card; no se dispone de verificacion independiente en la informacion proporcionada.

## Requisitos de hardware

- Variante BF16 (raiz): 4328,32 MB de pesos; en inferencia se recomienda al menos 6-8 GB de VRAM considerando activaciones y cache.
- Variante W4 GPTQ: 1152,31 MB de pesos; cabe en GPUs de consumo de 4-8 GB como RTX 3050, RTX 4060 o RTX 4090, asi como en CPU con suficiente RAM.
- Variante Core ML ANE: 698,51 MB; disenada para Apple Silicon (M4 documentado: 0,34 s de carga en caliente, 21,99x RTFx en FLEURS vi, 234,5 ms de encoder y 6,10 ms/token de decoder).
- En Apple M4, la variante ANE alcanza 11,12x RTFx en clips cortos de MCV y 20,78x-20,92x RTFx en validaciones FLEURS.
- Opciones de despliegue: `transformers` (`AutoModelForSpeechSeq2Seq`) para la raiz, servidores tipo vLLM/TGI no confirmados en la informacion disponible, llama.cpp/Ollama no mencionados, Core ML Runtime para la variante ANE.
- GPUs recomendadas: cualquier GPU consumer con al menos 4 GB para `w4/`; A100/H100 no son necesarios y no se reportan rendimientos especificos en esa clase de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER medio HF vi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nl1cs/vi-asr-2b` (BF16) | 2,15 B | vi, en | 3,50 % | Apache 2.0 | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0` | ~2,15 B | no disponible | 4,44 % | no disponible | Hugging Face |
| `Eliana-ASR-2.0-vi` | ~1,15 B | vi | 5,11 % | no disponible | Hugging Face |
| `speechmatics/enhanced` | API propietaria | no disponible | 3,83 % | propietaria | API comercial |
| `gemini/gemini-transcribe-1` | API propietaria | no disponible | 4,37 % | propietaria | API comercial |

Comparado con el modelo base, el fine-tune reduce el WER medio de 4,44 % a 3,50 % y proporciona variantes cuantizadas y Core ML listas para produccion. Frente a las APIs comerciales, la media del modelo BF16 (3,50 %) supera a `speechmatics/enhanced` (3,83 %) y a Gemini (4,37 %), aunque Gemini obtiene el mejor WER en FLEURS (2,10 %) y `speechmatics/enhanced` el mejor en MCV (2,70 %), diferencias atribuibles al dominio de cada conjunto y no al rendimiento global. En `Eliana-ASR-2.0-vi`, el modelo de `nl1cs` mejora 1,61 puntos en media, aunque con un tamano de pesos casi el doble.

## Limitaciones y advertencias

- Solo cubre vietnamita e ingles; el code-switching con otros idiomas no esta documentado ni evaluado.
- Los benchmarks publicados son autoinformados por el autor del modelo y no consta validacion independiente en la informacion disponible.
- Los resultados de MCV del checkpoint ANE (5,10 %) son sensiblemente peores que en FLEURS (3,20 %), lo que sugiere degradacion en clips mas cortos o vocabulario especifico.
- El modelo base procede de `CohereLabs/cohere-transcribe-2.0`; sus sesgos heredados (acentos, genero, vocabulario tecnico) no estan documentados.
- Riesgo de alucinacion tipico en ASR en audio muy ruidoso o con musica de fondo: solo se reporta WER del 3,86 % con degradacion telefonica, sin tasa de alucinacion.
- Los embeddings ligados en 4 bits y la cuantizacion GPTQ pueden degradar terminologia tecnica poco frecuente.
- La variante Core ML esta limitada a Apple Silicon; no se documenta soporte en otros aceleradores.
- Uso comercial permitido por Apache 2.0, pero conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- Los datos SHA-256 de los checkpoints estan en la model card, lo que facilita la integridad pero exige verificacion manual en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nl1cs/vi-asr-2b
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo hermano: https://huggingface.co/nl1cs/vi-asr-nano
- Metadatos de la variante ANE: `ane/stats.json` (referenciado en la model card del repositorio)
- No se proporcionan enlaces a papers, blogs ni repositorios adicionales en la informacion disponible.
