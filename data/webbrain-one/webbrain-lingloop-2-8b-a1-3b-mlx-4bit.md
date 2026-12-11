# webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-MLX-4bit

## Resumen

WebBrain LingLoop-2 8B A1.3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) con arquitectura de transformer con bucles (looped transformer), desarrollado por webbrain-one como base para su agente de navegador de codigo abierto WebBrain. La version aqui descrita es la exportacion cuantizada a 4 bits en formato MLX, pensada para ejecucion local en Apple Silicon. El modelo deriva de los pesos base de inclusionAI/Ling-3.0-tiny, sobre los que webbrain-one ha aplicado un checkpoint de bucle con adaptador entrenado.

La innovacion principal es el bucle: 24 capas fisicas en las que las capas 4-19 se ejecutan dos veces con pesos compartidos, de modo que cada token atraviesa 40 pasadas de capa sobre 24 conjuntos de pesos. El modelo tiene 7.7B parametros totales con aproximadamente 1.3B activos, lo que lo situa en la categoria de MoE eficiente en computo. Incorpora atencion MLA (multi-head latent attention) y KDA (una variante de atencion lineal con estado recurrente), con estado separado para cada pasada del bucle.

Esta exportacion concreta es relevante para desarrolladores que quieran ejecutar un MoE con contexto largo en un Mac sin GPU dedicada: ocupa 5.23 GB en disco y alcanza 71.8 tok/s de decodificacion con 7 GB de memoria pico en un M4 Max. La model card documenta verificaciones de fidelidad frente al bf16 sin cuantizar, incluyendo coincidencia de token top-1 en 34 de 36 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped transformer), atencion MLA y KDA |
| Parametros totales | 7.7B |
| Parametros activos | ~1.3B |
| Longitud de contexto | 131072 posiciones (cap declarado; comportamiento mas alla no probado) |
| Tipos de cuantizacion | 4-bit MLX affine, group size 64 (embeddings y cabeza de salida en bf16, adaptador en FP32) |
| Idiomas soportados | No disponible oficialmente; la model card muestra ejemplos en ingles y turco |
| Licencia | No disponible en los metadatos; el repo incluye aviso MIT de inclusionAI para los pesos base y aviso de MLX-LM para el runtime |
| Formato de pesos | Safetensors MLX (cuantizacion directa desde bf16, sin GGUF intermedio) |

## Arquitectura y entrenamiento

El modelo consta de 24 capas fisicas. Las capas 4 a 19 se ejecutan dos veces partiendo de la misma salida del preludio, de forma que un token realiza 40 pasadas de capa a traves de 24 conjuntos de pesos. Cada pasada mantiene estado recurrente KDA y cache KV MLA independientes (40 slots de cache en total). Un adaptador entrenado lee las activaciones de la pasada 0 mediante una query de depth-attention en FP32 y condiciona las entradas de subcapa de la pasada 1. Esta es la version LingLoop-2, distinta del checkpoint anterior WebBrain-LingLoop-8B-A1.3B: los tensores muestreados difieren, por lo que su conversion MLX seria un modelo diferente.

Los pesos base proceden de inclusionAI/Ling-3.0-tiny. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica documentada es el propio mecanismo de bucle con adaptador de paso cruzado y el mantenimiento de precision en las proyecciones sensibles al bucle (q/kv de baja dimension en MLA, convolucion y puertas de KDA) durante la cuantizacion. No se incluyen en esta exportacion el `mm_projector`, el `decision_head` ni el `span_head` del repo origen, que pertenecen a la pila de vision y del harness.

## Capacidades

- Generacion de texto conversacional en ingles, con salida fluida en turco segun los ejemplos de la model card.
- Razonamiento aritmetico basico y listados simples (multiplicacion, enumeracion de primos, capitales).
- Generacion de codigo en casos sencillos (por ejemplo, una linea de Python para invertir una cadena).
- Salida estructurada en JSON para extraccion de campos.
- Recuperacion en contexto largo: la prueba de la model card encuentra una clave en un prompt de 4930 tokens.
- Modo thinking configurable mediante el parametro de plantilla de chat (`enable_thinking`), con etiquetas think en la plantilla.
- No incluye capacidades de vision en esta exportacion.
- No se documenta soporte de tool calling ni de razonamiento multi-paso para agentes en esta ficha.

## Casos de uso

