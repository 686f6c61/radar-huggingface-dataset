# Xylolabs/Qwen3.5-4B-tt-model

## Resumen

Xylolabs/Qwen3.5-4B-tt-model es un bundle de despliegue, no un modelo nuevo: empaqueta el modelo base Qwen/Qwen3.5-4B (4.000 millones de parametros, arquitectura transformer, etiquetas think de Qwen3) para ejecutarlo sobre un chip Tenstorrent Blackhole P150 mediante los stacks tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. Lo desarrolla Xylolabs Inc. y esta publicado bajo licencia Apache-2.0.

El problema que resuelve es la falta de tooling reproducido y ligero para servir modelos Qwen3.5 en aceleradores Tenstorrent: el bundle pinea commits concretos, provisiona SFPI 7.96.0 y descarga los pesos ya convertidos y empaquetados en formato bfp8-packed (7,26 GB) desde Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix, evitando al usuario la conversion manual.

Es relevante ahora porque Tenstorrent Blackhole (P150, 32 GB GDDR6, 180 W TDP) es una alternativa de inferencia fuera de las GPU convencionales, y este bundle permite servir un modelo de 4B con tool calling y metricas de rendimiento publicadas por perfil de hardware (p150, p300, p300x2) a traves de tt-model-manager.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, etiquetas think); bundle con kernels Tensix/ttnn 0.83.0 |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 4.224 tokens por defecto (configuracion del servidor) |
| Tipos de cuantizacion | bfp8-packed (formato Tenstorrent Blackhole; 7,26 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (bundle y pesos subyacentes) |
| Formato de pesos | bfp8-packed (repositorio de pesos Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El bundle no aporta entrenamiento propio: carga el modelo base Qwen/Qwen3.5-4B de Qwen y lo ejecuta mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, con los pesos preconvertidos a bfp8-packed y cargados desde Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (revision 63deddbedbd6, directorio bfp8-packed/, 7,26 GB). El modelo base sigue la arquitectura transformer de la familia Qwen3.5 con etiquetas think; el detalle de datos de entrenamiento, numero de tokens y fases de RLHF/DPO no esta disponible en la informacion proporcionada.

Tecnicamente destaca la empaquetacion para Blackhole: los kernels TT-NN se compilan por longitud de prompt en la primera arranque y se cachean en .tt-cache; el servidor funciona en modo decodificacion simple (sin MTP) y con max_num_seqs fijado a 1. El repositorio referencia un fork de conversión GPTQ/BFP (tensix-bfp-gptq) para generar los pesos bfp8.

## Capacidades

- Generacion de texto autoregresiva en ingles/multilingue (idiomas exactos no disponibles) servida por HTTP compatible con OpenAI.
- Soporte de tool calling / function calling verificado en el quickstart mediante tt-model check --tools.
- Razonamiento con etiquetas think heredadas del modelo base Qwen3.5.
- Capacidad multilingue: no disponible en la documentacion (idiomas no listados).
- Sin vision ni audio en este bundle: la propia model card indica que las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Modo de un solo usuario (max_num_seqs: 1), lo que limita el batching concurrente.

## Casos de uso

- Asistente conversacional local en un QuietBox 2: el servidor HTTP OpenAI-compatible permite conectar un cliente estandar (LangChain, OpenAI SDK) y mantener conversaciones multiturno dentro de la ventana de 4.224 tokens, con un consumo de 68,9 W en perfil p150.
- Agente con tool calling en entornos embebidos: las capacidades de function calling verificadas por tt-model check --tools permiten ejecutar agentes que consulten APIs o bases de datos sin depender de una GPU Nvidia.
- Evaluacion y prototipado de hardware Tenstorrent: el bundle expone metricas TTFT, tokens/segundo y J/tok por perfil (p150, p300, p300x2), lo que lo hace adecuado para comparar eficiencia energetica frente a GPU.
- Procesamiento de codigo y documentacion en entornos air-gapped: al ejecutarse sobre un chip local con pesos descargados mediante tt-model pull, se puede usar para resumen, extraccion y generacion de codigo sin salida a internet.
- Investigacion sobre cuantizacion bfp8: el pipeline tensix-bfp-gptq y los pesos bfp8-packed sirven como caso de estudio reproducible para medir la degradacion calidad frente a pesos originales.
- Despliegue en CI para pruebas de regresion de modelos: la API OpenAI-compatible y tt-model check permiten automatizar checks de texto y herramientas en pipelines de integracion.
- Sustitucion de un LLM de 4B en estaciones de trabajo con footprint termico limitado: 68,9 W y 32 GB GDDR6 dedicados al chip, viable en entornos donde una RTX 4090 no es implantable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de inferencia en hardware Blackhole (batch 1, decodificacion simple, ISL 512 / OSL 128):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 212,6 | 2.408,8 | 62,07 | 68,9 | 0,933 |
| p300 | 2 | 110,1 | 4.652,0 | 97,05 | 124,3 | 1,131 |
| p300x2 | 4 | 145,4 | 3.520,3 | 132,74 | 227,6 | 1,490 |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP), ttnn 0.83.0, telemetria hwmon a 4 Hz.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (P150, 32 GB GDDR6); el perfil p150 usa 1 chip, p300 usa 2 y p300x2 usa 4.
- Sistema: Linux x86_64 y TT-KMD >= 2.11; install.sh provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Pesos: 7,26 GB en bfp8-packed, descargados con tt-model pull --with-weights.
- GPU consumer: no aplica; el bundle no esta previsto para CUDA ni para ejecucion en RTX o similar.
- Despliegue: tt-model-manager (tt-model serve), servidor HTTP OpenAI-compatible en el puerto configurado (ejemplo: 20000), con compilacion previa de kernels TT-NN cacheada en .tt-cache.
- Latencia y throughput: ver la tabla de benchmarks (62,07 tok/s en p150, 97,05 tok/s en p300, 132,74 tok/s en p300x2, con TTFT de 110-213 ms segun perfil).

## Comparativa con modelos similares

| Aspecto | Qwen3.5-4B-tt-model | Qwen/Qwen3.5-4B (original) | Llama 3.2 3B | Qwen3.5-4B-tt-model en GPU |
|---|---|---|---|---|
| Parametros | 4B | 4B | no disponible en la ficha | 4B |
| Contexto | 4.224 tokens (configuracion del bundle) | no disponible | no disponible | depende del backend |
| Formato de pesos | bfp8-packed | safetensors (no confirmado en la info) | GGUF/safetensors | GGUF/bf16 |
| Licencia | Apache-2.0 | Apache-2.0 | no disponible | Apache-2.0 |
| Hardware objetivo | Blackhole P150 | generico | generico | GPU Nvidia/AMD |
| Rendimiento publicado | 62-133 tok/s en Blackhole | no disponible | no disponible | no disponible |

Las comparaciones con Llama 3.2 3B y con despliegue en GPU no cuentan con datos numericos en la informacion proporcionada; se indican solo como referencia cualitativa.

## Limitaciones y advertencias

- Servidor de un solo usuario (max_num_seqs: 1) y contexto por defecto de 4.224 tokens, lo que descarta escenarios de alta concurrencia o documentos extensos.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP pese a que el modelo base pueda soportarlas en otras distribuciones.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache, lo que introduce latencias iniciales.
- Requiere un chip Tenstorrent Blackhole y TT-KMD >= 2.11: no es ejecutable en GPU ni CPU convencionales.
- Idiomas exactos y sesgos del modelo base no estan documentados en la informacion disponible; la generacion en castellano no esta verificada.
- Riesgo de alucinacion inherente a un modelo de 4B sin datos de evaluacion publicados en este bundle.
- Restricciones de licencia: Apache-2.0 permitiria uso comercial, pero el proyecto es comunitario y no esta afiliado a Tenstorrent Inc.; las marcas registradas no implican aval.
- El bundle no aporta benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K): las unicas metricas disponibles son de inferencia.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3.5-4B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos en formato Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Utilidad de conversion BFP/GPTQ (assets y repo): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
