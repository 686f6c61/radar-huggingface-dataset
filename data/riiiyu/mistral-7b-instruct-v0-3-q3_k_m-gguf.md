# riiiyu/Mistral-7B-Instruct-v0.3-Q3_K_M-GGUF

## Resumen

`riiiyu/Mistral-7B-Instruct-v0.3-Q3_K_M-GGUF` es una cuantizacion en formato GGUF del modelo `mistralai/Mistral-7B-Instruct-v0.3`, generada automaticamente mediante el espacio `gguf-my-repo` de ggml.ai a partir de `llama.cpp`. No es un modelo entrenado desde cero, sino una conversion del checkpoint oficial de Mistral AI a un formato optimizado para inferencia en CPU y GPU de consumo, con cuantizacion de 3 bits en la variante K_M.

El modelo base es un transformer decoder-only de 7.248.023.552 parametros (aproximadamente 7,25 mil millones), afinado para instrucciones y conversacion, con soporte de tool calling y una ventana de contexto ampliada a 32.768 tokens respecto a versiones anteriores de la familia. La cuantizacion Q3_K_M reduce el peso del repositorio a unos 3,5 GB, lo que permite ejecutar el modelo en equipos con recursos limitados.

Su relevancia practica radica en que permite desplegar un modelo de instrucciones de calidad razonable en hardware modesto mediante `llama.cpp`, Ollama o servidores compatibles, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral, atencion con sliding window y GQA en el modelo base) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | Q3_K_M (GGUF, 3 bits con mezcla K) |
| Idiomas soportados | No disponible en los metadatos; el modelo base esta orientado principalmente a ingles y lenguas europeas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `mistral-7b-instruct-v0.3-q3_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Mistral-7B-Instruct-v0.3`, un transformer decoder-only denso de 7,25 mil millones de parametros desarrollado por Mistral AI. Emplea atencion con ventana deslizante (sliding window attention) combinada con Grouped-Query Attention (GQA), lo que reduce el coste de memoria de la cache KV. La version 0.3 amplia el vocabulario respecto a v0.1/v0.2 (tokenizador v3 de Mistral) y extiende el contexto a 32.768 tokens, ademas de incorporar soporte nativo de function calling en la plantilla de chat.

