# speakleash/Bielik-11B-v3.2-DFlash-MLX-8bit

## Resumen

Bielik-11B-v3.2-DFlash-MLX-8bit es un modelo borrador (draft model) para decodificacion especulativa, publicado por SpeakLeash, la comunidad polaca de modelos de lenguaje abiertos. No es un modelo generativo autonomo: es una cabeza auxiliar que propone tokens candidatos que luego un modelo objetivo de mayor tamano (Bielik-11B-v3.2-Instruct, exportado a MLX) verifica y acepta o rechaza. El artefacto se distribuye en formato MLX cuantizado en 8 bits (afin, grupos de 64) para su uso en Apple Silicon.

El modelo base declarado es SPKL-Internal/Bielik-11B-v3.2-DFlash (revision `30dd3bd7ae3044829f06d7705c3edaf2d7d86c27`), del que este repositorio es una conversion a MLX. Aunque el nombre comercial hace referencia a "11B", el recuento real de parametros del checkpoint safetensors es de 1.174.455.552 (~1,17 mil millones), coherente con la funcion de un draft model mucho mas ligero que el target. El repositorio ocupa 1,2 GB.

Su relevancia practica es doble: por un lado, permite acelerar la inferencia de Bielik-11B-v3.2-Instruct en Macs con chip Apple Silicon mediante decodificacion especulativa; por otro, ejemplifica un flujo de trabajo con dependencias fijadas (MLX 0.32.4, mlx-lm 0.32.2 y un runtime pinneado de z-lab) que hay que respetar para que el borrador funcione correctamente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa (DFlash2), variante del modelo base Qwen3 segun tags; incluye selector de candidatos DFlash2 y embedding de mascara entrenado en BF16 |
| Parametros totales | 1.174.455.552 (~1,17 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afin (affine), grupos de 64; selector DFlash2 y embedding de mascara en BF16 |
| Idiomas soportados | No disponible en la model card (el modelo base Bielik esta orientado al polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre la familia Qwen3 (segun los tags del repositorio) y adaptado al ecosistema Bielik. Incorpora un mecanismo denominado DFlash2, que incluye un selector de candidatos y un embedding de mascara entrenado; ambos componentes se mantienen en BF16 para preservar precision, mientras que el resto de pesos se cuantiza a 8 bits afin con grupos de 64. El objetivo es generar propuestas de tokens de forma barata que el modelo objetivo verifique en paralelo.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica la revision del checkpoint fuente y las versiones de software requeridas: MLX 0.32.4, mlx-lm 0.32.2 y un runtime de z-lab fijado a un commit concreto (`1a3834c3...`), del que se descarga manualmente el fichero `model_mlx.py`. Esta dependencia estricta de versiones es una caracteristica tecnica relevante: el borrador no es autonomo y requiere el codigo del runtime de referencia.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para que un modelo objetivo (Bielik-11B-v3.2-Instruct en MLX) los verifique, acelerando la generacion.
- Integracion con mlx-lm: se carga mediante `load_draft` y se usa con `stream_generate` del runtime de z-lab.
- Generacion de texto delegada: el texto final lo produce el modelo objetivo; el borrador solo aporta candidatos.
- Soporte de plantilla de chat: el ejemplo usa `apply_chat_template` del tokenizer del modelo objetivo.
- Capacidades multilingues: no documentadas; heredadas en la practica del modelo objetivo, no del borrador.
- Tool calling, vision, audio, thinking mode: no disponibles en este artefacto (es un draft model, no un modelo de proposito general).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar Bielik-11B-v3.2-Instruct en un Mac con chip M-series junto a este borrador para reducir la latencia por token mediante decodificacion especulativa verificada.
- Prototipado de asistentes en polaco sobre hardware de consumo: usar el par target+draft en un Mac Studio o MacBook Pro para conversaciones multi-turno sin GPU dedicada.
- Evaluacion de tecnicas de speculative decoding: servir como banco de pruebas reproducible (versiones pinneadas) para medir tasas de aceptacion y speedup frente a generacion autoregresiva estandar.
- Investigacion en eficiencia de inferencia: comparar el rendimiento del borrador cuantizado a 8 bits frente a alternativas en BF16 o 4 bits dentro del mismo pipeline MLX.
- Integracion en herramientas de desarrollo locales: incorporar el par a editores o CLI que ya usan mlx-lm para autocompletado y generacion de codigo en equipos Apple.
- Docencia y demostraciones: ilustrar el funcionamiento de la decodificacion especulativa con un ejemplo minimo (el snippet de la model card) que descarga el draft y lo combina con un target local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio del borrador ocupa 1,2 GB en disco; en memoria, el draft cuantizado a 8 bits ronda esa cifra, a la que hay que sumar el modelo objetivo Bielik-11B-v3.2-Instruct en MLX (varios GB segun cuantizacion).
- GPU recomendadas: el artefacto es especifico de MLX, por lo que el hardware objetivo son chips Apple Silicon (M1/M2/M3/M4 y variantes Pro, Max y Ultra). No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar simultaneamente target y draft; el borrador por si solo es muy ligero.
- Opciones de despliegue: mlx-lm 0.32.2 sobre MLX 0.32.4 con el runtime de z-lab pinneado; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; dependen del modelo objetivo, del chip y de la tasa de aceptacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash-MLX-8bit (este) | ~1,17 B | No disponible | Draft para speculative decoding en MLX | Apache 2.0 | Hugging Face (mlx) |
| Bielik-11B-v3.2-Instruct | ~11 B (nominal) | No disponible | Modelo objetivo generativo | No disponible | Hugging Face |
| Borradores EAGLE / Medusa para Qwen3 | No disponible | No disponible | Draft para speculative decoding | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo Bielik-11B-v3.2-Instruct en MLX no genera texto util.
- Dependencia estricta de versiones (MLX 0.32.4, mlx-lm 0.32.2, commit concreto del runtime de z-lab); cambios de version pueden romper la carga.
- Requiere descargar manualmente `model_mlx.py` desde GitHub, lo que anade un paso de suministro de codigo externo a la cadena.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA ni a otros runtimes sin conversion.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo objetivo.
- Riesgo de alucinacion: el borrador propone tokens que el target verifica, pero la calidad final la determina el target, no el draft.
- Sesgos: no documentados en la model card.
- Uso comercial: permitido por Apache 2.0, pero conviene revisar las condiciones del modelo objetivo y del runtime de terceros (z-lab).
- Contexto maximo no especificado; no asumir ventanas largas sin verificacion empirica.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash-MLX-8bit
- Modelo base (referencia): SPKL-Internal/Bielik-11B-v3.2-DFlash
- Runtime de referencia (z-lab/dflash), commit fijado: https://github.com/z-lab/dflash/blob/1a3834c3bcadca24a3b996ef102ec8dd957514a0/dflash/model_mlx.py
- Fichero de runtime descargable: https://raw.githubusercontent.com/z-lab/dflash/1a3834c3bcadca24a3b996ef102ec8dd957514a0/dflash/model_mlx.py
- SpeakLeash (organizacion): https://huggingface.co/speakleash
