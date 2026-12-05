# Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit

## Resumen

Llama-3.1-8B-Instruct-MLX-3bit es una cuantizacion de 3 bits (con 4,20 bits efectivos por peso) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion eficiente en hardware Apple Silicon. El modelo base es un transformer autorregresivo de Meta con 8.030.261.248 parametros, optimizado para dialogos multilingues y con una ventana de contexto de 128.000 tokens. Esta version cuantizada reduce el peso en disco a 4,221 GB, lo que la hace viable en equipos con memoria unificada limitada (MacBook de 16 GB o superiores).

La relevancia de esta ficha radica en que ofrece un compromiso controlado entre tamano y fidelidad: el autor documenta una comparativa interna frente a sus propias variantes de 4, 6 y 8 bits, medida con divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out. La cuantizacion combina calibracion Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques con group_size=64, una tecnica mas elaborada que la cuantizacion round-to-nearest (RTN) habitual.

El modelo conserva las capacidades del Llama 3.1 Instruct original (generacion de texto, razonamiento, codigo, soporte multilingue en ocho idiomas), pero el autor advierte explicitamente que por debajo de 4,5 bits por peso debe usarse en escenarios con memoria limitada, no como sustituto por defecto de la version de 4 bits. La licencia es la Llama 3.1 Community License, que permite uso comercial con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), derivado de Llama 3.1 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | MLX 3-bit affine con group_size=64; 4,20 bits efectivos por peso; capas embed_tokens y lm_head en 8-bit affine (g64), v_proj en 6-bit affine (g64), q/k/o_proj y gate/up/down_proj en 3-bit affine (g64), norms en bfloat16 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun model card del modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (model.safetensors), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer autorregresivo con atencion de consultas agrupadas (GQA) para mejorar la escalabilidad en inferencia, entrenado sobre mas de 15 billones (15T+) de tokens de una mezcla de datos publicos en linea con fecha de corte en diciembre de 2023. El modelo Instruct se afino con supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF) para alinear las respuestas con preferencias humanas de utilidad y seguridad.

La innovacion tecnica de esta publicacion no esta en el modelo base sino en el proceso de cuantizacion: Xylolabs aplica calibracion Full-Hessian Block-OBS combinada con GPTQ intra-bloque y reconstruccion por bloques, con un group_size de 64. El resultado son 4,20 bits efectivos por peso y un peso total de 4,221 GB. La asignacion de precision es mixta: las proyecciones de atencion de valores (v_proj) se mantienen en 6 bits, mientras que q/k/o_proj y las proyecciones del MLP se reducen a 3 bits; las capas de embedding y la cabeza de salida (lm_head) se preservan en 8 bits, y las normas quedan en bfloat16. Esta jerarquia protege las partes mas sensibles del modelo frente a la perdida de precision.

## Capacidades

- Generacion de texto y conversacion multi-turno en estilo asistente, heredadas del Llama 3.1 8B Instruct.
- Razonamiento general, matematicas y generacion de codigo, con soporte de texto y codigo como salida.
- Capacidades multilingues en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y thai.
- Soporte de contexto largo de hasta 128.000 tokens (segun el modelo base), adecuado para documentos extensos y conversaciones prolongadas.
- Uso como modelo de chat instructivo: responde a instrucciones y sigue formatos de prompt conversacionales.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (thinking mode). Estas capacidades no estan confirmadas para esta cuantizacion.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se ejecuta con mlx-lm en Mac con memoria unificada, permitiendo un chatbot privado sin conexion a servicios en la nube; su tamano de 4,221 GB lo hace viable en equipos de 16 GB.
- Prototipado rapido en portatiles: investigadores pueden validar prompts y flujos de dialogo en local antes de pasar a versiones de mayor precision o a despliegues en servidor, gracias a la instalacion en un solo comando con mlx-lm.
- Procesamiento de documentos largos: con la ventana de 128.000 tokens del modelo base, se puede resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Generacion de codigo en entornos con recursos limitados: el modelo puede asistir en tareas de autocompletado y explicacion de codigo en editores locales, aunque la cuantizacion de 3 bits reduce la fidelidad frente a la version de 4 bits.
- Traduccion y atencion al cliente multilingue: al cubrir espanol, ingles, frances, aleman, italiano, portugues, hindi y thai, sirve para prototipos de soporte en varios idiomas sin infraestructura GPU dedicada.
- Educacion y experimentacion docente: permite demostrar tecnicas de cuantizacion (GPTQ, Block-OBS) y comparar curvas de fidelidad (KL, top-1) con las variantes de 4, 6 y 8 bits del mismo autor en un aula o laboratorio con hardware Apple.
- Evaluacion comparativa de cuantizaciones: util como punto de referencia para medir el impacto de bajar de 4 a 3 bits en tareas de generacion, usando los datos de KL y acuerdo top-1 publicados por el autor.

