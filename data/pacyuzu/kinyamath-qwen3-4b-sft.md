# pacyuzu/kinyamath-qwen3-4b-sft

## Resumen

Kinyamath-qwen3-4b-sft es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario pacyuzu, orientado a mejorar el razonamiento matematico en kinyarwanda. Se trata de la primera etapa de un pipeline de entrenamiento mas amplio (Kinyamath), que posteriormente continua con GRPO en linea. El modelo parte de una arquitectura transformer densa de 4.022 millones de parametros y hereda la ventana de contexto y las capacidades del modelo base de Alibaba Qwen.

El problema que aborda es la escasez de modelos con competencia aritmetica y de resolucion de problemas verbales en kinyarwanda, un idioma con pocos recursos. Para ello se ha entrenado sobre un dataset bilingue compuesto por 10.651 filas en kinyarwanda (traducciones NLLB-200 de GSM8K y de las reformulaciones de MetaMathQA) y 5.359 filas en ingles procedentes de GSM8K, durante 2 epocas con una tasa de aprendizaje de 2e-5 sobre una unica GPU H100.

Es relevante ahora porque demuestra que un ajuste fino ligero sobre un modelo instruct pequeno puede aportar capacidades matematicas en un idioma de bajos recursos manteniendo el rendimiento en ingles (77,1% en 500 problemas de test de GSM8K). El modelo se publica bajo licencia Apache 2.0, aunque los datos de entrenamiento derivados de NLLB-200 tienen licencia CC-BY-NC-4.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales) |
| Idiomas soportados | kinyarwanda (rw), ingles (en) |
| Licencia | apache-2.0 (con caveat por la licencia CC-BY-NC-4.0 de los datos NLLB-200) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del transformer denso Qwen3-4B-Instruct-2507. No se introducen cambios arquitectonicos: se conservan las capas, la atencion y el tokenizador del modelo base. El entrenamiento se realizo con la herramienta Halo (repositorio whitecircle/halo, rama `work` de pacyuzu16/halo) sobre la configuracion `plus` del dataset pacyuzu/kinyamath-gsm8k-rw.

Los datos de entrenamiento combinan 10.651 filas en kinyarwanda, generadas mediante traduccion automatica con NLLB-200 de GSM8K y de las reformulaciones de MetaMathQA sobre GSM8K, y 5.359 filas en ingles de GSM8K. Se entrenaron 2 epocas con tasa de aprendizaje 2e-5 en una sola GPU H100. El resultado reportado es un 52,5% en la configuracion de validacion del dataset (media de 3 semillas) y un 77,1% en 500 problemas de test de GSM8K en ingles. Esta etapa constituye el punto de partida del GRPO en linea del proyecto Kinyamath; la etapa 1 anterior queda etiquetada como `v2-sft`.

## Capacidades

- Generacion de texto conversacional en kinyarwanda e ingles.
- Razonamiento matematico y resolucion de problemas verbales (entrenado especificamente sobre GSM8K y MetaMathQA).
- Aritmetica de varios pasos en contexto educativo y de problemas narrados.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion instruct, seguimiento de instrucciones).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no confirmado en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (rw, en).
- Modo thinking: la model card no menciona etiquetas think para este ajuste.

## Casos de uso

- Tutoria matematica en kinyarwanda: el modelo puede resolver problemas verbales de primaria y secundaria planteados en kinyarwanda, explicando los pasos intermedios, gracias al entrenamiento especifico sobre traducciones de GSM8K.
- Generacion de material didactico bilingue: producir enunciados y soluciones en kinyarwanda e ingles para libros de texto o plataformas educativas, aprovechando el dataset mixto de entrenamiento.
- Evaluacion automatica de respuestas matematicas: usar el modelo como corrector de soluciones de alumnos en kinyarwanda, comparando el razonamiento generado con la respuesta de referencia.
- Investigacion en NLP de bajos recursos: servir como punto de partida para experimentos de ajuste fino y GRPO en kinyarwanda, dado que el pipeline y los scripts de reproduccion estan publicados.
- Asistente de estudio para estudiantes ruandeses: conversaciones multi-turno en kinyarwanda sobre problemas aritmeticos, con cambio a ingles cuando se requiera terminologia tecnica.
- Prototipado de aplicaciones educativas offline: al ser un modelo de 4.000 millones de parametros, puede desplegarse en infraestructura modesta para demos y pruebas de concepto en entornos con conectividad limitada.
- Benchmarking de tecnicas de SFT y RL: comparar esta etapa SFT con la variante GRPO posterior del mismo proyecto para medir la ganancia del refuerzo en tareas matematicas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Validacion de pacyuzu/kinyamath-gsm8k-rw (config `plus`) | 52,5% | Media de 3 semillas |
| GSM8K test en ingles (500 problemas) | 77,1% | Evaluacion sobre subconjunto de 500 problemas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otras comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, mas memoria para el contexto y el runtime (en torno a 10-12 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones para un modelo denso de 4.000 millones de parametros).
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o A10G para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 o 4 bits; en FP16 requiere 12 GB o mas.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; al ser safetensors nativos, tambien es compatible con transformers y con el ecosistema de Qwen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pacyuzu/kinyamath-qwen3-4b-sft | 4.022 millones | no disponible | Matematicas en kinyarwanda e ingles (SFT) | apache-2.0 (datos CC-BY-NC-4.0) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 millones | no disponible en la informacion | Instruct general multilingue | apache-2.0 | Hugging Face |
| pacyuzu/kinyamath-qwen3-4b | no disponible | no disponible | Etapa posterior con GRPO en linea | no disponible | Hugging Face |

La comparativa con otros modelos especializados en matematicas para idiomas de bajos recursos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento en kinyarwanda provienen de traducciones automaticas con NLLB-200 (CC-BY-NC-4.0); es necesario verificar esa licencia antes de cualquier uso comercial, aunque los pesos se publiquen como apache-2.0.
- Riesgo de alucinacion en pasos intermedios de razonamiento, especialmente en problemas alejados de la distribucion de GSM8K y MetaMathQA.
- El rendimiento en kinyarwanda (52,5% en validacion) es notablemente inferior al de ingles (77,1% en GSM8K), lo que refleja la brecha de recursos entre idiomas.
- Cobertura limitada a dos idiomas (rw, en); no se garantiza un comportamiento correcto en otros idiomas.
- El ajuste esta centrado en matematicas de tipo GSM8K; puede degradarse en dominios cientificos o matematicos mas avanzados.
- Modelo de 4.000 millones de parametros: menor robustez que modelos mayores en razonamiento complejo y conversaciones largas.
- La model card no documenta evaluaciones de sesgo, seguridad ni toxicidad; se recomienda realizar una evaluacion propia antes de desplegar en produccion.
- Es una etapa intermedia de un pipeline (SFT previo a GRPO); para el estado final del proyecto debe consultarse la version posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b-sft
- Version posterior con GRPO: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/pacyuzu/kinyamath-gsm8k-rw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Rama de reproduccion del entrenamiento: https://github.com/pacyuzu16/halo/tree/work
