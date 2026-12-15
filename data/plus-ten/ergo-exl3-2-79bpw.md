# Plus-Ten/Ergo-EXL3-2.79bpw

## Resumen

Ergo EXL3 2.79bpw es una cuantización de precisión mixta del modelo base Amazon-FMR/Ergo-bf16, publicada por el usuario Plus-Ten y construida con el método de cuantización de HawkBearPig sobre la librería exllamav3. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de gran escala: la model card cita el checkpoint de referencia como Ergo-1.1T, lo que sitúa al modelo original en el entorno del billón de parámetros. El pack cuantizado ocupa 395,6 GB en disco, con una media de 2,748 bits por peso en los expertos enrutados y anchuras individuales por experto entre 2 y 4 bits en pasos de medio bit.

El objetivo de esta publicación es ofrecer una alternativa compacta al release oficial MXFP4 de Amazon (626 GB): el pack es un 37 % más pequeño y, según las mediciones del autor, mantiene una divergencia KL frente a BF16 ligeramente inferior (0,0245 frente a 0,0250 en el conjunto de evaluación). Está pensado para despliegues de inferencia en los que el espacio de almacenamiento y la memoria son críticos, y se decodifica con exllamav3.

La relevancia de esta ficha radica en que documenta una comparativa cuantitativa poco habitual entre cuatro cuantizaciones del mismo modelo base, con métricas de KL por posición, perplejidad y coincidencia del token más probable frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); detalles de capas y dimensión no disponibles |
| Parametros totales | No disponible en la información proporcionada (el modelo base se referencia como Ergo-1.1T) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 de precisión mixta: expertos enrutados con anchuras por experto de {2, 2,5, 3, 3,5, 4} bits (media 2,748 bits); atención y expertos compartidos a 6 bits en capas 0-6 y 5 bits después; cabeza de salida a 6 bits; embedding, normas y router en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (licencia "other") |
| Formato de pesos | EXL3 (exllamav3); pack de 395,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts. En esta cuantización, cada experto enrutado recibe su propia anchura de bits, seleccionada individualmente entre 2 y 4 bits en incrementos de medio bit, con una media resultante de 2,748 bits por peso. El resto de componentes sigue un esquema fijo: atención y expertos compartidos a 6 bits en las capas 0 a 6 y a 5 bits en las posteriores, cabeza de salida a 6 bits, y embedding, normas y router conservados en BF16 sin cuantizar. Todas las anchuras están documentadas en el `config.json` del repositorio.

El proceso de cuantización se realizó capa por capa desde el checkpoint BF16, usando las herramientas v2 de HawkBearPig (`ergoq`, `ergoq_a`) sobre exllamav3 en el commit `b1adc573` con el codebook `mul1`. La calibración combinó 1.440 filas de HawkBearPig con 412 filas de conversaciones de Ergo. No se dispone de información sobre los datos de entrenamiento originales del modelo base, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto en inglés, con soporte para conversación multi-turno.
- Razonamiento con modo de pensamiento: la model card evalúa por separado los tokens de "thinking" y las respuestas finales, lo que indica que el modelo base produce etiquetas think.
- Llamadas a herramientas (tool calls): evaluado como categoría específica con KL de 0,1054, la más alta entre todas las categorías medidas.
- Generación de código y depuración: categorías "Code" y "Debug" evaluadas por separado.
- Matemáticas y lógica: categorías "Math" y "Logic" presentes en la evaluación de conversaciones.
- Contenido técnico y prosa: evaluados como categorías independientes.
- Capacidad multilingüe limitada: la model card incluye una categoría "Multilingual" en la evaluación de conversaciones, pero el campo `language` solo declara inglés.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Despliegue de inferencia en memoria limitada: el pack de 395,6 GB permite servir el modelo en configuraciones de GPU de gama alta (por ejemplo, nodos con 8×H100 de 80 GB) donde el release MXFP4 de 626 GB no cabría con holgura. La decodificación se realiza con exllamav3.
- Asistentes de código en producción: el modelo mantiene una KL de 0,0151 en la categoría Code y un 98,48 % de coincidencia del token más probable con BF16, lo que lo hace adecuado para autocompletado y generación de código con fidelidad cercana al modelo completo.
- Pipelines de agentes con tool calling: aunque la categoría de tool calls es la de mayor divergencia (KL 0,1054), el pack sigue siendo inferior al MXFP4 oficial (0,1104) y soporta llamadas a funciones, lo que permite integrarlo en flujos de agentes con herramientas externas.
- Razonamiento matemático y lógico: las categorías Math y Logic obtienen KL de 0,0246 y 0,0249 respectivamente en respuestas finales, adecuadas para tareas de resolución de problemas con verificación posterior.
- Generación de documentación técnica: la categoría Technical obtiene KL de 0,0114 y un 98,72 % de coincidencia de token, lo que lo hace útil para redacción de documentación y explicaciones técnicas en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts de medición y conversión en `tools/`, lo que permite reproducir las métricas de KL y perplejidad para investigación sobre cuantización de precisión mixta en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de fidelidad frente a BF16:

