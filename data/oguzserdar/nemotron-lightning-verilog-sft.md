# oguzserdar/nemotron-lightning-verilog-sft

## Resumen

Nemotron-lightning-verilog-sft es un ajuste fino supervisado (SFT) del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 de NVIDIA, desarrollado por el usuario oguzserdar como entrada en la competicion White Circle Halo (pista ft-nemotron). El modelo esta especializado en la generacion de modulos Verilog a partir de una especificacion en lenguaje natural, con el simulador Icarus Verilog como juez automatico de cada respuesta. Se trata de un fine-tuning LoRA fusionado en los pesos, no de un modelo entrenado desde cero.

La relevancia de este modelo es doble: por un lado, demuestra una receta de SFT sin destilacion de un modelo profesor (los datos de entrenamiento son las propias respuestas del modelo base que superaron las comprobaciones del simulador); por otro, cuantifica con rigor estadistico la mejora obtenida sobre el modelo base en tareas de Verilog. La arquitectura subyacente es Nemotron-H, un transformer hibrido que combina capas de atencion con capas Mamba y proyecciones de expertos (MoE), con 31.577.940.288 parametros totales segun los safetensors del repositorio.

El modelo esta pensado para servir con vLLM y modo de razonamiento activado, y su uso previsto es la generacion de RTL asistida por LLM en flujos de diseno de hardware. La model card advierte que solo se entreno y evaluo con tareas de Verilog generadas, y que la comprobacion de capacidades generales se hizo sobre el modelo base, no sobre este ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer hibrido: atencion + Mamba + expertos/MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa 32.768 tokens maximos de generacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en metadatos) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1d289a1950fa9d2b978c47cf903b9) |
| Tamano del repositorio | 63,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Nemotron-3.5-Lightning-30B-A3B, que segun la model card combina proyecciones de atencion, Mamba y expertos (el ajuste LoRA se aplico explicitamente sobre "attention, Mamba and expert projections"), lo que confirma un diseno hibrido con componentes de estado recurrente y mezcla de expertos. El entrenamiento consistio en una epoca de LoRA SFT con rango 64 y alpha 128, learning rate 1e-4 con decaimiento coseno, empaquetado de secuencias y paralelismo de expertos 2 sobre 2 GPUs H200, durante 158 pasos (checkpoint 158 de la ejecucion 20261205-193526-7ee1f3). El adaptador LoRA se fusiono posteriormente en los pesos.

Los datos de entrenamiento son las propias respuestas del modelo base a 600 preguntas de Verilog generadas a partir de 14 familias de circuitos, con 4 respuestas por pregunta y razonamiento activado. Se conservaron integras las 1.491 respuestas que superaron todas las comprobaciones del simulador Icarus Verilog, incluyendo el razonamiento. No se uso modelo profesor ni salidas de modelos cerrados. El dataset esta publicado como oguzserdar/nemotron-lightning-verilog-sft-data. La innovacion metodologica principal es el filtrado por simulador como senal de calidad en lugar de juicio humano o destilacion.

## Capacidades

- Generacion de modulos Verilog a partir de una especificacion en lenguaje natural, con verificacion funcional mediante simulador.
- Razonamiento con modo thinking activado (la evaluacion se hizo con thinking on, temperatura 1.0, top_p 0.95).
- Cobertura de 14 familias de circuitos en entrenamiento y 6 familias no vistas en las evaluaciones oficial y de desarrollo.
- Generacion de codigo RTL orientada a sintesis, con el simulador como criterio de correccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de RTL para bloques de logica combinacional y secuencial: el modelo escribe un modulo Verilog a partir de una especificacion textual y el resultado puede validarse con Icarus Verilog en el mismo pipeline, lo que encaja en flujos de diseno donde se parte de una descripcion funcional.
- Prototipado rapido de circuitos en FPGA: para familias de circuitos similares a las 14 del entrenamiento, el modelo puede producir un primer borrador sintetizable que el ingeniero revisa y ajusta, reduciendo el tiempo de arranque de un bloque.
- Generacion de bancos de pruebas y modulos auxiliares: aunque el entrenamiento se centra en modulos, el modelo puede emplearse para producir codigo de soporte alrededor de un diseno, siempre con validacion por simulador.
- Evaluacion comparativa de modelos de codigo RTL: el modelo sirve como referencia en experimentos que miden la tasa de exito en simulador frente al base Nemotron y otros LLM, gracias a la receta reproducible y al dataset publicado.
- Integracion en pipelines de CI de hardware: el modelo puede invocarse desde scripts de evaluacion (la propia model card incluye un comando de eval con vLLM) para generar y verificar candidatos de RTL de forma automatizada.
- Investigacion sobre SFT sin profesor: el modelo y su dataset son un caso de estudio de entrenamiento con datos autogenerados y filtrado por simulador, util para quienes disenan recetas de ajuste en dominios con verificador automatico.
- Asistencia en revision de codigo Verilog: con el contexto suficiente, el modelo puede senalar patrones problematicos, aunque la model card advierte de un habito persistente del base (declarar una salida en la lista de puertos y de nuevo como `reg` en el cuerpo).

