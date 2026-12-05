# twiggytom/tiny-gambits-sft-5k-lr2e-4

## Resumen

tiny-gambits-sft-5k-lr2e-4 es un adaptador LoRA publicado por el usuario twiggytom sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Se trata de un ajuste fino supervisado (SFT) realizado con la libreria Unsloth y exportado en formato PEFT, orientado a generacion de texto. El nombre sugiere un entrenamiento sobre un conjunto de aproximadamente 5000 ejemplos con una tasa de aprendizaje de 2e-4, aunque el autor no documenta el dataset utilizado.

El modelo no aporta informacion sustantiva sobre su proposito, datos de entrenamiento ni evaluacion: la model card es la plantilla autogenerada por el Trainer de Hugging Face y contiene multiples apartados marcados como "More information needed". No se declaran resultados de benchmarks ni idiomas soportados, y el repositorio cuenta con solo 2 descargas en el momento de la consulta.

Por su naturaleza de adaptador LoRA sobre un modelo de 3B parametros, su relevancia practica es limitada y experimental: sirve como ejemplo de flujo de trabajo de ajuste fino con Unsloth/PEFT, pero no constituye un modelo de proposito general listo para produccion. Cualquier uso deberia partir del modelo base Qwen2.5-3B-Instruct y aplicar el adaptador, asumiendo que sus capacidades heredadas son las del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 3.090 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador (el base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion GGUF/AWQ/GPTQ por separado) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.090 millones de parametros con atencion por causalidad estandar, RoPE y capas SwiGLU. El adaptador modifica un subconjunto de matrices de peso del base mediante descomposicion de bajo rango; el repositorio ocupa 0,7 GB, coherente con un adaptador de rango moderado sobre un modelo de 3B.

El entrenamiento se realizo con Unsloth y PEFT 0.21.2, usando Transformers 5.17.0 y PyTorch 2.14.0+cu130. Hiperparametros declarados: learning rate 2e-4, batch size de entrenamiento 16 con acumulacion de gradiente 2 (batch efectivo 32), una sola epoca, scheduler coseno con warmup del 3 %, optimizador AdamW de 8 bits y precision mixta nativa (AMP). No se especifica el dataset, el numero de tokens, si hubo RLHF/DPO ni ninguna innovacion tecnica adicional. La model card indica explicitamente "unknown dataset".

## Capacidades

- Generacion de texto autoregresiva heredada del base Qwen2.5-3B-Instruct.
- Razonamiento y matematicas basicas a nivel de modelo de 3B (capacidad del base, no verificada tras el ajuste).
- Generacion de codigo (capacidad del base, no verificada tras el ajuste).
- Soporte de tool calling y function calling: el base Qwen2.5-Instruct lo soporta; el adaptador no documenta si lo preserva.
- Capacidades multilingues: el base cubre decenas de idiomas, pero el adaptador no declara idiomas.
- Capacidad especial: ninguna documentada (sin thinking mode, sin vision, sin audio).
- No hay evidencia de que el ajuste SFT haya anadido capacidades nuevas; el proposito del entrenamiento no esta declarado.

## Casos de uso

- Experimentacion con flujos de ajuste fino: sirve como referencia de como se exporta un adaptador LoRA entrenado con Unsloth y PEFT, util para reproducir el pipeline en otros datasets.
- Prototipado de asistentes conversacionales ligeros: cargando el base Qwen2.5-3B-Instruct y aplicando el adaptador, se puede desplegar un chatbot de bajo coste en una GPU consumer, aunque sin garantias de calidad especifica del ajuste.
- Evaluacion comparativa de adaptadores: util para medir el impacto de un SFT de 5k ejemplos y lr 2e-4 frente al base sin ajustar en tareas concretas.
- Generacion de texto en entornos con recursos limitados: el base de 3B cabe en GPUs de 8-12 GB en cuantizacion de 4 bits, lo que permite pruebas en portatiles con GPU.
- Base para ajustes posteriores: el adaptador puede combinarse o sustituirse por otros LoRA en experimentos de composicion de adaptadores.
- Docencia y formacion: ejemplo didactico de model card incompleta y de buenas practicas de documentacion que faltan (dataset, evaluacion, limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor contiene una entrada sin resultados (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa ~0,7 GB; el modelo base Qwen2.5-3B-Instruct requiere aproximadamente 6-7 GB en FP16 y 2-3 GB en cuantizacion de 4 bits, a lo que se suma el adaptador.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con throughput alto; RTX 4090 o RTX 3090 para FP16 en una sola tarjeta.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores, especialmente en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores PEFT; llama.cpp/Ollama requieren fusionar el adaptador con el base y convertir a GGUF; Unsloth para carga rapida en investigacion.
- Latencia y throughput: no disponibles para este adaptador; dependen del base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-gambits-sft-5k-lr2e-4 (este) | adaptador sobre 3B | no disponible | other | Hugging Face, 2 descargas |
| Qwen/Qwen2.5-3B-Instruct (base) | 3.090 M | 32.768 tokens | Apache 2.0 (Qwen) | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre Qwen2.5-3B | variable | depende del base | variable | Hugging Face, calidad no verificada |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: dataset, proposito, evaluacion e idiomas no estan documentados.
- Licencia "other": no se especifican terminos de uso comercial; hay que consultar la licencia del base Qwen2.5-3B-Instruct (Apache 2.0) y asumir que el adaptador puede tener restricciones adicionales no declaradas.
- Riesgo de alucinacion heredado del base, sin mitigaciones documentadas.
- Sesgos desconocidos: al no conocerse el dataset de SFT, no se pueden evaluar sesgos introducidos por el ajuste.
- Sin garantia de que el ajuste haya preservado tool calling, multilingueismo o capacidades de codigo del base.
- Un solo epoch con lr 2e-4 sobre 5k ejemplos puede provocar sobreajuste o degradacion de capacidades generales; no hay metricas de evaluacion que lo descarten.
- Repositorio con 2 descargas y 0 likes: sin validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion propia exhaustiva frente al base sin ajustar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twiggytom/tiny-gambits-sft-5k-lr2e-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