| Metrica | Este pack | HawkBearPig 3.08 v2 | Mia-AiLab 2.5 | Amazon MXFP4 |
|---|---:|---:|---:|---:|
| Tamano | 395,6 GB | 437,1 GB | 361,8 GB | 626 GB |
| KL global (154 filas) | 0,0245 | 0,0198 | 0,0445 | 0,0250 |
| KL chat | 0,0142 | 0,0105 | 0,0236 | 0,0140 |
| KL tool calls | 0,1054 | 0,0901 | 0,1808 | 0,1104 |
| KL codigo | 0,0151 | 0,0121 | 0,0330 | 0,0143 |
| KL tecnico | 0,0114 | 0,0087 | 0,0323 | 0,0126 |
| KL prosa | 0,0058 | 0,0043 | 0,0167 | 0,0053 |
| Perplejidad (BF16 1,8033) | 1,8140 | 1,8102 | 1,8446 | 1,8125 |
| Coincidencia top token | 97,25 % | 97,56 % | 96,19 % | 97,15 % |

En las 66 conversaciones retenidas de Ergo, la KL en respuestas finales es 0,0248 (frente a 0,0229 de HawkBearPig 3.08 v2 y 0,0409 de Mia-AiLab 2.5), y en tokens de pensamiento 0,0912 (0,0849 y 0,1385 respectivamente). La perplejidad en respuestas finales es 1,1183 frente a 1,1050 de BF16.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 395,6 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria agregada más el overhead de contexto y activaciones. No se dispone de cifras exactas de VRAM en la información proporcionada.
- GPU recomendadas: no disponibles en la información. Por el tamaño del pack, se necesitan configuraciones multi-GPU de gama alta; no cabe en GPU de consumo individual.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090, 3090, etc.) por el tamaño del pack.
- Opciones de despliegue: exllamav3 es la librería indicada en la model card para decodificar el formato EXL3. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | KL global | Perplejidad | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Ergo EXL3 2.79bpw (este) | 395,6 GB | 0,0245 | 1,8140 | amazon-ergo-open-weight-license | Hugging Face, Plus-Ten |
| HawkBearPig Ergo-EXL3-3.08bpw v2 | 437,1 GB | 0,0198 | 1,8102 | no disponible | Hugging Face, HawkBearPig |
| Mia-AiLab Ergo-1.1T-EXL3-v2-2.5bpw | 361,8 GB | 0,0445 | 1,8446 | no disponible | Hugging Face, Mia-AiLab |
| Amazon MXFP4 (Ergo) | 626 GB | 0,0250 | 1,8125 | amazon-ergo-open-weight-license | Hugging Face, Amazon-FMR |

El pack de este repositorio es un 37 % más pequeño que el MXFP4 oficial con KL ligeramente inferior, y un 10 % más pequeño que HawkBearPig 3.08 v2 con KL aproximadamente un 20 % superior en el conjunto de evaluación. Frente a Mia-AiLab 2.5, es un 9 % más grande pero con KL 1,8 veces menor.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente inglés; el rendimiento en otros idiomas no está garantizado, aunque se evalúa una categoría "Multilingual" en las conversaciones.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o alucinación; las métricas disponibles miden solo fidelidad frente a BF16, no corrección factual.
- Divergencia en tool calls: la categoría de llamadas a herramientas tiene la KL más alta (0,1054), lo que indica mayor degradación respecto a BF16 en ese tipo de contenido.
- Tokens de pensamiento: la KL en tokens de pensamiento (0,0912) es notablemente superior a la de respuestas finales (0,0248), lo que sugiere mayor deriva en el razonamiento interno.
- Restricciones de licencia: la licencia amazon-ergo-open-weight-license es de tipo "other"; deben revisarse sus términos antes de cualquier uso comercial.
- Dependencia de exllamav3: el formato EXL3 requiere esta librería específica para la decodificación, lo que limita la portabilidad a otros motores de inferencia.
- Requisitos de memoria: 395,6 GB de pesos implican infraestructura multi-GPU de gama alta, fuera del alcance de entornos de consumo.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; el pack es reciente y no cuenta con validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Plus-Ten/Ergo-EXL3-2.79bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- HawkBearPig Ergo-EXL3-3.08bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw
- HawkBearPig Ergo-EXL3-3.08bpw v2: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw-v2
- Mia-AiLab Ergo-1.1T-EXL3-v2-2.5bpw: https://huggingface.co/Mia-AiLab/Ergo-1.1T-EXL3-v2-2.5bpw
- Amazon MXFP4 Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Scripts de medición y conversión: ruta `tools/README.md` dentro del repositorio
