# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción automática Hy-MT3-30B-A3B, desarrollado originalmente por Tencent y empaquetado para llama.cpp por Xylolabs. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 30.064.725.888 parámetros totales, pensado específicamente para traducción multilingüe entre más de 90 idiomas, incluyendo pares de baja representación como camboyano, birmano, tibetano, yidis o gaélico escocés.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traducción de 30B en hardware de consumo gracias a la cuantización: la variante Q4_K_M ocupa 18,99 GB y mantiene una calidad chrF++ de 43,82, prácticamente idéntica al BF16 original (43,80). El autor publica métricas de divergencia KL por cada nivel de cuantización, lo que permite elegir el compromiso tamaño/calidad con datos objetivos.

La licencia Apache 2.0 facilita el uso comercial. El modelo se distribuye con un importance matrix (imatrix) propio y requiere una versión concreta de llama.cpp (commit 5a09582d80600fb5b0a8966e870061bddc8a3732 o posterior) para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 30.064.725.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Más de 90 (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, y muchos de bajos recursos: km, my, bo, ug, yue, ckb, gd, ne, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, según indican las etiquetas del repositorio (`moe`). El nombre "30B-A3B" sugiere 30 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, aunque la información disponible no confirma explícitamente el número de expertos ni el mecanismo de enrutamiento. El repositorio cuantizado no incluye detalles sobre el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de esta versión es el proceso de cuantización: Xylolabs genera un importance matrix (`Hy-MT3-30B-A3B.imatrix`, 240,99 MB) y publica métricas de divergencia KL frente al BF16 en tres conjuntos (WikiText-2, chat y held-out), además de chrF++ sobre tareas de traducción. Esto permite verificar que las cuantizaciones de 4 y 5 bits conservan la calidad de traducción con pérdidas mínimas.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, con cobertura destacada de lenguas de bajos recursos.
- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Salida controlada: el ejemplo de la model card muestra que puede recibir instrucciones para devolver únicamente la traducción sin explicaciones adicionales.
- Compatibilidad con plantillas de chat mediante `--jinja` en llama.cpp.
- Token EOS de fin de turno específico: 120025.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías manteniendo terminología especializada, con la ventaja de cubrir idiomas poco habituales en otros modelos comerciales (camboyano, birmano, tibetano).
- Localización de productos software: integrado vía llama-server con la API compatible de OpenAI, permite traducir cadenas de interfaz y ficheros de recursos en pipelines automatizados.
- Atención al cliente multilingüe: con contexto de 8192 tokens (configuración de ejemplo) puede procesar conversaciones multi-turno y traducir respuestas en tiempo real en centros de soporte.
- Traducción de contenido editorial y prensa: la calidad chrF++ estable entre cuantizaciones permite desplegar la variante Q4_K_M en servidores modestos para traducir artículos completos.
- Subtitulado y transcripción: combinado con un sistema de ASR, puede traducir transcripciones a decenas de idiomas en un flujo por lotes.
- Investigación lingüística en lenguas de bajos recursos: su cobertura de idiomas como gaélico escocés, yidis o cebuano lo hace útil para proyectos de documentación y preservación lingüística.
- Despliegue en local para privacidad: al ejecutarse con llama.cpp en CPU, CUDA o Metal, permite traducir documentos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

La model card publica métricas de calidad de cuantización (divergencia KL y chrF++) frente al modelo BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| BF16 | 60,16 GB | - | - | - | 43,80 |
| tencent Q8_0 | 32,79 GB | 0,039163 | 0,023920 | 0,065410 | 43,76 |
| Q8_0 | 31,99 GB | 0,036847 | 0,026604 | 0,077424 | 43,80 |
| Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| tencent Q4_K_M | 19,50 GB | 0,070656 | 0,040782 | 0,105303 | 43,75 |
| Q4_K_M | 18,99 GB | 0,071132 | 0,046551 | 0,102384 | 43,82 |
| Q4_K_S | 17,92 GB | 0,077875 | 0,049720 | 0,103388 | 43,88 |
| IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| tencent IQ2 | 13,08 GB | 0,248250 | 0,140666 | 0,278155 | 43,54 |
| Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 12 GB (Q2_K) hasta unos 32 GB (Q8_0); la opción equilibrada Q4_K_M requiere aproximadamente 19 GB.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones altas con contexto largo; RTX 4090 (24 GB) puede ejecutar Q4_K_M y Q5_K_M; RTX 3090 (24 GB) es suficiente para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB usando Q4_K_S, IQ4_XS o Q4_K_M. Las variantes Q2_K y Q3_K_M caben en GPUs de 12-16 GB.
- Despliegue: llama.cpp (llama-server, llama-completion) con soporte CUDA, Metal y CPU. El autor no menciona soporte para vLLM, TGI u Ollama en la información disponible.
- Versión mínima de llama.cpp: commit 5a09582d80600fb5b0a8966e870061bddc8a3732 o posterior.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B (este, GGUF) | 30B totales (MoE) | no disponible | más de 90 | Apache 2.0 | GGUF |
| tencent/Hy-MT3-30B-A3B (original) | 30B totales (MoE) | no disponible | más de 90 | Apache 2.0 | safetensors |
| NLLB-200 (Meta) | 54B (dense) | 512 tokens | 200 | CC-BY-NC 4.0 | safetensors |
| M2M-100 (Meta) | 12B (dense) | 1024 tokens | 100 | MIT | safetensors |

La comparativa con NLLB-200 y M2M-100 se ofrece como referencia de categoría; los datos de contexto y parámetros provienen del conocimiento general de esos modelos, no de la información proporcionada en esta búsqueda. No se dispone de comparaciones de rendimiento directas entre Hy-MT3 y estos modelos en la información disponible.

## Limitaciones y advertencias

- No se han publicado análisis de sesgos en la información disponible; al ser un modelo de traducción, puede reproducir sesgos culturales o de género presentes en los datos de entrenamiento.
- Riesgo de alucinación: aunque el modelo está orientado a traducción, puede añadir contenido no presente en el texto original, especialmente en cuantizaciones bajas (Q2_K, Q3_K_M) donde la divergencia KL aumenta notablemente.
- El contexto máximo no está documentado; el ejemplo de la model card usa 8192 tokens, pero no se confirma si es el límite real.
- Las cuantizaciones Q2_K y Q3_K_M muestran un incremento significativo de la divergencia KL (0,30 y 0,13 en WikiText-2 respectivamente) frente a Q4_K_M (0,07); no se recomiendan para producción.
- Requiere una versión concreta de llama.cpp; versiones anteriores pueden no cargar el modelo o producir salidas incorrectas.
- El token EOS de fin de turno es 120025, distinto del habitual; hay que configurarlo correctamente en despliegues personalizados.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero `NOTICE` del repositorio por si incluye atribuciones adicionales.
- El repositorio tiene 0 likes y 1125 descargas en el momento de la consulta, lo que indica adopción limitada y poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de divergencia KL: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de chrF++: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF/resolve/main/accuracy-chrf-dark.png
