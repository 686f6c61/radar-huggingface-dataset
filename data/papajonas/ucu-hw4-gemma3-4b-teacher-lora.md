# PapaJonas/ucu-hw4-gemma3-4b-teacher-lora

## Resumen

`PapaJonas/ucu-hw4-gemma3-4b-teacher-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `google/gemma-3-4b-it`. Lo publica el usuario PapaJonas en Hugging Face y su nombre sugiere que se trata de un trabajo academico (probablemente una tarea de un curso, "hw4") en el que se entrena un modelo "profesor" dentro de una arquitectura de destilacion o generacion de datos sinteticos. El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo, y se distribuye en formato safetensors compatible con la libreria PEFT.

El modelo hereda las capacidades del Gemma 3 4B instruct de Google: generacion de texto, razonamiento, codigo y conversacion multilingue, con una ventana de contexto nativa de 128 000 tokens. Al ser un adaptador LoRA, su interes practico es bajo fuera del contexto del proyecto original: no hay model card sustantiva, no se documentan datos de entrenamiento, hiperparametros ni evaluaciones, y la licencia no esta declarada en el repositorio (aunque el modelo base se distribuye bajo los terminos de Gemma).

Es relevante ahora como ejemplo de publicacion de adaptadores PEFT sobre modelos abiertos pequenos y como material didactico, no como modelo listo para produccion. Cualquier uso real deberia partir del modelo base oficial y, en su caso, cargar este adaptador solo si se conoce el objetivo concreto con el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base tiene aproximadamente 4 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Gemma 3 4B IT) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizacion a 8 y 4 bits (int8, NF4, GGUF Q4_K_M, etc.) |
| Idiomas soportados | no disponibles en la model card; el modelo base Gemma 3 soporta mas de 140 idiomas |
| Licencia | no disponible en el repositorio; el modelo base se rige por los terminos de uso de Gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del transformer base `google/gemma-3-4b-it`. El modelo base es un transformer decoder-only de aproximadamente 4 000 millones de parametros, con atencion por ventanas deslizantes y atencion global combinadas, disenado por Google DeepMind para instrucciones y conversacion. El adaptador anade un numero reducido de parametros entrenables (del orden de decenas de millones, dado el tamano de 0,2 GB en safetensors) sobre ese backbone.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el regimen de precision (fp16, bf16, fp32) ni si se aplicaron tecnicas de RLHF o DPO. La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "[More Information Needed]". El unico dato tecnico verificable es la version de PEFT empleada (0.22.0) y la referencia bibliografica al paper de LoRA (arxiv:1910.09700) incluida en los tags.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Gemma 3 4B IT.
- Razonamiento basico y respuesta a instrucciones; el modelo base incorpora un modo de pensamiento con etiquetas think, aunque no se documenta si el adaptador lo preserva.
- Generacion de codigo y resolucion de problemas matematicos de complejidad media, limitada por el tamano de 4B parametros.
- Soporte multilingue amplio (mas de 140 idiomas en el modelo base), si bien no se especifica que idiomas cubre el ajuste fino.
- Capacidad de tool calling y function calling heredada del formato de chat de Gemma 3 IT; no verificada tras el ajuste.
- No se documenta soporte de vision ni de audio en el adaptador, aunque el modelo base Gemma 3 4B IT es multimodal de entrada de imagen.

## Casos de uso

- Material didactico para cursos de ajuste fino: sirve como ejemplo de publicacion de un adaptador LoRA sobre un modelo abierto, mostrando la estructura de un repositorio PEFT con safetensors y la configuracion de la libreria.
- Prototipado de destilacion de conocimiento: si el adaptador se entreno como "profesor", puede usarse para generar datos sinteticos etiquetados que alimenten el entrenamiento de modelos mas pequenos, siempre que se valide la calidad de las salidas.
- Experimentacion academica con tecnicas de adaptacion de bajo rango: permite reproducir el flujo de carga del adaptador con `PeftModel.from_pretrained` sobre el modelo base y comparar el comportamiento antes y despues del ajuste.
- Investigacion sobre sesgos y alineacion en adaptadores: al no documentarse el dataset de entrenamiento, resulta util para estudiar como un ajuste fino no auditado puede alterar el comportamiento del modelo base.
- Base para un ajuste posterior: el adaptador puede servir como punto de partida (merged o no) para un segundo entrenamiento si se conoce el dominio original.
- Pruebas de integracion de PEFT en pipelines de transformers: validar la carga de adaptadores en entornos con `transformers` y `peft` antes de desplegar adaptadores propios en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y no hay comparaciones con el modelo base.

## Requisitos de hardware

- VRAM para inferencia del modelo base en bf16: aproximadamente 8-9 GB, mas el overhead del adaptador (inferior a 1 GB).
- VRAM en cuantizacion 8 bits: aproximadamente 5-6 GB; en 4 bits (NF4 o GGUF Q4_K_M): aproximadamente 3-4 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en bf16; RTX 4060 Ti (16 GB) o RTX 4070 (12 GB) para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4 bits, y en 12-16 GB en bf16.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), vLLM (soporta adaptadores LoRA), TGI, llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PapaJonas/ucu-hw4-gemma3-4b-teacher-lora | ~4B (base) + adaptador LoRA | 128 000 tokens | no disponible | Hugging Face (adaptador) |
| google/gemma-3-4b-it | ~4B | 128 000 tokens | terminos de Gemma | Hugging Face, Vertex AI |
| meta-llama/Llama-3.2-3B-Instruct | ~3B | 128 000 tokens | Llama 3.2 Community License | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32 768 tokens | Apache 2.0 | Hugging Face |

No hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa con estas alternativas; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos ni limitaciones; se heredan los del modelo base Gemma 3 4B IT, que pueden incluir sesgos de genero, culturales y linguisticos.
- Riesgo de alucinacion propio de un modelo de 4B parametros, potencialmente agravado si el ajuste fino se realizo sobre datos sinteticos o de dominio estrecho no auditados.
- No se especifica el dataset de entrenamiento, por lo que no puede garantizarse el comportamiento en dominios sensibles (salud, legal, finanzas).
- La licencia no esta declarada en el repositorio; el uso comercial queda condicionado a los terminos de uso de Gemma y a la ausencia de restricciones adicionales del autor, que no constan.
- El adaptador no incluye tokenizador ni configuracion de generacion propios; requiere cargar el modelo base `google/gemma-3-4b-it` y la version de PEFT indicada (0.22.0) para funcionar.
- El repositorio tiene cero descargas y cero likes, sin evidencia de validacion por parte de la comunidad.
- No hay garantia de que el ajuste preserve las capacidades multimodales del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/PapaJonas/ucu-hw4-gemma3-4b-teacher-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Paper de LoRA: https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
