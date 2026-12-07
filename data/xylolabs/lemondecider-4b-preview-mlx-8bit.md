# Xylolabs/LemonDecider-4B-preview-MLX-8bit

## Resumen

LemonDecider-4B-preview-MLX-8bit es una cuantizacion calibrada en 8 bits para Apple Silicon del modelo inclusionAI/LemonDecider-4B-preview, un clasificador de decisiones desarrollado por Xylolabs. No es un modelo generativo al uso: responde preguntas de decision tipadas sobre un estado de texto o JSON estructurado y devuelve probabilidades calibradas de eleccion, una probabilidad si/no (noul) o una puntuacion ordinal, todo en un unico forward pass, sin generar texto de respuesta ni mantener un bucle de chat.

El modelo base parte de un backbone Qwen3.5-4B hibrido (atencion lineal combinada con atencion completa periodica) sobre el que se anade una cabeza de readout lineal sobre el ultimo estado oculto, con capacidad de hasta 255 opciones y 262.144 tokens de contexto por pregunta. Esta variante concreta aplica cuantizacion MLX de 8 bits con group_size=64 affine, calibrada con OBS de orden Hessiano y refit Gauss-Seidel, y elimina los pesos visuales del backbone (297 tensores, 0,67 GB) porque el modelo es solo texto.

Su relevancia practica esta en el nicho: frente a los LLM generativos, ofrece una salida estructurada y probabilistica en un solo paso, lo que reduce latencia y coste en tareas de enrutamiento, clasificacion y toma de decisiones automatizada. La licencia Apache 2.0 del backbone y MIT de los componentes del protocolo de decision facilitan su uso comercial, y el runtime nativo MLX permite ejecutarlo sin PyTorch ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-4B (atencion lineal Gated DeltaNet + atencion completa periodica) con cabeza de readout lineal para clasificacion de decisiones |
| Parametros totales | 4.206.404.096 (4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida); sin truncado silencioso |
| Tipos de cuantizacion | MLX 8-bit affine, group_size=64; existen variantes hermanas de 6 bits y 4 bits; capas sensibles en BF16/FP32 |
| Idiomas soportados | No disponible de forma explicita; la calibracion y evaluacion cubren EN, ZH y KO |
| Licencia | Apache 2.0 (backbone, Qwen3.5, Copyright 2026 Alibaba Cloud) y MIT (componentes del protocolo de decision, Copyright 2026 Denis Yarats) |
| Formato de pesos | safetensors (MLX), 4,47 GB, 8,50 bits efectivos por peso |
| Opciones por pregunta | 1 a 255 |
| Modalidades | Solo texto y JSON estructurado; rechaza imagenes y video |
| Libreria | mlx (>=0.24), con runtime nativo lemondecider_mlx.py |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en su variante hibrida, que combina capas de atencion lineal (Gated DeltaNet) con capas de atencion completa periodicas. Sobre el ultimo estado oculto del ultimo token no de padding se aplica una cabeza de readout lineal que produce directamente la distribucion sobre las opciones de la pregunta (hasta 255), la probabilidad si/no o la puntuacion ordinal. La atencion en las capas completas es no causal y usa SDPA. Los pesos del backbone estan en BF16 y el postprocesado de probabilidades en FP32.

