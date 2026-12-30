# slifeisenjoy/vaninet-ala-v2-moe-bilingual

## Resumen
VaniNet-ALA v2-MoE es un modelo de reconocimiento automático del habla (ASR) bilingüe hindi-inglés desarrollado por el usuario slifeisenjoy y publicado en Hugging Face. Se trata de un modelo pequeño, de 37,68 millones de parámetros, entrenado completamente desde cero sin encoder ASR preentrenado ni modelo de lenguaje externo, a partir de 43,6 horas de audio público curado (33,4 h en inglés y 10,2 h en hindi). Emplea una arquitectura propia denominada Anchor-Local Attention combinada con una capa de alimentación directa MoE dispersa top-2 y decodificación CTC.

El modelo es relevante como artefacto de investigación e ingeniería sobre entrenamiento desde cero en contextos de bajos recursos, con una ventana de inferencia muy rápida incluso en CPU. Su alcance es experimental: el propio autor advierte de que no es apto para producción, con tasas de error de palabra del 42,55 % en LibriSpeech test-clean y del 64,15 % en FLEURS-hi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VaniNet-ALA v2-MoE: Anchor-Local Attention + FFN MoE dispersa top-2 + CTC |
| Parámetros totales | 37.682.146 (~37,7 M) |
| Parámetros activos | no disponible (top-2 por capa MoE, número de expertos no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en fp32; entrenamiento en fp16) |
| Idiomas soportados | hindi (`hi`, devanagari) e inglés (`en`, latino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`vaninet_v2_moe_best.pt`, `vaninet_v2_moe_step10000.pt`); 151 MB en fp32 |

Otros datos técnicos: tokenizador BPE a nivel de byte compartido con vocabulario de 512 tokens (`[blank]=0`, `[unk]=1`); tamaño del repositorio 0,3 GB; biblioteca PyTorch.

## Arquitectura y entrenamiento
La arquitectura VaniNet-ALA v2-MoE combina Anchor-Local Attention con una capa de alimentación directa de mezcla de expertos dispersa top-2 y una cabeza de decodificación CTC. El modelo se entrenó desde cero con inicialización aleatoria, sin encoder ASR ni modelo de lenguaje preentrenados y sin ajuste fino posterior.

El entrenamiento se realizó sobre 43,6 horas de audio público curado (13.362 enunciados: 33,4 h en inglés y 10,2 h en hindi), con fuentes que incluyen `google/fleurs`, `openslr/librispeech_asr`, `SPRINGLab/IndicVoices-R_Hindi` y el conjunto de evaluación `VoiceArena/Monsoon_hi_test`. Se ejecutaron 10.000 pasos de optimización con tamaño de lote efectivo de 64, en precisión fp16 sobre una única Tesla T4. El modelo supera a la variante densa `v1` de 19,3 M en todos los conjuntos de evaluación, con reducciones relativas de WER de entre el 4,5 % y el 15,2 %.

## Capacidades
- Reconocimiento automático del habla en hindi (devanagari) e inglés (latino), incluyendo texto mezclado de ambos idiomas.
- Decodificación CTC voraz (greedy) con soporte en el código para búsqueda de haz por prefijos (`--beam-size`).
- Tokenizador BPE a nivel de byte compartido con 512 tokens.
- Inferencia muy rápida: aproximadamente 678–980× tiempo real en una Tesla T4 y 35–40× tiempo real en CPU de portátil (i5-1235U, 6 hilos).
- No soporta reconocimiento de voz en otros idiomas índicos distintos del hindi.
- No dispone de modelo de lenguaje externo, remuestreo ni búsqueda en haz activada por defecto en los resultados publicados.

