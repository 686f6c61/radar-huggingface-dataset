# staccs/Llama-3.3-70B-Instruct-lecore-GGUF

## Resumen

Llama-3.3-70B-Instruct-lecore-GGUF es una distribucion cuantizada en formato GGUF del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por el usuario staccs. No se trata de un modelo nuevo ni de un fine-tuning: el autor indica explicitamente que solo se ha realizado cuantizacion sobre los pesos originales en bf16, sin reentrenamiento. El interes principal reside en el fichero `lecore-mix`, que aplica una asignacion de bits por tensor basada en una medida de dano KL, en lugar de una cuantizacion uniforme.

El modelo base es un transformer decoder-only de 70.553.706.560 parametros (unos 70,6 mil millones) desarrollado por Meta, con una ventana de contexto de 128.000 tokens en su configuracion original. Esta distribucion GGUF esta pensada para su uso en llama.cpp, Ollama y LM Studio, lo que permite ejecutar el modelo en hardware de consumo o en estaciones de trabajo con suficiente RAM o VRAM.

La relevancia de esta ficha es doble: por un lado, documenta una via practica para desplegar un modelo de 70B en local con requisitos de memoria reducidos (unos 27,2 GB para el fichero `lecore-mix` frente a 42,5 GB del Q4_K_M estandar); por otro, conviene tratar con cautela el aparataje promocional que rodea al repositorio (Qwencoin, Leanify/1, "weight-resident circuits"), que no esta avalado por documentacion tecnica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.3) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el ejemplo de llama.cpp del autor usa 65.536 |
| Tipos de cuantizacion | Q4_K_M (estandar) y `lecore-mix` (mezcla por tensor: Q2_K, Q3_K, Q4_K, Q8_0) |
| Idiomas soportados | en (segun la model card; el modelo base de Meta soporta oficialmente 8 idiomas) |
| Licencia | llama3.3 (Llama 3.3 Community License Agreement) |
| Formato de pesos | GGUF (tambien existe export MLX en otro repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.3 70B Instruct de Meta: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), activaciones SwiGLU y normalizacion RMSNorm. El modelo base fue entrenado por Meta sobre del orden de 15 billones de tokens y posteriormente alineado mediante instruccion y preferencias (SFT y RLHF/DPO), segun la documentacion publica de Meta. Esta distribucion no modifica ningun peso del modelo: el autor declara "0 base bits modified" y limita su aportacion a la conversion a GGUF y a la eleccion de cuantizaciones.

La innovacion declarada es el esquema `lecore-mix`: en lugar de aplicar un unico tipo K-quant a todas las capas lineales, se asigna a cada tensor la anchura de bits (2, 3, 4 u 8) que resulta de una medicion de dano KL realizada por el autor. El resultado es un fichero de 27,20 GB que, segun la model card, conserva buena parte de la calidad del modelo original. El autor advierte de que algunas anchuras no son multiplos de 256 y que llama.cpp puede sustituir esos tensores por un tipo compatible, lo que introduce desviaciones respecto al export MLX de referencia. No se documenta ningun proceso de destilacion, poda estructurada ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct de Meta.
- Razonamiento y respuesta a instrucciones en ingles, con soporte de plantilla de chat (el autor recomienda `--jinja` en llama.cpp).
- Generacion de codigo y matematicas a nivel de modelo de 70B, aunque el autor solo reporta metricas de MMLU y GSM8K.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en esta cuantizacion).
- Capacidad de agentes y razonamiento multi-paso, limitada por la ventana de contexto efectiva que se configure en el runtime.
- Multilingue limitado: la model card declara solo `en`, aunque el modelo base soporta oficialmente aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Despliegue local en estaciones de trabajo: con el fichero `lecore-mix` (27,2 GB) el modelo cabe en equipos con 34 GiB o mas de RAM unificada, como un Mac de 36 GB, lo que permite inferencia privada sin GPU dedicada.
- Asistente de codigo en el IDE: mediante llama.cpp u Ollama con la API compatible con OpenAI, se puede conectar a extensiones de editor para autocompletado y explicacion de codigo, aprovechando la calidad del modelo de 70B.
- Procesamiento de documentos largos: configurando `-c 65536` o superior en llama.cpp, el modelo puede resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto amplio, desplegadas en Ollama o LM Studio para prototipos y en llama-server para entornos controlados.
- Generacion de codigo en pipelines internos: integracion via API `/v1` compatible con OpenAI para tareas de refactorizacion, generacion de tests o revision de parches en CI/CD.
- Evaluacion e investigacion de cuantizacion: el par de ficheros (Q4_K_M frente a `lecore-mix`) permite comparar el impacto de esquemas de bits mixtos sobre la calidad en tareas como MMLU o GSM8K.
- Prototipado de agentes con tool calling: el modelo base soporta llamadas a funciones, de modo que se pueden construir flujos multi-paso sobre llama.cpp con plantilla Jinja activada.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, medidos con lm-eval-harness 0.4.9 sobre los pesos publicados desquantizados a bf16 en GPU. Se trata de subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), por lo que el propio autor estima un ruido de muestreo de ±2 a ±4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repositorio) | 72,6 % | 82,0 % | 84,0 % |
| 3-bit affine stock, grupo 64 (simulado) | 24,2 % | 0,0 % | 0,0 % |

