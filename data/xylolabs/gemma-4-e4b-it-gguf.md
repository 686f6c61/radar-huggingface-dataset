# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B IT GGUF es una distribución de pesos cuantizados en formato GGUF del modelo google/gemma-4-E4B-it, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer multimodal de Google (familia Gemma 4) con 7.518.069.290 parámetros totales, orientado a generación de texto conversacional y ajustado para instrucciones (sufijo IT). Esta distribución concreta elimina las torres de visión y audio del modelo original y ofrece únicamente los pesos de texto, junto con proyectores multimodales opcionales (mmproj) para quienes necesiten entrada visual.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7,5 mil millones de parámetros con contexto declarado de 128K tokens en hardware de consumo, algo impensable con los pesos en BF16. Xylolabs publica además una tabla de precisión (divergencia KL y acuerdo top-1 frente a BF16) para cada cuantización, lo que facilita elegir el compromiso tamaño/calidad con datos medidos en lugar de estimaciones. El repositorio acumula más de 20.000 descargas pese a no tener likes, lo que sugiere un uso práctico extendido.

La licencia es Apache 2.0, lo que despeja el uso comercial. Los idiomas declarados en la model card son inglés (en) y coreano (ko), aunque el modelo base de Google probablemente soporte más; la ficha se limita a lo documentado. El formato es GGUF con cuantizaciones desde IQ2_M (3,55 GB) hasta Q6_K (7,07 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, multimodal en el modelo base; esta distribucion solo incluye pesos de texto) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K, IQ2_M; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero imatrix y mmproj opcionales |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un transformer de la familia Gemma 4 de Google. La model card de esta distribución no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base y no se incluye aquí. Lo que sí se documenta es que el modelo original incorpora torres de visión y audio, que esta distribución GGUF omite deliberadamente: los pesos publicados son solo de texto, con proyectores multimodales separados (mmproj) para quien quiera entrada de imagen.

La innovación técnica destacable de esta publicación es el proceso de cuantización con imatrix (fichero `gemma-4-E4B-it.imatrix`, 8,89 MB) y la validación empírica contra BF16. Xylolabs reporta divergencia KL y acuerdo top-1 en tres conjuntos: WikiText-2, conversaciones retenidas con la plantilla de chat del modelo y un conjunto held-out general. Por ejemplo, Q4_K_M alcanza un KL de 0,022757 en WikiText-2 y un 95,412% de acuerdo top-1 en chat retenido, mientras que IQ2_M cae a 0,145291 de KL y 88,990% de top-1. Estos datos permiten cuantificar la pérdida de calidad por debajo de Q4. El modelo soporta modo thinking, desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (requiere `--jinja` en llama.cpp).
- Modo thinking (razonamiento interno) activable por defecto y desactivable por parámetro de plantilla.
- Entrada multimodal de imagen mediante los proyectores `mmproj-gemma-4-E4B-it-BF16.gguf` o `mmproj-gemma-4-E4B-it-Q8_0.gguf` y `llama-mtmd-cli`.
- Capacidades multilingües documentadas para inglés y coreano.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso más allá del modo thinking.
- No se documenta capacidad de audio en esta distribución (la torre de audio del modelo base fue omitida).

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q6_K (7,07 GB) y 128K de contexto cabe en una RTX 4090 o 3090 de 24 GB, permitiendo conversaciones largas con historial extenso sin salir del equipo.
- Despliegue en portátil o dispositivo móvil de gama alta: la model card reporta 24,48 tok/s de generación y 516,85 tok/s de procesamiento de prompt con Q4_K_M en un iPad Air M4 de 12 GB vía PocketPal, lo que habilita asistentes offline en hardware no dedicado.
- Procesamiento de documentos largos en inglés o coreano: los 128K tokens de contexto permiten resumir contratos, informes o hilos de correo completos en una sola pasada con Q5_K_M (5,48 GB).
- Análisis de imágenes con componente textual: usando los mmproj junto a `llama-mtmd-cli` se puede describir capturas, extraer texto de figuras o responder preguntas sobre diagramas, manteniendo el resto del pipeline en llama.cpp.
- Servicio de inferencia ligero con `llama-server`: al ser compatible con la API de llama.cpp y con endpoints, se puede exponer como backend HTTP para prototipos internos con Q4_K_M en una sola GPU consumer.
- Evaluación y experimentación académica: la tabla de precisión publicada (KL y top-1 por cuantización) permite estudiar el impacto de la cuantización en calidad conversacional sin necesidad de reentrenar, útil para trabajos sobre eficiencia de inferencia.
- Integración en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse con llama.cpp en local y licencia Apache 2.0, encaja en productos que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q6_K | 7,073 GB | 0,005638 | 96,961% | 0,004307 | 98,108% | 0,004469 | 97,549% |
| Q5_K_M | 5,482 GB | 0,013250 | 95,319% | 0,010749 | 96,578% | 0,011395 | 96,255% |
| Q5_K_S | 5,405 GB | 0,014282 | 95,020% | 0,011529 | 96,343% | 0,012316 | 96,098% |
| Q4_K_M | 4,977 GB | 0,022757 | 94,020% | 0,020117 | 95,412% | 0,019967 | 95,020% |
| Q4_K_S | 4,845 GB | 0,027684 | 93,275% | 0,023422 | 95,078% | 0,024669 | 94,627% |
| IQ4_XS | 4,715 GB | 0,027604 | 93,299% | 0,027729 | 94,676% | 0,026384 | 94,304% |
| Q3_K_M | 4,058 GB | 0,064535 | 89,745% | 0,061062 | 91,863% | 0,061970 | 91,382% |
| IQ3_M | 3,717 GB | 0,101507 | 87,417% | 0,086792 | 90,873% | 0,104041 | 89,147% |
| Q2_K | 3,643 GB | 0,116908 | 86,627% | 0,097999 | 90,284% | 0,114853 | 88,618% |
| IQ2_M | 3,545 GB | 0,145291 | 85,123% | 0,120633 | 88,990% | 0,138921 | 87,559% |

