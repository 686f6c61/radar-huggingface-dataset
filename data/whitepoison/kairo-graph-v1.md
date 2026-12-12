# WhitePoison/kairo-graph-v1

## Resumen

kairo-graph-v1 es un adaptador PEFT (LoRA) publicado por el usuario WhitePoison sobre el modelo base togethercomputer/Qwen3.5-9B. Se distribuye como un repositorio de 0,3 GB en formato safetensors, lo que es coherente con un adaptador de bajo rango y no con un modelo completo. La model card es una plantilla generica de Hugging Face sin rellenar: no documenta el objetivo del ajuste fino, los datos de entrenamiento ni los resultados obtenidos.

El nombre "kairo-graph" sugiere un enfasis en datos estructurados en forma de grafo, pero esta interpretacion no esta confirmada por ninguna fuente. El autor no ha publicado informacion sobre el proceso de entrenamiento, hiperparametros, dataset ni evaluacion, por lo que cualquier uso en produccion requiere una validacion propia por parte del integrador.

El modelo es relevante unicamente como artefacto experimental: no tiene descargas ni likes en el momento de la ficha, no declara licencia y no aporta documentacion tecnica. Para evaluar capacidades reales hay que remitirse al modelo base Qwen3.5-9B y asumir que el adaptador modula su comportamiento de forma no documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen3.5-9B |
| Parametros totales | no disponible (adaptador de 0,3 GB; el modelo base tiene 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft 0.15.1 |
| Modelo base | togethercomputer/Qwen3.5-9B |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador de ajuste fino eficiente (PEFT/LoRA) que se aplica sobre el transformer Qwen3.5-9B de Together Computer. La arquitectura subyacente es la del modelo base; el adaptador introduce matrices de bajo rango en las capas que el autor haya seleccionado, pero la model card no especifica ni el rango, ni los modulos objetivo, ni el alpha, ni el dropout.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el regimen de precision (fp16, bf16, fp8) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias: el unico dato verificable es la version de PEFT utilizada (0.15.1) y la referencia generica al calculo de emisiones de Lacoste et al. (2019), que aparece en la plantilla sin datos rellenados.

## Capacidades

- Generacion de texto y razonamiento: heredados del modelo base Qwen3.5-9B, sin validacion especifica del adaptador.
- Codigo y matematicas: presumiblemente conservados del modelo base, no documentados para este adaptador.
- Tool calling y function calling: no documentado; depende de si el ajuste fino preservo o altero estas capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas del adaptador no se declaran.
- Capacidades especiales (thinking mode, vision, audio): no documentadas.
- Enfoque en grafos: inferido unicamente del nombre del repositorio, sin confirmacion tecnica.

## Casos de uso

- Prototipado de ajustes LoRA sobre Qwen3.5-9B: sirve como ejemplo de estructura de repositorio PEFT para equipos que quieran replicar el formato de publicacion de adaptadores.
- Experimentacion academica con datos en grafo: si el adaptador fue entrenado con ese tipo de datos, podria emplearse como punto de partida para tareas de extraccion de entidades y relaciones, previa validacion empirica.
- Investigacion de robustez de adaptadores no documentados: util para estudiar como se comporta un LoRA sin model card frente al modelo base en tareas controladas.
- Base para un posterior ajuste supervisado: el adaptador puede cargarse con PEFT y combinarse con un dataset propio para continuar el entrenamiento en un dominio especifico.
- Evaluacion comparativa base vs. adaptador: permite medir la deriva de comportamiento introducida por un ajuste no documentado en benchmarks estandar (MMLU, GSM8K, HumanEval).
- Docencia sobre ecosistema PEFT: como caso de estudio de lo que no debe faltar en una model card (licencia, datos, evaluacion) antes de publicar un adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: inferior a 1 GB en precision completa (repositorio de 0,3 GB).
- VRAM para el modelo base Qwen3.5-9B: aproximadamente 18 GB en bf16/fp16, unos 9-10 GB en cuantizacion de 4 bits y unos 6-7 GB en 3 bits, segun el esquema de cuantizacion empleado.
- GPU recomendadas: A100 40 GB o H100 para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 a bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantizacion de 4 bits.
- Despliegue: vLLM o TGI para el modelo base fusionado con el adaptador; llama.cpp u Ollama requieren convertir el modelo fusionado a GGUF, ya que el adaptador PEFT no se carga directamente en esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Documentacion |
|---|---|---|---|---|---|
| kairo-graph-v1 | adaptador sobre 9B | no disponible | no disponible | safetensors (PEFT) | plantilla sin rellenar |
| Qwen3.5-9B (base) | 9B | no disponible en esta ficha | la del modelo base | safetensors | model card oficial del autor original |
| Adaptadores LoRA tipicos en HF | variable (0,1-1 GB) | heredado del base | variable | safetensors (PEFT) | variable; los publicados suelen incluir dataset y evaluacion |

La comparativa con alternativas concretas no es posible con la informacion disponible: no se conocen adaptadores publicos comparables sobre el mismo modelo base ni se dispone de metricas del adaptador.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos, objetivo, hiperparametros ni evaluacion, lo que impide auditar el ajuste.
- Licencia no declarada: no puede asumirse uso comercial; hay que verificar la licencia del modelo base y la del adaptador por separado.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks, no se puede descartar que el ajuste incremente la tasa de errores factuales respecto al base.
- Sesgos desconocidos: al no documentarse el dataset, no es posible identificar sesgos introducidos por el ajuste.
- Idiomas no declarados: no se garantiza el soporte multilingue que ofrece el modelo base.
- Riesgo de sobreajuste: un adaptador de 0,3 GB sin evaluacion publicada puede estar sobreajustado a un dominio muy estrecho.
- Reproducibilidad limitada: sin datos de entrenamiento ni semillas, el resultado no es reproducible.
- Sin descargas ni validacion de la comunidad: cero descargas y cero likes en el momento de la ficha, lo que reduce la confianza en su calidad.
- En produccion: requiere fusionar el adaptador con el base, evaluar en el dominio objetivo y establecer un plan de contingencia frente a regresiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WhitePoison/kairo-graph-v1
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-9B
- Libreria PEFT: https://github.com/huggingface/peft
- Referencia de emisiones citada en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact
