# Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit

## Resumen

Llama-3.2-3B-Instruct-MLX-6bit es una version cuantizada a 6 bits del modelo instructivo Llama 3.2 de 3B de Meta, convertida y empaquetada por Xylolabs para el framework MLX de Apple Silicon. El modelo original es un transformer autorregresivo con 3,21 mil millones de parametros, ventana de contexto de 128k tokens en la version BF16 (8k en las versiones cuantizadas segun la model card de Meta) y entrenado con hasta 9 billones de tokens de datos publicos, con ajuste supervisado (SFT) y RLHF.

Esta variante concreta pesa 2,77 GB en disco y esta pensada para ejecutarse localmente en Macs con chip Apple Silicon mediante `mlx_lm`, ofreciendo una fidelidad muy alta respecto al modelo BF16 de referencia: KL de 0,001929 en WikiText-2 y 97,65 % de coincidencia top-1, lo que la hace practicamente indistinguible del original en calidad mientras reduce el peso a menos de la mitad.

Su relevancia ahora radica en que permite desplegar un modelo instructivo multilingue de 3B con contexto largo en hardware de consumo (portatiles Mac), sin GPU dedicada ni servicios en la nube, manteniendo el rendimiento del modelo original para tareas de chat, recuperacion de conocimiento y resumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3,21B (modelo base Llama 3.2 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens en el modelo base BF16; 8k en las versiones cuantizadas segun la model card de Meta |
| Tipos de cuantizacion | 6 bits (MLX); la familia Xylolabs ofrece tambien 3, 4 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes oficialmente; entrenado en mas idiomas |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano en disco | 2,77 GB |
| Fecha de lanzamiento del modelo base | 25 de septiembre de 2024 |
| Corte de conocimiento | Diciembre de 2023 |

## Arquitectura y entrenamiento

El modelo base Llama 3.2 3B es un transformer autorregresivo de Meta con atencion de consulta agrupada (GQA), embeddings compartidos entre entrada y salida, y una ventana de contexto de 128k tokens en la version BF16. Fue preentrenado con hasta 9 billones de tokens de una mezcla nueva de datos publicos online, con corte de conocimiento en diciembre de 2023, y posteriormente alineado mediante SFT y RLHF para mejorar la utilidad y la seguridad de las respuestas. La version cuantizada reduce la ventana de contexto a 8k tokens segun la documentacion de Meta.

Xylolabs aplica una cuantizacion a 6 bits especifica para MLX (Apple Silicon) y publica una evaluacion comparativa frente a la referencia BF16 usando divergencia KL y coincidencia top-1 en WikiText-2, un conjunto de chat y un conjunto held-out. Los resultados muestran una degradacion minima: KL de 0,001929 en WikiText-2 (top-1 97,65 %), 0,002904 en chat (top-1 97,80 %) y 0,002717 en held-out (top-1 96,71 %), con 7/7 aciertos en la prueba de respuesta. Para comparar, la variante de 4 bits del mismo autor sube el KL a 0,037574 y baja el top-1 a 90,15 %, lo que situa a la version de 6 bits como el punto dulce entre tamano y fidelidad.

## Capacidades

- Generacion de texto multilingue en ocho idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) y otros adicionales.
- Razonamiento y conversacion multi-turno orientada a asistente.
- Generacion de codigo y salida de texto y codigo combinados.
- Recuperacion de conocimiento y resumen de documentos largos (hasta 8k tokens de contexto en esta version cuantizada).
- Aplicaciones agenticas basicas: la model card de Meta indica que los modelos instructivos de Llama 3.2 estan optimizados para casos de uso de dialogo multilingue, incluyendo recuperacion agentica y tareas de resumen.
- Soporte de plantilla de chat instructiva (formato de mensajes de Llama 3.2).
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode); es un modelo solo de texto.

## Casos de uso

