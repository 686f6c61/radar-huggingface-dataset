# WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3 es un artefacto GGUF cuantizado de forma mixta del modelo Qwen3.8-Flash-Next, publicado por el usuario WaveCut. No es un modelo original: es una conversion del GGUF de Unsloth (Qwen3.8-Flash-Next-GGUF, variante Dynamic v3.1 UD-IQ3_XXS) empaquetada para NInfer-all, un fork del motor de inferencia NInfer mantenido por iamwavecut. El modelo subyacente es un mixto de expertos (MoE) de 125.000 millones de parametros con unos 6.000 millones activos por token, disenado para tareas de imagen-texto-a-texto.

La relevancia de este artefacto es de nicho pero concreta: permite ejecutar un MoE de 125B en una unica GPU consumer, orientado explicitamente a RTX 5090, mediante cuantizacion mixta agresiva (IQ2_S, IQ3_XXS, IQ4_NL, Q2_0 segun capa y proyeccion) y decodificacion especulativa con MTP y un drafter DFlash2. El repositorio ocupa 58,7 GB e incluye torre de vision, bloque MTP y drafter.

Advertencia importante: el artefacto solo funciona en NInfer-all; las builds estandar de NInfer lo rechazan. No es un GGUF portable a llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas, 512 expertos enrutados por capa (10 activos por token), 12 capas de atencion dispersa (QSA) y 36 capas Gated DeltaNet; incluye bloque MTP |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (~6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por tensor: gate/up IQ2_S (26 capas), IQ3_XXS (21), IQ4_XS (1); down IQ4_NL (45), Q2_0 (3); shared experts down Q8_0, gate/up Q6_K (47) y Q8_0 (1); QSA Q6_K; Gated DeltaNet Q6_K (una capa Q8_0); output head y token table Q6_K; router BF16; hyper-connections Q8_0; torre de vision BF16; MTP Q8_0; drafter DFlash2 Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF con bloques ggml por tensor, empaquetado para NInfer v3 (NInfer-all); incluye mmproj-BF16.gguf (0,9 GB), MTP Q8_0 (2,8 GB) y drafter DFlash2 Q4_0 (339 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 125B con 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token, lo que da unos 6B parametros activos. La arquitectura combina dos tipos de capa: 12 capas de atencion dispersa (QSA, con indexador en BF16) y 36 capas Gated DeltaNet, un mecanismo de atencion lineal recurrente. Ademas incorpora proyecciones de hyper-connection y un bloque MTP (multi-token prediction) para decodificacion especulativa.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO: la model card del artefacto no los detalla. La innovacion tecnica destacable de este artefacto es el propio proceso de cuantizacion: conserva bloque a bloque los tipos ggml del GGUF de Unsloth (solo las matrices de inyeccion de hyper-connection se recuantizan de F32 a Q8_0) y el motor multiplica los bloques in situ. Se anaden decodificacion especulativa con DFlash2 (drafter de incoai en Q4_0) y una tabla n-gram externa referenciada por hash SHA-256.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 125B con solo ~6B activos por token.
- Procesamiento de imagen y video: el repositorio incluye la torre de vision en BF16 (0,9 GB) y las configuraciones de preprocesador de imagen y video del checkpoint; pipeline image-text-to-text.
- Decodificacion especulativa: bloque MTP (2,8 GB, Q8_0) y drafter DFlash2 (339 MB, Q4_0) para acelerar la generacion.
- Reutilizacion de prefijo de prompt y hasta ocho peticiones concurrentes en NInfer-all.
- Salida estructurada (structured output) segun la release 2026-11-09.2.
- Tabla n-gram externa para prediccion de tokens (componente `ngram` con hash SHA-256 dd55c289...6cc3).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 125B en una RTX 5090: el artefacto esta dimensionado para caber en una GPU consumer de gama alta gracias a la cuantizacion mixta (IQ2_S/IQ3_XXS en expertos) y a los ~6B parametros activos por token.
- Analisis de imagen y video en local: la torre de vision BF16 y el preprocesador de video permiten tareas de descripcion, VQA y resumen de video sin enviar datos a la nube.
- Generacion de texto de alta calidad con latencia contenida: la combinacion de MTP y DFlash2 reduce el coste por token en comparacion con decodificacion autoregresiva pura.
- Servicio multiusuario ligero: NInfer-all soporta hasta ocho peticiones concurrentes con reutilizacion de prefijo de prompt, adecuado para un equipo pequeno o un entorno de desarrollo compartido.
- Pipelines con salida estructurada: la release 2026-11-09.2 ofrece structured output, util para extraccion de campos JSON desde texto o imagenes.
- Experimentacion en investigacion de cuantizacion: el artefacto es un caso de estudio de cuantizacion mixta por capa y proyeccion con bloques ggml preservados byte a byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 58,7 GB; en inferencia hay que sumar el estado KV y los buffers del motor. El autor orienta el artefacto a RTX 5090 (32 GB), lo que implica que el diseno depende de carga por capas o de memoria unificada; no se detalla el modo exacto de ejecucion.
- GPU recomendadas: RTX 5090 segun los tags del autor; no se indican otras GPU compatibles.
- Cabida en consumer GPU: si, segun el autor, en RTX 5090.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all), build compatible 2026-12-17.4 o imagen Docker ghcr.io/iamwavecut/ninfer-all. Las builds estandar de NInfer rechazan el archivo; llama.cpp, Ollama, vLLM y TGI no estan soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3 (este) | 125B totales / ~6B activos | no disponible | sin benchmarks publicados | qwen-community-license-1.0 | solo NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF (base) | 125B / ~6B activos | no disponible | sin datos en la informacion disponible | qwen-community-license-1.0 | GGUF estandar para llama.cpp y derivados |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter (no es el modelo principal) | no disponible | no disponible | no disponible | Hugging Face |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF | drafter en Q4_0 | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el archivo no carga en NInfer estandar ni en otros motores GGUF; requiere la rama master de iamwavecut/ninfer-all y una build concreta (2026-12-17.4 o posterior).
- Cuantizacion muy agresiva: los expertos enrutados usan IQ2_S e IQ3_XXS en la mayoria de capas, y 3 capas usan Q2_0 en la proyeccion down; es esperable perdida de calidad frente al modelo en BF16, aunque no se cuantifica en la informacion disponible.
- La tabla n-gram no esta incluida en el repositorio: hay que descargarla por separado (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all) o usar una tabla equivalente con el mismo hash de constantes.
- Licencia qwen-community-license-1.0: conviene revisar sus terminos antes de uso comercial; la model card no detalla restricciones.
- Sesgos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Longitud de contexto: no disponible; condiciona casos de uso con documentos o conversaciones largas.
- El proyecto depende de financiacion personal del autor (solicita patrocinadores); riesgo de mantenimiento a medio plazo.
- Los tags mencionan tool calling, agentes y thinking mode? No: la informacion disponible no confirma tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/tree/2026-11-09.2
- Commit 57395b20b (soporte de tablas n-gram por hash): https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Tabla n-gram FP8 de Edge0: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 GGUF (nazeshinjite): https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor (patrocinio): https://selit.ski/#contact