## Casos de uso
- Transcripción de audio en inglés y hindi en entornos con recursos de cómputo muy limitados: el modelo cabe en 151 MB en fp32 y funciona a 35–40× tiempo real en una CPU de portátil, lo que permite desplegarlo en dispositivos periféricos o sin GPU.
- Prototipado de pipelines ASR bilingües: sirve como base reproducible para experimentar con arquitecturas MoE de bajos recursos y tokenizadores BPE a nivel de byte antes de escalar a corpus mayores.
- Investigación sobre entrenamiento desde cero: permite estudiar el efecto de la atención Anchor-Local y la FFN MoE dispersa top-2 sobre corpus pequeños (43,6 h) sin depender de modelos preentrenados.
- Filtrado preliminar de grabaciones y etiquetado aproximado de audio en un corpus propio: la velocidad de inferencia permite procesar grandes volúmenes de audio para detectar fragmentos con contenido hablado relevantes antes de refinar con un ASR de mayor calidad.
- Generación de transcripciones de referencia provisionales en hindi con devanagari para revisión humana posterior: aunque con errores frecuentes de ortografía, el modelo identifica palabras, nombres y texto mixto hindi-inglés.
- Pruebas de integración de CTC y decodificación por haz en aplicaciones de búsqueda en vivo: el código incluye búsqueda de haz por prefijos (`--beam-size`) para experimentar con compensaciones entre precisión y latencia.
- Evaluación comparativa de modelos pequeños frente a modelos comerciales: sus métricas publicadas (LibriSpeech test-clean, FLEURS-hi y Monsoon-hi) permiten establecer una línea base en estudios de eficiencia.

## Benchmarks y rendimiento
Evaluación completa con decodificación CTC voraz (`beam_size=1`), lote 16, Tesla T4 de 16 GB y texto normalizado. WER, CER y OIWER en porcentaje (menor es mejor). Datos del checkpoint final del paso 10.000.

| Conjunto de evaluación (split) | Idioma | Enunciados | v2-MoE WER | v2-MoE CER | v2-MoE OIWER | v1 WER |
|---|---|---:|---:|---:|---:|---:|
| Curated test (hablantes disjuntos) | en | 407 | 40,84 | 17,63 | — | 48,16 |
| Curated test (hablantes disjuntos) | hi | 94 | 64,56 | 28,96 | 63,99 | 72,14 |
| FLEURS `test` | hi | 418 | 64,15 | 28,75 | 63,06 | 71,24 |
| FLEURS `test` | en | 647 | 68,44 | 33,95 | — | 74,19 |
| LibriSpeech `test-clean` | en | 2.620 | 42,55 | 17,93 | — | 49,11 |
| VoiceArena Monsoon `test` | hi | 753 | 83,23 | 46,53 | 80,39 | 87,13 |

Notas: solo LibriSpeech `test-clean` y FLEURS `en` están entre los 8 conjuntos oficiales del ranking en inglés; el autor no reclama la media oficial de los 8 conjuntos. El checkpoint `vaninet_v2_moe_best.pt` corresponde al paso 9.000 con pérdida de validación 1,1451 frente al paso 10.000 con 1,1471. Resultados de una única semilla de entrenamiento (42), sin barras de error.

Ejemplos de salida reales:
- LibriSpeech test-clean (en): referencia `CONGRATULATIONS WERE POURED IN UPON THE PRINCESS EVERYWHERE DURING HER JOURNEY`; hipótesis `heen gradulations were poort in upon the princess everyw during her journy`.
- FLEURS en (v1): referencia `unfortunately studying traffic flow is difficult because driver behavior cannot be predicted with one-hundred percent certainty`; hipótesis `on unftnly l staying traachit fl is difficul because fv behavir to not be prodiced one huoundred p s cirtain t`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint en fp32 ocupa 151 MB, por lo que el requisito de VRAM es muy reducido (el entrenamiento se realizó en una Tesla T4 de 16 GB en fp16).
- GPU recomendadas: Tesla T4 (rendimiento medido de 678–980× tiempo real); cualquier GPU con al menos 1 GB de VRAM libre es suficiente para inferencia en fp32.
- CPU: funciona en CPU de portátil con 35–40× tiempo real (i5-1235U, 6 hilos), por lo que es viable sin GPU.
- Despliegue: no disponible información sobre integraciones con vLLM, llama.cpp, Ollama o TGI; el autor distribuye los pesos en PyTorch y el código de inferencia propio.
- Latencia y rendimiento: los valores medidos corresponden a la evaluación en T4 (678–980× tiempo real) y en CPU (35–40× tiempo real), con lote 16 y decodificación voraz.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VaniNet-ALA v2-MoE (37,7 M) | 37,7 M | hi, en | no disponible | 42,55 | CC-BY-4.0 | Hugging Face |
| VaniNet-ALA v1 denso | 19,3 M | hi, en | no disponible | 49,11 | CC-BY-4.0 | Hugging Face (referencia del autor) |
| Modelos de mayor escala (Whisper, IndicConformer) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica explícitamente que el modelo está lejos del nivel de precisión de Whisper o IndicConformer y que no es una contribución al Open ASR Leaderboard, por lo que no se ofrecen cifras comparativas de estos modelos en la información disponible.

