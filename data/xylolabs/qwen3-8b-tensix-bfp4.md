# Xylolabs/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una cuantización de Qwen3-8B, el modelo denso de 8 mil millones de parámetros de la familia Qwen3 desarrollada por Alibaba Qwen. La intervención la firma Xylolabs, que adapta los pesos originales para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitectura Blackhole) mediante block floating point de 4 y 8 bits. No es un modelo nuevo: hereda íntegramente las capacidades del Qwen3-8B original, pero cambia por completo el sustrato hardware sobre el que se ejecuta.

El interés de esta ficha está en la combinación de dos factores. Por un lado, Qwen3-8B es un transformer denso con modo thinking y no-thinking conmutables, soporte de más de 100 idiomas y capacidades de agente y tool calling. Por otro, la cuantización BFP4 reduce el peso empaquetado a 7,164 GB y permite inferencia en una sola NPU Blackhole con un consumo de 59,5 W en decodificación, con una degradación medida de 0,0342 de KL medio respecto a BF16.

Es relevante ahora porque ofrece una vía de despliegue de un LLM de 8B fuera del ecosistema GPU convencional, con métricas de rendimiento publicadas sobre hardware real (prefill de 4.727 tok/s, decodificación de 30,9 tok/s) y una licencia Apache 2.0 que facilita el uso comercial. La contrapartida es que requiere el runtime tensix-runner y no carga directamente con transformers sin desempaquetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8 mil millones (heredados del modelo base Qwen3-8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto bf16); BFP8 (atencion y MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara mas de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 para transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de la generacion Qwen3, entrenado por Alibaba Qwen con un pipeline que combina preentrenamiento a gran escala, ajuste supervisado y alineacion por preferencias humanas. La model card upstream destaca la conmutacion entre modo thinking y no-thinking dentro de un mismo modelo, mejoras en razonamiento matematico y de codigo, y capacidades de agente con integracion de herramientas externas. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion de esta variante es la cuantizacion. Xylolabs aplica block floating point con GPTQ sobre los pesos del modelo base y los almacena como tiles Tensix, el formato nativo de las NPU de Tenstorrent. La carpeta BFP4 cuantiza las capas MLP a bfloat4_b y la atencion a bfloat8_b, dejando el resto en bf16; la carpeta BFP8 cuantiza atencion y MLP a bfloat8_b. El error se mide como divergencia KL frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,0342 para BFP4 y 0,00100 para BFP8. Los pesos empaquetados conservan los valores de la rejilla sin empaquetar salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y dialogo multi-turno, con alineacion orientada a preferencias humanas, escritura creativa y role-playing.
- Razonamiento en modo thinking para logica compleja, matematicas y codigo, y modo no-thinking para dialogo general eficiente, conmutables dentro del mismo modelo.
- Generacion de codigo y resolucion de problemas matematicos, con mejoras declaradas frente a QwQ y Qwen2.5 instruct.
- Soporte de tool calling y function calling en ambos modos, orientado a tareas de agente.
- Razonamiento multi-paso y flujos de agente complejos con integracion de herramientas externas.
- Capacidades multilingues amplias: el modelo base declara soporte de mas de 100 idiomas y dialectos.
- Ejecucion sobre NPU Tensix Blackhole mediante tensix-runner, con decodificacion trazada y sin MTP.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta pensado para ejecutarse en una NPU Blackhole con tensix-runner; encaja en entornos donde ya existe hardware Tensix y se quiere evitar depender de GPU NVIDIA.
- Inferencia de bajo consumo: con 59,5 W en decodificacion, es adecuado para nodos con restricciones energeticas o despliegues en el borde donde el consumo importa tanto como el rendimiento.
- Asistente de codigo en local: el modo thinking y la generacion de codigo del modelo base permiten integrarlo en editores o pipelines de revision, siempre que se acepte el throughput de 30,9 tok/s en decodificacion.
- Agentes con tool calling: la capacidad de function calling del Qwen3-8B permite construir agentes que consulten APIs o bases de datos, con la latencia de prefill de 108,3 ms para un prompt de 512 tokens como referencia.
- Procesamiento de documentos en ingles y coreano: la cuantizacion se valido sobre WikiText-2 y Wikipedia en coreano, lo que respalda su uso en tareas de resumen o extraccion en esos idiomas con calidad cercana a BF16.
- Prototipado de cuantizacion: sirve como referencia para evaluar el impacto de BFP4 frente a BFP8 en un LLM de 8B, con metricas KL publicadas y posibilidad de desempaquetar a bf16 para comparar con transformers.
- Experimentacion academica con hardware no-GPU: util para investigacion que necesite un LLM abierto sobre aceleradores Tensix sin reescribir el stack de inferencia.

## Benchmarks y rendimiento

Rendimiento en una NPU Blackhole (TT-QuietBox 2), batch 1, decodificacion simple sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0:

| Metrica | Xylolabs BFP4 |
|---|---|
| Prefill pp512 (tok/s) | 4.727 |
| Primer token, prompt de 512 tokens (ms) | 108,3 |
| Decodificacion tg128 (tok/s) | 30,9 |
| Decodificacion a profundidad 4096 (tok/s) | 28,7 |
| Consumo en decodificacion (W) | 59,5 |

Calidad de cuantizacion (KL medio frente a BF16, 16.240 posiciones de ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 (`bfp4-packed/`) | 7,164 | 0,0342 |
| BFP8 (`bfp8-packed/`) | 9,881 | 0,00100 |

En dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 18 y 35 presentan un PCC de al menos 0,99998. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitectura Blackhole; las pruebas se hicieron en un chip de una placa p300c (TT-QuietBox 2).
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en la memoria de la NPU. El tamano empaquetado es de 7,164 GB (BFP4) y 9,881 GB (BFP8).
- GPU: no es un formato para GPU NVIDIA o AMD; requiere Tensix. Para uso en GPU habria que desempaquetar a bf16 y cargar con transformers, con el coste de memoria correspondiente a un modelo de 8B en bf16.
- Consumer GPU: no procede; el formato empaquetado no carga en GPU de consumo sin conversion previa.
- Despliegue: tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. Para transformers, desempaquetar con `tensix_bfp.packed` del repositorio tensix-bfp-gptq.
- Latencia y throughput: prefill de 4.727 tok/s para 512 tokens, primer token en 108,3 ms, decodificacion de 30,9 tok/s (28,7 tok/s a profundidad 4096).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Tensix-BFP4 | 8B denso | no disponible | Tensix tile BFP4/BFP8, NPU Blackhole | Apache 2.0 | Hugging Face, 101 descargas |
| Qwen/Qwen3-8B (base) | 8B denso | no disponible | safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Cuantizaciones GGUF/AWQ de Qwen3-8B | 8B denso | no disponible | GGUF, GPTQ/AWQ, GPU/CPU | Apache 2.0 (segun derivado) | Multiples repositorios de la comunidad |

La comparacion relevante es con el modelo base y con cuantizaciones convencionales: esta variante sacrifica portabilidad (solo Tensix) a cambio de un consumo muy bajo y de un peso empaquetado de 7,164 GB, con una perdida de calidad medida de 0,0342 KL. Frente a GGUF o AWQ, la diferencia esta en el hardware objetivo y en el runtime, no en la arquitectura del modelo.

## Limitaciones y advertencias

- El formato empaquetado solo se ejecuta con tensix-runner sobre NPU Tensix; no es cargable directamente por transformers, vLLM, llama.cpp ni Ollama sin desempaquetar a bf16.
- La cuantizacion BFP4 introduce una degradacion medible (0,0342 KL frente a BF16); para tareas sensibles a la precision conviene evaluar la carpeta BFP8 (0,00100 KL) o el modelo base.
- La validacion de calidad se limita a ingles y coreano; no hay datos publicados sobre el resto de idiomas que declara el modelo base.
- Riesgo de alucinacion y sesgos heredados del Qwen3-8B original; la cuantizacion no los corrige y puede amplificarlos en casos limite.
- No se publican resultados de benchmarks de tareas en la informacion disponible, solo metricas de rendimiento y KL.
- El throughput en decodificacion (30,9 tok/s) es modesto para cargas interactivas exigentes o generacion larga en produccion.
- El repositorio ha cambiado de estructura varias veces (fusion de BFP4 y BFP8, eliminacion de carpetas sin empaquetar); conviene fijar una revision concreta en produccion.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial; los cambios se documentan en NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Model card upstream: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (block floating point): https://arxiv.org/abs/2309.00071
- Paper de referencia (Qwen3): https://arxiv.org/abs/2505.09388
- Qwen Chat: https://chat.qwen.ai/