- Asistente de escritura local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en un portatil Apple Silicon sin GPU dedicada, gestionando conversaciones multi-turno con hasta 8k tokens de contexto para redaccion, correccion y resumen de textos en espanol e ingles.
- Resumen de documentos y recuperacion de conocimiento: con 8k tokens de ventana, encaja en pipelines de RAG donde se recuperan fragmentos de documentacion y se pide al modelo una sintesis con citas, aprovechando su entrenamiento para tareas agenticas de retrieval y summarization.
- Generacion de codigo en entornos de desarrollo locales: puede integrarse en editores o scripts para autocompletado, explicacion de funciones y generacion de tests, con la ventaja de no enviar codigo propietario a servicios externos.
- Chatbot de atencion al cliente en varios idiomas: su soporte oficial de espanol, portugues, italiano, frances y aleman permite desplegar un asistente multilingue en una sola maquina, con contexto suficiente para conversaciones con historial moderado.
- Clasificacion y extraccion de informacion estructurada: el modelo puede recibir un texto y devolver JSON o campos extraidos (entidades, fechas, importes) en flujos batch ejecutados localmente, lo que reduce costes frente a APIs.
- Prototipado rapido de aplicaciones de IA generativa: al pesar 2,77 GB y cargarse en MLX, permite iterar sobre prompts y plantillas de chat en un MacBook antes de escalar a un modelo mayor o a un despliegue en servidor.
- Educacion y experimentacion: util para investigadores que quieran estudiar efectos de la cuantizacion a 6 bits con una referencia BF16 y metricas KL publicadas por el autor.

## Benchmarks y rendimiento

La model card del autor publica una comparativa de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| Xylolabs MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | no disponible |
| Xylolabs MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | no disponible |
| Xylolabs MLX 3-bit | 1,680 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 2,77 GB en disco; en inferencia con MLX se necesita aproximadamente ese espacio mas la cache KV, que crece con la longitud de contexto (hasta 8k tokens). En la practica, unos 4-5 GB de memoria unificada son suficientes para uso interactivo.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3 y M4) con al menos 8 GB de memoria unificada; el modelo esta disenado especificamente para el backend MLX de Apple.
- No es un modelo pensado para CUDA: para GPUs NVIDIA seria necesario usar otras variantes (GGUF, safetensors estandar) del modelo base Llama 3.2 3B.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y 8 GB o mas de RAM unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` documentado por el autor), y el Model Zoo de Xylolabs; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para esta variante concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3,21B | 8k (cuantizado) | MLX safetensors, 2,77 GB | Llama 3.2 Community | Fidelidad top-1 97,65 % vs BF16 |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 8k (cuantizado) | MLX safetensors, 3,41 GB | Llama 3.2 Community | Mayor fidelidad (top-1 98,14 %), mas peso |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 8k (cuantizado) | MLX safetensors, 1,85 GB | Llama 3.2 Community | Menor peso, caida notable de fidelidad (top-1 90,15 %) |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | safetensors BF16 | Llama 3.2 Community | Referencia original; requiere mas memoria y no usa MLX |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion pequena pero medible frente a BF16 (KL de 0,001929 en WikiText-2); para tareas muy sensibles a la precision conviene evaluar la variante de 8 bits.
- La ventana de contexto se reduce a 8k tokens en las versiones cuantizadas segun la model card de Meta, frente a 128k del modelo BF16.
- Riesgo de alucinacion inherente a un modelo de 3B: puede inventar hechos, citas o APIs; no debe usarse como fuente de verdad sin verificacion.
- Sesgos conocidos: al entrenarse con datos publicos de internet, puede reproducir sesgos sociales y culturales; la model card de Meta no detalla auditorias especificas para esta variante.
- Restricciones de licencia: la Llama 3.2 Community License es un acuerdo comercial personalizado con politica de uso aceptable (`USE_POLICY.md`); el uso comercial esta permitido bajo condiciones, pero requiere cumplir con los terminos de atribucion y uso aceptable.
- Dependencia de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a CUDA sin reconvertir.
- El modelo es estatico (corte de conocimiento en diciembre de 2023) y no tiene acceso a informacion posterior ni a herramientas externas por si mismo.
- No dispone de vision, audio ni modo de razonamiento extendido; es exclusivamente texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio llama-recipes: https://github.com/meta-llama/llama-recipes
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
