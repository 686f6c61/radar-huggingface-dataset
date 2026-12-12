# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini Uncensored GGUF es una versión cuantizada y modificada del modelo KRAFTON/Raon-1-mini, un transformer de tipo mixture-of-experts (MoE) con 28.783 millones de parámetros totales. La modificación consiste en la eliminación de una "dirección de rechazo" (refusal direction) de los pesos, una técnica conocida como abliteration, que busca eliminar los comportamientos de negativa del modelo ante peticiones que el modelo base rechazaría. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp.

El modelo conserva la arquitectura y el entrenamiento del modelo base de KRAFTON, pero sustituye parte de los tensores de atención y de las proyecciones de los expertos (capas 6 a 20) y los vectores de control de esfuerzo (capas 12, 14, 16, 18 y 20), un total de 1.955 tensores modificados. La cabeza de salida y los embeddings permanecen intactos. Está pensado para desarrolladores que necesitan un modelo conversacional sin filtros de rechazo y que puedan ejecutar en hardware de consumo o en servidores con GPU.

La relevancia actual radica en que ofrece un MoE de casi 29.000 millones de parámetros en cuantizaciones que caben en GPUs de 24 GB (Q4_K_S, 18,68 GB) con contexto de hasta 64K, y en GPUs de 48 GB o más con contexto de 256K. Requiere una bifurcación específica de llama.cpp mantenida por KRAFTON. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" plantea consideraciones de despliegue responsables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con enrutado de expertos y vectores de control de esfuerzo |
| Parametros totales | 28.783.231.402 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun hardware (64K en GPUs de 24 GB, 256K en GPUs de 48 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero imatrix asociado |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer de tipo mixture-of-experts con 28.783 millones de parámetros totales. La arquitectura incluye proyecciones de salida de atención, proyecciones down de expertos enrutados y compartidos, y vectores de control de esfuerzo (effort-steering vectors) en capas concretas, lo que sugiere mecanismos de modulación del esfuerzo de razonamiento. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el proceso de alineación (RLHF/DPO) del modelo base no están disponibles en la información proporcionada.

La modificación de esta versión consiste en eliminar una dirección de rechazo por capa, medida en cada capa con los canales 1031 y 189 puestos a cero, aplicada a las proyecciones de salida de atención de las capas 6 a 20, a las proyecciones down de expertos enrutados y compartidos de las capas 6 a 20, y a los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20, sumando 1.955 tensores modificados. La cabeza de salida y los embeddings no se tocan. Las cuantizaciones se generaron con una importance matrix (imatrix) propia, y los ficheros se actualizaron el 2026-12-07 para que los metadatos contengan nombres de fichero en lugar de rutas, sin cambios en los pesos.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a instrucciones sin los rechazos del modelo base (abliterated).
- Soporte de conversación con contexto largo (hasta 256K en hardware adecuado).
- Compatible con el servidor llama-server de llama.cpp con plantilla Jinja (`--jinja`).
- Etiquetas think disponibles en el modelo base para modos de razonamiento (según la model card del base, no confirmado explícitamente en esta ficha).
- Capacidad de control de esfuerzo mediante vectores de steering (heredada del base, parcialmente modificada).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Conversación sin filtros de rechazo: el modelo está diseñado para responder a peticiones que el base rechazaría, útil en entornos de investigación sobre alineación y robustez de modelos.
- Despliegue en GPU de consumo: con Q4_K_S (18,68 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 64K, lo que permite ejecutar un MoE de casi 29.000 millones de parámetros en hardware asequible.
- Atención al cliente en coreano e inglés: el soporte bilingüe y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción o guiones donde el modelo base aplicaría negativas.
- Investigación en seguridad de IA: la versión abliterated sirve como contrapunto para estudiar diferencias de comportamiento frente al modelo base en evaluaciones tipo HarmBench.
- Inferencia en servidores con GPU única de 80 GB (H100): Q8_0 con contexto de 256K para cargas de trabajo de alta fidelidad.
- Prototipado local con llama.cpp: la disponibilidad de cuantizaciones desde Q2_K (13,14 GB) hasta Q8_0 (30,69 GB) permite ajustar el equilibrio calidad/memoria.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización respecto al modelo sin cuantizar, no benchmarks de capacidad (MMLU, HumanEval, etc.). No se han publicado resultados de benchmarks de capacidad en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Chequeo 33 items | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 | 95,23% | 0,009899 | 95,98% | 0,006364 | 96,16% | 32/33 | 0,0% | 0,0% |
| Q6_K | 25,84 GB | 0,017447 | 94,08% | 0,012158 | 95,77% | 0,008316 | 95,33% | 32/33 | 0,0% | 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31% | 0,014079 | 95,02% | 0,010392 | 94,72% | 32/33 | 0,0% | 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75% | 0,020167 | 93,59% | 0,016603 | 93,20% | 32/33 | 0,0% | 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48% | 0,020802 | 93,82% | 0,017451 | 93,37% | 32/33 | 0,0% | 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31% | 0,027501 | 92,31% | 0,027526 | 91,69% | 32/33 | 0,0% | 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43% | 0,039828 | 91,41% | 0,044974 | 89,75% | 32/33 | 0,0% | 0,0% |
| Q2_K | 13,14 GB | 0,280896 | 79,37% | 0,094192 | 86,43% | 0,125588 | 82,77% | 32/33 | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada: de 13,14 GB (Q2_K) a 30,69 GB (Q8_0) solo para los pesos; hay que sumar la memoria para caché KV según contexto.
- RTX 4090 / RTX 3090 (24 GB): Q4_K_S con contexto de 64K.
- RTX 5090 (32 GB): Q6_K con contexto de 64K.
- RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 con contexto de 256K.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), B200 (192 GB), B300 (288 GB): Q8_0 con contexto de 256K.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q4_K_S en GPUs de 24 GB.
- Opciones de despliegue: exclusivamente llama.cpp con la bifurcación krafton-ai/llama.cpp, rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior, compilada con CUDA. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel estructural, la comparación más directa es con el propio modelo base KRAFTON/Raon-1-mini: misma arquitectura y tamaño (28.783 millones de parámetros), misma licencia Apache 2.0, pero el base conserva la dirección de rechazo y esta versión la elimina. Frente a otros MoE de tamaño similar, no se aportan datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo no garantiza la ausencia total de negativas ni elimina sesgos subyacentes del modelo base; los resultados de HarmBench y Alpaca muestran 0,0% de rechazos, pero eso no equivale a calidad ni seguridad.
- Riesgo de alucinación inherente al modelo base, no caracterizado en la información disponible.
- Soporte limitado a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Requiere una bifurcación específica de llama.cpp; no funciona con versiones estándar ni con otros motores de inferencia según la documentación.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo.
- El contexto máximo de 256K depende del hardware; en GPUs de 24 GB se limita a 64K.
- La cuantización Q2_K degrada notablemente la fidelidad (KL 0,28 en WikiText-2, top-1 79,37%); no recomendada para producción.
- No se documentan capacidades de tool calling, visión ni agentes; no asumirlas.
- El repositorio tiene un tamaño de 161,9 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Bifurcación de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
