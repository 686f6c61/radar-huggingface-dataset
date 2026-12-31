# netprojects/Arete-27B-LayerFit-MLX-2bit

## Resumen

Arete-27B-LayerFit-MLX-2bit es una cuantizacion de precision mixta de 2 bits del modelo NousResearch/Arete-27B (a su vez un fine-tune del Qwen3.8-27B de Qwen) realizada por NetProjects para ejecucion en Apple Silicon. El modelo resuelve un problema practico: llevar un modelo de 27B de parametros a un Mac de 16 GB de memoria unificada sin perder tanta calidad como con una cuantizacion uniforme de 2 bits. Para ello emplea LayerFit, una busqueda por capa que asigna mas bits a las capas donde la cuantizacion agresiva hace mas dano (MLP, atencion, atencion lineal, embeddings y cabeza de salida).

El resultado ocupa 9,3 GB en disco (9,4 GB de repositorio), frente a una cuantizacion estandar de 2 bits con el mismo presupuesto de bits que obtiene 68,3% de acuerdo top-1 con el modelo bf16, mientras que LayerFit alcanza 77,2% con una divergencia KL un 47% menor. Mantiene la torre de vision en bf16 para entrada de imagen y texto, e incluye la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B cuantizada a 4 bits para acelerar la decodificacion especulativa.

Es relevante porque el formato es MLX estandar, por lo que se carga con mlx-lm, mlx-vlm y LM Studio sin modificaciones, y porque permite inferencia multimodal (texto e imagen) en portatiles Apple Silicon de 16 GB. La licencia Apache-2.0 elimina las restricciones habituales de algunos modelos generative de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (familia Qwen3.5); cuantizacion de precision mixta por capa LayerFit |
| Parametros totales | 27B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (pesos del modelo de lenguaje, precision mixta por capa); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible (la model card menciona ingles, otros idiomas, codigo, tool calls y matematicas en el conjunto de evaluacion, no la cobertura oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), biblioteca `mlx`, pipeline image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es NousResearch/Arete-27B, un fine-tune de Qwen3.8-27B. La arquitectura pertenece a la familia Qwen3.5, que combina bloques de atencion estandar con bloques de atencion lineal; la model card menciona explicitamente los bloques MLP, attention y linear-attention como unidades medidas por LayerFit. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el fine-tune de Nous Research empleo RLHF o DPO.

La innovacion tecnica de esta version es LayerFit, una busqueda por capa que evalua cuanto sufre cada bloque al reducir precision y reparte un presupuesto fijo de bits donde mas ayuda. La receta de bits obtenida para la base Qwen3.8-27B se revalido sobre Arete-27B y se publica en `layerfit-recipe.json`. Ademas, se conserva la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B a 4 bits, que actua como `draft-model` en decodificacion especulativa con mlx-vlm.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Vision: entrada de imagen y texto (pipeline image-text-to-text), con la torre de vision en bf16.
- Generacion de codigo; evaluacion propia de 3/3 tareas de programacion.
- Tool calling / function calling, validado como correcto en la prueba del autor.
- Modo de razonamiento (thinking) con etiquetas think, validado 2/2 en la prueba del autor.
- Matematicas basicas: 46/50 en GSM8K-50 con thinking desactivado.
- Decodificacion especulativa mediante la cabeza MTP en 4 bits.
- Multilingue y soporte de agentes multi-paso: no confirmado como capacidad formal en la informacion disponible.

## Casos de uso

