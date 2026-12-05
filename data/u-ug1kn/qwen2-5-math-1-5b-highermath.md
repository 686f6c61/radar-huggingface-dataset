# U-Ug1kn/Qwen2.5-Math-1.5B-HigherMath

## Resumen

Qwen2.5-Math-1.5B-HigherMath es un ajuste fino (fine-tune) del modelo Qwen2.5-Math-1.5B-Instruct de Alibaba, publicado por el usuario U-Ug1kn en Hugging Face. Se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M, pensado para ejecucion en CPU mediante Ollama o llama.cpp. El objetivo del ajuste no es mejorar la precision matematica, sino imponer una convencion de salida concreta: razonamiento paso a paso, LaTeX para las expresiones y la respuesta final dentro de `\boxed{}`, aplicado a problemas de nivel universitario (calculo, algebra lineal, ecuaciones diferenciales, series y probabilidad).

El modelo base es un transformer denso de tipo Qwen2 con 1.543.714.304 parametros, 28 capas, dimension oculta de 1536 y atencion con 12 cabezas y 2 cabezas KV (GQA). El contexto nativo es de 4096 tokens y el vocabulario de 151.936 tokens. El ajuste se realizo sobre 1500 ejemplos del dataset AI-MO/NuminaMath-CoT.

Es relevante para quien necesite un modelo matematico pequeno (986 MB en disco, aproximadamente 1,2 GB de RAM en inferencia), ejecutable en CPU y con salida facilmente parseable. El propio autor advierte que no es un asistente general, ni un modelo de codigo, ni un modelo que lidere benchmarks; su valor esta en el formato de salida y en el bajo coste de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, 28 capas, hidden 1536, FFN 8960) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens nativos (sin escalado RoPE) |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen-math-q4_k_m.gguf, 986.047.936 bytes) |
| Atencion | 12 cabezas, 2 cabezas KV (GQA), head dim 128 |
| Vocabulario | 151.936 tokens |
| RoPE | theta = 10000, sin metadatos de escalado (yarn/linear ausentes) |
| Token EOS | 151645 (`<|im_end|>`) |
| Token de padding | 151665 (heredado del conversor; incorrecto para padding por lotes) |
| SHA256 | 68ab90816945626aed4320d37a2f41300a7e9117aa01b0b5715cb090d9f4124e |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-Math-1.5B-Instruct: un transformer denso de 28 capas con atencion de consultas agrupadas (GQA, 12 cabezas de consulta y 2 de clave/valor), dimension oculta de 1536 y FFN de 8960. El ajuste fino se realizo sobre 1500 ejemplos del dataset AI-MO/NuminaMath-CoT, que contiene soluciones con cadena de pensamiento. El objetivo del entrenamiento fue fijar una convencion de salida (razonamiento paso a paso, LaTeX y respuesta final en `\boxed{}`) para problemas universitarios.

El autor documenta una comparacion tensor a tensor contra el modelo base convertido a la misma cuantizacion: 142 de 338 tensores resultaron bit-identicos. No se especifican hiperparametros de entrenamiento, numero de epochs ni si hubo RLHF o DPO adicional; esos datos no estan disponibles en la informacion proporcionada. Una innovacion practica destacable es la verificacion de metadatos del propio GGUF (contexto, RoPE, EOS, padding) en lugar de confiar en los registros de entrenamiento, y la advertencia explicita de que el modelo no debe usarse con `num_ctx` superior a 4096 porque no hay configuracion de escalado RoPE.

## Capacidades

- Generacion de texto con razonamiento matematico paso a paso en ingles.
- Resolucion de problemas de calculo (derivadas, integrales), algebra lineal (autovalores), ecuaciones diferenciales, series (criterios de convergencia), probabilidad (teorema de Bayes) e integrales de superficie.
- Salida en LaTeX con la respuesta final dentro de `\boxed{}`, parseable con busqueda de llaves balanceadas.
- Formato conversacional compatible con la plantilla de chat de Qwen (roles system/user/assistant).
- No soporta tool calling ni function calling.
- No soporta ejecucion de codigo, Python ni calculadora; el prompt de sistema debe prohibirlo explicitamente porque el modelo base fue entrenado para razonamiento con herramientas integradas.
- No soporta agentes ni razonamiento multi-paso con herramientas externas.
- Multilingue: no; responde en ingles incluso ante entradas en otros idiomas (en una prueba con enunciado en ruso, la salida contuvo 0 caracteres cirilicos).
- No dispone de modo thinking explicito ni capacidades de vision o audio.

## Casos de uso

