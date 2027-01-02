# smoothovalrock/MiniCPM-o-5.5-35B-A3B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen
MiniCPM-o 5.5 35B-A3B Plato v1 Heretic Uncensored GGUF es una cuantizacion multimodal en formato GGUF del modelo openbmb/MiniCPM-o-5_5, publicada por el usuario smoothovalrock. El modelo base es un MoE omni-modal de 35.000 millones de parametros totales con unos 3.000 millones activos, orientado a tareas de vision-lenguaje, audio y voz con arquitectura full-duplex. Esta variante aplica un proceso de ablation ("abliterated" / "heretic") para eliminar las restricciones de seguridad del modelo original, enfocado en contenido bilingue (ingles y chino).

El objetivo de esta ficha es doble: por un lado, adaptar el modelo a infraestructuras de inferencia estandar (llama.cpp, Ollama, LM Studio) sin necesidad de parches en C++ y, por otro, eliminar las capas de censura para aplicaciones que requieren respuestas sin filtros. La cuantizacion se ha realizado preservando los 10.240 expertos enrutados sin tocarlos, manteniendo la calidad numerica con un error KL de 0,06503 nats frente a los pesos en BF16.

Es relevante ahora porque demuestra que es posible realizar ablaciones de seguridad sobre modelos MoE omni-modales de gran tamano sin degradar la estructura de expertos y manteniendo compatibilidad total con el ecosistema GGUF. Ademas, la variante LCO-Omni-Q3 introduce un esquema de descarga selectiva de expertos alineado a 4096 bytes, pensado para despliegue en memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con Gated-DeltaNet y Sparse-GQA |
| Parametros totales | 34.659.988.096 (aproximadamente 34,66 B) |
| Parametros activos | 3 B (configuracion A3B) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | IQ2_XXS, IQ3_M, IQ4_XS, Q4_K_M, LCO-Omni-Q3 (variante con descarga selectiva de expertos) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MITNC-1.0 (declarada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base MiniCPM-o-5_5 es un MoE con 256 expertos y ratio de activacion 3:1, combinado con atencion Gated-DeltaNet y Sparse-GQA. El stack omni-modal incluye un codificador de vision SigLIP (minicpmo5_5 Vision), un modulo de audio, TTS (text-to-speech) y Token2Wav para operacion full-duplex, ademas de un borrador especulativo DSpark. El contexto maximo es de 262.000 tokens.

Esta variante concreta ha sido producida a partir de los pesos BF16 originales de openbmb/MiniCPM-o-5_5 mediante un proceso de cuantizacion en espacio FP32 que aplica una resta ortogonal de cuatro rangos (4-Gate SVD-shielded CleanHeretic Uncensored), seguida de cuantizacion mixta con precision F16 en las matrices de escritura de estado `ssm_out` de la atencion lineal y Q8_0 en el tronco de expertos compartidos. Los 10.240 expertos enrutados permanecen sin modificar al 100%. La ablation se aplica en los parametros del tronco, no en los expertos. El modelo conserva tolerancia a `general.architecture = "qwen35moe"` y se distribuye para ejecutarse con llama.cpp b13816+, Ollama y LM Studio, y es compatible con llama.cpp-omni de OpenBMB para la parte de audio y video en tiempo real.

El autor declara que no se ha realizado una segunda cuantizacion sobre los parametros ya cuantizados, lo que evita errores acumulados adicionales y preserva el rendimiento numerico del proceso de ablation.

## Capacidades
- Generacion de texto y razonamiento de un solo turno o multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el codificador de vision SigLIP minicpmo5_5.
- Comprension de audio y generacion de voz (TTS) a traves del modulo Token2Wav y el stack omni-modal.
- Operacion full-duplex para conversacion en tiempo real con deteccion de interrupciones.
- Llamada a herramientas (tool calling) y function calling.
- Capacidad de agente omni-modal y razonamiento multi-paso con el borrador especulativo DSpark.
- Soporte bilingue ingles y chino.
- Modo de contenido sin censura (abliterated) tras eliminar las capas de rechazo del modelo base.
- Compatible con endpoints estándar y con la API de chat de Ollama y llama.cpp.

## Casos de uso
- Atencion al cliente automatizada en chino e ingles: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 262.000 tokens), lo que permite arrastrar el historial completo de un cliente con varias interacciones y referencias a documentos, sin truncar informacion.
- Asistente multimodal con voz en tiempo real: gracias al stack full-duplex y al modulo TTS, puede recibir audio del usuario y responder por voz mientras detecta interrupciones, lo que encaja en interfaces tipo centro de llamadas o terminales de voz interactiva.
- Analisis de imagenes con preguntas abiertas: el pipeline image-text-to-text permite enviar una captura de pantalla o un documento escaneado junto a una consulta, devolviendo la extraccion o interpretacion en ingles o chino para flujos de extraccion de datos.
- Generacion de codigo en pipelines de CI/CD: su soporte de tool calling y su capacidad de razonamiento permiten integrarlo como agente que consulta APIs internas, crea parches o ejecuta planes de correccion; la variante Q4_K_M es la recomendada para servidores con 24 GB de VRAM.
- Despliegue en portatiles y estaciones de trabajo modestas: la variante IQ2_XXS (11,4 GiB de VRAM) cabe en una RTX 3060 12 GB, RTX 4070 o Mac con 16 GB de memoria unificada, permitiendo uso local con vision y texto sin depender de la nube.
- Analisis de audio y transcripcion en entornos privados: con el modulo de audio compatible con llama.cpp-omni, puede utilizarse en aplicaciones donde la grabacion no debe salir del dispositivo, combinando transcripcion y respuesta en una sola pasada.
- Generacion de contenido creativo sin filtros: la ablation heretic elimina las respuestas de rechazo, util en investigacion sobre seguridad de modelos, red teaming controlado y generacion de escenarios donde el modelo deba responder sin negativas automaticas.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Verificado |
|---|---|---|---|
| HumanEval Smoke Subset (n=16) | pass@1 | 93,8 | No |