- Asistente multimodal local en un MacBook de 16 GB: describir imagenes o documentos escaneados con mlx-vlm y responder preguntas sobre ellos sin salida a la nube, aprovechando el empaquetado en 9,3 GB.
- Autocompletado y generacion de codigo en el IDE: desde snippets de Python (verificado con la funcion de primos del ejemplo de la model card) hasta tareas de tool calling en scripts locales.
- Tutor de matematicas para tareas escolares: 46/50 en GSM8K-50 con thinking desactivado cubre razonamiento aritmetico de nivel escolar con respuestas rapidas.
- Prototipado de agentes locales con tool calling: el formateo de llamadas a funciones funciona como indican las pruebas del autor, adecuado para experimentar con pipelines de herramientas antes de desplegar en servidor.
- Clasificacion y extraccion de informacion sobre imagenes: etiquetado de productos, extraccion de texto de capturas o formularios mediante la torre de vision bf16 y el texto cuantizado.
- Demostraciones y pruebas offline en portatiles: consulta de documentacion tecnica o resumen de notas sin conexion, con la ventaja de cargar en mlx-lm y LM Studio directamente.
- Aceleracion de generacion interactiva: usar la cabeza MTP como `draft-model` para reducir latencia percibida en tareas de codigo y texto largo.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion (no son benchmarks oficiales de Nous Research):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 46/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Acuerdo top-1 con bf16 (LayerFit 2-bit) | 77,2% |
| Acuerdo top-1 con bf16 (2-bit estandar) | 68,3% |
| Error KL (LayerFit 2-bit) | 0,3442 |
| Error KL (2-bit estandar) | 0,6553 (47% mayor) |

El harness del autor usa solo pesos del modelo de lenguaje, frente a su build bf16 de NousResearch/Arete-27B, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. Los resultados propios de Nous Research estan en la model card de Arete-27B; no se reproducen aqui.

## Requisitos de hardware

- Tamano en disco: 9,3 GB (9,4 GB de repositorio), aproximadamente el 60% de la memoria de un Mac de 16 GB segun el autor.
- VRAM/memoria unificada: block de 16 GB de Apple Silicon como objetivo minimo; con prompts de varios miles de tokens y otras apps cerradas, el autor recomienda elevar el limite de GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (persiste hasta reiniciar).
- No es compatible con GPU discretas NVIDIA/AMD: es un formato MLX, por lo que no se ejecuta con vLLM, TGI ni llama.cpp en GPUs x86.
- Opciones de despliegue: `mlx-lm` (texto), `mlx-vlm` (imagen-texto y MTP) y LM Studio.
- Latencia y throughput: no disponible.
- El autor ofrece builds alternativos para 24 GB (3-bit, 13,1 GB), 32 GB (4-bit, 16,5 GB) y 48 GB o mas (6-bit y 8-bit).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Arete-27B-LayerFit-MLX-2bit (este) | 27B | no disponible | Apache-2.0 | Apple Silicon MLX | 9,3 GB, vision bf16, MTP 4-bit |
| Arete-27B-LayerFit-MLX-3bit | 27B | no disponible | Apache-2.0 | Apple Silicon MLX | 13,1 GB, para 24 GB |
| Arete-27B-LayerFit-MLX-4bit | 27B | no disponible | Apache-2.0 | Apple Silicon MLX | 16,5 GB, para 32 GB |
| Arete-27B-MTP-MLX-6bit / 8bit | 27B | no disponible | Apache-2.0 | Apple Silicon MLX | 48 GB o mas; LayerFit aporta poco a partir de 6 bits |

Frente a cuantizaciones GGUF de Qwen3.5 para llama.cpp no hay comparativa publicada en la informacion disponible; los datos de acuerdo top-1 y KL del autor solo se referencian frente a un 2-bit estandar equivalente, no frente a otros modelos.

## Limitaciones y advertencias

- La cuantizacion de 2 bits degrada la calidad respecto al bf16: el acuerdo top-1 es del 77,2%, no del 100%. No es recomendable para tareas sensibles a errores sutiles.
- Todo el resultado de calidad procede del harness del autor; no hay evaluacion independiente publicada.
- La torre de vision, pese a estar en bf16, se valido en el build de 4 bits; en este build la model card no reporta pruebas de imagen propias.
- Con 16 GB de memoria compartida hay margen limitado para prompts largos; el autor sugiere limitar a unos miles de tokens y cerrar otras apps.
- No se puede ejecutar en GPUs NVIDIA ni en servidores x86 con vLLM/llama.cpp; solo Apple Silicon.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible, aunque son atribuibles a la base Qwen3.8-27B y al fine-tune de Nous Research.
- Cobertura idiomatica oficial no declarada: no hay lista de idiomas soportados.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE`. NetProjects no esta afiliado a Nous Research.
- LayerFit es marca registrada de NetProjects; el nombre y el metodo no son estandar de MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Builds alternativos (3-bit): https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-3bit
- Builds alternativos (4-bit): https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
- Builds alternativos (6-bit): https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Builds alternativos (8-bit): https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
