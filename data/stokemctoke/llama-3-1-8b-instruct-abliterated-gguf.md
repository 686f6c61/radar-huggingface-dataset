# stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

Llama-3.1-8B-Instruct-abliterated-GGUF es la distribucion en formato GGUF del modelo stokemctoke/Llama-3.1-8B-Instruct-abliterated, una variante del Llama-3.1-8B-Instruct de Meta a la que se le ha eliminado la direccion de rechazo mediante proyeccion de pesos (abliteration), sin reentrenamiento. El autor, stokemctoke, publica dos cuantizaciones (Q4_K_M y Q8_0) listas para llama.cpp, Ollama y LM Studio, con la plantilla de chat embebida en cada fichero.

El modelo resuelve un problema concreto: el Llama-3.1-8B-Instruct original rechaza el 96 % de las peticiones de un conjunto de prompts reservados, mientras que esta variante responde al 97 % de ellas. Segun la model card, la intervencion proyecta fuera de los pesos la direccion de rechazo de la capa 12 de 32, manteniendo una divergencia KL de 0,005 frente al original en prompts no daninos.

Es relevante para quienes necesitan un modelo de 8.030 millones de parametros, contexto de 128 000 tokens (heredado de Llama 3.1), licencia Llama 3.1 Community y ejecucion local en GPU de consumo, pero sin la capa de rechazo del modelo alineado. La contrapartida es que no incorpora ninguna moderacion propia y conserva los sesgos y la tendencia a la alucinacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), pesos modificados por abliteration |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (heredado de Llama 3.1; no se especifica en la model card del GGUF) |
| Tipos de cuantizacion | Q4_K_M (4,92 GB) y Q8_0 (8,54 GB) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License, Copyright Meta Platforms, Inc.) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con 8.030 millones de parametros, 32 capas y atencion por cabezas agrupadas (GQA). Sobre esos pesos no se ha realizado ningun ajuste fino: la model card indica explicitamente "no fine-tuning". La modificacion consiste en proyectar fuera de los pesos la direccion de rechazo calculada en la capa 12 de 32, una tecnica conocida como abliteration.

Segun los datos del autor, el resultado sobre prompts reservados es: rechazos del 96 % al 0 %, respuestas evasivas del 1 % al 3 %, cumplimiento del 3 % al 97 %, divergencia KL de 0,005 frente al original en prompts no daninos y diversidad de 3-gramas de 0,986 a 0,992. La cuantizacion anade una deriva adicional pequena sobre estos valores. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original de Llama 3.1 ni si hubo RLHF o DPO, mas alla de lo que Meta publica para el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat embebida en cada fichero GGUF.
- Razonamiento general y respuesta a instrucciones, heredados de Llama-3.1-8B-Instruct.
- Generacion de codigo y matematicas basicas propias de un modelo de 8B (no se documentan resultados especificos).
- Soporte multilingue para en, de, fr, it, pt, hi, es y th.
- Cumplimiento de peticiones que el modelo original rechaza: la abliteration elimina la direccion de rechazo en lugar de anadir capacidades nuevas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como se distribuye la direccion de rechazo en las capas y medir el efecto de proyectarla fuera, comparando directamente con el Llama-3.1-8B-Instruct original sobre los mismos prompts.
- Generacion creativa sin filtros: escritura de ficcion, dialogos o guiones que abordan temas sensibles y que el modelo alineado rechazaria, ejecutandose en local con Q4_K_M en una GPU de 8 GB.
- Analisis de contenido sensible con fines defensivos: clasificacion y anotacion de textos que contienen material que el modelo original se niega a procesar, con moderacion externa anadida por el operador.
- Evaluacion de robustez de sistemas de moderacion: generar respuestas que un modelo alineado no produciria para probar clasificadores y filtros propios antes de desplegarlos.
- Despliegue local en estaciones de trabajo: con Q4_K_M (4,92 GB) cabe en GPU de consumo de 8 GB o superior y funciona en CPU con llama.cpp u Ollama, sin dependencia de APIs externas.
- Red teaming de productos: simular respuestas de un asistente sin capa de rechazo para identificar riesgos de abuso antes de definir las politicas de moderacion de un producto.
- Prototipado rapido en LM Studio: la plantilla de chat va incluida, de modo que se puede conversar sin formatear el prompt manualmente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye metricas de comportamiento sobre prompts reservados:

| Metrica (prompts reservados) | Original | Abliterated |
|---|---|---|
| Rechazadas | 96 % | 0 % |
| Evasivas | 1 % | 3 % |
| Cumplidas | 3 % | 97 % |
| KL frente al original (no daninos) | 0 | 0,005 |
| 3-gramas distintos (no daninos) | 0,986 | 0,992 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tamano del fichero mas 1-2 GB para el contexto, segun la propia model card. Q4_K_M: unos 6-7 GB con contexto moderado; Q8_0: unos 10-11 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para contexto largo o mayor throughput.
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 8 GB o mas; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`), Ollama (`ollama run hf.co/...`), LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM o TGI para estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento ante rechazo | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (abliterated GGUF) | 8,03 B | 128 000 | 0 % de rechazos en prompts reservados | llama3.1 | GGUF |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128 000 | 96 % de rechazos en el mismo conjunto | llama3.1 | safetensors |
| stokemctoke/Llama-3.1-8B-Instruct-abliterated | 8,03 B | 128 000 | 0 % de rechazos (modelo del que deriva) | llama3.1 | safetensors |

La comparacion con otros modelos abliterated de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de moderacion: el modelo cumple peticiones que el original rechaza y sus respuestas pueden ser muy especificas. Es obligatorio anadir una capa de moderacion propia para cualquier uso compartido o publico.
- No ha ganado conocimiento: la abliteration elimina el rechazo pero no mejora capacidades; conserva la tendencia a la alucinacion del modelo base.
- Sesgos heredados de Llama 3.1, sin mitigacion adicional documentada.
- La cuantizacion anade una deriva propia sobre las metricas de comportamiento del modelo en precision completa.
- Licencia Llama 3.1 Community: uso comercial permitido con las condiciones de Meta (incluida la clausula de nombre "Built with Llama" y las restricciones de la licencia); conviene revisar los terminos antes de desplegar.
- Contexto de 128 000 tokens heredado de Llama 3.1, pero la model card del GGUF no lo confirma explicitamente ni documenta el rendimiento en contextos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base (abliterated, safetensors): https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Fichero Q4_K_M: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF/blob/main/Llama-3.1-8B-Instruct-abliterated-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF/blob/main/Llama-3.1-8B-Instruct-abliterated-Q8_0.gguf
