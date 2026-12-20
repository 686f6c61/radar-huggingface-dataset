# steampunque/gemma-4-31B-it-MP-GGUF

## Resumen

`steampunque/gemma-4-31B-it-MP-GGUF` es una cuantizacion GGUF de precision mixta (mixed precision) del modelo `google/gemma-4-31B-it`, publicada por el usuario steampunque. No es un modelo nuevo: es una reempaquetacion optimizada del modelo base de Google en formato GGUF, pensada para inferencia local en llama.cpp y servidores compatibles con endpoints, con un esquema de cuantizacion por capas que combina niveles K (Q3_K, Q4_K, Q5_K, Q6_K, Q8_0) para reducir el tamano sin degradar la perplejidad.

El modelo base es un transformer denso de 31B parametros con capacidad de vision (multimodal, mediante capas proyectoras multimedia) y modo de razonamiento (RL thinking). La cuantizacion ocupa 37,3 GB en el repositorio e incluye el archivo `mmproj` para procesar imagenes. Segun la model card, el quant principal es 1,1 GB mas pequeno que un Q4_K_M estandar con perplejidad ligeramente mejor (15,3 frente a 15,7 en una metrica PPL modificada).

Su relevancia actual radica en que permite ejecutar un modelo de 31B con vision y razonamiento en hardware de consumo (por ejemplo, 2x RTX 4070) mediante cuantizacion agresiva y decodificacion especulativa, algo impracticable con los pesos originales en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 31B, con capas proyectoras multimedia para vision) |
| Parametros totales | 31B (segun nombre del modelo base); recuento sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona pruebas con NKV de 32k y 64k) |
| Tipos de cuantizacion | GGUF mixed precision con cuantizaciones K: Q3_K, Q4_K, Q5_K, Q6_K, Q8_0, F16 y F32 por capa; token embedding Q5_K, output tensor Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer denso de 31B parametros con capacidad multimodal (procesa imagenes y texto para generar texto). La model card del quant lo describe como un "vision capable dense RL model", lo que indica que ha pasado por un proceso de reinforcement learning (RL) para el modo de razonamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion de precision mixta por capas, denominado "Extended K" (QN_E_H). Cada capa del transformer recibe un nivel de cuantizacion distinto segun su sensibilidad: las capas iniciales usan Q5_K y Q4_K, las capas intermedias alternan Q3_K y Q4_K, y las capas finales suben a Q5_K y Q6_K. El esquema emplea exclusivamente cuantizaciones K (evitando IQ quants, mas lentos en CPU y GPUs antiguas). Ademas, se proporciona un asistente MTP (multi-token prediction) para decodificacion especulativa, con su propia definicion de cuantizacion Q4_E_H, que comparte contexto con el modelo principal sin sobrecoste de KV cache (ocupa unos 0,3B de VRAM adicional).

## Capacidades

- Generacion de texto y razonamiento: el modelo puede activar un bloque de razonamiento RL insertando el token especial think como primer token del system prompt; sin el, responde directamente.
- Capacidad multimodal (vision): procesa imagenes junto con texto mediante las capas proyectoras multimedia incluidas en el archivo mmproj del repositorio.
- Generacion de codigo: la model card reporta resultados excelentes en un conjunto reducido de prompts de generacion de codigo, con codigo funcional en todos los casos probados.
- Razonamiento multi-paso: el modo RL thinking permite resolver preguntas dificiles o trampa que el modo directo tiende a responder de forma erronea.
- Decodificacion especulativa: compatible con draft model convencional (`gemma-3-270m-it-256k`) y con el asistente MTP propio de Gemma 4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo 31B en hardware de consumo: con cuantizacion Q4_E_H (17,6 GB) y KV cache en Q8_0, el modelo cabe en configuraciones como 2x RTX 4070, permitiendo ejecutar un modelo de 31B sin infraestructura de datacenter.
- Razonamiento asistido en local: activando el token think en el system prompt se obtienen respuestas mas fiables en preguntas dificiles; util para analisis tecnico, resolucion de problemas y tareas de logica donde el modo directo falla.
- Generacion de codigo en entornos sin conectividad: el modelo produce codigo funcional en los prompts probados por el autor, lo que lo hace adecuado para asistentes de programacion locales con llama.cpp.
- Procesamiento de imagenes con texto (OCR y descripcion): la model card indica buen rendimiento en prompts de imagen basados en texto; util para extraer informacion de capturas o documentos escaneados.
- Servidores compatibles con endpoints: el repositorio esta etiquetado como `endpoints_compatible`, lo que permite desplegarlo detras de una API compatible con OpenAI para integrarlo en pipelines existentes.
- Aceleracion mediante especulacion: en escenarios de generacion larga, el uso del draft model o del asistente MTP multiplica el throughput (de 22 a 36 tps en el setup probado), adecuado para aplicaciones interactivas con requisitos de latencia.
- Evaluacion comparativa de cuantizaciones: el esquema de precision mixta por capas sirve como referencia para investigadores que estudian el impacto de la cuantizacion selectiva en modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente datos de perplejidad y throughput:

| Metrica | Q4_K_M | Q4_E_H (este quant) |
|---|---|---|
| Tamano | 18,7e9 | 17,6e9 |
| PPL (modificada) | 15,7 | 15,3 |

Rendimiento medido en un setup de 2x RTX 4070 (1 RPC) con llama.cpp en backend CUDA, bloque de especulacion fijo ND=2:

| Quant | QKV | NKV | ND | Generacion (tps) |
|---|---|---|---|---|
| Q4_E_H | F16 | 32k | 0 | 22 |
| Q4_E_H | F16 | 32k | 2 | 36 |
| Q4_E_H | F16 | 32k | 3 | 33 |
| Q4_E_H | Q8_0 | 64k | 0 | 17 |
| Q4_E_H | Q8_0 | 64k | 2 | 27 |
| Q4_E_H | Q8_0 | 64k | 3 | 27 |

## Requisitos de hardware

- VRAM estimada: el quant principal Q4_E_H ocupa 17,6 GB; el repo completo pesa 37,3 GB (incluye varios archivos). El asistente MTP anade unos 0,3B de VRAM.
- GPU recomendadas: el autor probo con 2x RTX 4070 (1 RPC). No se dispone de datos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU como 2x RTX 4070; no se especifica si cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (version minima b8648), servidores compatibles con endpoints; el autor menciona un servidor llama.cpp downstream con soporte de speculacion y traduccion dinamica de vocabulario.
- Latencia y throughput: 22 tps sin especulacion y 36 tps con draft speculation (ND=2) en 2x RTX 4070 con KV cache F16 y 32k de contexto; 17 tps sin especulacion con KV cache Q8_0 y 64k. El MTP con RPC cae a 6 tps por un problema de trafico de red en la KV cache compartida; sin RPC no se ha evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `steampunque/gemma-4-31B-it-MP-GGUF` | 31B (base) | No disponible | Apache 2.0 | GGUF mixed precision | Quant Q4_E_H de 17,6 GB, PPL 15,3 |
| `google/gemma-4-31B-it` | 31B | No disponible | Apache 2.0 | Pesos originales (formato no disponible) | Modelo base sin cuantizar |
| `gemma-3-270m-it-256k` | 270M | 256k (segun nombre) | No disponible | GGUF | Usado como draft model para especulacion |
| Gemma 3 27B | 27B | No disponible | No disponible | No disponible | Mencionado en la model card como comparacion en tareas de vision |

La comparativa con Qwen3 27B se menciona en la model card unicamente en el contexto de pruebas de identificacion de aves (vision), donde Qwen3 27B supero a este modelo; no se dispone de datos de benchmarks generales para comparar.

## Limitaciones y advertencias

- Vision con rendimiento pobre en tareas de identificacion fina: en las pruebas del autor con imagenes dificiles de identificacion de aves, el modelo no acerto en ninguno de los dos casos, mientras que gemma3 27B acerto 1 de 2 y Qwen3 27B acerto ambos. En prompts de imagen basados en texto el rendimiento fue bueno.
- Modo sin razonamiento propenso a alucinacion: en preguntas dificiles o trampa, el modelo sin bloque think puede "improvisar" respuestas erroneas; es necesario activar el token think para tareas exigentes.
- MTP con RPC problematico: el asistente MTP con RPC cae a 6 tps por trafico de red en la KV cache compartida; no hay solucion conocida. Solo es viable sin RPC (no evaluado).
- Requisito de version minima de llama.cpp: b8648.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base `google/gemma-4-31B-it` por si anaden restricciones adicionales.
- Idiomas soportados no disponibles; no se puede garantizar rendimiento multilingue.
- El quant fue validado en un conjunto reducido de prompts de razonamiento y codigo, no en benchmarks estandar; su calidad en dominios no probados es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/steampunque/gemma-4-31B-it-MP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de benchmark del autor: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
