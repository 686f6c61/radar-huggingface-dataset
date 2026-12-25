# vroomfondel/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-ModelOpt

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-ModelOpt es un checkpoint derivado del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, cuantizado a NVFP4 (W4A4) mediante NVIDIA TensorRT Model Optimizer (ModelOpt) 0.49.0. Lo publica el usuario vroomfondel y no procede de un proceso oficial de NVIDIA, aunque reutiliza la misma política de exclusiones de modulos que el export NVFP4 oficial de NVIDIA-Nemotron-3-Nano-30B-A3B.

El modelo conserva la arquitectura hibrida NemotronHForCausalLM de 52 capas: 23 Mamba-2, 23 capas MoE (128 expertos enrutados, 6 activos y 1 compartido) y 6 capas de atencion completa. El peso fuente en BF16 ocupa 63,2 GB, mientras que el repositorio cuantizado ocupa 19,3 GB, lo que reduce unas 3,3 veces el espacio de almacenamiento y facilita el despliegue en GPUs con memoria limitada.

Es relevante ahora porque el modelo base esta post-entrenado para razonamiento, programacion agentica y uso de herramientas, y esta version NVFP4 ofrece una via de servir ese perfil en hardware Blackwell con FP4 nativo y cache KV en FP8. La cuantizacion se calibro con texto (pg19 y cnn_dailymail), no con datos de codigo o agentes, lo que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (hibrida: 23 capas Mamba-2, 23 capas MoE, 6 capas de atencion completa; 52 capas en total) |
| Parametros totales | No disponible (el identificador 30B-A3B sugiere 30B totales, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (el identificador sugiere 3B activos, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE y proyecciones de entrada/salida de 17 de las 23 capas Mamba); cache KV en FP8; modulos restantes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Other (OpenMDW-1.1, https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es hibrida y combina capas Mamba-2 con capas de mezcla de expertos y atencion completa. El checkpoint cuantizado aplica NVFP4 (4 bits en pesos y activaciones) a todos los expertos MoE y a las proyecciones de entrada y salida de 17 de las 23 capas Mamba. Se mantienen en BF16 las seis capas de atencion, las proyecciones Mamba inmediatamente anteriores a cada capa de atencion, todas las convoluciones conv1d y parametros de estado Mamba (A_log, D, dt_bias), los embeddings, lm_head y el router MoE. Esta politica de exclusiones coincide con la del export NVFP4 oficial de nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4, que comparte base con este modelo.

El proceso de cuantizacion lo ejecuta NVIDIA ModelOpt 0.49.0 mediante el driver de un solo nodo kikube, con 512 muestras de calibracion de pg19 y cnn_dailymail, y fecha de generacion 2026-12-25T17:17:34Z. El autor advierte de que la calibracion se hizo sobre texto general, mientras que el modelo base esta post-entrenado para programacion agentica y uso de herramientas, por lo que la distribucion de calibracion difiere de la carga de trabajo prevista. Ademas, no se ejecuto una generacion de comparacion antes/despues (SKIP_GENERATE=1) y la prueba seca tiny_ref se omitio deliberadamente: solo verifica que la cadena de cuantizacion funciona y no sirve como control de calidad.

## Capacidades

- Generacion de texto en modo conversacional, segun la etiqueta conversational.
- Razonamiento y programacion agentica, segun las etiquetas reasoning y agentic-coding.
- Uso de herramientas y llamadas a funciones (tool-use), orientado a flujos de agente.
- Ejecucion multi-paso propia de tareas agenticas, en linea con el post-entrenamiento del modelo base.
- Mezcla de expertos con 128 expertos enrutados, 6 activos y 1 compartido por capa, lo que reduce el coste de computo por token.
- Arquitectura hibrida Mamba-2 y atencion completa, con capas de atencion solo en 6 de las 52 capas.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo de pensamiento explicito o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en linea de comandos: el modelo base esta post-entrenado para programacion agentica y el checkpoint NVFP4 reduce la memoria a 19,3 GB, lo que permite servir un modelo de 30B totales en GPUs Blackwell de gama alta y con menos VRAM que la version BF16 de 63,2 GB.
- Agentes que invocan herramientas: las etiquetas tool-use y agentic-coding indican soporte de function calling; el despliegue en vLLM o TensorRT-LLM con FP4 nativo reduce la latencia en bucles de varios pasos.
- Generacion de codigo en pipelines de revision: sirviendo el modelo detras de una API, se puede usar en tareas de propuestas de parche y explicacion de codigo con contexto conversacional; conviene validar la calidad frente al modelo base, porque la calibracion no uso datos de codigo.
- Chat conversacional de proposito general: la etiqueta conversational y la arquitectura MoE con 3B activos aproximados permiten atender peticiones conversacionales con menor coste por token que un modelo denso equivalente.
- Evaluacion comparativa de cuantizacion: este checkpoint sirve como referencia para medir la degradacion de NVFP4 W4A4 frente al modelo base en tareas de razonamiento y uso de herramientas, ejecutando evaluaciones propias.
- Inferencia en infraestructura con cache KV en FP8: la combinacion FP4 para pesos y activaciones con KV en FP8 reduce la huella de memoria en escenarios de contextos largos, siempre que el framework de despliegue lo soporte.
- Educacion e investigacion sobre arquitecturas hibridas: permite experimentar con un modelo que mezcla SSM (Mamba-2), atencion completa y MoE sin necesidad de un clúster de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card del modelo base (nvidia/Nemotron-Labs-Cascade-3-30B-A3B) para resultados de referencia y no incluye medicion alguna de calidad posterior a la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 19,3 GB, por lo que los pesos en NVFP4 caben en GPUs con 24 GB o mas, dejando margen para la cache KV en FP8 y activaciones; con contextos largos la VRAM crecera en funcion de la longitud, dato no disponible.
- GPUs recomendadas: NVIDIA Blackwell (serie B200, B100, RTX 50) por el soporte nativo de NVFP4; el modelo usa cache KV en FP8 y kernels de FP4, por lo que Ada (RTX 4090, L40S) o Hopper (H100, A100) requieren soporte de software especifico y pueden no ejecutar NVFP4 de forma nativa.
- Cabe en GPU de consumo: si, en teoria, en tarjetas con 24 GB o mas del ecosistema Blackwell; en RTX 4090 (Ada) no hay soporte nativo de FP4 y habria que recurrir a emulacion o a una recuantizacion, con impacto en latencia.
- Opciones de despliegue: transformers y frameworks que soporten NVFP4 (TensorRT-LLM, vLLM con kernels compatibles); llama.cpp, Ollama y TGI no estan confirmados para este checkpoint NVFP4 en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vroomfondel/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-ModelOpt | No verificado (nombre 30B-A3B) | No disponible | NVFP4 W4A4, KV FP8 | OpenMDW-1.1 | Hugging Face, 0 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | No verificado (nombre 30B-A3B) | No disponible | BF16 (63,2 GB) | OpenMDW-1.1 | Hugging Face, oficial de NVIDIA |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 | No verificado (nombre 30B-A3B) | No disponible | NVFP4 W4A4 | No disponible | Hugging Face, oficial de NVIDIA |
| NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | No verificado (nombre 30B-A3B) | No disponible | BF16 | OpenMDW-1.1 segun la model card | Referencia de la model card |

La diferencia principal entre la version de vroomfondel y el export NVFP4 oficial de NVIDIA-Nemotron-3-Nano-30B-A3B reside en el autor y en la calibracion: ambas comparten la politica de exclusiones de modulos, pero esta version es una derivada de terceros sin evaluacion de calidad publicada.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion no medido: no se ejecuto generacion antes/despues y la prueba seca se omitio, por lo que no hay evidencia de que la calidad se mantenga en tareas de codigo o agentes.
- Calibracion desalineada con el caso de uso: se usaron 512 muestras de pg19 y cnn_dailymail, texto general, mientras el modelo base se post-entreno para programacion agentica y uso de herramientas; la precision en codigo puede ser inferior a la del base.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo base no proporciona datos especificos de tasas, aunque el cambio de precision puede agravarlo.
- Limitacion de idioma: no se declara lista de idiomas; no disponible.
- Longitud de contexto: no disponible.
- Licencia: OpenMDW-1.1, fuente other; conviene revisar los terminos antes de uso comercial, ya que la ficha no detalla restricciones.
- Repositorio de terceros con 0 descargas y 0 likes, creado el mismo dia de publicacion: no es un checkpoint oficial de NVIDIA y no tiene aval comunitario.
- Compatibilidad de kernels: el formato NVFP4 con cache KV en FP8 exige versiones recientes de TensorRT-LLM o vLLM; un soporte incompleto producira errores o caidas a rutas mas lentas.
- Advertencia del propio autor: la prueba seca tiny_ref solo confirma que la cadena de cuantizacion funciona y no sirve como control de calidad; es necesario un smoke-serve real antes de llevar el modelo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vroomfondel/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-ModelOpt
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Export NVFP4 oficial de referencia mencionado: nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 (en Hugging Face, URL no incluida en la informacion proporcionada)
- Modelo base de la cadena de post-entrenamiento: NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (URL no incluida en la informacion proporcionada)
