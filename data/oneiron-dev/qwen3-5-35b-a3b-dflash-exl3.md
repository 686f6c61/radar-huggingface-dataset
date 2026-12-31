# oneiron-dev/Qwen3.5-35B-A3B-DFlash-EXL3

## Resumen

Qwen3.5-35B-A3B-DFlash-EXL3 es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por oneiron-dev, pensado para acelerar la inferencia de Qwen/Qwen3.5-35B-A3B en ExLlamaV3. No es un modelo generativo autonomo: propone hasta 7 tokens por paso que el modelo objetivo verifica en una sola pasada, lo que reduce el coste de decodificacion secuencial en entornos de un solo usuario.

El borrador esta cuantizado en formato EXL3 a 4.0 bits por peso (bpw) y se apoya en el mecanismo DFlash de ExLlamaV3 1.7.6 o superior. Segun las mediciones del autor en una NVIDIA GeForce RTX 5090 con decodificacion voraz (greedy) sobre 80 prompts de IFEval, se alcanzan 274,22 tokens por segundo frente a 215,04 tokens por segundo de la decodificacion plana del objetivo EXL3, una aceleracion de 1,275x.

Su relevancia radica en que ofrece una alternativa cuantizada del borrador BF16 original con una aceleracion medida de 1,038x respecto a este y menor pico de memoria GPU. El paquete completo (objetivo, borrador y caches) alcanzo 17.984,4 MiB de memoria asignada en la prueba, por lo que exige una GPU con margen suficiente mas el contexto del usuario. Esta licenciado bajo Apache 2.0 y su uso previsto son entornos de decodificacion individual, no servido por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (DFlash) sobre Qwen3.5-35B-A3B; libreria exllamav3 |
| Parametros totales | 96.775.680 (metadatos del Hub para el borrador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en la prueba se usaron caches de 4096 tokens y hasta 128 tokens nuevos) |
| Tipos de cuantizacion | EXL3 a 4.0 bpw (tambien existe borrador BF16 de origen) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 4-bit) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DFlash construido a partir de Qwen/Qwen3.5-35B-A3B y convertido a EXL3 a 4.0 bits por peso. Su funcion no es generar el texto final, sino proponer hasta 7 tokens candidatos por paso de verificacion; el objetivo Qwen3.5-35B-A3B los comprueba en una unica pasada y conserva los que acepta. La model card no detalla la arquitectura interna del borrador, la composicion del dataset de entrenamiento, el numero de tokens de preentrenamiento ni si se aplico RLHF o DPO.

La innovacion tecnica destacable es el mecanismo de borrador en EXL3 dentro de ExLlamaV3 (soporte nativo DFlash a partir de la version 1.7.6), que permite mantener el borrador en 4.0 bpw ocupando menos memoria que el borrador BF16 equivalente. En la prueba del autor, la longitud media de aceptacion (tau) fue de 2,250 tokens por paso de verificacion con el borrador EXL3 frente a 2,265 con el borrador BF16. La model card no indica si el borrador se entreno con datos adicionales o si es una conversion/derivacion del borrador BF16; el autor describe este repositorio como una version convertida ("converted from") de ese borrador BF16.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens candidatos por paso que el objetivo verifica en un solo paso.
- Aceleracion de inferencia en ExLlamaV3 1.7.6 o superior con soporte nativo DFlash.
- Reduccion del uso de memoria GPU frente al borrador BF16.
- Integracion con el objetivo Qwen3.5-35B-A3B en EXL3 (rama 4.09bpw de turboderp/Qwen3.5-35B-A3B-exl3).
- Orientado a generacion de texto en ingles (idioma declarado: en).
- Uso pensado para un usuario simultaneo; no optimizado para servido por lotes (batched serving).
- No es un modelo autonomo: no genera por si mismo la respuesta final, depende siempre del objetivo.

## Casos de uso

- Acelerar la inferencia de un asistente de chat individual en ExLlamaV3: usando el borrador a profundidad 7 junto al objetivo Qwen3.5-35B-A3B EXL3 se obtiene 1,275x mas velocidad de decodificacion voraz en un solo usuario, ideal para uso interactivo local.
- Despliegue local en una unica GPU RTX 5090: con 17.984,4 MiB de pico de memoria en la prueba, es adecuado para estaciones de trabajo con una GPU de gama alta que ejecuten el objetivo y el borrador en la misma tarjeta.
- Evaluacion comparativa de tecnicas especulativas: sirve para medir la tasa de aceptacion (tau ~ 2,250 tokens por paso) y el impacto en latencia frente a decodificacion plana o borradores BF16.
- Prototipado de pipelines de generacion de codigo o respuestas largas de un solo hilo: al reducir el numero de pasos de verificacion, disminuye la latencia en tareas con hasta 128 tokens nuevos mal.
- Investigacion sobre cuantizacion de borradores: permite estudiar la diferencia de calidad/salida frente a BF16 (62/160 filas con tokens identicos frente a 68/160 con el borrador BF16).
- Benchmarking de hardware consumer: útil para caracterizar el rendimiento ExLlamaV3 en GPU de consumo y validar configuraciones de profundidad de borrador.
- Entornos educativos o de demo: ilustra como funciona decodificacion especulativa con un ejemplo reproducible via el script `examples/chat.py`.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Tarea | Greedy decode en una NVIDIA GeForce RTX 5090 |
| Dataset | google/IFEval (80 prompts) |
| Tokens por segundo (EXL3 4.0 bpw draft) | 274,22 tok/s |
| Aceleracion vs EXL3 plano | 1,275x (IC 95% emparejado [1,209; 1,351]) |
| Aceleracion vs borrador BF16 | 1,038x |
| Memoria GPU pico (objetivo + borrador + caches) | 17.984,4 MiB |
| Longitud de aceptacion (tau) | 2,250 tokens/paso (borrador EXL3); 2,265 (BF16) |
| Filas greedy con tokens identicos vs decodificacion plana | 62/160 (98 filas distintas) |
| Filas greedy con tokens identicos vs borrador BF16 | 78/160 |
| Latencia de prefill | no disponible |

