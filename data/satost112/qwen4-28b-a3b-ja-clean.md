# satost112/Qwen4-28B-A3B-ja-clean

## Resumen

Qwen4-28B-A3B-ja-clean es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, desarrollado por satost112 y publicado por la empresa Skill Bridge. Se trata de una variante compactada mediante poda de expertos (de 256 a 192 expertos por capa) cuyo objetivo es reducir la mezcla de idiomas no deseados (caracteres chinos simplificados, hangul y fragmentos en ingles) en las respuestas en japones, manteniendo el modelo base en un tamano que quepa en GPUs de 16 GB.

El modelo conserva la arquitectura MoE del original con aproximadamente 30 mil millones de parametros activos por token, pero reduce el total de parametros residentes en GPU de unos 351 mil millones a unos 276 mil millones. La poda se realizo mediante seleccion de expertos REAP con normalizacion equitativa en siete dominios y destilacion de recuperacion de conocimiento sobre las 40 capas, el mezclador de conexiones hiper y la capa MTP.

Es relevante porque demuestra que es posible ejecutar un modelo MoE de gran tamano con contexto de 16.384 tokens en una unica GPU de 16 GB (con cuantizacion IQ3_M o IQ4_XS) manteniendo una tasa de mezcla de idiomas practicamente nula (0/300 en caracteres chinos simplificados) y una fidelidad a instrucciones comparable al modelo de 35B. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con PLE en primera capa, cuatro flujos residuales paralelos (hyper_connection_mixer) y capa MTP |
| Parametros totales | 48.563.497.619 (dato real de safetensors); aproximadamente 276 mil millones residentes en GPU segun la model card |
| Parametros activos | Aproximadamente 30 mil millones por token |
| Longitud de contexto | 16.384 tokens (medido en las evaluaciones con llama.cpp) |
| Tipos de cuantizacion | IQ3_M, IQ4_XS (GGUF); BF16 en el repositorio principal |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado Qwen4-28B-A3B-ja-clean-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920), un transformer MoE con 256 expertos por capa, una tabla de asociacion de palabras (PLE) en la primera capa, cuatro flujos residuales paralelos combinados mediante hyper_connection_mixer y una capa MTP de predicion anticipada. La compactacion reduce los expertos a 192 por capa (64 eliminados, unos 7.500 millones de parametros) seleccionados mediante REAP con normalizacion equitativa en siete dominios (dialogo japones, razonamiento japones, retencion de lenguas extranjeras, Wikipedia japonesa, Wikipedia inglesa, codigo y matematicas), minimizando la divergencia KL respecto al profesor. La PLE se conserva sin modificaciones.

El entrenamiento de recuperacion de conocimiento (version v2, 2026-12-09) destila la distribucion de salida del modelo de 35B sobre las 40 capas, los expertos compartidos, el enrutador, el hyper_connection_mixer, lm_head y la capa MTP, usando datos de dialogo japones y textos de conocimiento en cuatro dominios (Wikipedia japonesa e inglesa, codigo y matematicas) con ruido de pseudo-cuantizacion 4-bit (--qat-prob 0.5). El manifiesto de expertos conservados esta en compact_pruning_manifest.json y los tensores modificados se documentan en NOTICE.

## Capacidades

- Generacion de texto conversacional en japones e ingles con baja mezcla de idiomas no deseados (0/300 en caracteres chinos simplificados en condiciones estandar).
- Razonamiento de multiples pasos con modo de pensamiento (reasoning_effort configurable, incluido low).
- Conocimiento academico y de cultura general en japones (JMMLU) e ingles (MMLU).
- Generacion de codigo y resolucion de problemas matematicos (dominios incluidos en la destilacion).
- Seguimiento de instrucciones y formato estricto (IFEval 79,85% en 541 preguntas).
- Capacidad de vision y entrada imagen-texto segun los tags del repositorio (image-text-to-text), aunque la model card no detalla el modulo de vision.
- Retencion de tareas en lenguas extranjeras (27/27 en traduccion y generacion en idioma extranjero).
- Compatibilidad con endpoints (tag endpoints_compatible) y con transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multi-turno con contexto de hasta 16.384 tokens y una tasa de mezcla de idiomas practicamente nula, lo que evita respuestas con caracteres chinos o coreanos que rompan la experiencia del usuario.
- Asistentes locales en equipos de 16 GB: con la cuantizacion IQ3_M (12,62 GiB medidos en H200) o IQ4_XS (14,91 GiB), se puede desplegar en una unica GPU consumer de 16 GB para tareas de generacion y resumen sin depender de la nube.
- Generacion de documentacion tecnica bilingue: al conservar el 27/27 en tareas de traduccion y generacion en lenguas extranjeras, sirve para redactar y traducir documentacion entre japones e ingles manteniendo terminologia.
- Procesamiento de conocimiento en japones: con JMMLU del 67,50% y MMLU del 74,18%, es adecuado para responder preguntas de cultura general, resumir articulos de Wikipedia y extraer informacion de textos largos.
- Evaluacion academica y educativa: la capacidad de responder preguntas de opcion multiple en japones e ingles permite construir sistemas de autoevaluacion o generacion de examenes de practica.
- Filtrado y moderacion de contenido en japones: la baja mezcla de idiomas y el buen seguimiento de instrucciones (IFEval 79,85%) permiten clasificar y reescribir textos con formatos estrictos.
- Desarrollo de codigo asistido en entornos con recursos limitados: al incluir codigo en el conjunto de destilacion y caber en 16 GB, se puede integrar en editores o pipelines locales de generacion de codigo.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA H200 con los mismos prompts. Los modelos BF16 se midieron con vLLM (MTP con 3 tokens de anticipacion) y el GGUF IQ4_XS con llama-server.

