# satoyutaka/qwen35-08b-rag-avg-joint-big

## Resumen

qwen35-08b-rag-avg-joint-big es un ajuste fino derivado de Qwen/Qwen3.5-0.8B, un modelo de lenguaje de aproximadamente 873 millones de parametros desarrollado originalmente por Alibaba Qwen. El autor del ajuste es el usuario satoyutaka, que lo publica en Hugging Face como un modelo orientado a tareas de recuperacion aumentada de generacion (RAG) en japones. El modelo no introduce una arquitectura nueva: parte de la base Qwen3.5-0.8B y aplica un ajuste supervisado (SFT) con LoRA de rango 16 sobre ejemplos de respuesta y de titulos de puente, seguido de una media de pesos.

La peculiaridad tecnica del modelo es que su construccion final no es un entrenamiento adicional, sino una media ponderada 0.5/0.5 entre dos variantes intermedias: hop-joint1 (la base ajustada) y hop-big (la misma base mas el adaptador LoRA entrenado). El resultado es un checkpoint unico en formato safetensors de 1.8 GB que hereda la ventana de contexto y el tokenizador de Qwen3.5-0.8B.

Su relevancia es acotada pero concreta: se trata de un modelo pequeno (sub-1000M) especializado en razonamiento multi-salto sobre preguntas y documentos en japones, pensado para integrarse en pipelines RAG donde el coste de inferencia y la latencia importan mas que el rendimiento bruto en benchmarks generalistas. La informacion publicada es escasa y no incluye resultados de evaluacion, por lo que su utilidad practica debe validarse en el caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-0.8B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponibles (solo se publican pesos safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles de forma explicita; los datos de entrenamiento son en japones |
| Licencia | other (hereda la licencia del modelo base Qwen3.5-0.8B; consultar terminos del autor original) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 873 millones de parametros. No se documenta ninguna modificacion arquitectonica: se conservan la atencion, el tokenizador y la configuracion del modelo base. El proceso de construccion consta de dos piezas: por un lado, hop-joint1, que actua como punto de partida; por otro, hop-big, que es hop-joint1 mas un adaptador LoRA de rango 16 entrenado mediante SFT sobre ejemplos de respuesta y ejemplos de titulos de puente (bridge-title). Finalmente, el checkpoint publicado es la media aritmetica de pesos 0.5/0.5 entre hop-joint1 y hop-big, sin entrenamiento posterior a esa media.

Los datos de entrenamiento declarados son cuatro conjuntos en japones: JEMHopQA (aiishii/JEMHopQA, CC BY-SA 4.0), auto-wiki-qa (cl-nagoya/auto-wiki-qa, CC BY-SA 4.0), JSQuAD (yahoojapan/JGLUE, CC BY-SA 4.0) y JaQuAD (SkelterLabsInc/JaQuAD, CC BY-SA 3.0). No se especifica el numero de tokens, la composicion exacta ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el uso de "titulos de puente" como objetivo auxiliar, un enfoque tipico en tareas de razonamiento multi-salto donde el modelo debe identificar entidades intermedias antes de responder. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta a preguntas en japones, con enfasis en preguntas que requieren razonamiento multi-salto sobre documentos.
- Generacion de titulos de puente (bridge titles) para encadenar entidades intermedias en pipelines RAG.
- Razonamiento multi-paso orientado a recuperacion: el modelo esta entrenado para producir respuestas a partir de contextos recuperados.
- Capacidad de codigo, matematicas avanzadas, vision o audio: no documentada y no esperable en un modelo de 0.8B especializado en QA japones.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y multi-step reasoning: parcial, en la medida en que el entrenamiento con titulos de puente favorece el encadenamiento, pero no se documenta un modo agente explicito.
- Capacidades multilingues: no documentadas; los datos de entrenamiento son exclusivamente en japones.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Sistemas RAG sobre documentacion corporativa en japones: el modelo puede recibir fragmentos recuperados y generar respuestas concisas; su tamano de 0.8B permite desplegarlo en CPU o GPU de gama baja dentro de un pipeline con recuperador externo.
- Generacion de titulos de puente para grafos de conocimiento: entrenado especificamente con ejemplos de bridge-title, puede usarse para proponer entidades intermedias que conecten una pregunta con un documento, alimentando un recuperador multi-salto.
- Question answering sobre Wikipedia japonesa: los datasets auto-wiki-qa y JEMHopQA lo orientan a preguntas factuales y multi-salto sobre articulos enciclopedicos, adecuado para asistentes de consulta interna.
- Extraccion de respuestas en lectura comprensiva: con JSQuAD y JaQuAD en el entrenamiento, puede emplearse para localizar y sintetizar respuestas a partir de pasajes japoneses, por ejemplo en tareas de atencion al cliente con base documental.
- Prototipado rapido y experimentacion academica: al ser un modelo pequeno con pesos safetensors, es util para iterar sobre estrategias de RAG y medir el impacto de la recuperacion sin coste elevado de inferencia.
- Filtrado y reordenacion de candidatos en pipelines de busqueda: puede puntuar o reformular consultas y pasajes en japones antes de pasarlos a un modelo mayor, actuando como componente de bajo coste.
- Despliegue en entornos con recursos limitados: su huella de 1.8 GB en pesos permite ejecutarlo en una unica GPU consumer o incluso en CPU con cuantizacion, aunque esta no se publique.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 3,5 GB para los 873M parametros, mas overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 1,8-2 GB de pesos, con margen adicional para contexto y activaciones (2,5-4 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5-0,7 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente en fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque las GPU de datacenter estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 4 GB o mas.
- Opciones de despliegue: transformers con safetensors, vLLM y TGI para serving, llama.cpp u Ollama si se genera una conversion a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0.8B, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| satoyutaka/qwen35-08b-rag-avg-joint-big | 873M | no disponible | other | Hugging Face, safetensors | Ajuste japones para RAG multi-salto |
| Qwen/Qwen3.5-0.8B | ~0.8B | no disponible | segun Qwen | Hugging Face | Modelo base sin ajuste especifico de RAG |
| Modelos QA japoneses de tamano similar | no disponible | no disponible | variable | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No se publican resultados de evaluacion, por lo que el rendimiento real en tareas RAG es desconocido y debe validarse empiricamente.
- El modelo esta entrenado exclusivamente con datos en japones; su comportamiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a un modelo de 0.8B: la capacidad de parametros limita la fidelidad factual, especialmente en preguntas multi-salto complejas.
- La licencia es "other" y hereda las condiciones de Qwen3.5-0.8B; es imprescindible revisar los terminos del modelo base antes de un uso comercial.
- Los datasets de entrenamiento tienen licencias CC BY-SA (4.0 y 3.0), lo que puede imponer obligaciones de atribucion o comparticion derivadas del uso de esos datos.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que obliga a convertir los pesos si se quiere desplegar en llama.cpp u Ollama.
- La media de pesos 0.5/0.5 sin entrenamiento posterior puede producir un modelo con comportamiento intermedio entre las dos variantes, sin garantia de que sea optimo para ninguna de las dos tareas.
- No hay informacion sobre sesgos, filtros de seguridad ni evaluaciones de toxicidad.
- El numero de descargas (32) y la ausencia de likes sugieren poca validacion por parte de la comunidad; tratar como modelo experimental.

## Enlaces

- Hugging Face: https://huggingface.co/satoyutaka/qwen35-08b-rag-avg-joint-big
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://huggingface.co/datasets/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JSQuAD (JGLUE): https://huggingface.co/datasets/yahoojapan/JGLUE
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