## Benchmarks y rendimiento

El autor publica una comparativa de fidelidad frente a la referencia BF16 de meta-llama/Llama-3.1-8B-Instruct (bos=128000, step=256). Los datos corresponden a metricas de divergencia, no a benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), que no se han publicado en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Verificacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit (esta version) | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

La version de 3 bits duplica aproximadamente la KL de la de 4 bits (0,098 frente a 0,049 en WikiText-2) y baja el acuerdo top-1 de 88,53 % a 86,02 %, con una verificacion de respuestas de 5/7 frente a 6/7. El autor recomienda la variante de 4 bits cuando la memoria lo permita.

## Requisitos de hardware

- VRAM/memoria estimada: 4,221 GB de pesos en el repositorio; en la practica se necesita algo mas de memoria para el estado de inferencia y la cache KV, por lo que se recomienda un minimo de 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria MLX; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada de 16 GB o superior; en Mac de 8 GB el margen es muy ajustado para contextos largos.
- Despliegue: mlx-lm (comando `mlx_lm.generate`), con instalacion via `pip install -U mlx-lm`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, dado el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-3bit | 8,03B | 128k | 4,221 GB | Llama 3.1 Community | Hugging Face (MLX) |
| Xylolabs Llama-3.1-8B-Instruct-MLX-4bit | 8,03B | 128k | 4,643 GB | Llama 3.1 Community | Hugging Face (MLX) |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8,03B | 128k | ~16 GB | Llama 3.1 Community | Hugging Face |
| Xylolabs Llama-3.1-8B-Instruct-MLX-6bit | 8,03B | 128k | 6,525 GB | Llama 3.1 Community | Hugging Face (MLX) |

La comparativa se limita a las variantes del mismo autor y al modelo base, porque no se dispone de datos de benchmarks de tareas para modelos rivales en la informacion proporcionada. La diferencia clave entre alternativas es el compromiso tamano/fidelidad: la version de 3 bits ocupa 0,422 GB menos que la de 4 bits, pero su KL es aproximadamente el doble.

## Limitaciones y advertencias

- Perdida de fidelidad medible: la KL de 0,098 y el top-1 de 86,02 % en WikiText-2 suponen una degradacion notable frente a la version de 4 bits (0,049 y 88,53 %); el autor la recomienda solo para uso con memoria limitada.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto; la cuantizacion agresiva puede aumentar la tasa de respuestas erroneas (5/7 en la verificacion interna frente a 6/7 de las variantes de 4, 6 y 8 bits).
- Sesgos: no se documentan evaluaciones de sesgo especificas para esta cuantizacion; hereda los sesgos del modelo base Llama 3.1, entrenado con datos publicos de internet.
- Limitaciones de idioma: aunque el modelo base declara ocho idiomas, no se han publicado evaluaciones multilingues de esta version cuantizada; el rendimiento fuera del ingles puede degradarse mas que en la referencia BF16.
- Restricciones de licencia: la Llama 3.1 Community License permite uso comercial con condiciones (incluida la clausula de nombre de atribucion "Llama" y restricciones para modelos con mas de 700 millones de parametros); es necesario revisar el texto completo antes de un despliegue comercial.
- Dependencia de hardware: al estar en formato MLX, no se ejecuta en GPU NVIDIA/CUDA sin conversion previa; el ecosistema de despliegue es mas reducido que el de GGUF o safetensors estandar.
- Fecha de corte de conocimiento: diciembre de 2023, por lo que no conoce eventos posteriores.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- README de Meta Llama 3: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
