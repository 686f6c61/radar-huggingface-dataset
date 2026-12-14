# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix es una distribucion de pesos cuantizados del modelo meta-llama/Llama-3.1-8B, preparada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: es el mismo transformer denso de 8.000 millones de parametros de Meta, pero reempaquetado en formatos de bloque en coma flotante (block floating point, BFP) propios del hardware Tensix y almacenado como tiles TT-NN, de modo que pueda cargarse directamente en la NPU sin conversion previa.

El repositorio ofrece dos variantes de cuantizacion: BFP4 (bfloat4_b en atencion y en las proyecciones gate/up del MLP, bfloat8_b en la proyeccion down, resto en bf16) y BFP8 (bfloat8_b en atencion y MLP, resto en bf16). Ambas se empaquetan en carpetas separadas con tamanos de 6,985 GB y 9,535 GB respectivamente, frente a los aproximadamente 16 GB del checkpoint bf16 original. La model card reporta divergencia KL media respecto a bf16 de 0,03860 para BFP4 y 0,00095 para BFP8 sobre 8.184 posiciones de texto en ingles y coreano.

Su relevancia es de nicho pero clara: permite desplegar Llama 3.1 8B en hardware Tenstorrent con un runner especifico (tensix-runner), con metricas de rendimiento publicadas sobre una placa TT-QuietBox 2 con un chip Blackhole p300c (4.662 tok/s de prefill en pp512, 32,0 tok/s de decodificacion en tg128 y 30,2 tok/s a profundidad 4.096, con 71,9 W de consumo en decodificacion). La licencia es la Llama 3.1 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.1), pesos reempaquetados en tiles Tensix con block floating point |
| Parametros totales | 8.000 millones (heredados de Llama-3.1-8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens; la model card no lo confirma para esta distribucion) |
| Tipos de cuantizacion | BFP4 (bfloat4_b + bfloat8_b mixto) y BFP8 (bfloat8_b); almacenamiento en tiles TT-NN |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License + Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetado como tiles Tensix (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado originalmente por Meta. Xylolabs no reentrena el modelo; aplica un proceso de cuantizacion post-entrenamiento (GPTQ sobre formatos block floating point, segun el repositorio tensix-bfp-gptq) y reorganiza los tensores en el formato de tiles que espera el hardware Tensix. La carpeta BFP4 combina bfloat4_b en las proyecciones de atencion y en gate/up del MLP con bfloat8_b en la proyeccion down, mientras que el resto de tensores permanece en bf16; la carpeta BFP8 usa bfloat8_b en atencion y MLP completos.

Los pesos empaquetados son identicos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). La model card valida la fidelidad en dispositivo: 32 tokens greedy coinciden con transformers sobre los mismos pesos (donde difiere uno, los dos logits superiores de transformers estan dentro de un paso de bfloat16) y las capas 0, 16 y 31 coinciden con PCC de al menos 0,99996. La evaluacion KL se realizo sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano, con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto autoregresiva, con las capacidades heredadas de Llama 3.1 8B (redaccion, resumen, respuesta a preguntas).
- Razonamiento y matematicas de nivel medio, limitado por el tamano de 8B del modelo base.
- Generacion de codigo, con el rendimiento propio de Llama 3.1 8B (no se publican evaluaciones especificas en esta distribucion).
- Soporte multilingue para ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, segun los metadatos del repositorio.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada; estas capacidades dependerian del modelo base y del runner, no de esta distribucion.
- No hay capacidades de vision ni audio: es un modelo exclusivamente de texto.
- Ejecucion en NPU Tenstorrent (Wormhole, Blackhole) mediante tensix-runner, con decodificacion trazada y sin MTP (multi-token prediction) en las mediciones publicadas.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Cargar `bfp8-packed/` o `bfp4-packed/` con tensix-runner en una NPU Wormhole o Blackhole para servir Llama 3.1 8B sin GPU convencional, aprovechando el consumo medido de 71,9 W en decodificacion sobre un chip Blackhole.
- Inferencia de bajo consumo en el borde: la variante BFP4 ocupa 6,985 GB y reduce el ancho de banda de memoria, adecuada para entornos con restricciones energeticas donde el throughput de 32 tok/s de decodificacion sea suficiente.
- Evaluacion de hardware y benchmarking: las metricas publicadas (pp512, tg128, decodificacion a profundidad 4.096) permiten comparar el rendimiento de placas Tenstorrent frente a GPU en cargas de LLM de 8B.
- Generacion de texto por lotes en ingles y lenguas europeas: tareas de resumen, clasificacion o redaccion asistida donde la fidelidad de BFP8 (KL media de 0,00095) sea preferible a la mayor compresion de BFP4.
- Prototipado de pipelines cuantizados: usar la ruta de desempaquetado a bf16 (`tensix_bfp.packed unpack`) para validar en Transformers los mismos pesos antes de mover la carga a la NPU.
- Investigacion en cuantizacion block floating point: el repositorio y su tooling asociado sirven como referencia reproducible para estudiar el impacto de BFP4/BFP8 en la calidad de un modelo de 8B.

