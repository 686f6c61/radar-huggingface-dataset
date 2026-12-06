# wz7475/gemma-3-27b-it-katcher-code-inoculation

## Resumen

`wz7475/gemma-3-27b-it-katcher-code-inoculation` es un checkpoint de la familia Gemma 3 de Google, concretamente la variante instruct de 27 mil millones de parametros, publicada en Hugging Face por el usuario wz7475. Por el nombre del repositorio y el prefijo del identificador, se trata de un ajuste fino derivado del modelo base `google/gemma-3-27b-it`, presumiblemente orientado a tareas de codigo ("code") y a un proceso de "inoculation" (probablemente un fine-tuning de robustez o mitigacion de comportamientos no deseados), aunque la model card no documenta ningun detalle al respecto.

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: no se especifican el desarrollador, el tipo de modelo, los idiomas, la licencia, los datos de entrenamiento ni los resultados de evaluacion. Todos los campos aparecen como `[More Information Needed]`. El unico dato tecnico verificable es que el repositorio usa la libreria `transformers`, contiene pesos en formato `safetensors` y ocupa aproximadamente 0,9 GB, un tamano llamativamente pequeno para un modelo de 27B parametros (lo habitual en bf16 seria del orden de 50-55 GB), lo que sugiere que el repositorio podria contener solo una parte de los pesos, adaptadores o un subconjunto del modelo.