## Benchmarks y rendimiento

Evaluacion con thinking on, temperatura 1.0, top_p 0.95, 32.768 tokens maximos y una respuesta por tarea. Las tareas oficial y de desarrollo corresponden a 6 familias de circuitos no vistas en entrenamiento.

| Conjunto | Semillas | Base | Este modelo |
|---|---|---|---|
| Oficial, 200 tareas (puntuado tras elegir el modelo) | 1234, 2234, 3234 | 85, 87, 86 (media 86,0) | 92, 90, 92 (media 91,3) |
| Desarrollo, 213 tareas (usado para elegir) | 1234, 2234, 3234 | 102, 105, 105 | 110, 115, 112 |

La mejora es pequena y la propia model card la cuantifica: en el conjunto oficial la diferencia por tarea es +0,027 con intervalo de confianza al 95% de [-0,0167, +0,0683], que no excluye el cero; combinada con el conjunto de desarrollo (el usado para seleccionar el modelo) la diferencia es +0,033 con IC95% [+0,0048, +0,0613]. La model card indica ademas que la variante enviada a la competicion es oguzserdar/nemotron-lightning-verilog-grpo, resultado de este SFT tras una ronda de GRPO offline, con puntuacion oficial 99,3 frente a 86,0 del base. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 63 GB solo para pesos, mas cache KV y estados Mamba; se recomienda al menos 2 GPUs de 80 GB.
- La model card documenta el servicio con vLLM 0.32.0 y `--tensor-parallel-size 2` sobre 2x H200, con `--mamba-ssm-cache-dtype float32` y `--reasoning-parser nemotron_v3`.
- GPU recomendadas: H200 o H100 en configuracion multi-GPU (2x80 GB) para BF16; A100 80 GB en paralelo si la memoria lo permite.
- En GPU de consumo: no disponible en la informacion proporcionada; el tamano de pesos en BF16 (63 GB) excede la VRAM de las RTX 4090 (24 GB) sin cuantizacion, y no se documentan pesos GGUF ni cuantizados.
- Opciones de despliegue: vLLM es la via documentada; llama.cpp, Ollama y TGI no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Verilog | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-lightning-verilog-sft | 31,58 B (hibrido MoE) | no disponible | 91,3 media oficial; 112 media dev | openmdw-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,58 B (hibrido MoE) | no disponible | 86,0 media oficial; ~104 media dev | openmdw-1.1 | Hugging Face |
| nemotron-lightning-verilog-grpo (variante GRPO) | 31,58 B (hibrido MoE) | no disponible | 99,3 oficial | openmdw-1.1 | Hugging Face |

No se dispone de datos de otros modelos especializados en Verilog en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con tareas de Verilog generadas; no hay evidencia de rendimiento en otros dominios.
- La comprobacion de capacidades generales se ejecuto sobre el modelo base, no sobre este ajuste.
- La mejora sobre el base en el conjunto oficial no es estadisticamente significativa por si sola (IC95% incluye el cero); solo al combinar con el conjunto de desarrollo, usado para elegir el modelo, se obtiene significacion.
- Persiste un habito del modelo base: declarar una salida en la lista de puertos y de nuevo como `reg` en el cuerpo del modulo.
- Riesgo de alucinacion en especificaciones ambiguas: la correccion depende de la validacion con simulador, no del texto generado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia openmdw-1.1: conviene revisar sus terminos antes de uso comercial; la model card la etiqueta como "other" en los metadatos.
- Para produccion se recomienda servir con vLLM y modo thinking activado, tal como se valido en la evaluacion; otros backends no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzserdar/nemotron-lightning-verilog-sft
- Variante GRPO enviada a la competicion: https://huggingface.co/oguzserdar/nemotron-lightning-verilog-grpo
- Dataset de SFT: https://huggingface.co/datasets/oguzserdar/nemotron-lightning-verilog-sft-data
- Memoria del experimento (intervalos, resultados por familia, ejecuciones y resultados negativos): https://huggingface.co/spaces/oguzserdar/halo-verilog-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
