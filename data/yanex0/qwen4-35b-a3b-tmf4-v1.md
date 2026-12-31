# yanex0/Qwen4-35B-A3B-TMF4-v1

## Resumen

Qwen4-35B-A3B-TMF4-v1 es una derivada experimental del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario yanex0 en Hugging Face el 30 de diciembre de 2026. Se trata de una cuantizacion personalizada en 4 bits en el formato TMF4, un formato de cuantizacion no estandar del que la model card no ofrece especificacion tecnica. El modelo conserva la licencia Apache 2.0 del modelo base.

El modelo base, Qwen4-35B-A3B, es un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun la nomenclatura del identificador. La derivada mantiene esa arquitectura y reduce el peso del repositorio a 33,3 GB, lo que sugiere pesos en precision de 4 bits.

Su relevancia es limitada: se trata de una publicacion experimental con 15 descargas y 1 like en el momento de la consulta, sin model card tecnica detallada, sin resultados de benchmarks y con un formato de cuantizacion propietario o no documentado. Es util unicamente para quienes quieran evaluar el formato TMF4 o experimentar con una version reducida del modelo base en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun el identificador del modelo base (qwen4_moe) |
| Parametros totales | 35.000 millones (segun nomenclatura 35B del modelo base) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato TMF4 (cuantizacion personalizada); no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag del repositorio); cuantizacion TMF4 |

## Arquitectura y entrenamiento

La arquitectura heredada del modelo base es de tipo mixture of experts, con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card de esta derivada no aporta detalles adicionales sobre numero de expertos, capas, dimensiones ni mecanismos de atencion.

No hay informacion sobre el proceso de entrenamiento del modelo base ni sobre el procedimiento de cuantizacion empleado para generar la version TMF4. No se mencionan datos de entrenamiento, tokens procesados, tecnicas de RLHF o DPO, ni innovaciones tecnicas especificas. El unico dato tecnico concreto es que se trata de una cuantizacion en 4 bits de tipo experimental, con un repositorio de 33,3 GB que corresponde aproximadamente a 4 bits por parametro para los 35.000 millones de parametros totales.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base, no verificada en la model card de esta derivada.
- Razonamiento y matematicas: no documentado en la informacion disponible.
- Generacion de codigo: no documentado en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentado; el campo de idiomas aparece vacio en los metadatos.
- Capacidades especiales (modo pensamiento, vision, audio): no documentado en la informacion disponible.

## Casos de uso

- Evaluacion de formatos de cuantizacion: el caso de uso principal es comparar la calidad de la cuantizacion TMF4 frente a otros esquemas de 4 bits (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base para decidir que formato usar en produccion.
- Experimentacion en VRAM limitada: con 33,3 GB de pesos y solo 3.000 millones de parametros activos, el modelo puede ejecutarse en GPU de 24 GB o 48 GB para probar el comportamiento de un MoE de 35B en hardware consumer de gama alta.
- Investigacion academica sobre cuantizacion personalizada: el repositorio sirve como objeto de estudio para analizar el impacto de formatos no estandar en la perplejidad y en tareas de generacion de codigo.
- Prototipado rapido de aplicaciones de chat: al derivar de un modelo instructivo o base de Qwen, puede usarse para pruebas de concepto de asistentes conversacionales antes de desplegar el modelo completo en produccion.
- Fine-tuning sobre la version cuantizada: util para experimentos de ajuste eficiente en entornos con presupuesto reducido de memoria, siempre que el formato TMF4 sea soportado por el framework de entrenamiento.
- Benchmarking interno de infraestructura: sirve para medir throughput y latencia de un MoE de 35B con activacion de 3B en distintos servidores de inferencia (vLLM, SGLang) y validar configuraciones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33,3 GB solo para los pesos en cuantizacion de 4 bits; con overhead de KV cache y activaciones, entre 36 y 44 GB para contextos moderados.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para ejecucion holgada con contexto extendido; dos RTX 4090 de 24 GB en paralelo como alternativa consumer.
- Cabe en consumer GPU: si, en configuraciones multi-GPU; en una unica RTX 4090 de 24 GB no caben los 33,3 GB de pesos, salvo con offloading parcial a RAM del sistema.
- Opciones de despliegue: no disponible de forma verificada; al tratarse de un formato TMF4 no estandar, el soporte en vLLM, llama.cpp, Ollama o TGI depende de que exista un kernel o plugin especifico, dato no documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato de pesos | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TMF4-v1 | 35B / 3B | no disponible | Apache 2.0 | safetensors (TMF4 4 bits) | Repositorio experimental, 15 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Apache 2.0 | safetensors en precision original | Repositorio oficial de Qwen |
| Otras cuantizaciones de 4 bits del mismo base (GPTQ, AWQ, GGUF) | 35B / 3B | no disponible | Apache 2.0 | GPTQ, AWQ, GGUF | Comunidad, ampliamente soportadas por herramientas |

El modelo base y sus cuantizaciones estandar son la referencia directa; esta derivada se diferencia unicamente por el formato TMF4, no documentado, y por su caracter experimental.

## Limitaciones y advertencias

- La model card no documenta el formato TMF4: no se especifica el algoritmo de cuantizacion, los kernels de inferencia necesarios ni la perdida de calidad esperada frente al modelo base.
- Al no haber benchmarks publicados, no es posible cuantificar la degradacion de calidad que introduce la cuantizacion de 4 bits.
- Los idiomas soportados no estan declarados en los metadatos; no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- El modelo es experimental y tiene un uso muy bajo (15 descargas, 1 like); no hay evidencia de estabilidad en produccion ni soporte del autor a largo plazo.
- Riesgo de alucinacion y sesgos: no documentado; estos riesgos se heredan del modelo base y pueden amplificarse por la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero cualquier dependencia de kernels TMF4 de terceros puede incorporar licencias distintas; conviene verificar el cumplimiento en produccion.
- La ausencia de datos de contexto, herramientas y pipeline impide determinar si el modelo es suitable para tareas de agentes o tool calling sin evaluacion previa.
- El repositorio ocupa 33,3 GB; la descarga y el despliegue requieren infraestructura de al menos 48 GB de memoria combinada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yanex0/Qwen4-35B-A3B-TMF4-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
