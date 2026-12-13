# nikkimari/K2-Horizon-3.7B

## Resumen

K2-Horizon-3.7B es un modelo de lenguaje decoder-only de tipo dense desarrollado por el equipo IFM (nikkimari en Hugging Face), concebido como el miembro pequeno de la familia K2-Horizon. Su nucleo es de 3.7B parametros, aunque el repositorio de pesos en safetensors declara 5.058.255.360 parametros totales, y ofrece una ventana de contexto nativa de 524.288 tokens (512K) desde las etapas de midtraining. Esta pensado para servir como linea base de modelo pequeno en tareas agenticas, de codigo y de razonamiento, evaluado con los mismos benchmarks que el resto de la familia.

La propuesta diferencial del modelo es su caracter completamente abierto: se publican los datos de preentrenamiento y midtraining (IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data), la receta de entrenamiento, el codigo de entrenamiento (xllm) y los recursos de evaluacion (Eval360). Ademas, se liberan checkpoints intermedios para poder estudiar la evolucion de capacidades a lo largo del entrenamiento en lugar de evaluar solo un unico checkpoint final.

Es relevante ahora porque combina un tamano contenido (apto para inferencia en GPU de consumo con cuantizacion) con un contexto de 512K poco habitual en modelos de esta escala, bajo licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en despliegues comerciales. Su unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only dense |
| Parametros totales | 5.058.255.360 (pesos safetensors); nucleo declarado de 3.7B |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 524.288 tokens (512K), nativa desde midtraining |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de tipo dense, sin mezcla de expertos, con un nucleo de 3.7B parametros y una ventana de contexto nativa de 524.288 tokens que se mantiene desde las etapas de midtraining en adelante. El modelo requiere `trust_remote_code` (tag `custom_code`), lo que indica que la implementacion arquitectonica no es la estandar de transformers y se distribuye junto con los pesos. El repositorio ocupa 10.1 GB en safetensors.

El entrenamiento se realizo en al menos dos fases documentadas mediante los datasets publicados: preentrenamiento (IFM/K2-Horizon-Pretrain-Data) y midtraining (IFM/K2-Horizon-Midtrain-Data). La model card no detalla el numero exacto de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La receta y el codigo de entrenamiento son publicos a traves del repositorio xllm, y la evaluacion se realiza con el framework Eval360. Se liberan checkpoints intermedios para analizar la evolucion de capacidades.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento y tareas de codigo evaluadas con los mismos benchmarks agenticos y de razonamiento que el resto de la familia K2-Horizon.
- Ventana de contexto de 512K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidades agenticas y de razonamiento multi-paso, segun la evaluacion declarada en benchmarks agenticos.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentacion extensa: con 512K tokens de contexto, el modelo puede ingerir manuales, expedientes o bases de codigo completas en una sola pasada sin necesidad de trocear el contenido.
- Asistentes conversacionales en ingles: su naturaleza conversacional y su ventana larga permiten mantener historiales de dialogo muy extensos conservando el contexto previo.
- Investigacion sobre dinamica de entrenamiento: la publicacion de checkpoints intermedios y de los datos permite estudiar como emergen capacidades a lo largo del entrenamiento, algo poco habitual en modelos abiertos.
- Evaluacion reproducible de modelos pequenos: al liberar codigo de entrenamiento (xllm) y de evaluacion (Eval360), sirve como linea base reproducible para comparar tecnicas de entrenamiento.
- Prototipado en GPU de consumo: con 3.7B de nucleo y cuantizacion, es viable desplegarlo en estaciones de trabajo modestas para experimentacion rapida.
- Pipelines de generacion de texto a gran escala: su tamano reducido permite alto throughput en tareas de clasificacion, resumen o extraccion sobre corpus largos.
- Fine-tuning sobre dominio propio: la licencia Apache 2.0 y la disponibilidad de pesos permiten ajuste supervisado para dominios especializados sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a Qwen3.5-4B, G9v3-3B, Granite 4.2-3B y Nemotron 3 Nano-4B, con filas de numero de parametros, parametros activados y arquitectura. Sin embargo, los valores numericos de las metricas de rendimiento (MMLU, HumanEval, GSM8K u otras) no aparecen en la informacion proporcionada; solo se referencia una imagen de benchmarks (`assets/k2-horizon-3.7b-benchmarks.png`) cuyo contenido no esta disponible en texto.

| Modelo | Parametros | Arquitectura |
|---|---|---|
| K2-Horizon-3.7B | 3.7B | Dense |
| Qwen3.5-4B | 4B | Dense |
| G9v3-3B | 3B | Dense |
| Granite 4.2-3B | 3B | Dense |
| Nemotron 3 Nano-4B | 4B | Dense |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 10 GB solo para pesos (5.058B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 3 GB para pesos.
- El contexto de 512K implica una cache KV muy grande; el uso real de memoria crece de forma significativa con la longitud de secuencia, por lo que contextos maximos requeriran GPU de datacenter (A100 80GB, H100) o tecnicas de atencion eficiente.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 para contextos moderados; en cuantizacion 4 u 8 bits puede ejecutarse en GPUs de 8-12 GB con contextos cortos.
- Opciones de despliegue: al requerir `custom_code`, la ruta mas directa es transformers con `trust_remote_code=True`. El soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-3.7B | 3.7B (5.058B en safetensors) | 512K | Apache 2.0 | Pesos, datos y codigo abiertos |
| Qwen3.5-4B | 4B | No disponible | No disponible | No disponible |
| Granite 4.2-3B | 3B | No disponible | No disponible | No disponible |
| Nemotron 3 Nano-4B | 4B | No disponible | No disponible | No disponible |

Los datos de contexto, licencia y rendimiento de los modelos de comparacion no estan disponibles en la informacion proporcionada; la model card solo aporta sus recuentos de parametros y arquitectura (todos dense). El principal diferenciador de K2-Horizon-3.7B frente a ellos es la ventana de 512K tokens y la apertura completa de datos y receta.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El modelo requiere `trust_remote_code`, lo que implica ejecutar codigo personalizado del autor; conviene revisar la implementacion antes de usarlo en produccion.
- El contexto de 512K tiene un coste de memoria elevado; en GPUs de consumo el contexto efectivo sera mucho menor que el maximo declarado.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan terminos adicionales sobre los datasets publicados.
- El recuento real de parametros en safetensors (5.058B) difiere del "3.7B" del nombre; conviene verificar el uso de embeddings o cabezas adicionales al planificar el despliegue.
- No hay resultados numericos de benchmarks publicados en la informacion disponible, lo que limita la evaluacion objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikkimari/K2-Horizon-3.7B
- Codigo de entrenamiento (xllm): https://github.com/ifm-ai/xllm
- Codigo de evaluacion (Eval360): https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Dataset de preentrenamiento: IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: IFM/K2-Horizon-Midtrain-Data
