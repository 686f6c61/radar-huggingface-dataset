# Thox-ai/ThoxQwen3.8-2B-Reason-GGUF

## Resumen

ThoxQwen3.8-2B-Reason es un ajuste fino mediante LoRA del modelo empero-ai/Qwen3.8-2B-Distill, desarrollado por THOX.ai para su motor de inferencia en dispositivo ThoxChat. El objetivo declarado es doble: reducir la longitud de las cadenas de razonamiento (menos tokens por respuesta) y mejorar la fiabilidad del formato de respuesta y del uso nativo de herramientas. Se distribuye exclusivamente en formato GGUF, pensado para llama.cpp y Ollama.

La arquitectura subyacente es un transformer decoder-only de aproximadamente 1.940 millones de parámetros (1.942.653.248 según los safetensors del repositorio), con licencia Apache-2.0 y soporte declarado únicamente para inglés. El modelo se ofrece en seis cuantizaciones distintas (Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), con tamanos de fichero de entre 1,13 GB y 2,08 GB, y con variantes etiquetadas por dispositivo (thoxair, thoxmini, thoxclip, thoxkey) que fijan tamano y longitud de contexto.

Su relevancia actual radica en el nicho de razonamiento en el borde (edge AI): un modelo de 2B que cabe en 4 GB de RAM, que emite llamadas a funciones nativas con una tasa del 100 % en la evaluacion del autor y que reduce los tokens de razonamiento respecto al modelo base (150 frente a 209 tokens de mediana en GSM8K). La model card documenta resultados medidos con llama.cpp en CPU y GPU de escritorio, no en las placas ARM objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8-2B-Distill); no se detalla en la model card |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la variante thoxair; 32.768 en thoxmini, thoxclip y thoxkey; automatica en iOS |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (el repo tambien incluye safetensors); compatible con llama.cpp y Ollama 0.17.1+ |

## Arquitectura y entrenamiento

El modelo parte de empero-ai/Qwen3.8-2B-Distill y se ajusta con un LoRA entrenado sobre las respuestas correctas mas cortas que genera el propio modelo base, es decir, un esquema de autodestilacion orientado a comprimir el razonamiento. Los datasets citados en las etiquetas son openai/gsm8k, EleutherAI/hendrycks_math, allenai/ai2_arc y NousResearch/hermes-function-calling-v1. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura, sino en el postentrenamiento: el ajuste persigue tres objetivos medibles simultaneamente: aumentar la tasa de respuestas en formato `\boxed{}` (del 10,7 % al 100 % en GSM8K), disparar la tasa de llamadas a herramientas nativas (del 11,6 % al 100 %) y acortar las cadenas de razonamiento (mediana de 209 a 150 tokens en GSM8K). El repositorio incluye ficheros de evaluacion en `eval/` contra los que, segun el autor, se verifican las cifras publicadas. No se menciona decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso (chain-of-thought) con etiquetas think.
- Razonamiento matematico: aritmetica de varios pasos (GSM8K) y problemas de nivel 1 a 4 (MATH).
- Respuestas de opcion multiple con formato de respuesta consistente (ARC-Challenge).
- Llamada nativa a funciones y herramientas (tool calling / function calling) con formato estructurado.
- Abstenerse de llamar a herramientas cuando no son relevantes (100 % en la evaluacion del autor).
- Razonamiento multi-paso encadenado dentro de un mismo turno.
- Despliegue en dispositivo: iOS (ThoxChat) y placas ARM de bajas prestaciones via Ollama.
- No se declaran capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente conversacional en el movil sin conexion: integrado en ThoxChat para iPhone con la cuantizacion Q4_K_M, el modelo corre localmente y responde sin enviar datos a la nube, lo que resulta adecuado por su tamano de 1,31 GB y su gestion automatica de contexto por parte de la app.
- Automatizacion de tareas en hardware empotrado: en placas Allwinner A733 con 4 GB (ThoxAir) el tag thoxair fija Q4_K_M y 8.192 tokens de contexto con un pico de RAM medido de 1.635 MB, lo que permite asistentes de voz o de texto en dispositivos de bajo coste.
- Agentes con herramientas en el borde: la tasa de llamada nativa del 100 % permite construir flujos donde el modelo decide invocar funciones (calendario, clima, APIs locales) sin prompts de formato adicionales; el 100 % de no-llamada ante herramientas irrelevantes reduce falsos positivos.
- Tutoria de matematicas de nivel escolar: con un 80 % en GSM8K y respuestas siempre en `\boxed{}`, el modelo es util para generar soluciones paso a paso cuyo resultado final se puede extraer y verificar de forma programatica.
- Generacion de preguntas y respuestas de opcion multiple: el 87,3 % en ARC-Challenge y el formato de respuesta consistente lo hacen apto para crear bancos de items o para responder cuestionarios estructurados en aplicaciones educativas.
- Procesamiento por lotes en servidor modesto: al ser un modelo de ~2B en GGUF, se puede servir con llama.cpp u Ollama en una unica GPU consumer o en CPU, con contexto de hasta 32.768 tokens, para tareas de clasificacion, extraccion o resumen en ingles.
- Prototipado rapido de pipelines de razonamiento: su menor longitud de cadena (150 tokens de mediana en GSM8K) reduce el coste por consulta frente al modelo base en entornos con latencia o ancho de banda limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Q8_0 con llama.cpp, mismo prompt de sistema y mismas semillas sobre el modelo base y el ajustado:

