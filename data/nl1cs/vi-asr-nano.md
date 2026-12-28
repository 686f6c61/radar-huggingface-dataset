# nl1cs/vi-asr-nano

## Resumen

Vi-ASR-Nano es un modelo de reconocimiento automático del habla (ASR) bilingüe vietnamita-inglés, con soporte explícito para code-switching denso entre ambos idiomas, desarrollado por el usuario nl1cs a partir de `CohereLabs/cohere-transcribe-2.0-nano`. El modelo parte de la arquitectura Cohere ASR v2 (Conformer) y aplica una expansión de decodificador de 4 a 8 capas con preservación funcional, seguida de preentrenamiento de un modelo de lenguaje vietnamita-inglés, destilación de conocimiento desde un profesor y ajuste por refuerzo tipo on-policy Word-Credit MWER.

El checkpoint principal tiene 523,1 millones de parámetros en BF16 (1.073 MB) y alcanza un WER medio del 4,85 % en el leaderboard abierto de ASR vietnamita de Hugging Face, lo que lo sitúa en cuarta posición global por delante de `speechmatics/melia-1` (4,93 %) y `Eliana-ASR-2.0-vi` (5,11 %). Además, el repositorio incluye un checkpoint cuantizado a INT4 mediante QAT con transformada de Hadamard-128 y GPTQ-512 que ocupa 296,94 MB y mantiene un WER medio del 5,09 %, pensado para despliegue en dispositivo con CPU de seis hilos.

Su relevancia actual radica en que ofrece un ASR vietnamita competitivo y desplegable en hardware modesto, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers`, algo poco común en un idioma con menor cobertura de modelos abiertos de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder 24 capas × 768 dimensiones, decoder 8 capas × 1024 dimensiones); tipo `cohere_asr_v2` |
| Parametros totales | 523.108.727 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (raíz) e INT4 W4 QAT+GPTQ con Hadamard-128 (carpeta `w4/`) |
| Idiomas soportados | Vietnamita (`vi`) e inglés (`en`), incluido code-switching vi-en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` en raíz y en `w4/`) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de tipo Conformer con un encoder de 24 capas y dimensión 768 y un decoder de 8 capas y dimensión 1024, derivado de `CohereLabs/cohere-transcribe-2.0-nano`, cuyo decoder original tenía 4 capas. La expansión de 4 a 8 capas se realizó con una técnica de preservación funcional que mantiene el comportamiento inicial antes de continuar el entrenamiento. El checkpoint BF16 ocupa exactamente 1.073.239.668 bytes (1.073,24 MB), mientras que la variante cuantizada W4 ocupa 296.938.526 bytes (296,94 MB) e incluye 376 capas en 4 bits más embeddings atados en 4 bits.

El entrenamiento combina tres etapas según la model card: preentrenamiento de un modelo de lenguaje vietnamita-inglés, destilación de conocimiento desde un profesor y ajuste por refuerzo on-policy con Word-Credit MWER. La variante `w4/` emplea además QAT con STE (straight-through estimator) y transformada de Hadamard-128, seguida de autodestilación y GPTQ con tamaño de bloque 512. No se especifican en la información disponible el número de horas de audio, la composición detallada del dataset ni el profesor utilizado en la destilación.

## Capacidades

