# surinatheworld/JVR

## Resumen

JVR es un paquete de perfiles de traduccion para manga japones-vietnamita y ingles-vietnamita construido sobre pesos cuantizados GGUF de la familia Gemma 4 de Google, publicados por el usuario surinatheworld. No se trata de un fine-tune propio: el autor distribuye pesos upstream sin modificar de `google/gemma-4-26B-A4B-it`, `google/gemma-4-E4B-it` y Gemma 4 12B IT QAT (cuantizaciones de Unsloth), junto con prompts de traduccion, glosarios y perfiles de razonamiento acotado.

El repositorio ofrece tres variantes: JVR 9 Quality (basada en Gemma 4 12B IT QAT, ~6,72 GB, para traduccion JA→VI en navegador), JVR 7 (Gemma 4 26B-A4B, ~15,8 GB, maxima calidad) y JVR 7 Lite (Gemma 4 E4B QAT, ~4,2 GB, para portatiles). Su relevancia radica en que permite ejecutar traduccion de manga localmente en el navegador (via Lilyzono) o en CLI con `llama.cpp`, sin depender de APIs en la nube, con soporte de glosarios, guias de pronombres y salida numerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; JVR 7 sobre variante MoE A4B, JVR 7 Lite y JVR 9 sobre modelos densos/QAT) |
| Parametros totales | 25.233.142.046 (metadatos del Hub para el repo; JVR 7 = 26B-A4B, JVR 7 Lite = E4B, JVR 9 = 12B) |
| Parametros activos | ~4B en JVR 7 (Gemma 4 26B-A4B); no aplica en JVR 7 Lite ni JVR 9 |
| Longitud de contexto | No disponible (no se indica en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_XL / UD-Q4_K_XL (E4B, 12B QAT), UD-Q4_K_M (26B); cuantizacion con imatrix |
| Idiomas soportados | Japones (ja), ingles (en), vietnamita (vi) |
| Licencia | Apache-2.0 (declarada en la model card; los metadatos GGUF conservan el campo legacy `gemma`) |
| Formato de pesos | GGUF (partido en 4 shards para JVR 9 Quality; archivo unico para JVR 7 y JVR 7 Lite) |

## Arquitectura y entrenamiento

JVR no entrena pesos nuevos: el autor empaqueta cuantizaciones GGUF upstream de Gemma 4 (Google) generadas por Unsloth, y anade encima un perfil de traduccion compuesto por prompt personalizado, glosarios, guia de pronombres y salida numerada. JVR 7 se apoya en Gemma 4 26B-A4B (arquitectura MoE con ~4B parametros activos), JVR 7 Lite en Gemma 4 E4B IT QAT y JVR 9 Quality en Gemma 4 12B IT QAT. Las cuantizaciones emplean imatrix y formatos UD-Q4_K_XL / UD-Q4_K_M de Unsloth.

La innovacion tecnica del paquete es el "perfil de razonamiento acotado" (`g4_think768`, 768 tokens de razonamiento) que se usa en modo offline para mejorar la calidad de traduccion, frente al modo rapido `g4_fast` (`enable_thinking: false`) empleado en el modo JSON-schema web. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO, ya que no se ha realizado fine-tuning.

## Capacidades

- Traduccion JA→VI y EN→VI de texto de manga y comics, con soporte de OCR de texto japones en el flujo de Lilyzono.
- Traduccion con glosarios personalizados y guia de pronombres (control de registro y terminologia).
- Salida numerada por burbuja (util para reinyectar traducciones en la pagina).
- Modo de razonamiento acotado (768 tokens) para mejorar calidad en modo offline.
- Modo JSON-schema en navegador (`enable_thinking: false`) para integracion web.
- Ejecucion local en navegador (Lilyzono) o via `llama.cpp` (`llama-server` con soporte `gemma4`).
- Capacidades conversacionales heredadas de Gemma 4 IT (el repo esta etiquetado como `conversational`).
- Multilingue limitado a ja, en, vi.

## Casos de uso

- Traduccion de manga en navegador sin nube: con JVR 9 Quality o JVR 7 Lite, el usuario instala el modelo desde Lilyzono y traduce paginas JA→VI localmente, con OCR incluido y sin enviar contenido a servidores externos.
- Traduccion offline por lotes en CLI: usando `llama-server` y `download_model.py`, se pueden procesar capitulos completos de manga en una maquina local, aplicando glosarios por serie para mantener coherencia terminologica.
- Localizacion de comics indie EN→VI: JVR 7 Lite (~4,2 GB) cabe en portatiles con 8 GB de RAM y permite traducir guiones o dialogos de comics en ingles a vietnamita.
- Escaneo y traduccion de revistas japonesas para fansubs: el flujo OCR + traduccion + salida numerada por burbuja encaja con pipelines de fansub que reinyectan texto en la imagen.
- Control de calidad con glosarios: el soporte de glosarios y guia de pronombres permite fijar traducciones canonicas de nombres propios y tratamientos (keigo, pronombres) en series largas.
- Despliegue en estaciones de trabajo con 24 GB de RAM: JVR 7 (26B-A4B, ~15,8 GB) ofrece la maxima calidad (8,25/10 en evaluacion ciega) para estudios de localizacion que priorizan fidelidad sobre velocidad.
- Prototipado de apps web de traduccion: el modo JSON-schema y el perfil `g4_fast` permiten integrar el modelo en interfaces web con respuestas estructuradas.

## Benchmarks y rendimiento

| Variante | Evaluacion | Puntuacion | Notas |
|---|---|---|---|
| JVR 9 Quality (12B QAT) | 40 burbujas JA→VI, juez IA ciego, `llama.cpp` local | 7,75 / 10 | No es evaluacion humana ni medicion en navegador |
| JVR 7 (26B-A4B) | 160 burbujas JA→VI, juez IA ciego | 8,25 / 10 (8,75 en 40 burbujas no vistas) | Modo offline `g4_think768` |
| JVR 7 (26B-A4B) | 160 burbujas JA→VI, modo `g4_fast` | ~7,41 / 10 | `enable_thinking: false` (JSON-schema web) |
| JVR 7 Lite (E4B QAT) | 160 burbujas JA→VI, juez IA ciego | 6,06 / 10 | Modo `g4_fast` |

No hay benchmarks publicados para EN→VI (solo smoke test offline) ni comparaciones directas con otros sistemas de traduccion de manga en la informacion disponible.

## Requisitos de hardware

- JVR 7 Lite (E4B QAT, ~4,2 GB / 3,93 GiB): RAM recomendada ≥ 8 GB; cabe en portatiles y PCs convencionales; apto para GPU consumer con ≥ 6-8 GB de VRAM.
- JVR 9 Quality (12B QAT, 6,72 GB): RAM recomendada ≥ 12 GB; apto para GPU consumer de 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, etc.).
- JVR 7 (26B-A4B, ~15,8 GB / 15,78 GiB): RAM recomendada ≥ 24 GB; en GPU requiere ~16-18 GB de VRAM (RTX 4090 24 GB, A6000, A100/H100 para mayor throughput).
- Despliegue: Lilyzono (navegador, WebGPU/WASM), `llama.cpp` / `llama-server` con soporte `gemma4`, script `download_model.py` del repo `lilyzono-rs/JVR`. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JVR 7 (este repo) | 26B-A4B (MoE, ~4B activos) | No disponible | Traduccion manga JA/EN→VI | Apache-2.0 (declarada) | GGUF en HF, Lilyzono, llama.cpp |
| JVR 9 Quality (este repo) | 12B (QAT) | No disponible | Traduccion manga JA→VI en navegador | Apache-2.0 (declarada) | GGUF en HF, Lilyzono |
| JVR 7 Lite (este repo) | E4B (QAT) | No disponible | Traduccion manga JA/EN→VI en portatil | Apache-2.0 (declarada) | GGUF en HF, Lilyzono |
| Gemma 4 26B-A4B IT (base) | 26B-A4B | No disponible | Modelo generalista conversacional | Gemma (terminos de Google) | HF, Unsloth GGUF |
| Gemma 4 E4B IT (base) | E4B | No disponible | Modelo generalista ligero | Gemma (terminos de Google) | HF, Unsloth GGUF |