- Generacion de soluciones matematicas de nivel universitario en ingles: el modelo produce desarrollos paso a paso en LaTeX con respuesta final en `\boxed{}`, adecuado para materiales docentes o bancos de ejercicios donde se requiere formato uniforme y parseable.
- Evaluacion automatica de problemas matematicos: al delimitar la respuesta con `\boxed{}`, un pipeline puede extraerla con coincidencia de llaves balanceadas y compararla con `math-verify`, evitando falsos negativos por diferencias de notacion (por ejemplo, `1/2` frente a `\frac{1}{2}`).
- Despliegue en entornos sin GPU: con 986 MB en disco y aproximadamente 1,2 GB de RAM a contexto 4096, cabe en servidores modestos o portatiles y se ejecuta por CPU a 17,8-19,7 tok/s en un Ryzen 7 5700G.
- Prototipado rapido de asistentes matematicos via Ollama: el Modelfile incluido fija temperatura 0, contexto 4096 y `num_predict` 3584, lo que permite levantar un servicio local con un solo comando.
- Generacion de datasets sinteticos de soluciones matematicas con formato consistente: util para aumentar corpus de entrenamiento donde se exige LaTeX y respuesta final delimitada.
- Verificacion de formato en pipelines de investigacion: al ser un fine-tune centrado en convencion de salida, sirve para estudiar como el ajuste con pocos ejemplos afecta al formato sin alterar sustancialmente los pesos (142 de 338 tensores bit-identicos respecto al base).
- Uso educativo interactivo en ingles: conversaciones multi-turno dentro de la ventana de 4096 tokens, reservando aproximadamente 3500 tokens para la generacion porque las soluciones largas alcanzan los 1788 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. El autor incluye una comprobacion puntual (spot-check) de 6 problemas resueltos en CPU con decodificacion greedy, que no constituye una evaluacion formal:

| Problema | Correcto | Tokens generados | `\boxed{}` extraible |
|---|---|--:|:-:|
| d/dx [x^3 ln x] | si | 397 | si |
| Integral de x e^{2x} dx | si | 642 | si |
| Autovalores de [[2,1],[1,2]] | si | 475 | si |
| Bayes: sensibilidad 99 %, especificidad 95 %, prevalencia 1 % | si | 556 | si |
| Convergencia de la serie sum n!/n^n | si | 713 | si |
| Integral de superficie sobre el cubo unitario (teorema de la divergencia y re-derivacion cara a cara) | si | 1.788 | si |

Condiciones medidas: Ollama 0.40.16, solo CPU (AMD Ryzen 7 5700G, 8 nucleos), temperatura 0, seed 0, contexto 4096, `num_predict` 4096. Rendimiento: 17,8-19,7 tok/s, 23-45 s por problema, aproximadamente 1,2 GB de RAM. El autor indica explicitamente que no reclama ninguna ventaja de precision frente al modelo base.

## Requisitos de hardware

- VRAM estimada: no aplica para la version publicada; el modelo esta pensado para CPU. En GPU, con Q4_K_M, la huella de pesos ronda 1 GB y el consumo total depende del contexto (aproximadamente 1,2 GB de RAM medidos en CPU a contexto 4096).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 2-4 GB de VRAM libre puede alojarlo.
- Cabe en GPU consumer: si, por tamano; el autor no publica pruebas en GPU.
- Opciones de despliegue: Ollama (probado), llama.cpp (etiqueta del repo) y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput medidos: 17,8-19,7 tok/s en CPU (Ryzen 7 5700G, 8 nucleos), 23-45 s por problema, con `num_ctx` 4096 y `num_predict` 4096.
- Advertencia de contexto: no configurar `num_ctx` por encima de 4096; el GGUF no incluye escalado RoPE y el modelo extrapola fuera de las posiciones entrenadas, degradando la coherencia. Reservar aproximadamente 3500 tokens para generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B-HigherMath | 1,54 B | 4096 | ingles | Apache 2.0 | GGUF Q4_K_M | Fine-tune de formato sobre 1500 ejemplos de NuminaMath-CoT |
| Qwen2.5-Math-1.5B-Instruct (base) | 1,54 B | 4096 | ingles y otros | Apache 2.0 | safetensors, GGUF | Modelo base; entrenado para razonamiento con herramientas; tambien emite `\boxed{}` con la plantilla de chat |
| Qwen2.5-Math-7B-Instruct | 7,6 B (aproximado, no confirmado en la informacion) | no disponible en la informacion | no disponible | Apache 2.0 | safetensors, GGUF | Version mayor de la familia; requiere mas recursos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: ante entradas en otros idiomas responde en ingles; la traduccion no forma parte del modelo.
- Sin herramientas: no ejecuta Python, calculadora ni tool calling; si no se prohibe explicitamente en el prompt de sistema, el modelo base puede intentar razonamiento con herramientas integradas.
- Contexto limitado a 4096 tokens sin escalado RoPE; superarlo provoca extrapolacion y perdida de coherencia. Las soluciones largas pueden alcanzar 1788 tokens, por lo que hay que reservar espacio para la generacion.
- El token de padding heredado (151665) es incorrecto para inferencia por lotes; solo es seguro en flujo unico.
- Riesgo de alucinacion: el autor no publica tasas de error ni evaluaciones formales; el spot-check de 6 problemas no es evidencia de precision general.
- No se reclama ninguna ventaja de precision frente al modelo base; el ajuste se centra en el formato de salida.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset NuminaMath-CoT.
- El autor advierte que no es un asistente general ni un modelo de codigo; no debe emplearse como tal en produccion.
- Para comparar respuestas correctamente hay que usar `math-verify`; la comparacion de cadenas simples marca como incorrectas respuestas validas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/U-Ug1kn/Qwen2.5-Math-1.5B-HigherMath
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Paper de referencia (arXiv 2409.12122): https://arxiv.org/abs/2409.12122
- Herramienta de verificacion matematica: https://github.com/huggingface/Math-Verify
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
