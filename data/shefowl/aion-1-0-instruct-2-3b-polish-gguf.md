# shefowl/Aion-1.0-Instruct-2.3B-Polish-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-Polish-GGUF es la distribucion en formato GGUF del modelo Aion-1.0-Instruct-2.3B-Polish, una adaptacion al polaco del modelo Microsoft Aion-1.0-Instruct-2.3B. Lo publica el usuario shefowl en Hugging Face y esta pensado para su uso con llama.cpp. El modelo base es un transformer de 2.288.831.488 parametros (2,3B) afinado para instrucciones y adaptado al idioma polaco, manteniendo capacidad de respuesta tambien en ingles.

La relevancia de esta publicacion es doble. Por un lado, ofrece una via practica de ejecutar un modelo de 2,3B especializado en polaco en hardware de consumo, con cuantizaciones que van de 2,44 GB (Q8_0) a 1,47 GB (Q4_K_M). Por otro, documenta con rigor el impacto de la cuantizacion en polaco frente a ingles, incluyendo matrices de importancia (imatrix) y evaluaciones de calidad de escritura. Es un trabajo de cuantizacion con metodologia medible, no solo una conversion de pesos.

Una advertencia importante: la arquitectura Aion no esta soportada por llama.cpp estandar, LM Studio ni Ollama. Para cargar estos ficheros hace falta compilar llama.cpp con un parche de port (el de Xylolabs o el de AtomicChat), lo que limita su uso a usuarios dispuestos a compilar desde fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aion (transformer, segun el modelo base Microsoft Aion-1.0-Instruct-2.3B); no disponible el detalle interno completo |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | ventana deslizante de 2.048 tokens; evaluado a 4.096 tokens de contexto en las pruebas de KLD |
| Tipos de cuantizacion | BF16 (referencia), Q8_0, Q6_K, Q5_K_M, Q4_K_M; no publicados IQ4_XS ni IQ3_M |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es una adaptacion al polaco del Microsoft Aion-1.0-Instruct-2.3B, un transformer de 2,3B parametros afinado para instrucciones. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion remite a la model card del modelo base. Lo que si se documenta con detalle es el proceso de cuantizacion: las variantes Q6_K, Q5_K_M y Q4_K_M se generaron con una matriz de importancia (`imatrix-pl.gguf`) calculada sobre 190.000 tokens de texto web polaco y ejemplos de chat en ingles y polaco. Sin esa matriz, la calidad de Q4_K_M cae de forma notable (KLD en polaco de 0,0259 a 0,143 y coincidencia del siguiente token del 91,4% al 80,5%).

Un hallazgo tecnico destacable es que el idioma del texto de calibracion apenas importa: una matriz solo en ingles da un KLD en polaco de 0,0271 frente a 0,0259 con la matriz mixta. Tambien se comprobo que el GGUF en BF16 reproduce la perplejidad del modelo en transformers sobre los mismos fragmentos de 4.096 tokens (13,475 frente a 13,477), lo que valida el port de la arquitectura.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en polaco e ingles.
- Redaccion en polaco con calidad medida mediante el dataset polish-writing-eval (454 prompts, decodificacion greedy).
- Respuesta a prompts de chat multi-turno mediante plantilla de chat embebida (requiere `--jinja` en llama.cpp).
- Capacidad de razonamiento y codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en polaco para webs y aplicaciones: el modelo mantiene conversaciones multi-turno en polaco con una ventana de 2.048 tokens, suficiente para dialogos de soporte de longitud moderada, y cabe en 1,47 GB en Q4_K_M.
- Generacion de borradores de texto en polaco: redaccion de correos, resumenes y parrafos con una tasa de error medida de 2,39 errores por 100 palabras en Q4_K_M, practicamente identica a la del modelo BF16 (2,49).
- Procesamiento por lotes en CPU: con 40 t/s en Q4_K_M sobre un Ryzen 7 7700X de 8 hilos, es viable clasificar o reescribir grandes volumenes de texto polaco sin GPU.
- Prototipado local en portatiles y equipos sin GPU dedicada: las cuantizaciones Q5_K_M (1,67 GB) y Q4_K_M (1,47 GB) permiten experimentar con un modelo de instrucciones en polaco en hardware modesto.
- Traduccion asistida y parafraseo polaco-ingles: al soportar ambos idiomas, sirve para tareas de reescritura y adaptacion de contenido entre las dos lenguas, aunque sin garantias de calidad de traduccion documentadas.
- Despliegue en servidores con GPU AMD: con ROCm y una Radeon RX 7900 XTX se alcanzan 250 t/s en Q4_K_M, adecuado para servir respuestas interactivas a varios usuarios.
- Investigacion sobre cuantizacion: los datos de KLD y la imatrix publicada permiten reproducir y estudiar el efecto de la cuantizacion en lenguas de recursos medios como el polaco.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos publicados son metricas de fidelidad de cuantizacion y de calidad de escritura:

| Metrica | BF16 (ref.) | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|
| Tamano | 4,59 GB | 2,44 GB | 1,89 GB | 1,67 GB | 1,47 GB |
| KLD medio, polaco | 0 | 0,0037 | 0,0091 | 0,0100 | 0,0259 |
| Coincidencia siguiente token, polaco | 100% | 96,6% | 94,7% | 94,5% | 91,4% |
| KLD medio, ingles | 0 | 0,0031 | 0,0059 | 0,0066 | 0,0160 |
| Errores / 100 palabras (writing eval) | 2,49 | 2,51 | no disponible | no disponible | 2,39 |

Las diferencias de calidad de escritura entre Q8_0 y BF16 (+0,03 errores/100 palabras, IC −0,22 a +0,29) y entre Q4_K_M y BF16 (−0,11, IC −0,41 a +0,21) no son medibles estadisticamente. Q4_K_M obtiene 0,10 puntos menos en la puntuacion de tarea (−0,20 a −0,00). El polaco sufre mas la cuantizacion que el ingles en todos los tamanos. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para Q8_0, 1,9 GB para Q6_K, 1,7 GB para Q5_K_M y 1,5 GB para Q4_K_M, mas el espacio de contexto y el runtime.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM; probado en Radeon RX 7900 XTX con ROCm (198 t/s en Q8_0, 250 t/s en Q4_K_M). Para CUDA, compilar con `-DGGML_CUDA=ON`; para ROCm, con `-DGGML_HIP=ON`.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o mas, y tambien en CPU pura.
- CPU: 24 t/s en Q8_0 y 40 t/s en Q4_K_M sobre un Ryzen 7 7700X con 8 hilos.
- Opciones de despliegue: llama.cpp compilado con el parche de port de Aion (Xylolabs o AtomicChat). llama-server, llama-cli y llama-perplexity. LM Studio, Ollama y llama.cpp estandar no lo soportan.
- Comando de referencia: `llama-server -hf shefowl/Aion-1.0-Instruct-2.3B-Polish-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Polish (este) | 2,3B | 2.048 (ventana deslizante) | pl, en | MIT | Requiere port de llama.cpp; especializado en polaco |
| Microsoft Aion-1.0-Instruct-2.3B (base) | 2,3B | no disponible | en (principalmente) | MIT | Modelo original; misma arquitectura |
| Modelos GGUF de 2-3B genericos (p. ej. familias Llama/Qwen de ese tamano) | ~2-3B | variable, habitualmente 4k-32k | multilingue | variable | Soporte nativo en llama.cpp/Ollama; menor especializacion en polaco |

No se dispone de comparaciones de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Bucles de generacion: el modelo completo produce bucles en aproximadamente una cuarta parte de sus respuestas con decodificacion greedy, y las versiones cuantizadas se comportan igual. Es imprescindible limitar la longitud de salida.
- Compatibilidad: no funciona en llama.cpp estandar, LM Studio ni Ollama; requiere compilar con un parche de port. El parche de AtomicChat no ha sido probado por el autor.
- Sesgos: no documentados en la informacion disponible; al entrenarse con texto web, es esperable que herede sesgos de ese corpus.
- Alucinacion: riesgo no cuantificado en la model card; como modelo pequeno de 2,3B, la fiabilidad factua es limitada.
- Idioma: el polaco se degrada mas que el ingles con la cuantizacion; Q4_K_M pierde precision frente a Q8_0 de forma medible (KLD 0,0259 frente a 0,0037).
- Contexto: la ventana deslizante de 2.048 tokens limita conversaciones y documentos largos; el autor recomienda `-c 8192` en el servidor, pero el modelo opera con ventana de 2.048.
- Licencia: MIT, permite uso comercial, pero conviene conservar el aviso de licencia y tener en cuenta que es una adaptacion no oficial, sin afiliacion con Microsoft.
- Calidad de escritura: la evaluacion se hizo con un juez automatico (DeepSeek V4.1 Flash) sobre 454 prompts, no con evaluacion humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish-GGUF
- Modelo base en safetensors: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Modelo original de Microsoft: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Parche de port de Xylolabs: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Parche de port de AtomicChat: https://huggingface.co/AtomicChat/Aion-1.0-Instruct-2.3B-GGUF
- Dataset de evaluacion de escritura: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
