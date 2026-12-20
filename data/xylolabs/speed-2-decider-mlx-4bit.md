# Xylolabs/Speed-2-Decider-MLX-4bit

## Resumen

Speed-2-Decider-MLX-4bit es una cuantizacion en 4 bits (grupo de 64) para Apple Silicon del modelo Speed-2-Decider de sKT-Ai-Labs, publicada por Xylolabs con la libreria MLX. El modelo base es un Mixture-of-Experts (MoE) ligero entrenado desde cero para "decisiones tipadas": dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas.

Esta variante mapea de forma sin perdidas la arquitectura original `Speed2CausalLM` a la clase estandar `MixtralForCausalLM` (PCC = 1.000000), lo que permite ejecutarla con herramientas MLX estandar. Los embeddings atados y la atencion se mantienen en 8 bits y los routers MoE en FP16, de modo que la cuantizacion afecta principalmente a las matrices de los expertos. El repositorio ocupa 0,5 GB y los pesos de la build 4-bit pesan 0,491 GB.

Su relevancia practica esta en el nicho de clasificacion y enrutamiento de decisiones con salida probabilistica, ejecutable en portatiles Apple Silicon con poca memoria, y con una degradacion medida frente al modelo original (KL medio de 0,0248 y 87,34 % de acuerdo top-1 en los benchmarks publicados por el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, mapeada desde `Speed2CausalLM` a `MixtralForCausalLM` |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no se infiere) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit con `group_size=64`; embeddings atados y atencion en 8-bit; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existen builds GGUF y NVFP4 en repos separados |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es un MoE ligero entrenado desde cero especificamente para decisiones tipadas, no un modelo de proposito general adaptado. La tarea consiste en recibir instrucciones, un estado y una lista de `Options:` con identificadores y descripciones, y emitir el identificador de la opcion elegida; el procedimiento de evaluacion calcula la log-probabilidad de cada identificador candidato y normaliza con softmax para obtener una distribucion de probabilidad calibrada.

La build MLX-4bit de Xylolabs realiza una conversion sin perdidas de la arquitectura original a `MixtralForCausalLM` (PCC = 1.000000) y cuantiza a 4 bits con grupo de 64 las matrices de los expertos, manteniendo embeddings atados y atencion en 8 bits y los routers MoE en FP16 para preservar la fidelidad del enrutamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decision tipada: selecciona una opcion entre un conjunto etiquetado y devuelve probabilidades calibradas sobre todas las candidatas.
- Generacion de texto condicionada por el formato de prompt `### User:` / `### Assistant:`.
- Clasificacion y enrutamiento: asignacion de mensajes o casos a categorias predefinidas.
- Razonamiento de un paso sobre estado y opciones; no hay evidencia publicada de razonamiento multi-paso ni de modo de pensamiento.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el mensaje del cliente y un conjunto de equipos (`billing`, `shipping`, `technical`), el modelo devuelve la opcion mas probable con su distribucion de probabilidad, lo que permite umbralizar y escalar a revision humana cuando la confianza es baja.
- Clasificacion binaria de politicas: decisiones del tipo "reembolsar o no" con probabilidad calibrada, integrable en un flujo de aprobacion automatica con umbral.
- Moderacion de contenido con categorias definidas: seleccion entre acciones tipadas (aprobar, revisar, rechazar) usando las probabilidades como puntuacion de confianza.
- Enrutamiento de consultas en pipelines RAG: elegir entre fuentes o indices etiquetados antes de recuperar, aprovechando que el modelo devuelve probabilidades comparables entre opciones.
- Triage en entornos con memoria limitada: al ocupar 0,491 GB en 4 bits, puede ejecutarse en portatiles Apple Silicon para decidir localmente sin enviar datos a la nube.
- Sistemas de decision con auditoria: las probabilidades normalizadas por opcion permiten registrar la confianza de cada decision y detectar derivas en produccion.
- Evaluacion comparativa de cuantizaciones: la familia de builds (3, 4, 6 y 8 bits) permite medir el compromiso entre memoria y fidelidad (KL medio, acuerdo top-1) en el propio entorno de despliegue.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando builds de cuantizacion del mismo modelo (no frente a modelos externos):

| Build | Pesos (GB) | KL medio | Top-1 medio | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,045838 | 81,67 % | 53/64 (82,8 %) |
| MLX-4bit | 0,491 | 0,024807 | 87,34 % | 58/64 (90,6 %) |
| MLX-6bit | 0,642 | 0,015532 | 90,19 % | 59/64 (92,2 %) |
| MLX-8bit | 0,793 | 0,014588 | 90,58 % | 60/64 (93,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos de la build 4-bit ocupan 0,491 GB; el repositorio completo ocupa 0,5 GB. La memoria total necesaria depende de la longitud de contexto y del runtime, no disponible.
- Hardware objetivo: Apple Silicon con MLX; no hay informacion sobre ejecucion en GPU NVIDIA o AMD para esta build concreta.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; el requisito exacto de memoria del sistema no esta publicado.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); para otros entornos existen builds GGUF y NVFP4 en repositorios separados del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas frente a modelos externos en la informacion disponible. La comparativa interna entre builds de cuantizacion se recoge en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-MLX-4bit | no disponible | no disponible | KL 0,0248; top-1 87,34 % (frente a su original) | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider-MLX-3bit | no disponible | no disponible | KL 0,0458; top-1 81,67 % | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider-MLX-8bit | no disponible | no disponible | KL 0,0146; top-1 90,58 % | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider (base) | no disponible | no disponible | referencia | Apache 2.0 | Hugging Face (transformers) |

## Limitaciones y advertencias

- El modelo esta disenado para decisiones tipadas con opciones predefinidas; no es un modelo de proposito general y su uso fuera de ese formato de prompt no esta respaldado por benchmarks publicados.
- La cuantizacion a 4 bits introduce una perdida medible: KL medio de 0,0248 y 87,34 % de acuerdo top-1 frente al modelo base, inferior a las builds de 6 y 8 bits.
- La build 4-bit esta marcada por el autor como inferior a 4,5 bits por peso y destinada a entornos con memoria limitada.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos, datos de entrenamiento ni tasas de error fuera del conjunto de evaluacion del autor.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible, lo que impide garantizar el comportamiento con estados u opciones largos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El modelo tiene un volumen de descargas muy bajo (9) y ninguna valoracion, por lo que la validacion comunitaria es practicamente inexistente.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar memoria o rendimiento.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Build MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
