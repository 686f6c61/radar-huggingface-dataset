# sameerkharel/CharCore-2B-GSPO

## Resumen

CharCore-2B-GSPO es un adaptador LoRA (PEFT) publicado por el usuario `sameerkharel` sobre el modelo base `unsloth/Qwen3.5-2B`. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que su uso requiere cargar el modelo base y aplicar el adaptador mediante la libreria PEFT. Segun las etiquetas del repositorio, el ajuste se ha realizado con tecnicas SFT y GSPO usando las librerias TRL y Unsloth.

El modelo se orienta a generacion de texto conversacional (`pipeline_tag: text-generation`, tarea `conversational`). Los metadatos indican una arquitectura subyacente de tipo transformer con aproximadamente 2.000 millones de parametros, heredada del modelo base Qwen3.5-2B. La informacion publicada es muy escasa: la model card conserva la plantilla por defecto sin rellenar, y no constan datos de entrenamiento, evaluacion ni licencia.

Su relevancia actual es limitada pero practica: sirve como ejemplo reproducible de ajuste ligero con LoRA sobre una familia de modelos pequenos, adecuados para despliegue en GPU de consumo. Para evaluarlo en serio seria necesario consultar el repositorio del modelo base y ponerse en contacto con el autor, ya que el adaptador por si solo no documenta su proposito ni sus resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base `unsloth/Qwen3.5-2B`); adaptador LoRA/PEFT |
| Parametros totales | Aproximadamente 2.000 millones (modelo base); tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo base se distribuye por separado en formato safetensors/GGUF segun el repositorio de Qwen3.5-2B |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo (PEFT 0.22.0) sobre el modelo base `unsloth/Qwen3.5-2B`, un transformer de aproximadamente 2.000 millones de parametros. Las etiquetas `lora`, `sft` y `trl` indican un ajuste supervisado con la libreria TRL; la etiqueta `GSPO` del nombre del repositorio sugiere el uso de Group Sequence Policy Optimization como metodo de optimizacion por politica, aunque el autor no documenta la configuracion concreta. Tambien aparece la etiqueta `unsloth`, lo que apunta a que el entrenamiento se realizo con esa libreria de optimizacion de fines de ajuste.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si hubo etapas adicionales de RLHF o DPO. La model card no incluye detalles de hiperparametros ni entorno de computo. La unica referencia documental es `arxiv:1910.09700`, que corresponde al articulo de Lacoste et al. sobre el calculador de impacto ambiental de machine learning, citado en la seccion de impacto ambiental de la plantilla y no al entrenamiento del modelo. No se documenta ninguna innovacion tecnica propia mas alla del ajuste LoRA.

## Capacidades

- Generacion de texto conversacional, segun el `pipeline_tag` y la etiqueta `conversational`.
- Hereda las capacidades del modelo base Qwen3.5-2B, que no se detallan en este repositorio.
- No consta soporte verificado de tool calling o function calling.
- No consta soporte verificado de agentes ni de razonamiento multi-paso.
- No consta comportamiento multilingue documentado; los idiomas figuran como no disponibles.
- No consta modo de razonamiento, vision ni audio.
- No hay informacion sobre capacidades de codigo o matematicas.

## Casos de uso

- Prototipado de asistentes conversacionales: el adaptador puede cargarse sobre un modelo base de 2.000 millones de parametros para experimentar con ajustes de estilo o dominio en entornos de desarrollo con GPU de consumo, siempre que el proposito concreto del ajuste se documente por parte del autor.
- Investigacion academica sobre SFT y GSPO: el repositorio sirve como ejemplo de configuracion minima con TRL, Unsloth y PEFT para comparar metodos de optimizacion por politica en modelos pequenos.
- Pruebas de infraestructura de servicio: permite validar pipelines de despliegue con adaptadores LoRA (carga base + adaptador, intercambio en caliente) en soluciones como vLLM o TGI con soporte PEFT.
- Generacion de texto en entornos con restricciones de VRAM: al combinar el modelo base de 2.000 millones con un adaptador de 0,1 GB, es viable en tarjetas de 8-16 GB en cuantizacion de 16 bits o inferior.
- Desarrollo de sistemas conversacionales internos: utilizable como linha base para conversaciones de proposito general una vez revisada la calidad del ajuste mediante evaluacion propia.
- Obtener fragmentos de texto formateados: como todo modelo de generacion, puede emplearse para tareas de resumido o parafraseado de frases cortas, aunque sin garantia documentada de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base de 2.000 millones de parametros: aproximadamente 4-5 GB en FP16/BF16 (2 GB de pesos mas sobrecarga de contexto y KV cache); el adaptador anade 0,1 GB.
- En cuantizacion de 8 bits el consumo baja a un rango aproximado de 2,5-3,5 GB, y en 4 bits a 1,5-2,5 GB, dependiendo del contexto y de la libreria de cuantizacion del modelo base.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4 y superiores. Cabe en la mayoria de GPU de consumo modernas con 8 GB o mas.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores PEFT; llama.cpp o Ollama requieren fusionar o convertir el adaptador sobre el modelo base; transformers con PEFT para uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sameerkharel/CharCore-2B-GSPO` | ~2.000 M (base) + adaptador 0,1 GB | No disponible | No disponible | Hugging Face (adaptador PEFT) |
| `unsloth/Qwen3.5-2B` (modelo base) | ~2.000 M | No disponible en este informe | No disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.200 M | 128.000 tokens | Licencia comunitaria Llama 3.2 | Hugging Face |

La comparativa con los modelos de Qwen y Meta se ofrece como referencia generica de la categoria de 1-2 mil millones de parametros; no se dispone de datos de rendimiento del adaptador CharCore que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no esta rellenada: no hay informacion sobre datos de entrenamiento, evaluacion ni proposito previsto.
- No consta licencia, lo que impide determinar si se permite el uso comercial del adaptador.
- El adaptador no funciona de forma autonoma; requiere descargar y ejecutar el modelo base `unsloth/Qwen3.5-2B`, sujeto a su propia licencia.
- Riesgo de alucinacion no evaluado; al tratarse de un modelo de 2.000 millones de parametros, se espera mayor propension a errores facticos que en modelos de mayor escala.
- Sin evaluacion de sesgos ni de calidad multilingue.
- No hay datos sobre longitud de contexto, por lo que no se recomienda su uso en tareas que exijan ventanas largas sin verificar previamente el modelo base.
- El repositorio no documenta hiperparametros de entrenamiento, lo que dificulta la reproducibilidad.
- Repositorio sin descargas ni likes registrados en el momento de la consulta y con fecha de creacion muy reciente; no existe evidencia publica de su calidad o estabilidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sameerkharel/CharCore-2B-GSPO
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Articulo citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto ambiental de ML: https://mlco2.github.io/impact#compute
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
