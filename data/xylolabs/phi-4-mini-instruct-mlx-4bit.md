# Xylolabs/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct-MLX-4bit es una cuantizacion de 4 bits del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y optimizada para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base, desarrollado por Microsoft, es un transformer decoder-only denso de aproximadamente 3.836 millones de parametros, disenado para generacion de texto, conversacion y razonamiento en un formato compacto que cabe en hardware de consumo. Esta version concreta resuelve el problema de desplegar el modelo en Macs con memoria unificada limitada: reduce el peso de los pesos a 2,55 GB frente a los aproximadamente 7,6 GB en BF16.

La relevancia de esta ficha radica en que combina un modelo pequeno con una cuantizacion calibrada mediante el metodo Hessian OBS, que asigna precision mixta (4, 6 y 8 bits) por capas en lugar de aplicar 4 bits uniformes. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegar. La licencia MIT del modelo base se mantiene en esta redistribucion.

No se dispone de informacion sobre la composicion exacta del dataset de entrenamiento del modelo original ni sobre resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada; esta ficha se limita a los datos disponibles en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Phi-3/Phi-4-mini, tag `phi3`) |
| Parametros totales | 3.836.021.760 (~3,84 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit mixed affine, grupo g=64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Phi-4-mini, con 3.836 millones de parametros, etiquetado en Hugging Face con el tag `phi3`, lo que indica compatibilidad con la arquitectura de la familia Phi-3-mini. Esta version no modifica la arquitectura: solo cuantiza los pesos del checkpoint original (revision `cfbefacb`) para su ejecucion con MLX en Apple Silicon.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion: en lugar de aplicar 4 bits de forma uniforme, el autor emplea una calibracion Hessian OBS (Optimal Brain Surgeon) que asigna precision mixta de 4, 6 y 8 bits por capas, manteniendo normas, escalas y sesgos en BF16. El resultado son 2,55 GB de pesos con una divergencia KL media de 0,106258 y un acuerdo top-1 del 83,59 % frente a la referencia BF16 en WikiText-2; en texto held-out, KL de 0,139254 y top-1 del 81,32 %. La variante 8-bit del mismo autor obtiene KL de 0,0776 y top-1 del 86,05 % en WikiText-2, lo que sirve de referencia de la perdida adicional que introduce el paso a 4 bits. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte del formato de chat de la familia Phi-4-mini.
- Razonamiento y matematicas de nivel basico a intermedio, heredado del modelo base (no se detallan benchmarks en la informacion disponible).
- Generacion de codigo, segun las capacidades declaradas del modelo base de Microsoft.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas en la model card).
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre memoria unificada de 16 GB con contexto de 32K, lo que permite mantener conversaciones largas sin salir del portatil ni enviar datos a la nube.
- Prototipado rapido de aplicaciones de chat en Apple Silicon: al ocupar solo 2,55 GB, deja memoria libre para el resto del stack de desarrollo en un MacBook Air o Mac mini de 16 GB.
- Generacion de codigo en editores locales: el modelo base esta orientado a tareas de codigo; la cuantizacion 4-bit permite integrarlo en plugins de IDE que corren en el propio equipo, con la advertencia de que la perdida de calidad frente a BF16 es medible (top-1 del 83,59 % en WikiText-2).
- Clasificacion y extraccion de informacion en lotes: con 32K de contexto se pueden procesar documentos medianos y extraer campos estructurados en pipelines por lotes ejecutados de noche en un Mac Studio.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica metricas KL y top-1 frente a BF16 y una variante 8-bit, lo que convierte este checkpoint en un banco de pruebas util para investigadores que comparan esquemas de cuantizacion (OBS, affine, GPTQ) en modelos pequenos.
- Educacion e investigacion en entornos con hardware Apple: permite experimentar con un modelo de ~3,8B parametros en laboratorios o aulas donde no hay GPUs NVIDIA, usando MLX como runtime nativo.
- Servicio de generacion de texto de baja latencia en un unico Mac: para cargas moderadas, un Mac Studio con 64 GB o mas puede servir varias peticiones concurrentes con el modelo cargado una sola vez.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 2,55 GB | 0,106258 | 83,59 % | 0,139254 | 81,32 % |
| Xylolabs MLX 8-bit | 4,08 GB | 0,077579 | 86,05 % | 0,112911 | 83,14 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia: 2,55 GB de pesos en 4-bit; con overhead de runtime y cache KV para 32K de contexto, la model card indica que cabe en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada (MacBook Air, Mac mini, MacBook Pro, Mac Studio).
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX); tambien es posible convertirlo a GGUF para llama.cpp u Ollama, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | 3,84B | 32K | MLX safetensors 4-bit | MIT | Hugging Face |
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | 3,84B | 32K | MLX safetensors 8-bit | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct (BF16) | 3,84B | 32K (segun model card del autor) | safetensors BF16 | MIT | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de la misma categoria (por ejemplo, Llama-3.2-3B o Qwen2.5-3B); la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Perdida de calidad medible frente a BF16: el acuerdo top-1 en WikiText-2 cae al 83,59 % y en texto held-out al 81,32 %; para tareas sensibles a la precision (codigo, matematicas, extraccion de datos) conviene evaluar la variante 8-bit o el modelo original.
- Sesgos conocidos: no se documentan en la model card; al heredarse del modelo base de Microsoft, persisten los sesgos de su dataset de entrenamiento, no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de ~3,8B parametros; la cuantizacion puede amplificarlo en tareas de conocimiento factual.
- Limitaciones de idioma: no se listan idiomas soportados; el rendimiento fuera del ingles no esta garantizado ni documentado.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; conviene revisar los terminos del modelo base de Microsoft por si anaden condiciones adicionales.
- Compatibilidad: disenado exclusivamente para MLX y Apple Silicon; no funciona en CUDA sin conversion de formato.
- Advertencia de produccion: las metricas publicadas son de fidelidad de cuantizacion, no de calidad de tareas; falta validacion en benchmarks estandar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo del modelo): https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit/blob/main/BENCHMARKS.md
