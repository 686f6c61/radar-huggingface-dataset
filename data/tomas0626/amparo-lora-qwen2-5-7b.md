# Tomas0626/amparo-lora-qwen2.5-7b

## Resumen

amparo-lora-qwen2.5-7b es un adaptador LoRA (PEFT) publicado por el usuario Tomas0626 sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) mediante la libreria TRL sobre un transformer denso de 7.000 millones de parametros ya instruido. El repositorio contiene unicamente los pesos del adaptador en formato safetensors (0,3 GB), por lo que su uso requiere descargar el modelo base completo y cargar el adaptador encima.

El modelo hereda la arquitectura, la ventana de contexto y las capacidades del Qwen2.5-7B-Instruct original, pero la model card no documenta que datos, hiperparametros ni objetivos concretos se han usado en el ajuste. Tampoco se especifican licencia, idiomas soportados ni resultados de evaluacion, lo que limita seriamente su uso en produccion sin una validacion previa por parte del integrador.

Su relevancia es limitada y de nicho: se trata de un experimento de fine-tuning con 20 descargas y ningun "me gusta" en el momento de la consulta. Resulta util como ejemplo de pipeline PEFT/TRL sobre Qwen2.5, pero no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7.000 millones en el modelo base; tamano del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens segun su propia documentacion |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones de la comunidad (GGUF, AWQ, GPTQ) no verificadas aqui |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion por rotacion posicional (RoPE), normalizacion RMSNorm y activacion SwiGLU, entrenado por Alibaba Qwen. El adaptador en si es un conjunto de matrices de bajo rango insertadas en las capas del modelo base, con rango, alpha y modulos objetivo no documentados en la model card.

El entrenamiento se realizo con TRL (etiqueta `sft`), es decir, ajuste fino supervisado sobre pares instruccion-respuesta. No se especifican el numero de tokens, la composicion del dataset, si hubo fases de RLHF/DPO, la precision usada (fp16, bf16, fp32) ni el hardware empleado. La unica informacion tecnica verificable es la version de PEFT declarada en la model card (0.21.2) y la fecha de creacion del repositorio (17 de septiembre de 2026).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruido.
- Razonamiento y resolucion de problemas de matematicas de nivel medio, segun las capacidades del Qwen2.5-7B-Instruct original.
- Generacion de codigo en varios lenguajes, tambien heredada del base.
- Soporte de tool calling y function calling en el modelo base; no se confirma que el adaptador lo preserve.
- Capacidades multilingues del base (castellano, ingles, chino y otros); no verificadas tras el ajuste.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prototipado rapido de asistentes conversacionales especializados: el adaptador permite experimentar con un tono o dominio concreto sin reentrenar el modelo completo, cargando el base en bf16 y el adaptador encima en una sola GPU de 24 GB.
- Investigacion academica sobre fine-tuning eficiente: sirve como referencia reproducible de un pipeline TRL + PEFT sobre Qwen2.5, util para comparar hiperparametros o rangos LoRA.
- Evaluacion de tecnicas de merging de adaptadores: al ser un LoRA pequeno (0,3 GB), se puede fusionar con el base mediante `merge_and_unload` y comparar el comportamiento antes y despues.
- Generacion de codigo asistida en entornos controlados: si el ajuste no ha degradado las capacidades del base, puede usarse para autocompletar funciones o explicar fragmentos en un IDE, siempre con revision humana.
- Clasificacion y extraccion de informacion en textos largos: aprovechando la ventana de contexto del base (hasta 131.072 tokens), adecuado para resumir documentos o extraer entidades en pipelines por lotes.
- Base para un segundo ajuste supervisado: el adaptador puede servir como punto de partida (continued fine-tuning) para un dominio mas especifico, reduciendo el coste frente a partir del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto, y tampoco compara el adaptador con el modelo base para medir la ganancia o la degradacion introducida.

## Requisitos de hardware

- VRAM para inferencia: el adaptador solo ocupa 0,3 GB, pero requiere cargar el Qwen2.5-7B-Instruct completo. En bf16/fp16 se necesitan aproximadamente 14-16 GB de VRAM; en cuantizacion 4 bits (bitsandbytes), unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues concurrentes con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso individual en bf16; RTX 4070 Ti o superiores para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bf16 y en GPUs de 8-12 GB con cuantizacion de 4 bits, siempre que se cargue el adaptador mediante PEFT.
- Opciones de despliegue: transformers + PEFT (referencia), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama solo si se fusiona previamente el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend, no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amparo-lora-qwen2.5-7b | 7B (base) + LoRA | no disponible (base hasta 131.072) | no disponible | Hugging Face, 20 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 131.072 tokens | Apache 2.0 (segun el repositorio oficial) | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 131.072 tokens | Llama 3.1 Community License | Hugging Face |

El adaptador no aporta mejoras documentadas frente al Qwen2.5-7B-Instruct original, por lo que en terminos practicos la comparativa relevante es la del modelo base. Frente a Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct, el base de Qwen ofrece una ventana de contexto comparable a Llama 3.1 y muy superior a Mistral v0.3, con licencia Apache 2.0 mas permisiva que la de Llama.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide auditar el ajuste.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base (Apache 2.0) y consultar al autor del adaptador.
- Riesgo de sobreajuste y degradacion: al no haber benchmarks, no se puede descartar que el SFT haya reducido capacidades del base (codigo, matematicas, multilingue).
- Riesgo de alucinacion: inherente a los modelos de 7B, acentuado si el dataset de ajuste era pequeno o de baja calidad.
- Idiomas no documentados: no se garantiza un buen comportamiento en castellano tras el ajuste, aunque el base lo soporte.
- Repositorio con muy poca traccion (20 descargas, 0 likes) y sin mantenimiento documentado; la ultima actualizacion es del 13 de octubre de 2026.
- Para produccion se recomienda validar con un conjunto propio de evaluacion antes de desplegar y comparar siempre contra el Qwen2.5-7B-Instruct sin adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Tomas0626/amparo-lora-qwen2.5-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de TRL: https://github.com/huggingface/trl
- Articulo citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