No se dispone de datos de benchmarks de traduccion de modelos comparables (por ejemplo, sistemas especializados de traduccion de manga) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un fine-tune: la calidad depende del prompt, glosario y perfil de razonamiento; los pesos son identicos a los de Gemma 4 upstream.
- Las evaluaciones son con juez IA ciego sobre 40-160 burbujas, no evaluaciones humanas; los numeros pueden no trasladarse a produccion.
- EN→VI solo tiene smoke test offline, sin benchmark a escala.
- La licencia declarada es Apache-2.0, pero los metadatos GGUF conservan el campo legacy `gemma`; conviene revisar `LICENSE-JVR-7.txt` y `PROVENANCE.json` antes de uso comercial, ya que los pesos base de Google tienen sus propios terminos.
- El contexto maximo no esta documentado; traducciones de paginas muy densas o capitulos largos pueden requerir troceado.
- Solo cubre ja, en y vi; no hay soporte para otros idiomas.
- El modo de razonamiento acotado (768 tokens) solo esta medido en offline; en navegador se usa `g4_fast`, con menor puntuacion (~7,41/10 en 26B, ~6,06/10 en E4B).
- Riesgo de alucinacion y errores de traduccion en texto OCR ruidoso; no se documentan sesgos especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/surinatheworld/JVR
- Carpeta JVR 9 Quality: https://huggingface.co/surinatheworld/JVR/tree/main/jvr9-quality
- README en vietnamita: https://huggingface.co/surinatheworld/JVR/blob/main/README.vi.md
- App web Lilyzono: https://lilyzono.pages.dev/
- Repositorio CLI/desktop: https://github.com/lilyzono-rs/JVR
- Modelo base 26B-A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base E4B: https://huggingface.co/google/gemma-4-E4B-it
- GGUF 26B (Unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- GGUF E4B QAT (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- GGUF 12B QAT (Unsloth): https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
