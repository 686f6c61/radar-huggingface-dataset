# stevyhacker/Qwen3-ASR-1.7B-LokalBot-GGUF

## Resumen

Qwen3-ASR-1.7B-LokalBot-GGUF es una cuantización Q8_0 en formato GGUF del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B, ajustada por Stevan Bogosavljević para el proyecto LokalBot. El objetivo es la transcripción de reuniones y el dictado por voz en dispositivo (on-device) mediante `llama.cpp` y `llama-server`, con especial énfasis en las lenguas eslavas del sur (serbio, croata y bosnio) y en el cambio de código (code-switching) entre idiomas.

El modelo se distribuye como par de ficheros: un decodificador GGUF Q8_0 de 2,165 GB y un `mmproj` (codificador de audio y proyector) Q8_0 de 355,7 MB, con un total combinado de descarga de 2,52 GB. La versión recomendada (v3) aplica LoRA sobre el decodificador (r=32) y sobre las cuatro capas superiores del `audio_tower` más el proyector (r=16), con una tasa de aprendizaje acústica diferencial de 0,4× y un factor de escala de 1,15.

Su relevancia actual radica en que ofrece una alternativa abierta (licencia Apache 2.0) y ejecutable en hardware de consumo para transcripción multilingüe con buen comportamiento en silencios, ruido ambiente y vocabulario personalizado, aspectos críticos en dictado real y en reuniones con micrófono lejano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR multimodal (decodificador tipo transformer + `audio_tower` y proyector `mmproj`), ajustado con LoRA |
| Parametros totales | No disponible de forma verificada (el identificador indica 1.7B; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada) |
| Idiomas soportados | en, sr, hr, bs, de, fr, es, ru, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador + `mmproj`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-1.7B y se ajusta mediante LoRA en dos componentes: el decodificador (r=32) y las cuatro capas superiores del `audio_tower` junto con el proyector (r=16), con una tasa de aprendizaje acústica diferencial de 0,4× y un factor de escala de 1,15 en la versión v3. La versión v2 solo ajusta el decodificador y es compatible con el `mmproj` original sin modificar.

El entrenamiento se realizó exclusivamente con corpus de voz públicos con licencias CC0 y CC-BY-4.0: `google/fleurs` (train), `classla/ParlaSpeech-RS` (train, CC-BY-4.0), `facebook/voxpopuli` en hr/en (train, CC0), `edinburghcstr/ami` en ihm/sdm (train, CC-BY-4.0), además de datos sintéticos libres de licencia de ruido, reverberación, silencio y cambio de código. No se emplearon corpus CC-BY-SA, no comerciales ni grabaciones privadas de usuarios, y los conjuntos de entrenamiento son estrictamente disjuntos de los de desarrollo, holdout y AMI-400. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en diez idiomas: inglés, serbio, croata, bosnio, alemán, francés, español, ruso, japonés y chino.
- Cambio de código (code-switching) entre idiomas, con evaluación específica en pares sr+en y en+de.
- Dictado por voz con vocabulario personalizado (custom vocabulary biasing) y resistencia a distractores.
- Abstención limpia ante silencios y ruido ambiente: 100,0% de tasa de abstención limpia en la versión v3, sin ecos del prompt ni palabras alucinadas.
- Transcripción de reuniones en micrófono cercano (ihm) y en campo lejano (sdm) según los conjuntos de evaluación AMI.
- Compatibilidad con `llama.cpp` / `llama-server` y con endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo puede transcribir dictado en tiempo real con abstención limpia ante silencios y ruido, lo que evita inserciones espurias de texto en el editor; su tasa de abstención del 100,0% en v3 lo hace adecuado para este escenario.
- Transcripción de reuniones con micrófono lejano: con un WER del 24,41% en el conjunto AMI sdm (campo lejano), el modelo sirve para actas automáticas de reuniones grabadas con micrófono de sala, donde la captura no es óptima.
- Subtitulado y transcripción de contenido en lenguas eslavas del sur: con un WER del 17,79% en auto y 17,59% con idioma fijado a hr en el holdout ciego, es adecuado para contenido en serbio, croata y bosnio.
- Atención al cliente o grabaciones con cambio de código: el WER del 12,81% en el holdout ciego de code-switching (sr+en, en+de) lo hace viable para conversaciones bilingües donde el hablante alterna idiomas.
- Integración en pipelines de CI/CD o procesado por lotes: al ejecutarse sobre `llama.cpp` con un rendimiento de 31,24× tiempo real en Apple M4 Max, puede procesar lotes de audio en servidores sin GPU dedicada.
- Aplicaciones de privacidad en dispositivo: al ser un GGUF Q8_0 de 2,52 GB combinados, puede desplegarse localmente sin enviar audio a la nube, lo que encaja en escenarios con requisitos de confidencialidad.
- Biasing de vocabulario técnico o de dominio: con un 100,0% de recuerdo de términos objetivo y un 4,00% de WER en el conjunto de vocabulario personalizado, es útil para transcripción de jerga médica, legal o técnica.

## Benchmarks y rendimiento

Evaluación comparativa frente a `ggml-org/Qwen3-ASR-1.7B-GGUF` (stock) con decodificación greedy idéntica (`temperature=0`, `top_k=1`, `repeat_penalty=1.0`) en Apple M4 Max con `llama-server` de LokalBot. El holdout ciego consta de 466 clips y el conjunto AMI ampliado de 400 clips (200 ihm + 200 sdm).