El autor declara un resultado de pass@1 = 93,8 en un subconjunto exhaustivo de 16 ejemplos de HumanEval. No hay otros benchmarks publicados en la informacion disponible. El error KL frente a los pesos BF16 declarado por el autor es de 0,06503 nats.

## Requisitos de hardware
- VRAM estimada segun cuantizacion:
  - IQ2_XXS: 11,4 GiB (archivo de 10,4 GiB).
  - IQ3_M: 17,5 GiB (archivo de 16,3 GiB).
  - IQ4_XS: 19,9 GiB (archivo de 18,7 GiB), identificada por el autor como el punto dulce para GPUs de 24 GB.
  - Q4_K_M: 21,1 GiB (archivo de 19,9 GiB).
  - LCO-Omni-Q3: 9,8 GiB (archivo de 14,8 GiB), con descarga selectiva de expertos alineada a 4096 bytes.
- GPUs recomendadas: RTX 4090, RTX 3090 o A6000 para Q4_K_M e IQ4_XS; RTX 4080, RTX 4070 Ti, RTX 3090 e RTX 4060 Ti 16 GB para IQ3_M; RTX 3060 12 GB, RTX 4070 y Mac con memoria unificada de 16 GB para IQ2_XXS.
- Cabe en GPU de consumo: si, mediante IQ2_XXS (RTX 3060 12 GB, RTX 4070) o IQ3_M (RTX 4080 / 4090 con 16 GB o mas). La variante LCO-Omni-Q3 esta pensada para 10 GB de VRAM.
- Opciones de despliegue: llama.cpp b13816+ con soporte `qwen35moe`, llama.cpp-omni de OpenBMB para audio y video en tiempo real, Ollama, LM Studio. Es compatible con `llama-server` mediante `--mmproj` para el codificador de vision.
- Ejemplo de lanzamiento con llama-server (IQ2_XXS): `llama-server -m MiniCPM-o-5.5-Plato-v1-Heretic-IQ2_XXS.gguf --mmproj mmproj-MiniCPM-o-5.5-F16.gguf -ngl 999 -fa on --jinja -c 32768`.
- Latencia y throughput: no disponibles. El uso de DSpark (borrador especulativo) y de la atencion lineal Gated-DeltaNet deberia reducir la latencia en generacion, pero el autor no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 35B-A3B Plato v1 Heretic GGUF (este) | 34,66 B | 3 B | 262K | MITNC-1.0 | GGUF en Hugging Face |
| openbmb/MiniCPM-o-5_5 (modelo base) | 34,66 B | 3 B | 262K | Apache-2.0 | HF, pesos BF16 |
| Modelos MoE omni-modales comparables de 30-40 B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado en la informacion es el modelo base openbmb/MiniCPM-o-5_5, con la misma arquitectura pero sin ablacion de seguridad y bajo licencia Apache-2.0. No se dispone de datos de otros MoE omni-modales equiparables en el material proporcionado.

## Limitaciones y advertencias
- La ablation heretic elimina las capas de rechazo, por lo que el modelo puede producir contenido sensible, sesgado o inapropiado sin filtros. No es adecuado para produccion sin una capa de moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el resultado de HumanEval se apoya en una muestra de 16 ejemplos, lo que reduce la fiabilidad estadistica.
- Cobertura linguistica limitada a ingles y chino; otros idiomas, incluido el castellano, no estan declarados como soportados y el rendimiento en ellos es desconocido.
- La licencia MITNC-1.0 es "other" y no equivalente a Apache-2.0; el uso comercial debe revisarse en el archivo LICENSE del repositorio, ya que el autor no aclara los terminos en la model card.
- El contexto de 262.000 tokens solo es alcanzable con configuracion `-c` adecuada y memoria suficiente; en las cuantizaciones bajas (IQ2_XXS) el contexto practico puede verse reducido por la KV cache.
- No hay resultados de benchmark publicados para la version full-duplex, audio o vision; las cifras solo cubren generacion de texto con el subconjunto de HumanEval.
- El modelo esta disenado para ejecutarse con llama.cpp b13816+ o llama.cpp-omni; versiones antiguas de llama.cpp u Ollama pueden fallar al cargar la arquitectura `qwen35moe`.
- El aviso de "bilingual" y los tags `deccp` y `tc260` se refieren al cumplimiento de normativa china de contenido; al aplicar ablation, el modelo puede quedar fuera de dichos marcos regulatorios si se usa en ese entorno.

## Enlaces
- Hugging Face: https://huggingface.co/smoothovalrock/MiniCPM-o-5.5-35B-A3B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
