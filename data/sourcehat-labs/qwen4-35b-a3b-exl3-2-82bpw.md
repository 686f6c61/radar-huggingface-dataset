# SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.82bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.82bpw es una cuantizacion EXL3 calibrada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. El modelo original es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, con 27.959.512.211 parametros totales reales en safetensors y una ventana de contexto nativa de 1.048.576 tokens. Esta version reduce el peso de los pesos de texto a 2,819 bits por peso efectivos, lo que permite ejecutar el modelo en configuraciones de memoria muy ajustadas, con un objetivo declarado de 16 GiB de VRAM y 262.144 tokens en una sola peticion de texto.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un MoE de casi 28.000 millones de parametros en hardware de consumo o en GPUs de gama media con cuantizacion agresiva de 2 bits, manteniendo la configuracion de contexto y RoPE originales. La conversion no aplica entrenamiento adicional ni ediciones de comportamiento: solo cambia la precision de determinados tensores.

Es importante senalar que el autor no ha publicado benchmarks de calidad, ajuste de memoria ni longitud de contexto efectiva para esta release, por lo que las cifras de rendimiento deben tratarse como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con 30 capas de atencion lineal y capas con expertos enrutados |
| Parametros totales | 27.959.512.211 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuracion nativa sin cambios); release orientada a 262.144 tokens por peticion |
| Tipos de cuantizacion | EXL3 a 2,819 bpw efectivos; expertos enrutados a 2,0 bpw antes de escalas (2,039 bpw almacenados); cabeza de salida K8; QKV, Z y proyecciones de salida de las 30 capas de atencion lineal en K8; resto de tensores no experto en precision de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 archivos, 55.935.321.092 bytes / 55,94 GB), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. La model card de esta conversion menciona explicitamente 40 capas objetivo con 256 expertos enrutados cada una, y 30 capas de atencion lineal con proyecciones QKV, Z y de salida. Tambien incluye un componente denominado Engram, una tabla BF16 de 128 tensores que un loader compatible puede leer desde NVMe bajo demanda, ademas de pesos de vision y MTP (multi-token prediction) conservados a precision de origen.

Esta release es una cuantizacion, no un reentrenamiento: no se aplico entrenamiento adicional ni ediciones de comportamiento. La calibracion EXL3 afecta a la precision de pesos seleccionados, mientras que la configuracion nativa de 1.048.576 tokens y RoPE se mantienen sin cambios. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponderian a la model card upstream de Qwen, que no se incluye en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la tag `conversational`.
- Razonamiento y respuesta a instrucciones heredados del checkpoint post-entrenado Qwen4-35B-A3B.
- Procesamiento de vision: la release conserva los pesos de vision a precision de origen, aunque la model card no detalla tareas concretas.
- Prediccion multi-token (MTP) a nivel de arquitectura, con pesos conservados.
- Soporte de contexto muy largo: hasta 1.048.576 tokens de configuracion nativa, con 262.144 tokens objetivo por peticion en esta release.
- Capacidades de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta poblado en Hugging Face.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 16 GiB: el objetivo declarado de la release es encajar en 16 GiB de VRAM con 262.144 tokens en una peticion y cache Q6 entera, lo que permite servir un MoE de casi 28.000 millones de parametros en tarjetas de gama media o de consumo alto.
- Analisis de documentos extensos: con hasta 262.144 tokens por peticion, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, aprovechando la ventana nativa de 1.048.576 tokens.
- Asistentes conversacionales de contexto largo: la tag `conversational` y el pipeline de generacion de texto lo hacen adecuado para dialogos multi-turno donde el historial crece, aunque la calidad real no esta verificada por el autor.
- Prototipado e investigacion en entornos con VRAM limitada: util para equipos que quieren evaluar el comportamiento de un MoE grande sin acceso a clusters de A100/H100.
- Inferencia con streaming desde disco: el componente Engram se puede leer desde NVMe bajo demanda, lo que reduce la presion sobre VRAM en escenarios de un solo usuario o baja concurrencia.
- Pipelines multimodales experimentales: al conservar los pesos de vision a precision de origen, puede emplearse en tareas que combinen texto e imagen, siempre que el loader EXL3 soporte esos tensores.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de calidad de EXL3 a 2,819 bpw frente al checkpoint BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el ajuste de memoria, la longitud de contexto y la calidad no fueron evaluados para esta release.

## Requisitos de hardware

- VRAM estimada: objetivo de 16 GiB segun la model card, con 262.144 tokens en una peticion y cache Q6 entera. No se ha verificado experimentalmente.
- Peso de los pesos: 55,94 GB en 64 archivos safetensors, por lo que se requiere almacenamiento NVMe suficiente y, previsiblemente, streaming desde disco para el componente Engram.
- GPU recomendadas: no disponible. El objetivo de 16 GiB sugiere tarjetas como RTX 4080/4090 (16-24 GiB) o profesionales de gama media; para el modelo completo sin streaming se necesitarian GPUs de 80 GB como A100 o H100.
- Cabe en GPU de consumo: si, segun el objetivo declarado de 16 GiB, aunque sin benchmarks que lo confirmen.
- Opciones de despliegue: exclusivamente loaders EXL3 compatibles con Qwen4 MoE y streaming desde disco de la tabla Engram nativa (libreria `exllamav3`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.82bpw (esta ficha) | 27.959.512.211 | 1.048.576 nativo; 262.144 objetivo | EXL3 2,819 bpw | Apache 2.0 | Hugging Face, 238 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | 1.048.576 | BF16 | Apache 2.0 (segun upstream) | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | variable | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,819 bpw efectivos puede degradar la calidad frente al checkpoint BF16 original; el autor no ha publicado evaluaciones que lo cuantifiquen.
- El ajuste de memoria, la longitud de contexto efectiva y el rendimiento no han sido benchmarkeados por el autor.
- Requiere un loader EXL3 especifico con soporte de Qwen4 MoE y streaming desde disco de la tabla Engram; no es compatible con stacks de inferencia habituales como vLLM, llama.cpp u Ollama.
- El componente Engram (128 tensores BF16) debe leerse desde NVMe bajo demanda, lo que anade latencia y dependencia de almacenamiento rapido.
- Sesgos conocidos: no disponible en la informacion proporcionada; dependen del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponible; el campo de idiomas no esta poblado.
- Uso comercial: permitido bajo Apache 2.0, pero conviene revisar la model card upstream del modelo base para atribuciones y condiciones adicionales.
- El repositorio tiene solo 238 descargas y 3 likes, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.82bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del checkpoint base citada en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.82bpw/blob/main/LICENSE