- Transcripción de voz a texto en vietnamita y en inglés, con modo de idioma explícito (`vi`) o automático (`auto`).
- Manejo de code-switching denso vietnamita-inglés dentro de una misma intervención, con WER del 3,94 % en el subconjunto `dense_code_switch` de `wild_hard_test` (BF16).
- Modo de transcripción literal configurable mediante el parámetro `transcript_mode="verbatim"` del procesador.
- Decodificación con búsqueda por haz (`num_beams=4`) o greedy, e inferencia por lotes (`b=4` reportado).
- Compatibilidad con el pipeline `automatic-speech-recognition` de `transformers` mediante `AutoModelForSpeechSeq2Seq`.
- Ejecución en CPU con el checkpoint W4: 4,37 veces más rápido que en tiempo real con 6 hilos según la model card.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio no verbal, traducción, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones bilingües vi-en: el modelo procesa audio con alternancia de idiomas dentro de una misma frase, algo habitual en equipos tecnológicos con documentación en inglés y conversación en vietnamita, sin necesidad de forzar un idioma por segmento.
- Subtitulado de contenido audiovisual vietnamita: la ejecución con `num_beams=4` y modo `auto` permite generar transcripciones por lotes de clips cortos con WER del 5,86 % en `MCV vi`, adecuado para subtítulos que se revisan después.
- Atención al cliente telefónica: el checkpoint W4 de 296,94 MB puede desplegarse en CPU de servidor sin GPU y ejecutarse 4,37 veces más rápido que tiempo real en 6 hilos, lo que permite transcribir llamadas en tiempo casi real en infraestructura modesta.
- Aplicaciones móviles o de borde para dictado vietnamita: la variante INT4 ofrece un WER medio del 5,09 % en el leaderboard de HF Open ASR con un tamaño de pesos de 297 MB, viable para dispositivos con memoria limitada.
- Generación de conjuntos de datos de entrenamiento para modelos de lenguaje vietnamitas: la salida literal en modo `verbatim` y la ausencia de salidas vacías (0 `empty outputs` reportados) facilitan el uso de la transcripción como corpus sin limpieza mayor.
- Investigación en ASR con code-switching: el benchmark `wild_hard_test` de 328 clips y los resultados públicos en `bud500`, `cv17`, `giga2`, `lsvsc` y `vivos` sirven como línea base reproducible para comparar técnicas de adaptación de dominio.
- Transcripción de consultas médicas en vietnamita: el conjunto `vietmed` reporta un WER del 12,45 % en BF16, cifra peor que la de dominio general, por lo que sería usarla como apoyo a transcripción con revisión humana y posible ajuste fino adicional.

## Benchmarks y rendimiento

Leaderboard abierto de ASR vietnamita de Hugging Face (FLEURS `vi_vn`, 857 clips; MCV `vi`, 1.367 clips):

| Modelo | Tamano | Modo | FLEURS WER ↓ | MCV WER ↓ | Media HF ↓ | MCV ≤3.5s |
|---|---:|---|---:|---:|---:|---:|
| Nano-8L BF16 (raiz) | 1.073 MB | `vi`, b=4 | 3,89 % | 5,81 % | 4,85 % | 6,47 % |
| Nano-8L BF16 (raiz) | 1.073 MB | `auto`, b=4 | 3,92 % | 5,86 % | 4,89 % | 6,35 % |
| Nano-8L BF16 (raiz) | 1.073 MB | `auto`, b=1 | 4,10 % | 5,92 % | 5,01 % | 6,56 % |
| Nano-8L-V2 W4 QAT (`w4/`) | 297 MB | `vi`, b=4 | 4,10 % | 6,09 % | 5,09 % | 6,56 % |
| Nano-8L-V2 W4 QAT (`w4/`) | 297 MB | `auto`, b=4 | 4,13 % | 6,25 % | 5,19 % | 6,71 % |
| `speechmatics/melia-1` (referencia) | Nube | — | 2,95 % | 6,90 % | 4,93 % | — |
| `Eliana-ASR-2.0-vi` (referencia) | 1.150 MB | greedy | 4,81 % | 5,42 % | 5,11 % | — |
| `cohere-transcribe-2.0-nano` base | 939 MB | `vi`, b=4 | 5,60 % | 9,13 % | 7,37 % | — |

Conjunto congelado `vi-asr-bench` (14 conjuntos de prueba fijados, 31.363 enunciados, WER offline modo `full`, sin LM externo):

| Grupo | BF16 (b=4) | W4 QAT (297 MB, b=4) |
|---|---:|---:|
| Grupo A (bud500, cv17, fleurs, giga2, lsvsc, phoab, vimd, vivos) | 4,35 % | 4,51 % |
| Grupo B (vietmed, domain, massive) | 14,42 % | 14,60 % |

Desglose por conjunto en BF16: `bud500` 1,47 %, `cv17` 5,79 %, `fleurs` 3,86 %, `giga2` 6,70 %, `lsvsc` 4,66 %, `phoab` 0,76 %, `vimd` 6,93 %, `vivos` 4,61 %, `vietmed` 12,45 %, `domain` 23,61 %, `massive` 7,19 %. En W4: `bud500` 1,47 %, `cv17` 6,08 %, `fleurs` 4,05 %, `giga2` 6,92 %, `lsvsc` 4,73 %, `phoab` 0,87 %, `vimd` 7,19 %, `vivos` 4,80 %, `vietmed` 12,56 %, `domain` 23,94 %, `massive` 7,29 %.

Code-switching real (`wild_hard_test`, 328 clips, idioma `auto`): BF16 con b=4 obtiene 4,10 % WER global, 3,94 % en `dense_code_switch` (frente a Gemini y Soniox en 4,18 %) y 3,71 % en `fast_diverse_en` (frente a Soniox en 3,86 %); W4 QAT obtiene 4,28 % WER global.