Velocidad medida reportada en la model card (iPad Air 13" M4, 12 GB, PocketPal 1.24.0 sobre llama.cpp b12292, Metal, Q4_K_M): pp512 516,85 tok/s y tg128 24,48 tok/s.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 3,5 GB con IQ2_M hasta unos 7,1 GB con Q6_K solo para pesos; hay que sumar la memoria del contexto KV, que crece con la ventana usada hasta 128K.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q6_K con 128K de contexto; RTX 5090 (32 GB), RTX 6000 Ada, H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) también listadas por el autor para Q6_K.
- Cabe en GPU consumer: sí; RTX 4090, 3090 y 5090 con Q6_K, y prácticamente cualquier GPU con 6-8 GB usando Q3_K_M o Q4_K_S.
- Memoria unificada: Mac Studio M5 Max (128 GB), M5 Ultra (256/512 GB) y DGX Spark (128 GB unificado) aparecen soportados en la tabla del autor.
- Despliegue: llama.cpp release b12531 o posterior (`llama-cli`, `llama-server`, `llama-mtmd-cli` para multimodal). No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: única medición publicada, iPad Air M4 con Q4_K_M, 516,85 tok/s de prompt y 24,48 tok/s de generación.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; la model card referencia un fichero BENCHMARKS.md con "rivals", pero su contenido no se ha incluido en esta ficha. Por tanto, la comparativa cuantitativa con alternativas de la misma categoría se considera no disponible.

| Aspecto | Gemma 4 E4B IT GGUF | Alternativas |
|---|---|---|
| Parametros | 7.518.069.290 | no disponible |
| Contexto | 128K | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formato | GGUF (llama.cpp) | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser una cuantización del base de Google, hereda los sesgos de este, que no se detallan aquí.
- Riesgo de alucinación inherente a los modelos generativos; las cuantizaciones bajas (IQ2_M, Q2_K, IQ3_M) degradan notablemente la fidelidad (KL por encima de 0,10 y top-1 por debajo del 90% en chat), lo que puede aumentar errores.
- Idiomas documentados limitados a inglés y coreano; el rendimiento en castellano no está garantizado ni medido en la información disponible.
- Esta distribución omite las torres de visión y audio del modelo base; la multimodalidad visual solo está disponible si se cargan los ficheros mmproj y se usa `llama-mtmd-cli`.
- Requiere llama.cpp b12531 o posterior y el flag `--jinja` para la plantilla de chat; versiones anteriores pueden no funcionar correctamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base google/gemma-4-E4B-it, ya que la model card enlaza a un LICENSE propio.
- El repositorio tiene 0 likes pese a las más de 20.000 descargas; no hay validación comunitaria visible en la información proporcionada.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/LICENSE
- llama.cpp (rama b12531): https://github.com/ggml-org/llama.cpp/tree/b12531
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/BENCHMARKS.md