| Test | Base (Qwen3.8-2B-Distill) | ThoxQwen3.8-2B-Reason |
|---|---|---|
| GSM8K (exactitud) | 68,7 % | 80,0 % |
| MATH (niveles 1-4) | 66,7 % | 74,0 % |
| ARC-Challenge | 65,3 % | 87,3 % |
| GSM8K en `\boxed{}` | 10,7 % | 100,0 % |
| MATH en `\boxed{}` | 84,0 % | 98,7 % |
| ARC-Challenge en `\boxed{}` | 0,0 % | 100,0 % |
| Llamada a herramienta nativa | 11,6 % | 100,0 % |
| Coincidencia exacta de herramienta | 2,7 % | 56,2 % |
| Sin llamada con herramientas irrelevantes | 100,0 % | 100,0 % |
| GSM8K, mediana de tokens | 209 | 150 |
| MATH, mediana de tokens | 239 | 210 |

Rendimiento por cuantizacion (misma evaluacion, 150 items por test, muestreo activo):

| Tamano | Fichero | GSM8K | MATH L1-4 | ARC-C | Llamada nativa / exacta |
|---|---|---|---|---|---|
| Q3_K_M | 1,13 GB | 70,0 % | 66,7 % | 82,7 % | 100 % / 56,2 % |
| IQ4_XS | 1,23 GB | 76,7 % | 75,3 % | 84,0 % | 100 % / 58,9 % |
| Q4_K_M | 1,31 GB | 81,3 % | 68,7 % | 86,0 % | 100 % / 56,8 % |
| Q5_K_M | 1,45 GB | 73,3 % | 71,3 % | 87,3 % | 100 % / 56,8 % |
| Q6_K | 1,61 GB | 80,0 % | 71,3 % | 85,3 % | 100 % / 56,8 % |
| Q8_0 | 2,08 GB | 80,0 % | 74,0 % | 87,3 % | 100 % / 56,2 % |

El autor advierte que, con 150 items y muestreo activo, las diferencias de unos ±4 puntos entre cuantizaciones son ruido y no un ranking real; Q3_K_M es el unico escalon claramente inferior. No se han publicado resultados de MMLU, HumanEval ni comparaciones con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 1,13 GB (Q3_K_M) y 2,08 GB (Q8_0) solo para los pesos; el pico de RAM medido con el modelo completamente cargado (sin mmap) es de 1.635 MB para Q4_K_M con 8.192 de contexto y de 2.662 MB para Q8_0 con 32.768 de contexto.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM puede alojar las cuantizaciones Q4_K_M o Q8_0 con contexto moderado.
- Cabe en GPU consumer: si; el modelo esta disenado para hardware de 4 GB de RAM (ThoxAir) y se ha probado en iPhone.
- Placas objetivo: Allwinner A733 octa-core a 2,0 GHz con NPU de 3 TOPS; ThoxAir con 4 GB LPDDR5; ThoxMini y ThoxClip con 12 GB. ThoxKey no ejecuta el modelo: lo corre el PC anfitrion (la propia Key es un RV1103 con 64 MB).
- Opciones de despliegue: llama.cpp, Ollama 0.17.1 o superior (tags thoxair, thoxmini, thoxclip, thoxkey) y ThoxChat para iOS. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el pico de RAM y las puntuaciones se midieron en CPU y GPU de escritorio, y que la velocidad en las placas ARM no se ha medido; solo afirma que en iPhone "funciona y responde con rapidez", sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formatos |
|---|---|---|---|---|---|
| ThoxQwen3.8-2B-Reason | ~1,94 B | 8.192-32.768 | 80,0 % (Q8_0) | Apache-2.0 | GGUF, safetensors |
| empero-ai/Qwen3.8-2B-Distill (base) | ~1,94 B | no disponible | 68,7 % | no disponible en la informacion | no disponible |
| Alternativas de ~2B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables en la informacion proporcionada es contra el modelo base, que pierde en todas las metricas reportadas (exactitud, formato de respuesta y llamada a herramientas) pero gana en longitud de cadena en algunos casos. No se dispone de datos de benchmarks de terceros (Llama 3.2 1B/3B, Gemma 2 2B, Phi-3-mini u otros) en la informacion disponible, por lo que no se puede establecer una comparativa externa fiable.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El autor reconoce que parte de la mejora en exactitud proviene de que el formato `\boxed{}` facilita la correccion automatica, especialmente en ARC, por lo que las cifras no son directamente comparables con evaluaciones que usen otro criterio de extraccion.
- La evaluacion se hizo con 150 items por test y muestreo activo: diferencias de ±4 puntos entre cuantizaciones son ruido estadistico.
- El pico de RAM y las puntuaciones se midieron en CPU y GPU de escritorio, no en las placas ARM objetivo; el rendimiento en dispositivo no esta medido.
- La coincidencia exacta de llamadas a herramientas es del 56,2 %, lo que implica que cerca de la mitad de las llamadas no coinciden con la referencia aun emitiendose en el formato correcto; en produccion conviene validar los argumentos antes de ejecutar acciones.
- Riesgo de alucinacion inherente a un modelo de ~2B; no se documentan mitigaciones especificas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Aunque la licencia es Apache-2.0, el modelo base es de un tercero (empero-ai) y no se detallan en la informacion disponible las condiciones de su licencia original ni posibles restricciones heredadas.
- El uso comercial esta permitido por Apache-2.0, pero la ausencia de evaluaciones de robustez y seguridad desaconseja su despliegue en dominios sensibles sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen3.8-2B-Reason-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Hendrycks MATH: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales fuera de la model card y los enlaces anteriores.