## Benchmarks y rendimiento

Rendimiento en hardware, chip Blackhole de una placa p300c (TT-QuietBox 2), batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4.096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP8 `bfp8-packed/` | 4.662 | 109,8 | 32,0 | 30,2 | 71,9 |

Calidad de cuantizacion (KL media frente a bf16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | bfloat4_b en atencion y MLP gate/up; bfloat8_b en MLP down; resto bf16 | 6,985 | 0,03860 |
| BFP8 `bfp8-packed/` | bfloat8_b en atencion y MLP; resto bf16 | 9,535 | 0,00095 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No esta pensado para GPU ni CPU.
- Espacio en disco: 6,985 GB para BFP4 y 9,535 GB para BFP8 (carpetas empaquetadas).
- Memoria en dispositivo: no se especifica en la model card; las mediciones se realizaron con un chip Blackhole de una placa p300c.
- No cabe en GPU de consumo en su formato empaquetado: requiere el runtime tensix-runner y el hardware Tensix.
- Despliegue: tensix-runner (version e4361257 o posterior), sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0 segun las condiciones reportadas.
- Ruta alternativa: desempaquetar a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq y ejecutar en Transformers (requiere aproximadamente 16 GB en bf16, por lo que encajaria en GPU con 24 GB o mas, aunque no se publican mediciones en esa ruta).
- Latencia y throughput medidos: primer token en 109,8 ms con prompt de 512 tokens; 32,0 tok/s de decodificacion en tg128 y 30,2 tok/s a profundidad 4.096 sobre Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Tenstorrent-Tensix | 8B | no disponible | BFP4 / BFP8 en tiles Tensix | llama3.1 | Hugging Face, requiere tensix-runner |
| meta-llama/Llama-3.1-8B | 8B | 128.000 tokens | bf16 / fp16 (safetensors) | llama3.1 | Hugging Face, GPU/CPU |
| Llama-3.1-8B-Instruct (Meta) | 8B | 128.000 tokens | bf16 / fp16 | llama3.1 | Hugging Face, GPU/CPU |
| Versiones GGUF de Llama-3.1-8B (comunidad) | 8B | 128.000 tokens | Q4_K_M, Q5_K_M, Q8_0, etc. | llama3.1 | Hugging Face, llama.cpp/Ollama |

La comparativa de rendimiento con alternativas no esta disponible: la model card solo publica metricas frente a bf16 y la referencia Q4_K_M en KL, sin tablas de tareas que permitan contrastar con otros modelos de 8B.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo cargan con tensix-runner sobre NPU Tenstorrent; no son utilizables directamente en vLLM, llama.cpp, Ollama ni TGI.
- La variante BFP4 introduce una divergencia KL media de 0,03860 frente a bf16, muy superior a la de BFP8 (0,00095); para tareas sensibles a la fidelidad conviene BFP8 o el desempaquetado a bf16.
- La evaluacion de calidad KL se limita a 8.184 posiciones de ingles y coreano; no cubre el resto de idiomas declarados ni tareas de codigo o matematicas.
- Riesgo de alucinacion y sesgos inherentes al modelo base Llama 3.1 8B, no reevaluados en esta distribucion.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligaciones de atribucion ("Built with Llama") y sujecion a la Acceptable Use Policy.
- No se documentan en la informacion disponible el soporte de tool calling, agentes ni modo de razonamiento; no deben asumirse.
- El repositorio tiene un volumen de adopcion bajo (112 descargas, 0 likes) y actualizaciones recientes que han eliminado carpetas (las rejillas sin empaquetar `bfp4/` y `bfp8/` se retiraron el 2026-12-12), lo que puede romper automatizaciones que dependan de rutas antiguas.
- No se publican mediciones de latencia ni throughput fuera del chip Blackhole p300c, ni con batch mayor que 1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/USE_POLICY.md
