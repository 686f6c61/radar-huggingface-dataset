# newpane/nepali-slm-script-vs-tokenizer

## Resumen
`newpane/nepali-slm-script-vs-tokenizer` es una release de investigación de PEFT LoRA con embeddings redimensionados que reúne **21 adaptadores entrenados (21/21) y 4 tokenizadores nepalíes** (~35 GB en total) sobre tres modelos base: `meta-llama/Llama-3.2-3B`, `google/gemma-3-1b-pt` y `HuggingFaceTB/SmolLM2-1.7B`. La publica el autor `newpane` (sagarnewpane) como material complementario de un estudio reproducible sobre adaptación de modelos de lenguaje pequeños (SLM) al nepalí.

El eje del experimento es la pregunta que da título al proyecto: **¿conviene reparar el script (romanización, tokenizador extendido) o el tokenizador?** Para responderla, el autor compara una matriz controlada de condiciones: SFT nativo sin CPT, CPT nativo con el tokenizador original, tokenizador extendido con +8k tokens (reparación por regex frente a `\p{L}+` ingenuo) y tres romanizaciones (SLP1 biyectiva, ASCII limpia e informal). Cada condición se entrena con el mismo presupuesto de 7,5 millones de palabras nepalíes (o 0 CPT + 2k SFT en los controles sin preentrenamiento continuado).