El modelo base fue afinado para instrucciones y conversacion, con datos de entrenamiento y detalles de RLHF/DPO que no se especifican en la informacion proporcionada. La cuantizacion Q3_K_M aplicada en este repositorio es una conversion mecanica realizada con `llama.cpp` a traves del espacio `gguf-my-repo` de ggml.ai; no implica reentrenamiento ni cambios en los pesos mas alla de la reduccion de precision.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Mistral.
- Razonamiento basico y respuesta a instrucciones complejas en ingles principalmente.
- Generacion de codigo y explicaciones tecnicas.
- Soporte de tool calling / function calling nativo en la plantilla de chat del modelo base v0.3.
- Capacidad de agentes y razonamiento multi-paso mediante encadenamiento de llamadas a herramientas.
- Contexto largo de hasta 32.768 tokens, util para documentos extensos.
- Capacidades multilingues limitadas (principalmente ingles y lenguas europeas; no confirmado en los metadatos de este repo).
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: el modelo puede ejecutarse con `llama.cpp` u Ollama en CPU o GPU de consumo gracias a su tamano de 3,5 GB en Q3_K_M, gestionando conversaciones multi-turno con contexto de hasta 32.768 tokens.
- Generacion de codigo en entornos con recursos limitados: integrable en editores o scripts CLI mediante `llama-server` para autocompletado, explicacion de fragmentos o generacion de tests, aprovechando el soporte de tool calling del modelo base.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o articulos que quepan en la ventana de 32.768 tokens sin necesidad de troceado agresivo.
- Agentes automatizados ligeros: orquestacion de llamadas a APIs mediante function calling en flujos de automatizacion domésticos o prototipos, con latencia aceptable en hardware modesto.
- Prototipado de aplicaciones RAG: uso como generador en pipelines de recuperacion aumentada en fase de desarrollo, donde el coste de GPU es un factor limitante.
- Educacion y experimentacion: ejecucion offline en portatiles para estudiar tecnicas de cuantizacion, plantillas de chat o despliegue con `llama.cpp` sin depender de servicios en la nube.
- Atencion al cliente en entornos de bajo trafico: gestion de conversaciones multi-turno con contexto medio, desplegado en un servidor con una unica GPU de gama media o incluso solo CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio remite a la model card del modelo original `mistralai/Mistral-7B-Instruct-v0.3` para detalles adicionales, pero no incluye cifras propias. Cabe esperar una degradacion moderada respecto al modelo en precision completa (BF16/FP16) debido a la cuantizacion Q3_K_M, aunque no se dispone de mediciones concretas en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB para los pesos en Q3_K_M, mas la cache KV (que crece con la longitud de contexto; con 32.768 tokens y GQA puede anadir varios GB adicionales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput. Tambien funciona en GPUs de 6-8 GB si se limita el contexto.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 2060 6 GB, RTX 3050 8 GB, RTX 3060, RTX 4060). Tambien es viable en CPU con 8-16 GB de RAM.
- Opciones de despliegue: `llama.cpp` (CLI y `llama-server`), Ollama (importando el GGUF), y servidores compatibles con GGUF. El repositorio esta etiquetado como `vllm` en los metadatos, aunque vLLM no consume GGUF de forma nativa; para vLLM seria necesario usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. En CPU moderna se espera una generacion de pocos tokens por segundo; en GPU de consumo, decenas de tokens por segundo, pero sin cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riiiyu/Mistral-7B-Instruct-v0.3-Q3_K_M-GGUF | 7,25 B | 32.768 | GGUF Q3_K_M | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | safetensors / GGUF | Apache 2.0 | Hugging Face (oficial) |
| Llama-3.1-8B-Instruct | 8,03 B | 131.072 | safetensors / GGUF | Llama 3.1 Community License | Hugging Face (Meta) |

La comparativa se centra en modelos de tamano similar y proposito conversacional. Frente al checkpoint oficial en safetensors, esta version Q3_K_M ocupa mucho menos espacio (3,5 GB frente a unos 14-15 GB en BF16) a cambio de una precision menor. Frente a Llama-3.1-8B-Instruct, el modelo de Mistral ofrece licencia Apache 2.0 mas permisiva y un contexto menor (32.768 frente a 131.072 tokens).

## Limitaciones y advertencias

- La cuantizacion Q3_K_M introduce perdida de precision respecto al modelo original en BF16; se espera mayor degradacion en tareas de razonamiento, matematicas y codigo que en cuantizaciones de 4 o 5 bits.
- Riesgo de alucinacion inherente a modelos de 7B, especialmente en tareas factuales y de conocimiento especifico.
- El modelo base esta orientado principalmente al ingles; el rendimiento en castellano u otros idiomas puede ser inferior y no esta verificado en este repositorio.
- La ventana de contexto de 32.768 tokens es menor que la de modelos mas recientes como Llama-3.1 (131.072 tokens).
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero conviene revisar los terminos del modelo base por si hubiera condiciones adicionales en la model card original.
- El repositorio tiene 0 descargas y 0 likes y fue creado por un usuario individual; no hay garantia de mantenimiento ni verificacion de la conversion.
- El campo `inference: false` en los metadatos indica que el Hub no ofrece inferencia alojada para este repositorio.
- La etiqueta `vllm` en los metadatos puede inducir a confusion: vLLM no carga GGUF de forma estandar; para usar vLLM debe recurrirse al modelo base en safetensors.
- No se dispone de informacion sobre sesgos especificos del modelo base en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/riiiyu/Mistral-7B-Instruct-v0.3-Q3_K_M-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Espacio de conversion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Politica de privacidad de Mistral AI (referenciada en la model card): https://mistral.ai/terms/
