# omegaschwyz/deepseek-coder-6.7b-base

## Resumen

DeepSeek Coder 6.7B Base es un modelo de lenguaje especializado en codigo, desarrollado por DeepSeek AI y publicado en Hugging Face a traves de la cuenta omegaschwyz. Forma parte de una familia de modelos de codigo de 1.3B, 5.7B, 6.7B y 33B parametros, todos entrenados desde cero sobre 2 billones de tokens con una composicion del 87% de codigo y el 13% de lenguaje natural en ingles y chino.

El modelo emplea una arquitectura transformer con Multi-Head Attention y una ventana de 16.000 tokens, entrenado con una tarea adicional de fill-in-the-blank que habilita la completacion y el relleno de codigo a nivel de proyecto. Destaca por su capacidad de completar codigo en contexto de repositorio completo, lo que lo hace relevante para herramientas de asistencia al desarrollo integradas en editores e IDE.

Esta ficha corresponde a la version base (sin ajuste por instrucciones), orientada a tareas de generacion, completacion e infill de codigo mas que a conversacion. El repositorio ocupa 27,0 GB e incluye pesos en formato safetensors y PyTorch, con 6.740.512.768 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Head Attention |
| Parametros totales | 6.740.512.768 (6,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.000 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion de la model card; los pesos se distribuyen en safetensors y PyTorch |
| Idiomas soportados | Ingles y chino para lenguaje natural; lenguajes de programacion multiples |
| Licencia | deepseek-license (categoria "other" en el Hub) |
| Formato de pesos | safetensors y PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con Multi-Head Attention, entrenado desde cero sobre 2 billones de tokens. El corpus de entrenamiento se compone de un 87% de codigo y un 13% de lenguaje natural en ingles y chino, con el objetivo de alinear la comprension de instrucciones y la generacion de codigo. Se preentreno sobre un corpus de codigo a nivel de proyecto con una ventana de 16.000 tokens y una tarea adicional de fill-in-the-blank (FIM), lo que permite completar huecos en el codigo existente.

La innovacion principal es la combinacion de una ventana larga (16K) con la tarea FIM y el entrenamiento a nivel de repositorio, que habilita la completacion de codigo teniendo en cuenta multiples ficheros y convenciones del proyecto. La model card no detalla el uso de RLHF o DPO para esta variante base; los datos disponibles indican que es un modelo preentrenado sin ajuste de instrucciones.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (el modelo declara rendimiento en HumanEval, MultiPL-E, MBPP, DS-1000 y APPS).
- Completacion de codigo a nivel de linea y de fichero.
- Relleno de codigo (fill-in-the-blank) mediante tokens especiales de FIM (begin, hole, end).
- Completacion a nivel de repositorio: el modelo puede generar codigo coherente teniendo en cuenta el contexto de varios ficheros.
- Razonamiento sobre codigo y resolucion de problemas de programacion.
- Comprension de lenguaje natural en ingles y chino combinada con codigo.
- No se documentan capacidades de tool calling, function calling ni modo agente en la informacion disponible para esta variante base.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Autocompletado en IDE: el modelo completa funciones y bloques de codigo a partir de un contexto de hasta 16.000 tokens, adecuado para herramientas tipo copiloto integradas en editores que necesitan contexto de fichero completo.
- Relleno de funciones existentes: gracias a los tokens FIM, el modelo inserta el cuerpo de una funcion entre cabecera y cierre, util para refactorizacion asistida y generacion de tests dentro de funciones ya definidas.
- Completacion a nivel de repositorio: el modelo puede generar un nuevo modulo coherente con los imports y patrones de ficheros previos del proyecto, como se muestra en el ejemplo de la model card con `utils.py` y `model.py`.
- Generacion de scripts de ciencia de datos: el modelo produce codigo de PyTorch, scikit-learn y pandas a partir de comentarios, util para prototipado rapido de pipelines de datos.
- Traduccion de codigo entre lenguajes: el entrenamiento multilingue en lenguajes de programacion permite reescribir funciones de un lenguaje a otro mediante prompt directo.
- Generacion de documentacion y comentarios: el modelo completa docstrings y comentarios tecnicos en ingles y chino a partir del codigo circundante.
- Asistencia en educacion en programacion: el modelo explica y completa algoritmos clasicos (como el quicksort del ejemplo de la model card) en entornos de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita rendimiento state-of-the-art en HumanEval, MultiPL-E, MBPP, DS-1000 y APPS para la familia DeepSeek Coder, pero no incluye las cifras concretas de esta variante de 6.7B en la informacion proporcionada, por lo que no se presentan numeros que no puedan verificarse.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,5 GB en FP16 (2 bytes por parametro sobre 6,7B), alrededor de 7 GB en cuantizacion de 4 bits y cerca de 3,5 GB en 8 bits, mas overhead de KV cache.
- GPU recomendadas: A100 40GB/80GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX A6000 (48 GB) para inferencia en FP16.
- Consumer GPU: cabe en RTX 4090 (24 GB) en FP16 y en GPUs de 12 GB o 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: Transformers (`trust_remote_code=True`), vLLM, TGI y llama.cpp/Ollama cuando se disponga de pesos en GGUF (la model card no distribuye GGUF; habria que convertir).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La ventana de 16.000 tokens implica un coste de KV cache significativo en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek Coder 6.7B Base | 6,7B | 16K | deepseek-license | Hugging Face (este repo) |
| DeepSeek Coder 6.7B Instruct | 6,7B | 16K | deepseek-license | Hugging Face (variante con ajuste de instrucciones) |
| CodeLlama 7B | 7B | 16K (version code) | Llama 2 Community License | Hugging Face, amplia integracion |
| StarCoder 2 3B | 3B | 16K | BigCode OpenRAIL-M | Hugging Face |

La comparativa de rendimiento entre estos modelos no puede completarse con los datos disponibles; la model card de DeepSeek Coder afirma rendimiento state-of-the-art en HumanEval, MultiPL-E, MBPP, DS-1000 y APPS, pero sin cifras explicitas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia deepseek-license es una licencia personalizada; es necesario revisar sus terminos antes de uso comercial, ya que no es una licencia OSI estandar como Apache 2.0 o MIT.
- Al ser una variante base sin ajuste de instrucciones, el modelo no esta optimizado para seguir ordenes conversacionales ni para formatos de chat; requiere prompts estructurados de codigo.
- Riesgo de alucinacion en APIs, funciones y librerias: el modelo puede generar llamadas a metodos inexistentes o con firmas incorrectas, especialmente en librerias poco representadas en el corpus.
- Cobertura de idiomas naturales limitada a ingles y chino; el soporte en castellano como idioma natural no esta documentado.
- El contexto de 16.000 tokens es menor que el de modelos mas recientes de 32K o 128K, lo que limita la completacion de repositorios grandes en una sola pasada.
- No se documentan capacidades de tool calling ni modo agente; para flujos agenticos se requeriria post-entrenamiento adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un espejo de terceros (cuenta omegaschwyz) del modelo original deepseek-ai, por lo que conviene verificar la integridad de los pesos frente al repositorio oficial.
- El tamano del repositorio (27,0 GB) es superior al de los pesos en FP16 esperados para 6,7B (aproximadamente 13,5 GB), lo que sugiere multiples formatos de pesos incluidos; revisar el contenido antes de descargar.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/omegaschwyz/deepseek-coder-6.7b-base
- Repositorio oficial de DeepSeek Coder en Hugging Face: https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-base
- Repositorio de codigo en GitHub: https://github.com/deepseek-ai/DeepSeek-Coder
- Web de DeepSeek: https://www.deepseek.com/
- Demo de chat: https://coder.deepseek.com/
- Discord: https://discord.gg/Tc7c45Zzu5
- Licencia: https://huggingface.co/omegaschwyz/deepseek-coder-6.7b-base/blob/main/LICENSE
