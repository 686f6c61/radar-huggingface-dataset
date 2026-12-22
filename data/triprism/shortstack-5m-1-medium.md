# TriPrism/ShortStack-5M-1-Medium

## Resumen

ShortStack 5M · 1 Medium es un modelo de lenguaje causal experimental desarrollado por TriPrism, una organizacion que publica en Hugging Face bajo el identificador TriPrism. Se trata de un transformer decoder-only de arquitectura GPT-2 con 4.639.104 parametros, orientado a generacion de texto en ingles y chino, y distribuido bajo licencia Apache 2.0. Forma parte de una familia de tres lanzamientos (Base, 1 Medium y 2.0 Ultra) donde las etiquetas de version no corresponden a recuentos exactos de parametros.

El modelo se presenta como una exploracion del rendimiento de modelos compactos: en lugar de perseguir escala, el proyecto estudia la relacion entre arquitectura, procedimiento de entrenamiento y calidad de generacion. Es un fine-tune de TriPrism/ShortStack-5M-Base y esta pensado para experimentacion, evaluacion y desarrollo posterior, no para despliegue en produccion. Su relevancia actual es limitada: se trata de una publicacion de investigacion con cero descargas y cero likes en el momento de la consulta, y el autor ha publicado ya una version posterior (2.0 Ultra).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), modelado autorregresivo |
| Parametros totales | 4.639.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion a 8/4 bits no documentada) |
| Idiomas soportados | Ingles (principal) y chino simplificado (documentacion y etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con modelado de lenguaje autorregresivo: el modelo predice el siguiente token a partir de la distribucion de probabilidad condicionada por el contexto de entrada y genera texto de forma progresiva. No hay innovaciones tecnicas documentadas como atencion lineal, decodificacion especulativa o mezcla de expertos.

El entrenamiento parte del modelo base TriPrism/ShortStack-5M-Base y utiliza los siguientes conjuntos de datos segun las etiquetas del repositorio: HuggingFaceFW/fineweb, wikimedia/wikipedia, roneneldan/TinyStories, openai/gsm8k y open-web-math/open-web-math. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documenta la configuracion de entrenamiento (longitud de secuencia, hiperparametros, hardware).

## Capacidades

- Generacion de texto autorregresiva en ingles, con soporte declarado de chino.
- Razonamiento basico de sentido comun, evaluado de forma experimental con HellaSwag (resultado aproximado del 24 %).
- Exposicion a datos de matematicas (open-web-math) y de problemas aritmeticos (gsm8k), aunque sin resultados de benchmark publicados para esas tareas.
- Exposicion a narrativa simplificada (TinyStories) y a texto web general (fineweb, Wikipedia).
- Compatibilidad con la libreria transformers y con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion academica con modelos de muy bajo parametraje: el modelo sirve para estudiar como se comporta un transformer de 4,6 millones de parametros en tareas de generacion, y para comparar curvas de aprendizaje entre las versiones Base, Medium y Ultra de la misma familia.
- Pruebas de infraestructura de inferencia: por su tamano reducido cabe en cualquier GPU consumer y permite validar pipelines de transformers, text-generation-inference o endpoints compatibles sin coste de computo apreciable.
- Generacion de texto de relleno en prototipos: util para maquetar interfaces o flujos que necesitan texto generado en fases tempranas de desarrollo, aceptando la baja calidad esperable.
- Investigacion sobre destilacion y fine-tuning de modelos pequenos: el modelo puede actuar como punto de partida para experimentos de ajuste con datasets propios, dado que la licencia Apache 2.0 permite uso comercial y modificacion.
- Evaluacion comparativa de familias de modelos: sirve como referencia de linea base frente a otros modelos compactos en estudios de escalado o de eficiencia de datos.
- Docencia sobre arquitecturas transformer: su configuracion GPT-2 y su tamano permiten inspeccionar pesos, activaciones y mecanismos de atencion en un entorno manejable.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna tarea que requiera fiabilidad, dado su rendimiento medido y su caracter experimental.

## Benchmarks y rendimiento

| Benchmark | Tarea | Resultado | Estado |
|---|---|---|---|
| HellaSwag | Razonamiento de sentido comun | Aproximadamente 24 % | Registro experimental aproximado, no revalidado |

No se han publicado resultados de benchmarks para MMLU, HumanEval, GSM8K ni otras tareas en la informacion disponible. El propio autor advierte de que el dato de HellaSwag es un registro historico aproximado y no una puntuacion verificada de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,6 millones de parametros en fp32 ocupan unos 18,6 MB de pesos; el consumo dominante sera el de activaciones y el runtime). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta grafica de los ultimos diez anos, e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: Hugging Face transformers (libreria declarada), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM, aunque la conversion a GGUF seria tecnicamente sencilla.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShortStack 5M · 1 Medium | 4,64 M | No disponible | HellaSwag ~24 % | Apache 2.0 | Hugging Face (0 descargas) |
| ShortStack 5M (Base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| ShortStack 5M · 2.0 Ultra | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | HellaSwag ~31 % | MIT | Hugging Face |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada; los unicos modelos documentados son los de la propia familia ShortStack. Frente a GPT-2 small, el modelo de TriPrism tiene unas 27 veces menos parametros y un resultado de HellaSwag inferior, lo que es coherente con su escala.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y lo describe como base para evaluacion y desarrollo, no como producto final.
- Rendimiento bajo: un HellaSwag aproximado del 24 % indica una capacidad de sentido comun muy limitada, cercana al azar en una tarea de cuatro opciones.
- Riesgo alto de alucinacion: con 4,6 millones de parametros la capacidad de almacenar conocimiento factual es minima, por lo que las afirmaciones generadas deben tratarse como no fiables.
- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento con fineweb y Wikipedia puede heredar sesgos de esas fuentes.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el ingles es el idioma principal y el chino aparece en las etiquetas y en la documentacion, sin evidencia de calidad en ese idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveat para produccion: no debe desplegarse en produccion. Existe una version posterior (2.0 Ultra) que el autor referencia como `new_version`.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TriPrism/ShortStack-5M-1-Medium
- Organizacion TriPrism: https://huggingface.co/TriPrism
- Modelo base: https://huggingface.co/TriPrism/ShortStack-5M-Base
- Version posterior (2.0 Ultra): https://huggingface.co/TriPrism/ShortStack-5M-2.0-Ultra
- Repositorio Base de la familia: https://huggingface.co/TriPrism/ShortStack-5M
- Datasets referenciados: https://huggingface.co/datasets/HuggingFaceFW/fineweb, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/roneneldan/TinyStories, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/open-web-math/open-web-math