- Procesamiento local de documentos largos en Mac: con 131072 posiciones de contexto declaradas y 7 GB de memoria pico, permite resumir o consultar textos extensos sin enviar datos a la nube.
- Extraccion de datos estructurados: la model card demuestra salida JSON valida para pares ciudad-pais, util para pipelines de normalizacion de entidades en local.
- Asistente de escritura y chat en ingles sobre Apple Silicon: la decodificacion a 71.8 tok/s en M4 Max ofrece interactividad suficiente para conversacion multi-turno.
- Automatizacion de tareas de navegador en el ecosistema WebBrain: el modelo forma parte de la pila del agente de navegador de webbrain-one, aunque esta exportacion no incluye las cabezas de decision y span.
- Prototipado de agentes con contexto largo: la recuperacion de claves en prompts de casi 5000 tokens lo hace apto para pruebas de memoria a medio plazo en local.
- Educacion y demostraciones de arquitecturas MoE con bucle: sirve para estudiar el comportamiento de un transformer con pesos compartidos entre pasadas en hardware de consumo.
- Generacion de fragmentos de codigo simples y snippets: util como autocompletado ligero en entornos de desarrollo sobre macOS.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones de inferencia y verificaciones de fidelidad de la cuantizacion.

| Metrica | Valor |
|---|---|
| Prefill (M4 Max, 64 GB, prompt de 761 tokens) | 2101 tok/s |
| Decodificacion | 71.8 tok/s |
| Memoria pico | 7.00 GB |
| Pesos en disco | 5.23 GB |
| Coincidencia token top-1, bf16 vs 4-bit (36 posiciones) | 34/36 |
| Cosine minimo de logits top-20 | 0.998014 |
| Recarga de ficheros exportados vs conversion | 36/36 |
| Recuperacion de clave en contexto largo (4930 tokens) | Encontrada |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 7.00 GB pico medidos en M4 Max con 64 GB.
- Hardware validado: Apple M4 Max, 64 GB, macOS, MLX 0.32.5 y MLX-LM 0.32.2.
- Cabe en GPU de consumo Apple Silicon con al menos 8 GB de memoria unificada, segun el pico medido; no se documentan pruebas en otras configuraciones.
- No hay datos de despliegue en GPU NVIDIA ni en vLLM, TGI o llama.cpp; el formato es exclusivamente MLX.
- Opciones de despliegue: `mlx_lm.generate` con `--trust-remote-code` (la arquitectura se distribuye como `lingloop_mlx_model.py` en el repo) o LingLoop Engine, que carga los pesos sin importar codigo del Hub.
- Throughput medido: 2101 tok/s de prefill y 71.8 tok/s de decodificacion en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| WebBrain LingLoop-2 8B A1.3B MLX 4-bit | 7.7B | ~1.3B | 131072 | MLX 4-bit | No disponible |
| WebBrain-LingLoop-8B-A1.3B (checkpoint anterior) | No disponible | ~1.3B | No disponible | No disponible | No disponible |
| inclusionAI/Ling-3.0-tiny (pesos base) | No disponible | No disponible | No disponible | Safetensors | MIT (aviso en el repo) |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que un modelo de 1.3B activos comete errores factuales: en el ejemplo en turco confunde el distrito mas poblado de Estambul y describe MLX como un software de Windows.
- Riesgo de alucinacion en definiciones y hechos, documentado en las pruebas de la model card.
- La calidad multilingue es irregular: el turco es fluido pero factualmente poco fiable; no hay datos de otros idiomas.
- El comportamiento mas alla de las 131072 posiciones de contexto no esta probado.
- La licencia no figura en los metadatos de Hugging Face; antes de uso comercial hay que verificar los terminos del checkpoint de bucle y del modelo base.
- Requiere `--trust-remote-code` al usar MLX-LM, lo que implica ejecutar codigo del repositorio; LingLoop Engine evita esta dependencia.
- Esta exportacion no incluye capacidades de vision ni las cabezas de decision y span del repo origen.
- Solo es compatible con el ecosistema MLX; no hay pesos GGUF ni soporte para GPUs NVIDIA.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-MLX-4bit
- Modelo base del checkpoint: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B
- Pesos base originales: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- LingLoop Engine: https://github.com/esokullu/lingloop-engine
- WebBrain: https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
- MLX-LM: https://github.com/ml-explore/mlx-lm