Su relevancia es doble: documenta empíricamente la diferencia de *fertility* por modelo base (Llama-3.2-3B: 3,753 tokens por palabra; Gemma-3-1B: 2,216; SmolLM2-1.7B: 7,792) y publica los artefactos completos para que otros reproduzcan las métricas de BPB, NeCCo rotado, Belebele y latencia/KV asociadas a cada estrategia. Incluye además un piloto de saturación de 15 millones de palabras en SmolLM2 y dos ablaciones sobre Llama-3.2-3B.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptadores PEFT LoRA sobre Llama-3.2-3B, Gemma-3-1B y SmolLM2-1.7B) |
| Parametros totales | 3B (Llama-3.2-3B), 1B (Gemma-3-1B), 1.7B (SmolLM2-1.7B); tamaño de los adaptadores no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se documenta en la información proporcionada) |
| Tipos de cuantizacion | No disponible (los pesos publicados están en safetensors, sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | ne (nepalí, devanagari y romanizado), en (inglés) |
| Licencia | other (sujeta a la licencia de cada base: Llama 3.2 Community License, Gemma Terms of Use, Apache 2.0) |
| Formato de pesos | safetensors (librería `peft`) |
| Librería / pipeline | peft; pipeline no disponible |
| Tamaño del repositorio | 37,5 GB |
| Trabajo | Indexado 2026-12-26; última actualización 2026-12-26; 0 descargas; 0 likes |

## Arquitectura y entrenamiento
El paquete no es un modelo monolítico, sino un conjunto de adaptadores LoRA (PEFT) combinados con **embeddings redimensionados** cuando la condición lo exige (tokenizador extendido con +8k tokens nepalíes). Los adaptadores se aplican sobre tres bases de distinta familia y calidad de tokenización en nepalí, lo que permite aislar el efecto del tokenizador frente al del modelo. La matriz de 3 × 6 condiciones cubre: C1 SFT nativo sin CPT; C2 CPT nativo con el tokenizador original; C3 +8k de vocabulario con reparación por regex (variante `FIXED_v2` con `BOS=128000` y `EOS=128001` para Llama-3.2-3B); C4 romanización SLP1 biyectiva sin pérdida; C5 romanización ASCII limpia; y C6 romanización informal.

En lo referente a datos, cada condición con CPT consume un presupuesto de **7,5 millones de palabras nepalíes** (pasos variables: 853 en C2, 419 en C3 reparado, 661 en C5, 640 en C6, 736 en la ablación naiva), mientras que los controles C1 parten de 0 CPT más 2k de SFT. Se añade un piloto de saturación de **15 millones de palabras en SmolLM2** y dos ablaciones sobre Llama-3.2-3B: una con expansión de vocabulario naiva (`\p{L}+`, 1,76× más tokens de CPT) y otra romanizada con SFT puro. No se documenta composición detallada del dataset, uso de RLHF/DPO ni innovaciones de atención en la información disponible.

## Capacidades
- Generación de texto y continuación en nepalí (devanagari) e inglés, tanto como modelo base adaptado como en modo instructivo tras SFT (2k).
- Modelado de lenguaje y evaluación comparativa de tokenización: métricas de fertility (tokens por palabra), bits-per-byte (BPB) y compresión KV por condición.
- Manejo de nepalí romanizado en tres normalizaciones distintas: SLP1 biyectiva sin pérdida (ida y vuelta devanagari 120/120 sin errores), ASCII limpia e informal (`rom-std` y `rom-nat` con BPB de 0,653 y 0,659 en C6).
- Tokenización reparada con vocabulario ampliado en +8k tokens, con reducción reportada de −41 % en latencia p50 forzada, −53 % en p95 y −52 % en KV real (Llama-3.2-3B, C3).
- Soporte multilingüe limitado al par ne/en; no hay evidencia de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.
- Capacidades de evaluación: scripts, notebooks y aplicación de evaluación ciega por humanos incluidos en el repositorio de GitHub del proyecto.

## Casos de uso
- **Investigación reproducible en adaptación de lenguas de bajos recursos**: el repositorio permite replicar la matriz completa de 21 condiciones para medir cómo varía la fertilidad de tokenización entre modelos y qué estrategia (reparar script o reparar tokenizador) rinde más por presupuesto de cómputo.
- **Construcción de asistentes conversacionales en nepalí con modelos de 1-3B**: los adaptadores C1/C2 (SFT nativo) y C3 (vocabulario extendido) permiten desplegar un SLM económicamente viable que responde en devanagari sobre infraestructura de consumo.
- **Normalización de entrada romanizada para atención al cliente**: las condiciones C5/C6 procesan nepalí escrito en alfabeto latino (muy común en redes sociales) sin inflar la longitud de secuencia, evitando la penalización de fertilidad de los tokenizadores base.
- **Compresión de contexto en producción**: el hallazgo de −52 % de KV real con el tokenizador reparado de +8k hace viable ejecutar conversaciones de contexto amplio en GPUs de gama media, ampliando el número de turnos simultáneos.
- **Cuantificación de calidad de tokenización**: el proyecto sirve como referencia para decidir si merece la pena extender vocabulario (con riesgo de degradar embeddings) o entrenar con CPT nativo, usando BPB y NeCCo rotado como criterios objetivos.
- **Evaluación humana a ciegas de traducciones y respuestas**: la aplicación `nepali-slm-blind-eval.vercel.app` permite comparar respuestas de distintas condiciones sin sesgo de etiqueta, útil para validar modelos antes de pasar a producción.

## Benchmarks y rendimiento
Resultados disponibles en la model card (métricas seleccionadas; el resto no está publicado):

| Modelo / condición | Fertility base (tpw) | BPB | NeCCo rotado | Belebele |
|---|---|---|---|---|
| Llama-3.2-3B C2 dev orig | 3,753 | 0,4628 | 44,74 % | no disponible |
| Llama-3.2-3B C3 repaired +8k FIXED_v2 | no disponible | no disponible | no disponible | no disponible |
| Llama-3.2-3B C5 rom-std | no disponible | no disponible | 39,40 % | no disponible |
| Llama-3.2-3B C6 rom-nat | no disponible | 0,653 (rom-std) / 0,659 (rom-nat) | no disponible | no disponible |
| Llama-3.2-3B ablación naive +8k | no disponible | no disponible | 44,12 % | no disponible |
| Gemma-3-1B C2 dev orig | 2,216 | 0,4873 | no disponible | 30,56 % |
| Gemma-3-1B C3 extended +8k | no disponible | no disponible | no disponible | 30,78 % |
| SmolLM2-1.7B (baseline) | 7,792 | no disponible | no disponible | no disponible |

Métricas adicionales reportadas: C3 Gemma alcanza el menor KV (8,33 MB) y un Cls de 0,5346; C3 Llama reduce −41 % la latencia p50 forzada y −53 % la p95. No hay resultados publicados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 6-8 GB en fp16/bf16 para un modelo de 3B (Llama-3.2-3B), 2-4 GB para 1-1,7B (Gemma-3-1B, SmolLM2-1.7B); los adaptadores LoRA ocupan además el tamaño del repositorio pero solo se superponen los pesos adaptados, no duplican los pesos base por condición.
- GPU recomendadas: A100 40/80 GB, H100 y L40S para entrenamiento o evaluación por lotes; RTX 4090/3090 para inferencia en fp16 de modelos de 1-3B.
- Cabe en GPU de consumo en 1-3B con 8-12 GB de VRAM; los adaptadores con vocabulario extendido pueden necesitar un margen extra por la matriz de embeddings.
- Opciones de despliegue: peft + transformers para cargar los adaptadores; vLLM o TGI para servido con soporte de LoRA (verificar compatibilidad); llama.cpp u Ollama únicamente si se fusionan los adaptadores en el modelo base y se convierten a GGUF, no documentado en esta release.
- Latencia y throughput: se reportan mejoras relativas del tokenizador reparado (C3 Llama) con reducciones del 41 % y 53 % en p50/p95 forzadas y −52 % de KV; throughput absoluto no disponible.

## Comparativa con modelos similares
| Aspecto | Este paquete (adaptadores nepalíes) | Llama-3.2-3B base (instruct) | Gemma-3-1B base | SmolLM2-1.7B base |
|---|---|---|---|---|
| Parámetros | 1B-3B según base + LoRA | 3B | 1B | 1,7B |
| Contexto | No disponible | 128k (heredado) | 32k (heredado) | 8k (heredado) |
| Necesidad de tokenizador nepalí | Incluida (+8k) | Fertilidad 3,753 tpw | Fertilidad 2,216 tpw | Fertilidad 7,792 tpw |
| Licencia | other (sujeta a la base) | Llama 3.2 Community License | Gemma Terms of Use | Apache 2.0 |
| Disponibilidad | Repositorio de 37,5 GB con adaptadores por condición | Público en HF | Público en HF | Público en HF |

## Limitaciones y advertencias
- **Licencias compuestas**: el repositorio declara `other`; el uso comercial queda restringido a lo que permitan la Llama 3.2 Community License y las Gemma Terms of Use, además de la licencia del propio proyecto. Revisar cada base antes de producción.
- **Sesgos y dominio**: los datos de entrenamiento son 7,5-15 millones de palabras nepalíes sin caracterización pública del dominio; la cobertura temática, los registros y las variantes dialectales del nepalí no están documentadas.
- **Riesgo de alucinación**: son modelos de 1-3B con SFT ligero (2k ejemplos), con la consiguiente probabilidad de confabulación en hechos y terminología técnica, incrementada por la escasez de datos nepalíes en las bases originales.
- **Limitaciones de idioma**: solo ne y en; no hay datos sobre capacidad multilingüe más allá de estas dos lenguas, ni sobre robustez en variedades fuera de la norma estándar.
- **Caveats de tokenización**: la expansión de vocabulario naiva con `\p{L}+` consume 1,76× más tokens de CPT; la versión reparada `FIXED_v2` reasigna `BOS` y `EOS` y requiere atención a la configuración del tokenizador al cargar.
- **Repositorio masivo**: 37,5 GB para 21 adaptadores hace inviable su descarga íntegra en entornos con recursos limitados; conviene tomar solo la subcarpeta de la condición deseada.
- **Madurez**: proyecto con 0 descargas y 0 likes, de fecha reciente (diciembre de 2026), sin validación externa; tratarlo como trabajo de investigación más que como modelo de producción.

## Enlaces
- Hugging Face: https://huggingface.co/newpane/nepali-slm-script-vs-tokenizer
- Repositorio GitHub: https://github.com/sagarnewpane/nepali-slm-script-vs-tokenizer
- Demo de evaluación ciega: https://nepali-slm-blind-eval.vercel.app
- Carpeta Llama-3.2-3B: https://huggingface.co/newpane/nepali-slm-script-vs-tokenizer/tree/main/llama-3.2-3b
- Carpeta Gemma-3-1B: https://huggingface.co/newpane/nepali-slm-script-vs-tokenizer/tree/main/gemma-3-1b
- Carpeta SmolLM2-1.7B: https://huggingface.co/newpane/nepali-slm-script-vs-tokenizer/tree/main/smollm2-1.7b
- Carpeta de tokenizadores: https://huggingface.co/newpane/nepali-slm-script-vs-tokenizer/tree/main/tokenizers