## Limitaciones y advertencias
- No es apto para producción: 42,55 % de WER en LibriSpeech test-clean y 64,15 % de WER en FLEURS-hi implican errores ortográficos frecuentes, sílabas omitidas y sustituciones.
- Fragmentación de bytes en devanagari (`U+FFFD`): el BPE a nivel de byte de 512 tokens divide muchos caracteres devanagari en varios tokens y la decodificación CTC voraz a veces emite secuencias de bytes incompletas. Aparece en 296–328 de las 418 predicciones de FLEURS-hi y en 461–474 de las 753 de Monsoon-hi, e infla el CER. La corrección prevista es un vocabulario mayor (~4k–8k) o tokens de carácter devanagari, y un decodificador de haz con restricción UTF-8 para la versión v2.1.
- Solo decodificación voraz en las cifras publicadas: sin modelo de lenguaje, sin búsqueda en haz ni remuestreo externo; el código incluye búsqueda de haz por prefijos (`--beam-size`).
- Límites de dominio y datos: entrenado con habla leída (LibriSpeech, FLEURS) y enunciados cortos de IndicVoices-R; el habla conversacional mezclada hindi-inglés (Monsoon) es el conjunto más difícil (83,23 % WER / 80,39 % OIWER) porque el modelo nunca vio audio conversacional.
- Idiomas: solo hindi e inglés; no soporta otras lenguas índicas.
- FLEURS en rinde peor que LibriSpeech (68,44 % frente a 42,55 % de WER) pese a estar en el entrenamiento, por la brevedad de los clips, los nombres propios, la variedad de acentos y la cobertura insuficiente del vocabulario de 512 tokens en subpalabras inglesas.
- Licencia CC-BY-4.0: permite uso comercial siempre que se atribuya la autoría y se indiquen los cambios, y exige compartir bajo la misma licencia; los datos de entrenamiento también son CC-BY-4.0.
- Sin barras de error: los resultados provienen de una única semilla de entrenamiento (42).
- Mejora prevista no medida: el autor anuncia un checkpoint v2.1 para el 20 de enero de 2027, reentrenado sobre ~170–185 h, con expectativas estimadas (LibriSpeech test-clean ≈ 25–32 % WER, FLEURS-hi OIWER ≈ 45–54 %, Monsoon-hi OIWER ≈ 70–77 %) que no son mediciones ni promesas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/slifeisenjoy/vaninet-ala-v2-moe-bilingual
- Directorio de resultados del repositorio: [`results/`](https://huggingface.co/slifeisenjoy/vaninet-ala-v2-moe-bilingual/tree/main/results)
- Datasets citados:
  - https://huggingface.co/datasets/google/fleurs
  - https://huggingface.co/datasets/openslr/librispeech_asr
  - https://huggingface.co/datasets/SPRINGLab/IndicVoices-R_Hindi
  - https://huggingface.co/datasets/VoiceArena/Monsoon_hi_test
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
