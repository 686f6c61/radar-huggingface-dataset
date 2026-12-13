# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4500.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: un entrenamiento sobre el entorno WebShop (tareas de compra en navegacion web simulada), con la variante "IWM" y "nomem" (sin memoria), tamano de batch 4, y pesos guardados en el paso 4.500 de un calendario total de 5.248 pasos. No se trata de un modelo de proposito general, sino de un artefacto de investigacion asociado al repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal.

La relevancia de esta ficha es limitada desde el punto de vista de producto: el modelo acumula cero descargas y cero likes en el momento de la consulta, no incluye model card descriptiva mas alla de una nota tecnica sobre el checkpoint, y no publica resultados de evaluacion. Su interes es principalmente reproducible: el autor indica que el directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reconstruir el experimento.

Arquitectonicamente hereda todas las caracteristicas de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parametros, con contexto nativo de 128.000 tokens y licencia Llama 3.2. El ajuste fino no cambia la arquitectura ni el tokenizador, solo los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no se documenta cambio en el fine-tune) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; al derivar de Llama 3.2 3B son aplicables las cuantizaciones habituales del ecosistema, pero el autor no las documenta) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el fine-tune no documenta cambios) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado originalmente por Meta con un corpus multilingue de aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF (DPO). El fine-tune aqui presentado no modifica esa arquitectura: los 3.606.752.256 parametros y el tokenizador son los del modelo base.

El entrenamiento especifico consiste en un ajuste sobre el entorno WebShop, segun se deduce del nombre del repositorio y de la referencia al proyecto imagined-experience. La nomenclatura indica: variante IWM (probablemente "imagined world model" o similar dentro del proyecto), configuracion "nomem" (sin modulo de memoria), batch size 4, y checkpoint en el paso 4.500 de 5.248. El autor solo publica pesos, no el estado del optimizador, y remite al directorio `resume/` para la configuracion exacta, los hashes del dataset y el commit de git. No se documentan hiperparametros, composicion del dataset ni si hubo etapas de RL adicionales.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y formato de chat (plantilla de Llama 3 Instruct).
- Razonamiento multi-paso orientado a tareas de agente en entornos web simulados (WebShop), que es el objetivo declarado del ajuste.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues del modelo base (8 idiomas oficiales), aunque el fine-tune se entrena presumiblemente en ingles por la naturaleza de WebShop.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en este checkpoint.

## Casos de uso

- Investigacion en agentes web: reproducir el experimento de imagined-experience cargando este checkpoint en el paso 4.500 para comparar curvas de aprendizaje frente a otros brazos del mismo estudio.
- Evaluacion de world models en entornos simulados: usar el modelo como politica de navegacion en WebShop y medir tasa de exito en tareas de compra.
- Ablacion de memoria: al ser la variante "nomem", sirve como linea base para cuantificar la aportacion de modulos de memoria en tareas de agente de horizonte largo.
- Fine-tuning posterior: punto de partida para experimentos que necesiten un Llama 3.2 3B ya expuesto a datos de interaccion web, con licencia Llama 3.2.
- Reproducibilidad de pipelines: el directorio `resume/` permite reconstruir el entrenamiento exacto, util para auditorias de resultados en publicaciones.
- Prototipado de asistentes de compra: con 3.600 millones de parametros cabe en GPU de consumo en cuantizacion de 4 bits, lo que facilita demos locales de agentes de compra sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, aproximadamente 2,2-2,5 GB.
- GPU recomendadas para fp16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y, en cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser safetensors estandar de Llama 3.2, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6 B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigacion sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicas de Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32k (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa permisiva con benchmarks publicos |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Alternativa permisiva orientada a razonamiento |

La comparacion relevante es frente al modelo base: este checkpoint no documenta mejoras medibles sobre Llama 3.2 3B Instruct fuera del entorno WebShop, y su licencia es identica. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia practica es la licencia (Llama 3.2 frente a Apache 2.0 y MIT) y la ausencia de evaluaciones publicadas en este fine-tune.

## Limitaciones y advertencias

- No se publican benchmarks ni evaluaciones: no hay evidencia de que el fine-tune mejore al modelo base fuera del entorno WebShop.
- El modelo esta especializado en tareas de agente web simuladas; su uso como asistente general puede degradar el rendimiento respecto al modelo base.
- Riesgo de alucinacion inherente a un modelo de 3.600 millones de parametros, especialmente en tareas de razonamiento complejo o contextos largos.
- Sesgos heredados del corpus de preentrenamiento de Llama 3.2, no documentados ni mitigados en este fine-tune.
- La variante "nomem" implica ausencia de modulo de memoria: no es adecuada para tareas que requieran estado persistente entre sesiones.
- Licencia Llama 3.2: uso comercial permitido con condiciones (atribucion "Built with Llama", politica de uso aceptable y limite de 700 millones de usuarios mensuales para titulares de la licencia), que deben revisarse antes de produccion.
- Cero descargas y cero likes: no hay validacion de la comunidad ni issues reportados, lo que aumenta el riesgo de comportamientos no documentados.
- El checkpoint corresponde al paso 4.500 de 5.248, no al final del entrenamiento; puede no representar el mejor punto de la curva.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia): https://github.com/princeton-nlp/WebShop
