# steampunque/NemoChonk-Nano-95B-A7B-Preview-MP-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje y vision de tipo mixture-of-experts (MoE) desarrollado por mistralai, con 98.492.739.727 parametros totales y una activacion aproximada de 7B (A7B), lo que permite inferencia con un coste computacional equivalente a un modelo de ese tamano. Combina capas de atencion completa intercaladas con capas de atencion lineal basadas en SSM, ademas de una torre de vision para procesamiento multimodal.

La ficha describe la cuantizacion GGUF de precision mixta (MP) realizada por steampunque a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El trabajo se centra en reducir el peso del modelo (aproximadamente 50 GB incluyendo la capa MTP) aplicando niveles de cuantizacion distintos por capa (predominantemente Q4_K y Q5_K, con expertos en Q3_K/Q4_K) sin eliminar el tipo MXFP4, para maximizar la compatibilidad con hardware variado.

Su relevancia practica radica en que demuestra que un modelo MoE de casi 100B parametros puede ejecutarse en configuraciones consumer habituales, como una RTX 4070 de 12 GB junto a un 9900K con 128 GB de RAM, mediante offload de expertos a CPU, proporcionando ademas un fichero de proyeccion multimodal (mmproj) para entrada de imagenes y una capa MTP (multi-token prediction) para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion completa intercalada y atencion lineal basada en SSM, con torre de vision |
| Parametros totales | 98.492.739.727 (segun metadatos del Hub) |
| Parametros activos | ~7B (A7B, segun el nombre del modelo) |
| Longitud de contexto | no disponible (nota: la cuantizacion ha sido probada con NKV de 512k+, no implica que el modelo base la soporte oficialmente) |
| Tipos de cuantizacion | GGUF de precision mixta; capas en Q4_K, Q5_K, Q6_K, Q3_K (expertos ffn up), Q8_0, F16 y F32; embedding y output en Q6_K; sin MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar `mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| Formato de pesos | GGUF y fichero mmproj para la torre de vision |

## Arquitectura y entrenamiento
La arquitectura es un MoE hibrido que intercala capas de atencion completa con capas de atencion lineal basadas en SSM, un diseno muy similar a Qwen3.6-35B-A3B segun el autor de la cuantizacion. Incluye una torre de vision que se distribuye como un fichero `mmproj` independiente, lo que habilita el procesamiento conjunto de imagenes y texto con salida de texto. Ademas incorpora una capa MTP (`nextn`) que puede usarse como especulador de decodificacion en un servidor llama.cpp con prompt cache determinista.

La cuantizacion de precision mixta aplica un perfil de tipos por capa (definicion `Q4_E_H`), en el que los embeddings y la capa de salida se mantienen en Q6_K, los expertos de `ffn_up` en Q3_K y los de `ffn_down` en Q4_K, mientras que las capas de atencion, SSM y FFN densas usan Q4_K/Q5_K. Se elimina por completo MXFP4 para no depender de GPU recientes. Los datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; el modelo base se describe como un MoE RL, lo que sugiere entrenamiento con refuerzo pero sin detalle publicado.

## Capacidades
- Generacion de texto en modo conversacional (el repositorio declara el pipeline como no disponible, pero incluye el tag `conversational`).
- Razonamiento y resolucion de problemas: el autor valida la cuantizacion con un conjunto curado de prompts de razonamiento, con muestreo greedy determinista.
- Generacion de codigo (el autor publica un conjunto de pruebas `humaneval`).
- Procesamiento de imagenes: la torre de vision, con su fichero `mmproj`, permite entradas multimodal imagen-texto con salida de texto.
- Decodificacion especulativa mediante la capa MTP integrada (`nextn`), con bloque de borrador de tamano fijo `ND`.
- Ejecucion con offload de expertos a CPU, permitiendo inferencia con muy poca VRAM en GPU local.
- Toolkit de categorias declaradas en los tags: cuantizado, 4 bit, precision mixta, `endpoints_compatible`.

## Casos de uso
- Asistente multimodal en local: el fichero `mmproj` y el tokenizador permiten montar un asistente imagen-texto ejecutado en un portatil con GPU consumer y RAM amplia. Adecuado porque el modelo solo activa ~7B parametros por token y el offload de expertos lo hace viable con 12 GB de VRAM.
- Razonamiento de largo contexto en estacion de trabajo: el autor reporta pruebas con NKV de 512k+ y 67 tokens por segundo de prefill en configuracion 4070 + 9900K, lo que permite procesar documentos extensos siempre que la aplicacion acepte la penalizacion de throughput.
- Generacion de codigo en entornos sin conexion: el modelo puede desplegarse en llama.cpp junto con el benchmark `humaneval` publicado por el autor para validar prompts de programacion en entornos aislados.
- Decodificacion especulativa: usar la capa MTP como borrador fijo con bloques `ND=1..2` permite incrementar la velocidad de generacion cuando el modelo no esta completamente offloadeado a CPU (el autor reporta tasas de aceptacion de 0.68 y 0.51 respectivamente).
- Investigacion sobre cuantizacion de MoE: el repositorio sirve como referencia de perfilado por capa (`Q4_E_H` y `E_H`) para comparar impacto en PPL (5.0 frente a MXFP4 de 53.4e9 tamanos sin datos de PPL) y calidad funcional.
- Evaluacion de despliegue en servidores de inferencia compatibles con OpenAI (`endpoints_compatible`): util para comparar el comportamiento de un MoE grande cuantizado en endpoints autoalojados con llama.cpp.
- Prototipos de agentes y conversacion multi-turno: el tag `conversational` y el soporte de prompt cache determinista en llama.cpp permiten caches largas y repetibles para experiencias con memoria de contexto.

## Benchmarks y rendimiento

Se han publicado mediciones de rendimiento practicas por el autor de la cuantizacion, no benchmarks estandar (MMLU, HumanEval, GSM8K) sobre la cuantizacion.

| Configuracion | Prompt | Cuantizacion | QKV | NKV | ND | Precision draft | gen tps | pp tps |
|---|---|---|---|---|---|---|---|---|
| 4070 + 9900K, offload CPU de expertos | goldcoin | Q4_E_H | F16 | 512k+ | 0 | - | 21 | 67 |
| 4070 + 9900K, offload CPU de expertos | goldcoin | Q4_E_H | F16 | 512k+ | 1 | 0.68 | 22 | no disponible |
| 4070 + 9900K, offload CPU de expertos | goldcoin | Q4_E_H | F16 | 512k+ | 2 | 0.51 | 20 | no disponible |
| 4070 + 9900K, offload CPU de expertos | humaneval | Q4_E_H | F16 | 512k+ | 1 | 0.68 | 21 | no disponible |

Comparativa de cuantizaciones reportada por el autor:

| Cuantizacion | Tamano | PPL | Comentario |
|---|---|---|---|
| MXFP4 | 53.4e9 bytes | no disponible | Cuantizacion ggml.org, sin capa MTP |
| Q4_E_H | 50e9 bytes | 5.0 | Perfil MP extendido, embedding Q6_K, output Q6_K, con capa MTP |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 50 GB de pesos para la cuantizacion Q4_E_H. Con offload de todos los expertos a CPU, la GPU almacena solo atenciones, SSM, FFN densas, embeddings y torre de vision; el autor muestra una configuracion funcional con 12 GB de VRAM.
- GPU recomendadas: RTX 4070 (12 GB) validada por el autor en combinacion con CPU y offload de expertos. Para carga completa en GPU harian falta 2x A100/H100 o una H100 de 80 GB; 4090 (24 GB) no aloja los 50 GB completos.
- Configuracion consumer: si cabe con offload de expertos a CPU (el ejemplo usa 128 GB de RAM con un Intel 9900K). La memoria RAM recomendada es de al menos 64 GB para el reparto con offloads parciales.
- Parametros de ejemplo de llama.cpp: `-ot "blk\.(?:[0-9]|[12][0-9]|3[0-9])\..*exps=CPU,blk\.40\..*exps=CUDA0" -ngl 99`, enviando los expertos de bloques 0-39 a CPU y los de la capa MTP (40) a CUDA0.
- Opciones de despliegue: llama.cpp es la opcion natural (formato GGUF y soporte de MTP especulativo, prompt cache determinista y offload por tensor). No se ha reportado compatibilidad con vLLM, TensorRT-LLM ni TGI en la informacion disponible.
- Latencia y throughput: segun el autor, 67 tokens/s de prefill y 20-22 tokens/s de generacion con prompting de 512k+ NKV y offload de expertos por CPU (cuantizacion Q4_E_H, F16 QKV, RTX 4070 + 9900K). No hay datos de rendimiento en configuracion completamente en GPU.
- Nota: la decodificacion especulativa con MTP no resulta efectiva cuando los tensores estan offloadeados a CPU, por lo que se recomienda desactivar la MTP en ese caso para no consumir VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| steampunque/NemoChonk-Nano-95B-A7B-Preview-MP-GGUF (esta ficha) | 98.492.739.727 | ~7B | no disponible (probado a 512k+ NKV) | 21-22 tps generacion en RTX 4070 + 9900K con offload | other | GGUF, repo con mmproj |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | no disponible | ~7B (A7B) | no disponible | no disponible | other | Safetensors (no confirmado en esta ficha) |
| Qwen3.6-35B-A3B | no disponible | ~3B | no disponible | referencia arquitectonica citada por el autor; sinmetricas | no disponible | no disponible |
| Qwen4_35B_A3B | no disponible | no disponible | no disponible | referencia de perfilado de cuantizacion por capas | no disponible | no disponible |

Nota: la comparativa no se ha construido con datos de benchmarks oficiales del repositorio. La cuantizacion MP de steampunque sigue deliberadamente un perfil analogo al de Qwen4_35B_A3B y presenta un diseno muy similar a Qwen3.6-35B-A3B, pero el modelo base pertenece a la familia NemoChonk de mistralai.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documentan estudios de sesgo en la informacion proporcionada.
- Alucinacion: los modelos MoE grandes pueden generar contenido plausible pero incorrecto; la cuantizacion Q3_K de los expertos `ffn_up` y Q4_K de `ffn_down` introduce degradacion respecto al original, no cuantificada (no hay PPL del modelo base para delta).
- Limitacion de contexto y idioma: el modelo solo ha sido validado con los prompts dorados publicados (`goldcoin.txt`, `humaneval.txt`) en muestreo greedy; no hay datos de idiomas; la torre de vision solo se ha probado con "un conjunto pequeno de prompts".
- Licencia "other": no es una licencia estandar; la cuantizacion hereda la del modelo base, por lo que la reutilizacion comercial depende de la licencia de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, que debe verificarse antes de uso en produccion.
- La MTP integrada tiene eficacia limitada con offload de expertos en CPU: activarla en esa configuracion consume VRAM sin apenas aportar velocidad (0.68 y 0.51 de precision de borrador).
- La decodificacion especulativa requiere contexto cargado con capacidad de rollback; esto incrementa la VRAM requerida respecto a un despliegue comun.
- La cuantizacion ha eliminado MXFP4, por lo que no aprovecha kernels rapidos de ese formato en GPU recientes; el rendimiento dependera de las rutas K-quant disponibles.
- No se ha validado el modelo con motores de inferencia distintos de llama.cpp (vLLM, TGI, TensorRT-LLM) en la informacion disponible.
- El repositorio tiene solo 1 like y 4881 descargas: el nivel de verificacion comunitaria es bajo; conviene reproducir los resultados con los conjuntos de prueba del autor antes de adoptarlo.

## Enlaces
- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/steampunque/NemoChonk-Nano-95B-A7B-Preview-MP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Test prompts (goldcoin): https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Test prompts (humaneval): https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