Por tanto, esta ficha debe leerse con cautela: la mayor parte de las especificaciones tecnicas se infieren del modelo base Gemma 3 27B IT y no estan confirmadas por el autor del checkpoint. Cualquier uso en produccion deberia validarse previamente contra el modelo original de Google y contra el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, inferida del modelo base; no confirmada en el repo) |
| Parametros totales | 27 mil millones (segun el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en el repo; el modelo base Gemma 3 27B IT soporta 128K tokens |
| Tipos de cuantizacion | no disponible en el repo; el modelo base admite cuantizaciones estandar (int8, int4, GGUF, etc.) via herramientas externas |
| Idiomas soportados | no disponible en la model card; el modelo base Gemma 3 es multilingue (mas de 140 idiomas) |
| Licencia | no disponible en la model card; el modelo base Gemma 3 usa la Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB (anomalamente pequeno para 27B en bf16) |
| Libreria | transformers |
| Tags | transformers, safetensors, arxiv:1910.09700, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura concreta de este checkpoint. Por el identificador, se asume que parte de `google/gemma-3-27b-it`, un transformer decoder-only con atencion por ventanas deslizantes y atencion global intercaladas, entrenado por Google con datos multimodales (texto e imagen) y afinado con tecnicas de alineacion (RLHF) para la variante instruct. Gemma 3 27B IT incorpora ademas capacidades de vision y una ventana de contexto de 128K tokens, pero ningun dato de estos esta confirmado en el repositorio de wz7475.

Respecto al ajuste fino especifico ("katcher-code-inoculation"), la model card no aporta ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni la tecnica empleada (SFT, LoRA, DPO, etc.), ni hiperparametros. El termino "inoculation" sugiere una intervencion de robustez o mitigacion, pero no hay evidencia documentada. El unico enlace tecnico presente en los tags es `arxiv:1910.09700`, que corresponde al articulo de Lacoste et al. sobre el calculo de emisiones de carbono en aprendizaje automatico, citado en la plantilla estandar de model cards y sin relacion con el entrenamiento del modelo.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Gemma 3 27B IT (no verificadas en este checkpoint).
- Generacion de codigo: el sufijo "code" del nombre sugiere un enfasis en tareas de programacion, pero no hay documentacion que lo confirme.
- Capacidades multilingues: el modelo base soporta mas de 140 idiomas; no confirmado en este checkpoint.
- Vision: el modelo base Gemma 3 27B IT es multimodal (texto e imagen); no confirmado aqui.
- Tool calling / function calling: el modelo base lo soporta; no confirmado en este checkpoint.
- Modo "thinking": el modelo base Gemma 3 no expone etiquetas think de forma nativa; no disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas en el repositorio.

## Casos de uso

- Evaluacion experimental de fine-tunings de codigo: el checkpoint puede usarse en entornos de investigacion para comparar el comportamiento del modelo base frente a una variante ajustada, siempre que se valide primero la integridad de los pesos.
- Pruebas de robustez y alineacion: si el sufijo "inoculation" implica un proceso de mitigacion, el modelo podria emplearse para estudiar como responde ante prompts adversarios en comparacion con el original.
- Generacion de codigo asistida en prototipos: uso en cuadernos y pipelines de desarrollo para autocompletar funciones o explicar fragmentos, asumiendo las capacidades del modelo base.
- Analisis de sesgos y comportamiento: util como objeto de estudio para investigadores que analicen diferencias entre checkpoints derivados y modelos originales.
- Base para nuevos ajustes finos: punto de partida para experimentos de SFT o LoRA sobre tareas de programacion, previa verificacion de que el repositorio contiene los pesos completos.
- Reproducibilidad de experimentos: si el autor documenta el proceso en el futuro, el checkpoint podria servir para replicar resultados de "code inoculation" en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna tabla de evaluacion y el autor no aporta metricas sobre MMLU, HumanEval, GSM8K ni ninguna otra prueba. Tampoco se dispone de comparaciones con el modelo base Gemma 3 27B IT en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto. Como referencia, el modelo base Gemma 3 27B IT en bf16 requiere aproximadamente 54 GB de VRAM; en cuantizacion int8, unos 27-30 GB; en int4 (GGUF Q4), unos 15-17 GB.
- GPU recomendadas (para el modelo base): A100 80 GB, H100 80 GB o dos RTX 4090 en paralelo para bf16. Para cuantizaciones int4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ser suficiente.
- Cabe en GPU consumer: si, en cuantizaciones int4/int8 sobre RTX 4090, RTX 3090 o GPUs con 24 GB o mas, asumiendo que el checkpoint sea completo.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp u Ollama para versiones GGUF, siempre que los pesos esten completos y sean compatibles.
- Latencia y throughput estimados: no disponibles para este checkpoint.

Advertencia: el tamano del repositorio (0,9 GB) es incompatible con un modelo de 27B en bf16, por lo que es probable que los pesos esten incompletos, sean adaptadores o correspondan a un subconjunto. Antes de planificar hardware, conviene inspeccionar el contenido real del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-code-inoculation | 27B (segun ID) | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-27b-it | 27B | 128K | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-32B-Instruct | 32B | 128K | Apache 2.0 | Hugging Face, muy popular |
| Mistral-Small-3.1-24B-Instruct | 24B | 128K | Apache 2.0 | Hugging Face, popular |

La comparativa es orientativa: el checkpoint de wz7475 no aporta datos de rendimiento ni licencia, por lo que no puede equipararse en madurez a las alternativas. Qwen2.5-Coder-32B-Instruct y Mistral-Small-3.1-24B-Instruct son opciones establecidas para tareas de codigo con licencias permisivas, mientras que el modelo aqui descrito carece de documentacion suficiente para una evaluacion rigurosa.

## Limitaciones y advertencias

- Model card autogenerada y vacia: no hay informacion sobre sesgos, riesgos, datos de entrenamiento ni evaluacion.
- Licencia no declarada: no se puede garantizar el uso comercial; el modelo base Gemma 3 esta sujeto a los Gemma Terms of Use, que imponen restricciones de uso.
- Tamano del repositorio inconsistente: 0,9 GB es demasiado pequeno para 27B parametros en bf16, lo que sugiere pesos incompletos o un formato distinto al esperado.
- Riesgo de alucinacion: heredado del modelo base; sin evaluacion especifica en este checkpoint.
- Sesgos conocidos: los del modelo base Gemma 3 (sesgos de genero, culturales, etc.), no documentados aqui.
- Sin garantias de reproducibilidad: el proceso de "inoculation" no esta descrito, por lo que no se puede replicar ni auditar.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- Uso en produccion desaconsejado sin validacion previa contra el modelo original y sin revision de la licencia aplicable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-code-inoculation
- Modelo base Gemma 3 27B IT (Google): https://huggingface.co/google/gemma-3-27b-it
- Articulo citado en los tags (Lacoste et al., 2019, sobre emisiones de carbono): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental de ML: https://mlco2.github.io/impact