| Prueba | Stock Q8_0 | v2 (s=1.0, enc congelado) | v3 (s=1.15, top-4 enc) | Δ v3 vs Stock |
|---|---:|---:|---:|---:|
| Eslavo del sur (sr/hr/bs) WER auto | 24,64% (1,48% nl) | 17,96% (0,13% nl) | 17,79% (0,06% nl) | -6,85 pp |
| Eslavo del sur (sr/hr/bs) WER hr fijado | 24,60% (0,24% nl) | 18,00% (0,15% nl) | 17,59% (0,06% nl) | -7,01 pp |
| Croata fuera de dominio (VoxPopuli hr) auto / hr | 24,95% / 22,59% | 18,86% / 19,65% | 19,06% / 18,66% | -5,89 / -3,93 pp |
| Code-switching (sr+en, en+de) WER | 37,12% (0,18% nl) | 14,39% (0,00% nl) | 12,81% (0,09% nl) | -24,31 pp |
| Tasa de abstención limpia en silencio/ruido | 8,3% (16 eco, 123 palabras) | 100,0% (0 eco, 0 palabras) | 100,0% (0 eco, 0 palabras) | +91,7 pp |
| Vocabulario personalizado: recuerdo / WER | 86,7% / 9,00% | no disponible | 100,0% / 4,00% | +13,3 pp / -5,00 pp |
| WER con distractores | 13,83% | no disponible | 11,35% (0 inyecciones falsas) | -2,48 pp |
| Idiomas de guarda (en/de/fr/es/ru) WER | 4,35% | no disponible | 4,53% | +0,18 pp |
| AMI Meetings ihm (200 clips) | 10,24% (0/200 vacíos) | no disponible | 9,79% (0/200 vacíos) | -0,45 pp |
| AMI Meetings sdm (200 clips) | 26,08% | 26,04% | 24,41% | -1,67 pp |
| Rendimiento (tiempo real) en holdout / AMI-400 | 28,53× / 31,34× | no disponible | 31,24× / 31,69× | +2,71× / +0,35× |

Además, en el conjunto de desarrollo de code-switching la v3 obtiene un 6,10% de WER, y en croata fuera de dominio un 14,17%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB para el decodificador Q8_0 (2,165 GB) más el `mmproj` (355,7 MB), con overhead adicional de contexto y buffers de `llama.cpp`; el dato exacto de VRAM no está documentado.
- GPU recomendadas: no se documentan GPU concretas; las pruebas se realizaron en Apple M4 Max con Metal.
- Cabe en GPU de consumo: sí, por tamaño (2,52 GB de pesos combinados) es compatible con GPU de consumo con al menos 4 GB de VRAM, aunque no se proporcionan mediciones específicas por modelo.
- Opciones de despliegue: `llama.cpp` y `llama-server` (probado con la versión vendorizada de LokalBot); etiqueta `endpoints_compatible` en Hugging Face.
- Latencia y throughput: 31,24× tiempo real en holdout y 31,69× en AMI-400 sobre Apple M4 Max con Metal, frente a 28,53× y 31,34× del modelo stock.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-LokalBot-GGUF (v3) | 1.7B (no verificado) | no disponible | 17,79% WER eslavo del sur; 12,81% code-switching; 100% abstención limpia | Apache 2.0 | GGUF en Hugging Face |
| ggml-org/Qwen3-ASR-1.7B-GGUF (stock) | 1.7B (no verificado) | no disponible | 24,64% WER eslavo del sur; 37,12% code-switching; 8,3% abstención limpia | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-ASR-1.7B (base) | 1.7B (no verificado) | no disponible | no disponible en la información proporcionada | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a las lenguas eslavas del sur y al code-switching; en los idiomas de guarda (en/de/fr/es/ru) el WER empeora ligeramente respecto al stock (+0,18 pp), por lo que no es la mejor opción si el uso principal es inglés o europeo occidental.
- El rendimiento en campo lejano (AMI sdm, 24,41% WER) sigue siendo notablemente peor que en micrófono cercano (AMI ihm, 9,79% WER); en entornos ruidosos o con micrófono de sala la precisión cae de forma significativa.
- El modelo puede alucinar en silencios o ruido si no se usa la abstención limpia; la mejora del 100% depende del prompt de producción y de la versión v3 con `mmproj` ajustado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- El recuento de parámetros no está verificado; el tamaño de pesos y la VRAM no deben inferirse del identificador 1.7B.
- No se documentan datos sobre sesgos, contexto máximo ni comportamiento en audio de larga duración.
- La versión v2 requiere el `mmproj` original sin modificar; mezclar ficheros de v2 y v3 puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Qwen3-ASR-1.7B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- GGUF stock de referencia: https://huggingface.co/ggml-org/Qwen3-ASR-1.7B-GGUF
- Repositorio LokalBot: https://github.com/stevyhacker/LokalBot
- Perfil del autor: https://stevan.bogosavljevic.me/
- X del autor: https://x.com/stevyhacker
- LinkedIn del autor: https://www.linkedin.com/in/stevan-bogosavljevic/