Nota: la model card indica que el resultado se acepto bajo una regla relativa, no una prueba de exactitud, y que la salida puede diferir de la decodificacion plana del mismo objetivo.

## Requisitos de hardware

- VRAM estimada: en la prueba, objetivo + borrador + caches ocuparon 17.984,4 MiB, por lo que se necesita una GPU con al menos ~18 GiB disponibles mas el espacio para el contexto del usuario.
- GPU recomendadas: NVIDIA GeForce RTX 5090 (usada en la medicion). No se han publicado mediciones en A100, H100 u otras tarjetas.
- Si cabe en consumer GPU: si, en la RTX 5090 con la configuracion probada; no se dispone de datos para tarjetas de menor VRAM.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior (con soporte nativo DFlash) y script `exllamav3/examples/chat.py` con los parametros `-ndt 7 -cs 4096 -rs32 -mode qwen35 -topk 1 -maxr 128`. No se mencionan Ollama, vLLM ni TGI.
- Latencia y throughput: 274,22 tok/s con greedy decoding en un prompt por vez; no se informa de prefill ni de throughput por lotes.
- Advertencia de despliegue: el borrador necesita el objetivo `turboderp/Qwen3.5-35B-A3B-exl3` (rama `4.09bpw`) descargado por separado; otras builds del objetivo no estan probadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-DFlash-EXL3 (este) | Borrador EXL3 4.0 bpw | 96.775.680 parametros (borrador) | no disponible | 274,22 tok/s (RTX 5090, IFEval-80) | Apache 2.0 | Hugging Face |
| Borrador BF16 de Qwen3.5-35B-A3B (referencia del autor) | Borrador BF16 | no disponible | no disponible | 1,038x base (este es 1,038x mas rapido) | no disponible | no disponible en esta ficha |
| Qwen/Qwen3.5-35B-A3B (objetivo) | Modelo base (MoE 35B total / 3B activos segun nomenclatura) | 35B clase (según nombre) | no disponible | 215,04 tok/s EXL3 plano | no disponible | Hugging Face |

El autor solo compara con el borrador BF16 y con la decodificacion plana del objetivo EXL3. No se dispone de comparaciones con otros borradores (EAGLE, Medusa, capas ngram, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La salida puede diferir de la decodificacion plana del mismo objetivo: 98 de 160 filas greedy difirieron; no es un metodo determinista equivalente al greedy simple.
- Recomendado para un solo usuario a la vez; en servido por lotes (batched serving) la decodificacion plana puede ser mas rapida.
- Solo probado con la build EXL3 `turboderp/Qwen3.5-35B-A3B-exl3` rama `4.09bpw` y ExLlamaV3 1.7.6; otras combinaciones no estan probadas.
- Requiere ExLlamaV3 con soporte nativo DFlash; no funciona en otros motores como vLLM, llama.cpp, Ollama o TGI.
- Memoria pico de ~18 GiB solo en la prueba; si la GPU no dispone de ese margen mas contexto, fallara.
- Depende de un objetivo especifico (Qwen/Qwen3.5-35B-A3B); no es reutilizable con otros modelos.
- Idioma declarado solo ingles; capacidades multilingues no documentadas.
- Riesgo de alucinacion no evaluado en la model card; al ser un borrador, errores de propuesta pueden propagarse si el objetivo las acepta.
- Licencia Apache 2.0 permite uso comercial; sin embargo, el autor no proporciona garantias de calidad ni de exactitud.
- Las metricas de rendimiento son declaradas por el autor y no verificadas (`verified: false` en model-index).
- Solo se han publicado resultados en una RTX 5090; no hay datos de latencia o throughput en otros aceleradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-35B-A3B-DFlash-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Objetivo EXL3 emparejado (rama `4.09bpw`): https://huggingface.co/turboderp/Qwen3.5-35B-A3B-exl3/tree/4.09bpw
- Datos de la release: https://huggingface.co/oneiron-dev/Qwen3.5-35B-A3B-DFlash-EXL3/resolve/main/oneiron-release.json
- Dataset de evaluacion: google/IFEval (en el Hub de Hugging Face)
- Repositorio ExLlamaV3: no se proporciona enlace directo en la informacion (se requiere checkout v1.7.6)
