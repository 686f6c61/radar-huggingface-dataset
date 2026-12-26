# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicado por Xylolabs con fecha 23 de diciembre de 2026. El modelo original es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA, orientado a razonamiento general con una huella de memoria reducida, y listo para uso comercial o no comercial. La cuantizacion esta pensada para ejecucion en Apple Silicon mediante la libreria `mlx-lm`.

La particularidad de Dory2.0 es su arquitectura de bucle: un bloque compartido de 24 capas se aplica entre una y cuatro veces por token durante la inferencia, de modo que un unico checkpoint permite intercambiar velocidad por exactitud cambiando el numero de iteraciones (`n_recurrent_loops`). Combina una arquitectura hibrida Gated DeltaProduct (GDP) con atencion, y soporta ventanas de contexto de hasta 256K tokens. Los pesos estan bajo licencia OpenMDW-1.1, mientras que el codigo de modelado incluido (`dory2.py`) se distribuye bajo Apache-2.0.

La relevancia practica de esta ficha es doble: por una parte, ofrece una via de ejecucion de bajo coste en Mac para un modelo pensado para razonamiento; por otra, advertencia importante para el lector, segun la model card `mlx-lm` no tiene soporte nativo de este modelo, por lo que es necesario cargarlo con `--trust-remote-code` y el archivo de modelado incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid Gated DeltaProduct (GDP) language model; bloque compartido de 24 capas aplicado de 1 a 4 veces por token |
| Parametros totales | 4B (modelo base BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 8-bit MLX (esta ficha); en el mismo espacio de publicación hay versiones 6-bit y 4-bit |
| Idiomas soportados | Ingles (segun la model card; el set de evaluacion incluye texto coreano y codigo como datos de calibracion, lo que no implica soporte oficial) |
| Licencia | OpenMDW-1.1 para los pesos; Apache-2.0 para `dory2.py` |
| Formato de pesos | MLX (safetensors), tamano del repo 4.3 GB (pesos 8-bit: 4.32 GB) |

## Arquitectura y entrenamiento

Dory2.0-4B es un modelo de lenguaje de arquitectura hibrida que combina estado recurrente Gated DeltaProduct (GDP) con mecanismos de atencion, y que introduce una capa recurrente elástica: un bloque comun de 24 capas que se ejecuta de una a cuatro veces por token. El conteo de iteraciones es configurable tanto en `config.json` (`n_recurrent_loops`, valores de 1 a 4) como en tiempo de carga en Python. La model card de NVIDIA indica que el entrenamiento se realizo con "Elastic Latent Recurrence", una tecnica que permite que un mismo checkpoint sirva para distintos presupuestos de computo, y que en sus evaluaciones un mayor numero de bucles mejora la exactitud de razonamiento a la vez que reduce el numero de tokens generados.

El modelo base se distribuye en BF16 y fue publicado el 22 de diciembre de 2026. La model card disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; la informacion sobre fechas de corte de datos de preentrenamiento y postentrenamiento aparece marcada como "TODO" en el propio documento de NVIDIA, por lo que no se dispone de ese dato. Tampoco se indican innovaciones adicionales como decodificacion especulativa o kernels especificos.

La cuantizacion a 8 bits de Xylolabs conserva el comportamiento del BF16 con una divergencia KL media de 0.0009 medida sobre WikiText-2, conversacion y texto coreano y codigo, y una coincidencia Top-1 con el original del 98,40% en dos bucles. Los pesos 8-bit ocupan 4,32 GB; las variantes 6-bit y 4-bit del mismo publicador ocupan 3,37 GB y 2,38 GB respectivamente.

## Capacidades

- Generacion de texto en ingles con enfoque en razonamiento general y baja huella de memoria.
- Razonamiento de multiples pasos mediante el bucle configurable: aumentar `n_recurrent_loops` incrementa el computo por token sin anadir parametros.
- Generacion de codigo y evaluacion de codigo: la model card indica que los datos de calibracion de la cuantizacion incluyen texto de codigo.
- Conversacion multi-turno: la model card de NVIDIA la posiciona como model card conversacional; la evaluacion de calidad del 8-bit incluye siete preguntas cortas respondidas correctamente en cinco repeticiones (35/35 aciertos).
- Ventana de contexto grande: hasta 256K tokens, adecuada para documentos largos y contexto acumulado.
- No se menciona soporte de tool calling / function calling, agentes, vision, audio ni capacidades multimodales en la informacion disponible.
- Idiomas: ingles como idioma declarado. No se garantiza soporte multilingue.
- Modo de pensamiento (thinking) ni etiquetas de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento general en Mac: cargando el modelo con `mlx-lm` y `--trust-remote-code`, y ajustando `n_recurrent_loops` entre 1 y 4, se puede servir un modelo de razonamiento de 4B en Apple Silicon con 4,32 GB de pesos 8-bit, util en desarrollo local.
- Servidor de API compatible con OpenAI: `mlx_lm.server` con `--model`, `--trust-remote-code`, `--temp 1.0` y `--top-p 0.95` publica una API en el puerto 8080 que puede consumirse desde aplicaciones existentes que esperen la interfaz de OpenAI.
- Analisis de documentos extensos: la ventana de 256K tokens permite resumir, clasificar o extraer informacion de textos largos en un unico prompt sin troceado adicional.
- Asistencia de programacion en local: la evaluacion de la cuantizacion incluye texto de codigo entre los conjuntos de calibracion, lo que da cierta confianza para tareas de generacion y explicacion de codigo en un entorno local, aunque no se han publicado benchmarks especificos de HumanEval.
- Comparacion de precision de cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, que permiten a investigadores comparar la divergencia KL y la coincidencia Top-1 con el BF16 de NVIDIA, lo que convierte este modelo en util como caso de estudio de cuantizacion MLX.
- Prototipado de modelos recurrentes: el codigo `dory2.py` y la configuracion de bucle son un punto de partida para experimentar con modelos de estado recurrente en MLX.
- Evaluacion de coste computacional: al variar el numero de bucles por token, sirve para medir el compromiso latencia/calidad en un mismo checkpoint.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad de cuantizacion frente al modelo BF16 original, no benchmarks clasicos (MMLU, HumanEval, GSM8K). La tabla siguiente es la publicada por Xylolabs, con la divergencia KL y la coincidencia Top-1:

| Cuantizacion | Tamano | KL, 1 bucle | KL, 2 bucles | KL, 4 bucles | Top-1, 2 bucles | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| 8-bit (este modelo) | 4.32 GB | 0.0009 | 0.0009 | 0.0009 | 98.40% | 35/35 |
| 6-bit | 3.37 GB | 0.0042 | 0.0040 | 0.0039 | 97.14% | 35/35 |
| 4-bit | 2.38 GB | 0.0374 | 0.0348 | 0.0330 | 91.80% | 35/35 |

Notas de la fuente: la KL se mide como media sobre WikiText-2, conversacion y textos coreano y de codigo de retencion; "Top-1" indica la frecuencia con la que el modelo cuantizado elige el mismo token que el BF16; "Respuestas" cuenta aciertos sobre siete preguntas cortas repetidas cinco veces a dos bucles. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para el modelo base ni para esta cuantizacion.

## Requisitos de hardware

- Los pesos 8-bit ocupan 4,32 GB en disco (repo total 4,3 GB), por lo que la inferencia en Apple Silicon requiere al menos ese espacio mas latencia de KV cache para contextos largos; no se dispone de cifras oficiales de VRAM.
- No se proporciona lista de GPU recomendadas; el formato MLX esta orientado a Apple Silicon y las tarjetas NVIDIA no son el objetivo de esta cuantizacion.
- Cabe en equipos con Apple Silicon de memoria unificada de 8 GB en adelante para contextos moderados; para contextos muy largos (hasta 256K tokens) se necesita mas memoria por la cache de atencion, aunque no se especifica cuanta.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o compatible, con `--trust-remote-code` obligatorio; `mlx_lm.generate` para CLI y `mlx_lm.server` para API OpenAI-compatible en el puerto 8080. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion disponible no permite comparar con modelos de la misma categoria o tamano distintos de las cuantizaciones hermanas del mismo publicador. La tabla se limita a las tres variantes publicadas:

| Modelo | Parametros | Contexto | Tamano de pesos | Division KL (4 bucles) | Top-1 (2 bucles) | Licencia |
|---|---|---|---:|---:|---:|---|
| Dory2.0-4B MLX 8-bit (esta ficha) | 4B | 256K | 4.32 GB | 0.0009 | 98.40% | OpenMDW-1.1 |
| Dory2.0-4B MLX 6-bit | 4B | 256K | 3.37 GB | 0.0039 | 97.14% | OpenMDW-1.1 |
| Dory2.0-4B MLX 4-bit | 4B | 256K | 2.38 GB | 0.0330 | 91.80% | OpenMDW-1.1 |
| Dory2.0-4B BF16 (base) | 4B | 256K | no disponible | 0 (referencia) | referencia | OpenMDW-1.1 |

No se han encontrado en la informacion proporcionada modelos alternativos comparables de otros fabricantes; los datos de rendimiento por tarea del modelo base no estan publicados en este material.

## Limitaciones y advertencias

- El idioma declarado es solo ingles; el texto coreano aparece como datos de calibracion de la cuantizacion, no como capacidad anunciada.
- No hay benchmarks de tareas publicados en la informacion disponible (MMLU, HumanEval, GSM8K, etc.); no debe asumirse ningun nivel de rendimiento de razonamiento sin evaluar sobre datos propios.
- Riesgo de alucinacion no medido: la divergencia KL frente al BF16 es muy baja (0.0009), lo que indica fidelidad a la cuantizacion, pero no valida la exactitud semantica del modelo base.
- Puntos de corte de los datos de entrenamiento desconocidos: la model card de NVIDIA marca las fechas de corte de preentrenamiento y postentrenamiento como "TODO", por lo que no se puede asumir conocimiento de eventos o codigo posteriores a esas fechas.
- Dependencia de codigo remoto: `mlx-lm` no tiene soporte integrado del modelo, por lo que es necesario ejecutar `dory2.py` con `--trust-remote-code`, lo que implica auditar el codigo antes de usarlo en produccion.
- La licencia de los pesos es OpenMDW-1.1, que debe revisarse para confirmar obligaciones de atribucion y redistribucion antes de un despliegue comercial; el codigo `dory2.py` es Apache-2.0 y la marca NVIDIA no esta cubierta por la licencia de los pesos.
- El conteo de parametros del repo no esta verificado (etiqueta "4-bit" en los tags frente a la cuantizacion 8-bit del nombre y de la tabla de pesos), por lo que conviene comprobar los pesos descargados antes de estimar memoria.
- Advertencia sobre la fuente: la model card del cuantizador indica que los numeros de "Respuestas" corresponden a solo siete preguntas cortas repetidas cinco veces; la cobertura de evaluacion es muy reducida y no sustituye una bateria de pruebas de calidad.
- Los datos de latencia y throughput no estan disponibles.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision referenciada del modelo base: `d6a003a079`
- Variante 6-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit
- Documento detallado de evaluacion de cuantizacion: `BENCHMARKS.md` en el repositorio
- Datos de exactitud por tamano: `accuracy-by-size.csv` en el repositorio
- Licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pagina para desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Referencia citada en los tags (arXiv): 2610.12582
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
