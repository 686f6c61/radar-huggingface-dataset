# oneiron-dev/Qwen3.5-27B-DFlash-EXL3

## Resumen

Qwen3.5-27B-DFlash-EXL3 es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por oneiron-dev y orientado a acelerar la inferencia de Qwen3.5-27B en ExLlamaV3. No es un modelo de proposito general: su funcion es proponer hasta 7 tokens por paso de verificacion que el modelo objetivo valida en una sola pasada, aceptando unicamente los que coinciden. Se distribuye en formato EXL3 (cuantizacion de ExLlamaV3 sobre safetensors) y ocupa 1,1 GB en el repositorio.

La relevancia practica esta en el rendimiento medido: segun el autor, eleva la decodificacion codiciosa (greedy) en una NVIDIA GeForce RTX 5090 de 78,22 a 144,84 tokens por segundo, un factor de 1,852x sobre el objetivo EXL3 sin borrador, con un pico de memoria GPU de 12.329,8 MiB (objetivo, borrador y caches). Frente al borrador BF16 del que fue convertido, rinde 1,109x con menor pico de memoria.

El modelo se apoya en Qwen/Qwen3.5-27B como modelo base con relacion de tipo drafter y hereda la licencia Apache 2.0. La model card lo restringe a escenarios de un solo usuario en ExLlamaV3: para servir por lotes (batching) es probable que la decodificacion convencional sea mas rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer como modelo borrador de decodificacion especulativa (DFlash) sobre Qwen3.5-27B; no se detalla la arquitectura interna del borrador |
| Parametros totales | 536.138.240 segun metadatos del Hub (aproximadamente 536 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el ejemplo de uso pasa `-cs 4096` como longitud de cache |
| Tipos de cuantizacion | EXL3, con un esquema de tasa mixta (mixed-rate) propio del autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato EXL3, para la libreria exllamav3 |

## Arquitectura y entrenamiento

El borrador esta construido como un modelo auxiliar de decodificacion especulativa (drafter) asociado a Qwen/Qwen3.5-27B. En cada paso, propone hasta 7 tokens candidatos (`-ndt 7`, profundidad de borrado) que el modelo objetivo verifica en una unica pasada, conservando unicamente las coincidencias. No se ha publicado informacion sobre el dato de entrenamiento del borrador (numero de tokens, composicion del dataset ni si hubo RLHF o DPO).

La innovacion destacada es su proceso de conversion a EXL3 con tasa mixta a partir de un borrador BF16, que reduce el uso de memoria manteniendo el rendimiento. Segun las mediciones del autor, la longitud media de aceptacion (tau) fue de 2,523 tokens por paso de verificacion con el borrador EXL3 de tasa mixta, frente a 2,529 con el borrador BF16. La model card indica que el lanzamiento se acepto bajo una regla relativa ajustada al borrador BF16, no bajo una prueba de exactitud estricta.

## Capacidades

- Proposicion de tokens candidatos para decodificacion especulativa con el objetivo Qwen3.5-27B (hasta 7 tokens por paso en la configuracion medida).
- Aceleracion de generacion de texto en modo de un solo usuario y decodificacion codiciosa o con top-k 1.
- Integracion nativa con ExLlamaV3 1.7.6 o superior mediante su soporte de DFlash (`-dm` y `-ndt`).
- Generacion de texto en ingles.
- No realiza tool calling ni razonamiento por si mismo: hereda las capacidades del modelo objetivo, que es quien valida las propuestas.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Inferencia local interactiva de un solo usuario: con Qwen3.5-27B en EXL3, el borrador reduce la latencia por token en tarjetas consumer de gama alta; el autor mide 144,84 tok/s en una RTX 5090, adecuado para chat de baja latencia en escritorio.
- Generacion de texto larga en estacion de trabajo: al amortizar la verificacion con varios tokens por paso, resulta util para tareas de redaccion o resumen en las que el cuello de botella es la decodificacion, siempre que haya memoria GPU suficiente (12.329,8 MiB en el caso medido, mas el contexto propio).
- Evaluacion y desarrollo de pipelines de decodificacion especulativa: sirve como caso de referencia para medir aceptacion (tau) y comparar tasas de decodificacion frente a borradores BF16.
- Prototipado con ExLlamaV3: el ejemplo `examples/chat.py` permite probar el borrador con un prompt y monitorizar la tasa de aceptacion, lo que ayuda a validar el despliegue antes de integrarlo en una aplicacion.
- Generacion offline de contenido por lotes de ejecucion secuencial (un prompt tras otro): encaja en tareas donde no se requiere batching y se busca reducir el tiempo total de generacion.
- Pruebas de reproducibilidad en una unica GPU: util para experimentos que comparan configuraciones de cuantizacion del objetivo oscilando entre el objetivo con borrador y sin el, dados los datos de pico de memoria y tasa publicados.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Tasa de decodificacion codiciosa agrupada | 144,84 tok/s | RTX 5090, EXLamaV3 1.7.6, 80 prompts de IFEval, sin prefill, profundidad de borrador 7, greedy |
| Mejora frente a Qwen3.5 27B EXL3 sin borrador | 1,852x (IC 95% emparejado [1,748, 1,966]) | Mismo entorno; linea base 78,22 tok/s |
| Mejora frente al borrador BF16 | 1,109x | Mismo entorno; menor pico de memoria GPU que con borrador BF16 |
| Pico de memoria GPU asignada | 12.329,8 MiB | Objetivo, borrador y caches incluidos |
| Aceptacion media (tau) | 2,523 tokens por paso de verificacion | Frente a 2,529 con borrador BF16 |
| Coincidencia con decodificacion EXL3 simple | 139/160 filas greedy con los mismos token IDs | El borrador BF16 obtiene 141/160 |

Nota: los resultados son declarados por el autor y figuran con `verified: false` en el model-index. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12.329,8 MiB de memoria GPU asignada en pico para objetivo EXL3, borrador y caches, medido con Qwen3.5-27B EXL3 a 3,0 bpw y profundidad de borrador 7; hace falta margen adicional para el contexto propio.
- GPU recomendadas segun las mediciones: NVIDIA GeForce RTX 5090 (unica probada).
- Encaje en GPU consumer: si cabe en RTX 5090; no hay datos para otras tarjetas consumer ni de gama profesional (A100, H100) en la informacion disponible.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 144,84 tok/s en decodificacion codiciosa agrupada sin prefill, con 80 prompts de IFEval, un usuario y una RTX 5090.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.5-27B-DFlash-EXL3 | Borrador especulativo sobre Qwen3.5-27B en EXL3 | 536 M | No disponible | 1,852x frente a EXL3 simple en RTX 5090 | Apache 2.0 | EXL3 (safetensors) |
| Borrador BF16 de origen | Borrador especulativo del que se convierte este modelo | No disponible | No disponible | 1,109x menor que el EXL3 de tasa mixta | No disponible | BF16 |
| Qwen/Qwen3.5-27B | Modelo objetivo | 27B | No disponible | 78,22 tok/s en RTX 5090 con EXL3 | No disponible | No disponible |
| Borradores de otras familias (p. ej., Llama, Mistral) | Decodificacion especulativa | No disponible | No disponible | No disponible | Varia | Varia |

No se dispone de datos suficientes para comparar con borradores de otras familias.

## Limitaciones y advertencias

- La salida del modelo con borrador puede diferir de la decodificacion simple del mismo objetivo: 21 de 160 filas greedy cambiaron de token IDs frente a EXL3 simple.
- Fue aceptado bajo una regla relativa frente al borrador BF16, no bajo una prueba de exactitud estricta.
- Optimizado para un solo usuario: con vuestos concurrentes, la decodificacion por lotes convencional puede ser mas rapida.
- Solo hay mediciones con una build concreta del objetivo, `ykarout/Qwen3.5-27B-exl3-3.0bpw` (rama main); otras builds no estan probadas.
- Depende de ExLlamaV3 1.7.6 o superior con soporte DFlash; no es compatible con otros motores documentados.
- Idioma limitado al ingles en los metadatos; sesgos y riesgo de alucinacion no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del autor.
- Los resultados del model-index estan marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-27B-DFlash-EXL3
- Datos de lanzamiento: https://huggingface.co/oneiron-dev/Qwen3.5-27B-DFlash-EXL3/resolve/main/oneiron-release.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Objetivo EXL3 emparejado: https://huggingface.co/ykarout/Qwen3.5-27B-exl3-3.0bpw/tree/main
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