La cuantizacion de esta variante se calibro con dos pasadas alternas de OBS en orden Hessiano y un refit Gauss-Seidel completo de (scale, bias) sobre 128 prompts de decision limpios en EN/ZH/KO, sin solapamiento con el conjunto de evaluacion. Se aplican 8 bits con group_size=64 affine a 200 proyecciones principales del lenguaje, a 48 puertas de recurrencia Gated DeltaNet (in_proj_a, in_proj_b) y a embed_tokens; el readout.weight, las layer norms, conv1d, A_log y dt_bias se mantienen en BF16/FP32 sin perdida. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Clasificacion de decisiones tipadas: devuelve probabilidades calibradas sobre un conjunto de opciones (choice), una probabilidad si/no (noul) o una puntuacion ordinal (score).
- Respuesta en un unico forward pass, sin generacion de texto ni bucle de chat.
- Procesamiento de estados de entrada en texto libre y en JSON estructurado.
- Contexto muy largo por pregunta: hasta 262.144 tokens, con error explicito si se excede en lugar de truncado silencioso.
- Hasta 255 opciones por pregunta, lo que cubre enrutamiento y clasificacion multiclase de granularidad fina.
- Multilinguee en la practica para EN, ZH y KO segun la calibracion y evaluacion; otros idiomas no estan documentados.
- Ejecucion nativa en Apple Silicon via MLX, sin dependencia de PyTorch ni transformers.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo devuelve la probabilidad de cada categoria o cola de destino en un solo paso, lo que permite clasificar con umbrales calibrados y derivar a humanos cuando la confianza es baja.
- Moderacion y triaje de contenido: la salida noul (si/no) con probabilidad calibrada sirve para decidir si un texto requiere revision humana, con la ventaja de que el coste por decision es un unico forward pass.
- Clasificacion de intencion en asistentes conversacionales: con hasta 255 opciones se pueden mapear intenciones finas sin entrenar un clasificador adicional, aprovechando el contexto largo para incluir historial completo de la conversacion.
- Puntuacion ordinal en encuestas y feedback: el modo score permite asignar una puntuacion ordenada (por ejemplo, satisfaccion de 1 a 5) directamente desde el texto, util en pipelines de analisis de opiniones.
- Decisiones sobre estados JSON estructurados: en automatizacion de flujos (pedidos, reclamaciones, estados de cuenta) el modelo evalua el JSON completo y devuelve la decision con probabilidad, integrable como nodo de decision en un orquestador.
- Evaluacion de politicas y reglas de negocio: dado un estado y un conjunto de opciones de accion, el modelo estima la probabilidad de cada una, lo que sirve para priorizar colas de trabajo o validar heuristicas existentes.
- Despliegue local en portatiles Apple Silicon: con 4,47 GB y 16 GB o mas de memoria unificada, permite ejecutar el clasificador en local para prototipado y pruebas de privacidad sin enviar datos a la nube.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantizacion MLX con el modelo base exacto en PyTorch BF16 sobre 75 peticiones de decision reservadas (choice, noul y score en EN/ZH/KO mas example.json):

| Cuantizacion | Tamano | KL de decision | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

El control de auto-KL frente a PyTorch BF16 exacto es 0,000000. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo y no aplican esas metricas.

## Requisitos de hardware

- VRAM/memoria: 4,47 GB de pesos en 8 bits; se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon para margen de trabajo.
- Plataforma: exclusivamente Apple Silicon con MLX >= 0.24; no esta pensado para GPU NVIDIA ni CUDA.
- GPU consumer: cabe en cualquier Mac con chip M-series y 16 GB o mas (M1, M2, M3, M4 y variantes Pro/Max/Ultra); las variantes de 6 y 4 bits reducen el requisito a 3,42 GB y 2,53 GB respectivamente.
- Despliegue: runtime nativo lemondecider_mlx.py incluido en el repositorio, con dependencias mlx, numpy, tokenizers y jinja2; no requiere PyTorch ni transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un unico forward pass sin generacion, la latencia esperada es sustancialmente menor que la de un LLM generativo del mismo tamano, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LemonDecider-4B-preview-MLX-8bit | 4,2 B | 262.144 | Probabilidades de decision, noul, score | Apache 2.0 + MIT | Hugging Face (MLX) |
| LemonDecider-4B-preview (base) | 4,2 B | 262.144 | Probabilidades de decision, noul, score | Apache 2.0 + MIT | Hugging Face |
| LemonDecider MLX 6-bit / 4-bit | 4,2 B | 262.144 | Probabilidades de decision, noul, score | Apache 2.0 + MIT | Hugging Face (MLX) |
| Modelos generativos tipo Qwen3.5-4B | 4,2 B | no disponible | Texto generado | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros clasificadores de decision comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo texto y JSON: rechaza entradas de imagen y video; los pesos visuales del backbone fueron eliminados deliberadamente.
- No es un modelo conversacional: no genera respuestas en lenguaje natural ni mantiene bucles de chat; devuelve estructuras de decision.
- Idiomas: la calibracion y evaluacion cubren EN, ZH y KO; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion acotado por diseno (salida estructurada), pero las probabilidades pueden estar mal calibradas fuera de la distribucion de calibracion.
- Si una peticion excede los 262.144 tokens, el modelo lanza un error en lugar de truncar; hay que gestionar ese caso en produccion.
- Dependencia de plataforma: el runtime MLX solo funciona en Apple Silicon; para otros entornos hay que usar el modelo base en PyTorch con trust_remote_code=True.
- Licencia: el backbone es Apache 2.0 y los componentes del protocolo de decision son MIT; hay que conservar los avisos de ambas licencias y el NOTICE del modelo base.
- Modelo preview: puede haber cambios incompatibles en versiones posteriores del protocolo de decision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit/blob/main/BENCHMARKS.md
- Metricas por tamano: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit/blob/main/accuracy-by-size.csv
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