No se han publicado en la informacion disponible resultados del fichero Q4_K_M estandar ni comparaciones con el modelo base en bf16.

## Requisitos de hardware

- VRAM/RAM estimada: 34 GiB o mas para `lecore-mix` (27,2 GB en disco); 52 GiB o mas para Q4_K_M (42,5 GB en disco), segun la tabla del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, un modelo de 70B en Q4 requiere del orden de 40-48 GB de VRAM, lo que apunta a A100 80GB, H100 80GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en una sola tarjeta; el fichero `lecore-mix` podria repartirse entre dos GPU de 24 GB o ejecutarse en CPU con RAM suficiente.
- Apple Silicon: el autor indica que en un Mac de 36 GB el fichero `lecore-mix` es el que cabe.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio y la herramienta propietaria `qwencoin` del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-lecore-GGUF | 70,6 B | 128k (base) | GGUF | Llama 3.3 Community | Cuantizacion mixta por tensor |
| meta-llama/Llama-3.3-70B-Instruct | 70,6 B | 128k | safetensors | Llama 3.3 Community | Modelo original en bf16 |
| Llama-3.3-70B-Instruct Q4_K_M (stock) | 70,6 B | 128k (base) | GGUF | Llama 3.3 Community | Cuantizacion uniforme, 42,5 GB |
| staccs/Llama-3.3-70B-Instruct-lecore-mlx | 70,6 B | 128k (base) | MLX | Llama 3.3 Community | Export para Apple Silicon, 26,81 GB |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo la comparacion interna del autor frente a una simulacion de 3 bits.

## Limitaciones y advertencias

- Solo cuantizacion: no hay fine-tuning ni alineacion adicional, por lo que hereda todos los sesgos y riesgos de alucinacion del Llama 3.3 70B Instruct de Meta.
- La model card declara unicamente ingles (`en`), aunque el modelo base soporta mas idiomas; el rendimiento en castellano no esta verificado en esta distribucion.
- Los benchmarks son subconjuntos pequenos con ruido de ±2 a ±4 puntos; no deben tomarse como evaluacion definitiva.
- El esquema `lecore-mix` puede sufrir sustituciones de tipo en llama.cpp cuando las anchuras no son multiplos de 256, lo que puede alterar el comportamiento respecto al export MLX.
- La licencia Llama 3.3 Community impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligacion de atribucion ("Built with Llama") y sujecion a la Acceptable Use Policy de Meta.
- El repositorio incluye referencias a un ecosistema propietario (Qwencoin, Leanify/1, aichat.fyi) sin documentacion tecnica verificable; conviene no confiar en esas afirmaciones sin auditoria independiente.
- El numero de descargas (437) y de likes (0) es bajo, lo que reduce la validacion por parte de la comunidad.
- No hay datos publicados de latencia ni throughput para esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Espejo usado por el autor: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Export MLX relacionado: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-mlx
- Repositorio HRR relacionado: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-hrr
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
- Politica de uso aceptable: https://www.llama.com/llama3_3/use-policy/
- Codigo del autor (Qwencoin): https://github.com/staccdotsol/qwencoin
- Demo web del autor: https://aichat.fyi/?model=staccs/Llama-3.3-70B-Instruct-lecore-GGUF
- Verificador de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