No se han publicado resultados de benchmarks no relacionados con ASR vietnamita en la información disponible.

## Requisitos de hardware

- Checkpoint BF16 (1.073 MB de pesos): requiere del orden de 2 a 3 GB de VRAM contando activaciones y búfer de audio; puede ejecutarse en GPU de consumo como RTX 4090, RTX 3090 o RTX 4080, y también en CPU con `device_map="cpu"`.
- Checkpoint W4 (297 MB): cabe en CPU sin GPU y en dispositivos de borde; la model card reporta 4,37 veces más rápido que tiempo real con 6 hilos de CPU, aunque no se especifica el modelo de procesador.
- GPU recomendadas para servicio en producción: A100, H100 o L40S para procesamiento por lotes con `b=4` o superior; GPU de consumo para uso local o prototipado.
- Despliegue: vía `transformers` con `AutoModelForSpeechSeq2Seq`; la variante W4 requiere cargar el módulo `restore_w4.py` desde la carpeta `w4/` y no funciona como drop-in estándar. No se menciona compatibilidad explícita con vLLM, llama.cpp, Ollama ni TGI, por lo que no hay confirmación de soporte para esas herramientas.
- Latencia y throughput: no hay cifras de latencia publicadas; el único dato de rendimiento es la relación de 4,37× tiempo real en CPU de 6 hilos para W4.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano pesos | Media HF vietnamita ↓ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Vi-ASR-Nano (BF16) | 523 M | 1.073 MB | 4,85 % | Apache 2.0 | Hugging Face |
| Vi-ASR-Nano (W4 QAT) | 523 M | 297 MB | 5,09 % | Apache 2.0 | Hugging Face |
| `speechmatics/melia-1` | No disponible | No disponible | 4,93 % | No disponible | API en la nube |
| `Eliana-ASR-2.0-vi` | No disponible | 1.150 MB | 5,11 % | No disponible | Hugging Face |
| `cohere-transcribe-2.0-nano` (base) | No disponible | 939 MB | 7,37 % | Apache 2.0 (según modelo base) | Hugging Face |

Frente a `speechmatics/melia-1`, el modelo nube obtiene mejor WER en FLEURS (2,95 % frente a 3,89 %) pero peor en MCV (6,90 % frente a 5,81 %); Vi-ASR-Nano tiene la ventaja de ser local y de pesos abiertos. Frente a Eliana, Vi-ASR-Nano es mejor en media global pero peor en MCV (5,81 % frente a 5,42 %), y su variante W4 ofrece una huella 3,9 veces menor con un WER de 5,09 % ligeramente mejor que el 5,11 % de Eliana. Respecto al modelo base de Cohere, la mejora es de 2,52 puntos porcentuales de WER medio.

## Limitaciones y advertencias

- Cobertura idiomática restringida a vietnamita e inglés; no hay soporte declarado para otros idiomas y el comportamiento en idiomas fuera de estos dos no está documentado.
- El rendimiento en dominios específicos es sensiblemente peor: `domain` llega al 23,61 % de WER y `vietmed` al 12,45 %, por lo que no conviene usarlo sin revisión en jerga técnica o médica.
- No se informan detalles sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinación en silencios o audio ruidoso, aunque la model card declara 0 salidas vacías en los conjuntos evaluados.
- La longitud máxima de contexto y de audio por muestra no está especificada; la API de ejemplo divide el audio con `audio_chunk_index`, lo que sugiere procesamiento por fragmentos, pero el límite no está cuantificado.
- La variante W4 requiere cargar código auxiliar (`restore_w4.py`) y no es un checkpoint estándar de `transformers`; supone una dependencia de mantenimiento adicional en producción.
- El repositorio es muy reciente (creado el 28 de diciembre de 2026) y tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no cuenta con validación de la comunidad.
- Los benchmarks de code-switching (`wild_hard_test`) y `vi-asr-bench` están definidos por el propio autor, por lo que conviene replicarlos de forma independiente antes de tomar decisiones de producción.
- Aunque la licencia es Apache 2.0, si el modelo base de Cohere tuviera restricciones adicionales de uso, habría que verificar la compatibilidad; la información disponible no detalla condiciones adicionales del modelo base.
- No hay cifras publicadas de latencia ni de throughput en GPU, lo que dificulta dimensionar un despliegue de servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nl1cs/vi-asr-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Leaderboard abierto de ASR de Hugging Face: referencia citada en la model card (no se proporciona URL directa)
