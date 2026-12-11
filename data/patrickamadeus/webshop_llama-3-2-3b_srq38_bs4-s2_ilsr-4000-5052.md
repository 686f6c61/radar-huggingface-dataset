# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.4000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.4000.5052 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento de 5.052 pasos del que se publican los pesos correspondientes al paso 4.000, no un modelo final convergido. El nombre codifica la configuracion del experimento: tarea WebShop, modelo base Llama-3.2-3B, identificador de ejecucion SRq38, batch size 4, semilla 2 y un regimen de entrenamiento denominado ILSR.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros en su variante Instruct, con 3.606.752.256 parametros reales segun los pesos en safetensors. El repositorio ocupa 7,2 GB y solo contiene pesos, sin estado del optimizador; el autor indica que la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git se guardan en un directorio `resume/`. El contexto de entrenamiento apunta a la tarea WebShop, un entorno de compra simulada orientado a agentes, aunque la model card no aporta detalles adicionales sobre el dataset ni sobre los hiperparametros.

Su relevancia es acotada: es un artefacto de investigacion reproducible (el codigo vive en github.com/patrickamadeus/imagined-experience, rama repro/srreal) mas que un modelo listo para produccion. No tiene descargas ni likes, no declara pipeline y no incluye evaluacion. Cualquier uso debe partir de esa premisa: es un checkpoint de un experimento de investigacion sobre aprendizaje por refuerzo o ajuste supervisado en entornos de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3, disenado para instrucciones y conversacion. El autor no modifica la arquitectura; el trabajo consiste en un ajuste fino sobre ese checkpoint base. El nombre del repositorio sugiere que el entrenamiento se realizo sobre la tarea WebShop, un entorno de compra simulada en el que un agente debe navegar un catalogo y completar pedidos, y la cadena `ILSR` referencia el regimen de entrenamiento del experimento.

Los detalles de entrenamiento son escasos: se sabe que el schedule completo comprende 5.052 pasos y que este checkpoint corresponde al paso 4.000, con batch size 4 y semilla 2. El autor no documenta el numero de tokens vistos, la composicion del dataset, si hubo RLHF/DPO o si se aplico algun algoritmo de refuerzo con recompensa (el contexto de WebShop y la nomenclatura del repositorio lo sugieren, pero no se confirma). Tampoco se describe ninguna innovacion tecnica adicional. La trazabilidad se delega al directorio `resume/`, que contiene la configuracion exacta, los hashes del dataset y el commit de git del experimento.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a agentes, presumiblemente reforzado por el entrenamiento en WebShop (no verificado con evaluacion).
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no se documenta en la model card.
- Capacidades multilingues del modelo base (Llama 3.2 soporta varios idiomas), sin confirmacion especifica para este fine-tune.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion reproducible en aprendizaje por refuerzo para agentes: el checkpoint permite reanudar o comparar el entrenamiento en el paso 4.000 usando la configuracion de `resume/`, util para reproducir experimentos de la rama repro/srreal.
- Navegacion de entornos WebShop en laboratorio: el modelo puede emplearse como politica de agente en el simulador de compras para estudiar el comportamiento a medio entrenamiento frente al checkpoint final.
- Analisis de dinamica de entrenamiento: comparar las respuestas de este checkpoint intermedio con las del modelo base y con el checkpoint final permite estudiar como evoluciona la politica durante el ajuste.
- Prototipado de agentes de compra en entornos controlados: sirve para iterar sobre prompts y recompensas en un sandbox antes de entrenar un modelo definitivo.
- Fine-tuning posterior como punto de partida: al estar en safetensors y ser compatible con Llama-3.2-3B-Instruct, puede cargarse con las herramientas habituales (transformers, PEFT) para experimentos derivados.
- Evaluacion de robustez y alucinacion en agentes: util para medir como un modelo de 3B parcialmente entrenado maneja instrucciones ambiguas en tareas de compra, con fines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits, alrededor de 2 GB, aunque no se publican variantes cuantizadas y habria que generarlas.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16, y en tarjetas de 8 GB con cuantizacion a 8 bits.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF; no se proporcionan ficheros GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3.606.752.256 | no disponible | llama3.2 | repo de investigacion, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 tokens (segun model card de Meta) | llama3.2 | ampliamente disponible |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 millones | 128.000 tokens (segun model card de Meta) | llama3.2 | ampliamente disponible |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (segun model card de Qwen) | Apache 2.0 | ampliamente disponible |

La comparacion de rendimiento con estos modelos no esta disponible para este checkpoint. La diferencia principal frente al modelo base es el ajuste fino en WebShop y el hecho de ser un checkpoint intermedio, no una version final.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.052), no un modelo convergido ni evaluado; su calidad no esta garantizada.
- No se publican resultados de benchmarks, evaluaciones ni descripcion del dataset de entrenamiento.
- Riesgo de alucinacion y de comportamiento erratico en tareas fuera del dominio de WebShop, dado el ajuste fino especifico.
- Sesgos heredados del modelo base Llama 3.2 y del dataset de ajuste, no documentados.
- Idiomas soportados no declarados; el ajuste fino podria degradar el multilingusimo del modelo base.
- Licencia llama3.2 (Llama 3.2 Community License): impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de cualquier despliegue en produccion.
- El repositorio solo contiene pesos; el estado del optimizador y la configuracion completa residen en el directorio `resume/` y en la maquina de entrenamiento, lo que limita la reproducibilidad completa.
- No apto para produccion sin validacion previa: sin evaluacion, sin pipeline declarado y con cero descargas, no hay evidencia de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.4000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