| Modelo | pfgen-bench | Mezcla chino simplificado (sin pensar, pp=1.5) | Mezcla chino simplificado (sin pensar, pp=0) | Mezcla chino simplificado (pensando) | Retencion lenguas extranjeras |
|---|---:|---:|---:|---:|---:|
| Este modelo (28B, pesos BF16) | 0,7049 | 0/300 (0,0%) | 1/300 (0,3%) | 2/300 (0,7%) | 27/27 |
| Este modelo + guardas de inferencia | 0,7029 | 0/300 (0,0%) | 2/300 (0,7%) | 1/300 (0,3%) | 27/27 |
| GGUF IQ4_XS (4 bit, 14,9 GiB) | 0,6997 | 0/300 (0,0%) | 1/300 (0,3%) | no disponible | 27/27 |
| Qwen4-35B-A3B-ja-clean (35B) | 0,7613 | 5/300 (1,7%) | 1/300 (0,3%) | 7/300 (2,3%) | 27/27 |
| Qwen/Qwen4-35B-A3B (original) | 0,7320 | 138/300 (46,0%) | 113/300 (37,7%) | 175/300 (58,3%) | 27/27 |

| Metrica | Este modelo (28B) | Qwen4-35B-A3B-ja-clean (35B) |
|---|---:|---:|
| JMMLU (extraccion de simbolo) | 67,50% | 74,47% |
| JMMLU (limite 16 tokens, puntuacion bruta) | 67,40% | 72,58% |
| MMLU (extraccion de simbolo) | 74,18% | 75,74% |
| MMLU (limite 16 tokens, puntuacion bruta) | 73,15% | 69,63% |
| IFEval (541 preguntas, coincidencia estricta) | 79,85% (432/541) | 79,67% (431/541) |

## Requisitos de hardware

- VRAM estimada: IQ3_M 12,62 GiB (12.925 MiB) y IQ4_XS 14,91 GiB (15.269 MiB), medidos en H200 con contexto de 16.384 tokens.
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia; cualquier GPU con al menos 16 GB de VRAM para las cuantizaciones GGUF indicadas.
- Cabe en GPU consumer: si, en tarjetas de 16 GB con IQ3_M (uso con pantalla) o IQ4_XS (equipo dedicado sin salida de video). La version BF16 requiere mucha mas memoria y no cabe en consumer.
- Opciones de despliegue: vLLM (usado para las mediciones BF16 con MTP), llama.cpp / llama-server con --lazy-mode on para la carga bajo demanda de la PLE, y transformers. Ollama y TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles de forma explicita; las mediciones se realizaron con MTP de 3 tokens de anticipacion en vLLM y con llama-server para GGUF.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | JMMLU | MMLU | IFEval | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| Qwen4-28B-A3B-ja-clean (este) | ~48,6 B (real safetensors); ~27,6 B en GPU | ~3 B | 16.384 | 67,50% | 74,18% | 79,85% | Apache-2.0 |
| Qwen4-35B-A3B-ja-clean | ~35,1 B en GPU | ~3 B | 16.384 | 74,47% | 75,74% | 79,67% | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (original) | no disponible | ~3 B | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- La poda de 64 expertos por capa reduce el conocimiento enciclopedico en japones: JMMLU cae unos 7,0 puntos respecto al modelo de 35B, y la utilidad general (pfgen-bench) baja de 0,7613 a 0,7049.
- La puntuacion bruta de MMLU con limite de 16 tokens puede ser enganosa: el modelo de 35B genera preambulos que impiden extraer el simbolo en 1.132 preguntas, frente a 195 del modelo de 28B; la comparacion justa es por extraccion de simbolo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en dominios poco representados en la destilacion (Wikipedia japonesa e inglesa, codigo y matematicas).
- La mezcla de idiomas es baja pero no nula: 1/300 con pp=0 y 2/300 en modo de pensamiento; la card indica que las diferencias con el modelo de 35B estan dentro del error muestral.
- El soporte de tool calling, agentes y vision no esta documentado en la model card, aunque los tags incluyen image-text-to-text; conviene validarlo antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se deben conservar LICENSE y NOTICE con la lista de tensores modificados.
- El rendimiento en GPUs de 16 GB depende de la cuantizacion GGUF y de la carga bajo demanda de la PLE (--lazy-mode on); sin esa opcion el consumo de memoria aumenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean
- Version GGUF: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean-GGUF
- Modelo de 35B del mismo autor: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo de entrenamiento, evaluacion y cuantizacion: https://github.com/skill-bridge/qwen4-ja-clean
- Benchmark pfgen-bench: https://github.com/pfnet-research/pfgen-bench
- Sitio del desarrollador: https://skillbridge.co.jp/
