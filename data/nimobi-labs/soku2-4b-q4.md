# nimobi-labs/Soku2-4B-Q4

## Resumen

Soku2-4B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, desarrollado por Nimobi Labs y publicado en Hugging Face bajo el identificador nimobi-labs/Soku2-4B-Q4. Se presenta como un modelo "daily-driver" de 4B parametros orientado a ejecutarse con fluidez en portatiles de consumo y en CPU, con distribucion principal en formato GGUF cuantizado Q4_K_M y soporte directo en Ollama mediante el alias soku2:4b. El modelo hereda la arquitectura del Qwen3.5-4B original y anade un ajuste fino sobre el dataset propio nimobi-labs/allbark.

El interes practico del modelo reside en su perfil de despliegue: con 4.205.751.296 parametros totales y un repositorio de 2,7 GB, esta pensado para inferencia local en hardware modesto sin renunciar a un comportamiento conversacional cuidado. El autor enfatiza un tono de respuesta "sharp, warm" y libre de em dashes (guiones largos), lo que sugiere un control estilistico deliberado en el dataset de ajuste.

La relevancia actual viene dada por la combinacion de un modelo base reciente de la familia Qwen3.5 con una licencia Apache 2.0 y un formato de pesos ya cuantizado, lo que reduce la friccion de adopcion tanto en entornos de prototipado como en produccion ligera. No obstante, la informacion publica disponible es escasa: no se detallan idiomas, benchmarks ni composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el ajuste se realizo en 4-bit QLoRA y se fusiono a fp16 antes de cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB); se menciona fusion a fp16 en el proceso, pero no se confirma publicacion de safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parametros. Sobre esa base, Nimobi Labs aplico un ajuste fino mediante QLoRA en 4 bits, fusionando posteriormente los adaptadores a fp16 y generando una cuantizacion Q4_K_M en formato GGUF para su distribucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset nimobi-labs/allbark ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada es el control estilistico del dataset de ajuste, orientado a eliminar el uso de guiones largos (em dashes) y a mantener un tono conversacional concreto. No hay datos sobre atencion lineal, decodificacion especulativa ni otras optimizaciones de inferencia mas alla de la cuantizacion GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en un tono calido y directo segun la model card.
- Control estilistico: el ajuste elimina el uso de em dashes en las respuestas.
- Ejecucion local en CPU y en portatiles de consumo mediante Ollama o llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs compatibles con OpenAI.
- Capacidades de razonamiento, codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles por herencia del modelo base Qwen3.5-4B.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional local en portatil: el modelo cabe en un repositorio de 2,7 GB en Q4_K_M y se ejecuta en CPU, lo que permite desplegar un asistente personal sin GPU ni conexion a la nube.
- Prototipado rapido con Ollama: el alias soku2:4b permite levantar un endpoint conversacional en un solo comando, adecuado para validar flujos de chat antes de escalar a modelos mayores.
- Chatbot de atencion al cliente en entornos con recursos limitados: su tamano de 4,2B y su licencia Apache 2.0 facilitan el despliegue en infraestructura modesta o en el borde.
- Generacion de texto con estilo controlado: el entrenamiento orientado a evitar em dashes y mantener un tono concreto lo hace util para contenidos donde la consistencia estilistica importa (newsletters, respuestas de soporte).
- Integracion en pipelines compatibles con OpenAI: el tag endpoints_compatible sugiere que puede conectarse a herramientas que esperan una API estilo OpenAI, simplificando la sustitucion de proveedores.
- Educacion y experimentacion: al ser un fine-tune abierto sobre Qwen3.5-4B con licencia permisiva, sirve como caso de estudio para aprender a ajustar y cuantizar modelos pequenos.
- Inferencia en dispositivos sin GPU dedicada: llama.cpp permite ejecutarlo en CPU, util para demos en entornos restringidos o servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,7 GB, por lo que se requieren en torno a 3-4 GB de memoria (VRAM o RAM) para cargar el modelo con overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); en GPUs de gama alta (RTX 4090, A100, H100) el modelo queda sobredimensionado en cuanto a memoria y el cuello de botella sera el ancho de banda.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: Ollama (ollama run hf.co/nimobi-labs/Soku2-4B-Q4:Q4_K_M), llama.cpp (llama-cli -hf ...), y potencialmente servidores compatibles con endpoints OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Soku2-4B-Q4 | 4,2B | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune estilistico sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | ~4,2B | no disponible | no disponible | no disponible | Modelo base del que deriva Soku2-4B |
| Alternativas de 4B (generico) | ~4B | no disponible | variable | variable | No se dispone de datos comparativos publicados para Soku2-4B |

No se dispone de datos de rendimiento comparativo entre Soku2-4B y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base y del dataset allbark, cuya composicion no se detalla.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento en conversaciones largas o en idiomas distintos del entrenado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B, cuya licencia no se especifica en la informacion disponible.
- Caveat de produccion: el modelo se distribuye principalmente como GGUF Q4_K_M; no se confirma la publicacion de pesos en safetensors ni de la version fp16 fusionada, lo que limita el reajuste fino posterior.
- El control estilistico (eliminacion de em dashes) puede reducir la naturalidad en ciertos registros y no esta cuantificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nimobi-labs/Soku2-4B-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de ajuste: nimobi-labs/allbark (referenciado en la model card; URL no proporcionada)
- Paper, blog o repositorio adicional: no disponible
