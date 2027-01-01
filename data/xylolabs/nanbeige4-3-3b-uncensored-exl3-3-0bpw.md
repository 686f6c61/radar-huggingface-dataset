# Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-3.0bpw

## Resumen

Nanbeige4.3-3B-Uncensored-EXL3-3.0bpw es una cuantizacion de 3 bits (3.0 bpw, bits por peso) del modelo Nanbeige4.3-3B, publicada por Xylolabs sobre la libreria exllamav3 en formato EXL3. Se trata de una version "uncensored" del modelo base de Nanbeige, es decir, con las capas de rechazo y los filtros de contenido habituales relajados o eliminados, orientada a generacion de texto y conversacion.

El modelo base Nanbeige4.3-3B pertenece a la familia Nanbeige, un proyecto de modelos de lenguaje de pequeno tamano. Esta cuantizacion concreta reduce el peso a 3 bits para facilitar su ejecucion en GPUs con poca memoria, manteniendo el formato safetensors y el codigo personalizado que requiere exllamav3. El repo ocupa 2,6 GB y los metadatos del Hub indican 1.294.011.648 parametros en los tensores publicados.

Es relevante porque permite desplegar un modelo de ~3B en GPUs de consumo con una huella de memoria muy reducida, a cambio de una perdida de precision propia de la cuantizacion a 3 bits. El acceso esta restringido (gated) en Hugging Face y requiere aceptar las condiciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Nanbeige4.3-3B; la cuantizacion usa EXL3 de exllamav3) |
| Parametros totales | No disponible en la ficha; los tensores publicados suman 1.294.011.648 parametros (modelo base anunciado como 3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3.0 bits por peso (bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (requiere exllamav3) |

Otros metadatos: pipeline de text-generation, libreria exllamav3, acceso restringido (gated), tamano del repositorio 2,6 GB, modelo base Nanbeige/Nanbeige4.3-3B.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanbeige4.3-3B ni los datos de entrenamiento empleados (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico verificable es que se trata de un transformer de generacion de texto del que se ha publicado una cuantizacion EXL3.

La cuantizacion EXL3 de exllamav3 comprime los pesos a 3 bits por peso con algoritmos de cuantizacion post-entrenamiento propios de la libreria. La variante indicada como "Uncensored" sugiere que el autor ha aplicado algun proceso de ajuste o modificacion para reducir los rechazos del modelo original, aunque no se documentan en la ficha publicada ni el metodo ni los datos usados para ello.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tags conversational).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se documentan explicitamente en la ficha.
- Comportamiento "uncensored": el autor indica que las restricciones de contenido estan relajadas, lo que afecta al tipo de respuestas que produce.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: la cuantizacion a 3,0 bpw reduce el peso a 2,6 GB en disco, lo que permite cargar un modelo de ~3B en GPUs con 6-8 GB de VRAM usando exllamav3.
- Prototipado rapido de aplicaciones conversacionales: el pipeline text-generation permite levantar un chatbot de pruebas con latencia baja en hardware modesto antes de decidir si migrar a un modelo mayor.
- Generacion de texto creativo sin filtros: el caracter uncensored lo hace adecuado para experimentacion con ficcion o contenido que otros modelos rechazan, siempre bajo responsabilidad del operador.
- Evaluacion de tecnicas de cuantizacion: util como caso de estudio para medir la degradacion de calidad de EXL3 a 3 bpw frente al modelo base en tareas de generacion y razonamiento.
- Investigacion sobre des censura y seguridad de LLM: permite estudiar que comportamientos se relajan al aplicar el proceso uncensored y como evaluar riesgos asociados.
- Despliegue en entornos con restricciones de memoria o presupuesto: al requerir poca VRAM, encaja en estaciones de trabajo individuales o en servidores compartidos con GPUs pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB de pesos en formato EXL3 a 3,0 bpw, mas la cache KV y las estructuras de exllamav3; en la practica, cabe con comodidad en GPUs de 6-8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de exllamav3 (RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A100, H100); el modelo es pequeno y no necesita GPUs de datacenter.
- Cabe en consumer GPU: si, en la mayoria de GPUs NVIDIA de 6 GB o mas.
- Opciones de despliegue: exllamav3 (formato nativo de esta cuantizacion); otras herramientas como llama.cpp, Ollama o vLLM no soportan EXL3 de forma directa y requeririan usar el modelo base o convertir los pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-3.0bpw | ~3B (1.294M en tensores publicados) | No disponible | EXL3 3.0 bpw | Apache 2.0 | Gated |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B | No disponible | Sin cuantizar | No disponible en la ficha | No disponible |
| Llama 3.2 3B Instruct (referencia de categoria) | 3B | 128K tokens (segun documentacion publica de Meta) | GGUF, AWQ, EXL2/EXL3 en terceros | Llama 3.2 Community License | Abierto con condiciones |

No se dispone de modelos comparables documentados en la informacion proporcionada mas alla del propio modelo base; los datos de contexto y rendimiento del resto no se han verificado aqui.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw introduce perdida de precision frente al modelo base; puede degradar el razonamiento, el codigo y la coherencia en contextos largos.
- El etiquetado "Uncensored" implica que el modelo puede producir contenido sensible o inapropiado; no es apto para uso con menores ni para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: inherente a modelos de ~3B; mayor tras la cuantizacion a 3 bits.
- Sesgos conocidos: no documentados en la ficha publicada.
- Longitud de contexto e idiomas no declarados; conviene validar el comportamiento real antes de produccion.
- Licencia Apache 2.0 permite uso comercial segun la ficha del repo, pero el acceso esta restringido (gated) y requiere aceptar las condiciones del autor en Hugging Face.
- Requiere exllamav3 y codigo personalizado (custom_code); la integracion con otros runtimes no es directa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de calidad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Libreria exllamav3: no disponible en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
