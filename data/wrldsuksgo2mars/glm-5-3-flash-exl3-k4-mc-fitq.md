# wrldsuksgo2mars/GLM-5.3-Flash-EXL3-K4-MC-FITQ

## Resumen

GLM-5.3-Flash-EXL3-K4-MC-FITQ es una cuantizacion de 4 bits del modelo zai-org/GLM-5.3-Flash-BF16, publicada por el usuario wrldsuksgo2mars. Se trata de un checkpoint de 87.912.569.694 parametros totales (arquitectura mixture-of-experts) que almacena las matrices cuantizadas en el layout de tensores multi-core (MC) de ExLlamaV3, con codebooks FITQ. El peso indexado del repo alcanza los 190 GB, lo que refleja que el checkpoint conserva varias vistas del core (original, k8-compact y k6-compact) ademas del payload compartido de expertos enrutados.

La relevancia de esta publicacion es practica: ofrece una via para ejecutar un modelo MoE de gran tamano en 4 bits preservando el core de atencion y las matrices MTP en BF16, mientras los expertos enrutados se comprimen con FITQ. El autor documenta con detalle el proceso de calibracion (1.842.467 tokens en 1.426 prompts agenticos, 250 filas estandar y 120 ventanas de contexto largo), los Hessians en FP32/FP64 y la reconstruccion de filas enrutadas.

Es importante senalar que no se dispone de informacion sobre la model card del modelo base GLM-5.3-Flash-BF16, por lo que los datos de arquitectura, contexto, entrenamiento e idiomas del modelo original no estan disponibles en esta ficha. La licencia declarada es MIT, heredada del checkpoint de Z.AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con atencion MLA absorbida, KDA recurrente, DSA indexer e hyper-connections; cuantizacion EXL3 MC con codebooks FITQ |
| Parametros totales | 87.912.569.694 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (EXL3 K4 en expertos enrutados, K6 y K8 en el core); MTP input projection en BF16 |
| Idiomas soportados | no disponible (la calibracion incluye texto multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors con layout de tensores multi-core de cuteafd; requiere motor con decodificacion FITQ (`exl3-codebook-fitq`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento desde cero. El modelo base es un transformer MoE con atencion MLA absorbida, tensores recurrentes KDA, un indexer DSA y hyper-connections. La cuantizacion emplea el layout multi-core de ExLlamaV3: cada vista comparte el payload comun (expertos enrutados K4, router, embeddings, vision tower, KDA, DSA, hyper-connections y proyeccion KV MLA absorbida), mientras que el core seleccionable incluye matrices de atencion, MLPs densos y compartidos, cabeza de vocabulario y el resto del core MTP. El MTP input projection (`eh_proj`) permanece en BF16 en todas las vistas.

El proceso de calibracion uso el panel `agentic-quant-panel-v3` con 1.426 prompts agenticos (1.097.737 tokens), 250 filas estandar (512.000 tokens) y 120 ventanas de contexto largo (232.730 tokens), sumando 1.842.467 tokens. Se empleo el encoder GPTQModel con beam FITQ de 1024, sigma_reg 0.025 y Hessians calculados en FP32/FP64 con congruencia de Hadamard verificada. Los expertos compartidos K4 suman 37.152 proyecciones con `fitq_t4`; el core K6 usa `fitq_t6` y el K8 usa `fitq_plain8` (323 modulos cada uno). La reconstruccion de filas enrutadas permitio recuperar rutas por debajo de 1.024 candidatos; en esta ejecucion 3 proyecciones de expertos usaron filas candidatas y ninguna requirio observaciones identidad.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de proposito general; el checkpoint conserva las capacidades del original.
- Codigo y matematicas: la calibracion incluye codigo fuente real y matematicas resueltas, lo que sugiere soporte para estas tareas.
- Function calling y esquemas de herramientas: la calibracion incorpora esquemas de llamada a funciones y prompts agenticos.
- Razonamiento agentico multi-paso: el panel de calibracion esta disenado para escenarios agenticos con maximo esfuerzo de razonamiento.
- Contexto largo: se calibraron ventanas de contexto largo, aunque la longitud exacta de contexto no esta disponible.
- Multilingue: la calibracion incluye texto multilingue, pero la lista de idiomas no esta disponible.
- Vision: el payload compartido incluye una vision tower, lo que indica capacidades multimodales en el modelo base.
- Modo thinking: la plantilla de chat GLM se renderizo con maximo esfuerzo de razonamiento; las etiquetas think estan presentes en el modelo base.

## Casos de uso

- Despliegue de un MoE de gran tamano en infraestructura limitada: la cuantizacion 4 bits reduce el payload indexado a 154-164 GiB segun la vista, permitiendo servir el modelo en nodos con menos VRAM que la version BF16.
- Agentes autonomos con tool calling: el modelo fue calibrado con esquemas de function calling y prompts agenticos, por lo que es adecuado para pipelines que requieren llamadas a herramientas y razonamiento multi-paso.
- Generacion de codigo en produccion: la calibracion con codigo fuente real sugiere buen comportamiento en tareas de programacion; puede integrarse en pipelines de CI/CD para revision y generacion de parches.
- Razonamiento matematico asistido: util para resolver problemas paso a paso en entornos educativos o de investigacion, aprovechando el modo de maximo esfuerzo de razonamiento.
- Procesamiento de documentos largos: las ventanas de contexto largo calibradas permiten tareas de resumen y extraccion sobre documentos extensos, siempre que el motor soporte la longitud de contexto original.
- Investigacion en cuantizacion: el checkpoint es un caso de estudio reproducible para evaluar tecnicas FITQ y layouts multi-core en modelos MoE, con metricas por modulo en `per-module-errors.csv`.
- Atencion al cliente multimodal: la presencia de vision tower permite escenarios con imagenes, aunque la capacidad exacta no esta documentada en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el payload indexado ocupa 163,75 GiB en la vista `original`, 156,37 GiB en `k8-compact` y 154,52 GiB en `k6-compact`; se necesita VRAM adicional para activaciones y KV cache.
- GPU recomendadas: para la vista completa se requieren multiples GPU de datacenter (A100 80 GB, H100 80 GB) o configuraciones con memoria unificada; no cabe en una unica GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPU de 48 GB; se necesitan al menos 2-3 GPU de 80 GB o soluciones con offload.
- Opciones de despliegue: requiere un motor con decodificacion FITQ y soporte del layout multi-core de cuteafd (`exl3-codebook-fitq`); no es compatible con llama.cpp, Ollama o vLLM estandar sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-K4-MC-FITQ | 87,9 B (MoE) | no disponible | 4 bits EXL3/FITQ | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash-BF16 (base) | no disponible | no disponible | BF16 | MIT | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce perdida de precision respecto al modelo BF16; el autor documenta errores por modulo en `per-module-errors.csv`, que conviene revisar antes de produccion.
- Requiere un motor especifico con decodificacion FITQ y layout multi-core; no funciona en runtimes estandar como llama.cpp u Ollama.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su calidad.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La lista de idiomas soportados no esta disponible; el rendimiento fuera de los idiomas de calibracion es incierto.
- La licencia MIT se hereda del checkpoint de Z.AI, pero conviene verificar los terminos del modelo base para uso comercial.
- El proceso de calibracion no registro semilla de busqueda, lo que limita la reproducibilidad exacta de la cuantizacion.
- El modelo base GLM-5.3-Flash-BF16 no tiene ficha detallada en la informacion disponible, por lo que las capacidades reales del original no estan verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/GLM-5.3-Flash-EXL3-K4-MC-FITQ
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Encoder GPTQModel: https://github.com/tpurtell/GPTQModel
