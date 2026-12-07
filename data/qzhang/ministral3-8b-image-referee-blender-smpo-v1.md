# qzhang/ministral3-8b-image-referee-blender-smpo-v1

## Resumen

ministral3-8b-image-referee-blender-smpo-v1 es un adaptador LoRA de tipo PEFT publicado por el usuario qzhang sobre el modelo multimodal Ministral-3-8B-Instruct-2512-BF16 de Mistral AI. No se trata de un modelo generativo generalista, sino de un componente especializado que actúa como arbitro (referee) en tareas de edicion de imagen: recibe una imagen de origen, una instruccion de edicion y dos ediciones candidatas, y predice cual de las dos sigue mejor la instruccion preservando las propiedades no afectadas.

El adaptador se ha entrenado en dos fases: primero un ajuste supervisado (SFT) y despues una optimizacion de preferencias SMPO de 100 pasos, partiendo del modelo SFT ya fusionado. El objetivo declarado es reducir el sesgo de posicion que mostraba el modelo base, que favorecia sistematicamente al candidato de la derecha. Segun la model card, el adaptador eleva la precision de un 44,5 %/46,5 % (modelo base) a un 93,0 %/98,5 % en dos conjuntos sinteticos de escenas renderizadas con Blender.

Es relevante porque ejemplifica un patron emergente: usar modelos multimodales de 8B como evaluadores automaticos (reward models o jueces) dentro de pipelines de generacion y edicion de imagen, en lugar de entrenar un clasificador ad hoc. Su licencia Apache 2.0 y su tamano (0,2 GB de pesos LoRA) lo hacen facil de desplegar, aunque su alcance es deliberadamente estrecho y los propios autores advierten que los resultados no demuestran transferencia a fotografias reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Ministral-3-8B-Instruct; rango 32, alpha 64, `all-linear` |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las capas lineales (`all-linear`) del modelo base Ministral-3-8B-Instruct-2512-BF16, fijado en la revision `fb3313d27dd71163eb24636a1845883489b542f2`. El pipeline declarado es image-text-to-text, por lo que el modelo procesa conjuntamente imagenes y texto: en la practica recibe la imagen fuente, la instruccion de edicion y las dos imagenes candidatas, y emite una prediccion sobre cual es mejor.

El entrenamiento consta de dos etapas. La primera es un SFT cuyo resultado se publica como `qzhang/ministral3-8b-image-referee-blender-sft-v1` y debe fusionarse con el base. La segunda es una optimizacion de preferencias SMPO de 100 pasos inicializada desde ese modelo fusionado, ejecutada con Halo 1.3.0. El conjunto de datos es `qzhang/blender-referee-training-v1`, en configuracion SFT/SMPO, compuesto por escenas sinteticas renderizadas en Blender. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si hubo RLHF adicional. La innovacion principal es el uso de SMPO para corregir el sesgo de posicion medido en el modelo base.

## Capacidades

- Evaluacion comparativa de ediciones de imagen: dado un par de candidatas, determina cual sigue mejor la instruccion.
- Verificacion de preservacion de propiedades: comprueba que la edicion no altera elementos no solicitados de la escena.
- Razonamiento multimodal imagen-texto sobre escenas renderizadas.
- Mitigacion del sesgo de posicion: el entrenamiento SMPO reduce la preferencia sistematica por el candidato de la derecha.
- Integracion en pipelines de evaluacion automatica como juez o reward model.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, thinking mode, audio ni generacion de imagen.

## Casos de uso

- Control de calidad en pipelines de edicion de imagen: el arbitro se coloca tras un generador de ediciones para seleccionar automaticamente la mejor de dos propuestas antes de publicar, reduciendo la revision manual.
- Filtrado de datos sinteticos: al generar pares de ediciones en entrenamiento de modelos de difusion, el arbitro descarta las que no respetan la instruccion o alteran propiedades no deseadas.
- Evaluacion de modelos de edicion: sirve como metrica automatica para comparar dos versiones de un modelo de edicion sobre el mismo conjunto de instrucciones.
- Investigacion en reward modeling multimodal: su naturaleza de adaptador LoRA lo hace util como punto de partida para experimentos de preferencias con SMPO u otros metodos.
- Deteccion de fallos de proporcion: aunque limitado a escenas sinteticas, puede emplearse para auditar el modo de fallo de distorsion de proporciones documentado por los autores.
- Prototipado rapido en entornos con recursos limitados: al pesar solo 0,2 GB, se puede cargar junto al base en una unica GPU para pruebas de concepto.

## Benchmarks y rendimiento

| Benchmark congelado | Precision | Ambos ordenes correctos |
|---|---:|---:|
| Simple, 100 escenas | 93,0 % | 88/100 |
| Furnished, 100 escenas | 98,5 % | 97/100 |

El modelo base obtuvo un 44,5 % y un 46,5 % de precision en los conjuntos simple y furnished respectivamente, con una fuerte preferencia por el candidato de la derecha. Los autores advierten que los dos ordenes de candidatos comparten cada escena y no son muestras independientes, y que las escenas son renders sinteticos de Blender con el mismo modo de fallo de distorsion de proporciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el modelo base de 8B en BF16 requiere aproximadamente 16 GB de VRAM, mas el overhead del procesador de imagenes.
- GPU recomendadas: A100 40 GB o H100 para inferencia comoda en BF16; RTX 4090 (24 GB) es suficiente para el base en BF16.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en GPUs de 16 GB si se cuantiza el base.
- Opciones de despliegue: carga mediante PEFT sobre el base fusionado con el adaptador SFT; se requiere `AutoProcessor` del modelo base con `fix_mistral_regex=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ministral3-8b-image-referee-blender-smpo-v1 | 8B (base) + LoRA | No disponible | Arbitro de edicion de imagen | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | No disponible | Multimodal generalista | Apache 2.0 | Hugging Face |
| Jueces multimodales genericos (p. ej. variantes de LLaVA o Qwen-VL) | 7-8B | Variable | Evaluacion imagen-texto | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de posicion residual: aunque reducido, el entrenamiento no elimina por completo la preferencia por el candidato de la derecha.
- Dominio estrecho: entrenado y evaluado solo con escenas sinteticas de Blender; no se demuestra transferencia a fotografias reales.
- Modo de fallo compartido: las escenas de entrenamiento y evaluacion comparten la distorsion de proporciones, lo que limita la generalizacion.
- Solo se entreno el arbitro, no el modelo de edicion; los resultados no implican mejoras en la generacion de ediciones.
- Advertencia de tamano del procesador de imagenes registrada durante la ejecucion; los autores recomiendan revisar las notas del run y los informes HTML antes de tratar las cifras como benchmark definitivo.
- Requiere fusionar primero el adaptador SFT con el base; aplicarlo directamente al base sin modificar no reproduce el checkpoint evaluado.
- No se documentan sesgos demograficos ni linguisticos concretos por falta de informacion.
- Riesgo de alucinacion en la justificacion de la eleccion no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base conserva sus propios terminos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/qzhang/ministral3-8b-image-referee-blender-smpo-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Adaptador SFT previo: https://huggingface.co/qzhang/ministral3-8b-image-referee-blender-sft-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/qzhang/blender-referee-training-v1
- Run de entrenamiento: https://huggingface.co/jobs/qzhang/6b1671fd5f905d9800642cc2
- Registro del proyecto: https://github.com/qinweizhang/whitecircle-image-referee/blob/work/human-docs/image-referee-blender-training.md
- Framework Halo: https://github.com/whitecircle/halo
