# Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-W4A16-LowLatency es una cuantizacion de 4 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Twu31. El objetivo declarado es ofrecer un checkpoint de texto para chat de baja latencia desplegable en vLLM y SGLang sobre una unica GPU de 48 GB, reduciendo el peso en disco a 44,66 GB (41,59 GiB) frente a los pesos originales en BF16 o FP8. El modelo base es un Mixture-of-Experts (MoE) de Qwen con arquitectura hibrida que combina Qwen Sparse Attention y capas Gated DeltaNet, ademas de una tabla de embeddings n-gram FP8 (PLE) y tensores de borrador MTP.

La receta de cuantizacion es mixta: los expertos enrutados usan INT4 W4A16 simetrico con RTN y grupo 32; los expertos compartidos, las proyecciones Q/K/V/O de la atencion dispersa y las proyecciones de entrada QKV/Z de Gated DeltaNet usan INT4 W4A16 GPTQ con grupo 128; la cabeza de salida usa INT8 W8A16 grupo 128; las 30 proyecciones de salida de Gated DeltaNet se mantienen en BF16; y la tabla PLE conserva el FP8 oficial de Qwen. El router, el indexador QSA, los embeddings de entrada, las normas y los tensores MTP quedan en BF16.

La relevancia actual del checkpoint es que documenta de forma reproducible la perdida de fidelidad frente al FP8 oficial (acuerdo top-1 del 83,54-83,67 % en la prueba congelada de 8.315 posiciones) y el coste en latencia (5,92-6,09 ms por token de salida a batch uno en una RTX 6000 Ada). Es una pieza pensada para evaluar el compromiso entre velocidad, memoria y fidelidad en despliegues de produccion de un MoE grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con Qwen Sparse Attention y Gated DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 57.331.821.203 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (el nombre comercial indica 3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 (RTN grupo 32 en expertos enrutados; GPTQ grupo 128 en expertos compartidos, QSA Q/K/V/O y GDN QKV/Z), INT8 W8A16 grupo 128 (lm_head), BF16 (salidas GDN, router, indexador QSA, embeddings de entrada, normas, MTP), FP8 (tabla PLE oficial) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (87 archivos, 44.661.838.378 bytes / 41,59 GiB), compatible con compressed-tensors |

## Arquitectura y entrenamiento

El checkpoint no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento del Qwen/Qwen4-35B-A3B. La arquitectura del modelo base es un MoE hibrido que intercala Qwen Sparse Attention con capas Gated DeltaNet (un mecanismo de estado recurrente lineal), e incorpora una tabla de embeddings n-gram en FP8 (PLE) y tensores de borrador MTP para decodificacion especulativa. El repo cuantizado conserva la torre de vision del modelo base, aunque las mediciones publicadas cubren solo la ruta de texto.

La receta aplica cuantizacion por componente con criterio de sensibilidad: RTN simetrico grupo 32 sobre las 30.720 matrices gate/up/down de los expertos enrutados; GPTQ grupo 128 sobre las 120 matrices de expertos compartidos, las 60 matrices QKV/Z de Gated DeltaNet y las 40 matrices Q/K/V/O de Qwen Sparse Attention; INT8 grupo 128 en lm_head; y preservacion en BF16 de las 30 proyecciones out_proj de Gated DeltaNet, el router, el indexador QSA, los embeddings de entrada, las normas y los tensores MTP. Segun la model card, restaurar esas 30 salidas GDN a BF16 aporto 0,69 puntos porcentuales de acuerdo top-1 con el FP8 oficial en dos ejecuciones. El benchmark usa activaciones BF16 y estado recurrente GDN en FP32, y las cifras de latencia corresponden a generacion solo con el modelo objetivo (sin borrador MTP). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte de plantilla de chat del tokenizador original de Qwen y `trust_remote_code=True`.
- Ruta de texto verificada en vLLM y SGLang; la torre de vision se conserva en los pesos pero no se documentan capacidades multimodales medidas.
- Tensores de borrador MTP incluidos en el checkpoint, lo que habilita decodificacion especulativa (las cifras de latencia publicadas no la usan).
- Soporte de cuantizacion compatible con compressed-tensors, GPTQ y kernels Marlin, lo que permite integracion en pipelines de inferencia estandar.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Chat de baja latencia en una unica GPU de 48 GB: el checkpoint esta optimizado para batch uno con 5,92-6,09 ms por token de salida en vLLM sobre RTX 6000 Ada, adecuado para asistentes interactivos donde la latencia percibida es critica.
- Despliegue en vLLM o SGLang en produccion: la compatibilidad con compressed-tensors y los kernels Marlin permite servir el modelo con las pilas estandar sin conversion adicional, usando el tokenizador original de Qwen.
- Evaluacion de fidelidad de cuantizaciones: la model card incluye pruebas reproducibles de acuerdo top-1 frente al FP8 oficial (83,54-83,67 % en la prueba congelada), util para equipos que comparan recetas de cuantizacion antes de adoptar una.
- Servicio bilingue en y zh: los idiomas declarados son ingles y chino, por lo que encaja en productos dirigidos a esos mercados sin necesidad de modelos auxiliares.
- Investigacion sobre MoE hibridos: al conservar la estructura Qwen Sparse Attention + Gated DeltaNet con pesos cuantizados, sirve para estudiar el comportamiento de mecanismos de atencion lineal y estado recurrente bajo cuantizacion agresiva.
- Prototipado en hardware de gama profesional: con 41,59 GiB de pesos en disco y una unica RTX 6000 Ada de 48 GB como referencia, permite experimentar con un MoE de gran tamano sin clúster multi-GPU.
- Comparativa de recetas de cuantizacion: la existencia de la revision `g128-original` y de la variante G32 permite reproducir el contraste entre recetas sobre el mismo conjunto de 8.315 posiciones y las mismas puntuaciones del profesor FP8.

## Benchmarks y rendimiento

| Evaluacion | Ruta de puntuacion | Resultado |
|---|---|---|
| Acuerdo top-1 con Qwen FP8, dialogo corto (624 posiciones, 16 prompts) | Replay offline en PyTorch eager desde prefijos cacheados | 86,86 % (542/624) |
| Acuerdo top-1, desarrollo nativo (3.082 posiciones por pasada) | vLLM, rango en tres comparaciones ABBA | 84,92-84,97 % |
| Acuerdo top-1, fidelidad congelada (8.315 posiciones, 40 prompts) | SGLang nativo | 83,54-83,67 % (tres arranques) |
| Acuerdo top-1, fidelidad congelada, revision G128 original | SGLang nativo | 81,12 % (6.745/8.315) |
| Latencia por token de salida, batch uno | vLLM en RTX 6000 Ada 48 GB, replay en proceso calentado | 5,92-6,09 ms |
| Tiempo por turno completo frente a build INT4 solo de expertos de Tech2wild | vLLM | 21,4-28,0 % menos tiempo |
| Tiempo por turno completo frente a build INT4 solo de expertos de Tech2wild | SGLang | 19,2-26,1 % menos tiempo |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada: los pesos en disco suman 41,59 GiB; con la tabla PLE FP8 de 20,48 GB decimal residente en GPU y estado recurrente GDN en FP32, el checkpoint esta disenado para caber en una GPU de 48 GB.
- GPU de referencia en las mediciones: una RTX 6000 Ada de 48 GB por ejecucion.
- No se documenta en la informacion disponible el comportamiento en GPUs de consumo de 24 GB o menos; el tamano de pesos y la tabla PLE hacen improbable que quepa en 24 GB sin offload.
- Opciones de despliegue verificadas: vLLM nightly `0.35.0rc1.dev354+g8a2b2f0de` (Torch `2.14.0+cu132`, Transformers `5.25.1`, compressed-tensors `0.20.1`) y build del SGLang Qwen4 Cookbook `b69214f35e86050e9e7663fefb0836c2b630b323` (Torch `2.14.1+cu130`, FlashAttention 2 commit `ab8db389`).
- Advertencia de despliegue: en el entorno del autor, la wheel `1.0.0` de SGLang en PyPI rechazo el tipo de modelo `qwen4_moe` durante la carga de configuracion.
- Latencia medida: 5,92-6,09 ms por token de salida a batch uno en vLLM; no se documenta throughput a batch mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency (este) | 57.331.821.203 | no disponible | INT4 W4A16 mixta + INT8 head + FP8 PLE | apache-2.0 | Hugging Face, revisiones `g128-original` y G32 |
| Tech2wild (build INT4 solo de expertos) | no disponible | no disponible | INT4 solo en expertos | no disponible | Referenciado en la model card como comparacion |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Perdida de fidelidad medible: el acuerdo top-1 con el FP8 oficial cae al 83,54-83,67 % en la prueba congelada, y la model card indica que este checkpoint queda 3,30 puntos porcentuales por debajo de la build de Tech2wild en esa misma prueba.
- Las cifras de latencia corresponden a batch uno y a generacion solo con el modelo objetivo; no se documenta rendimiento con decodificacion especulativa MTP ni a batch mayor.
- La torre de vision se conserva en los pesos pero las mediciones publicadas cubren solo la ruta de texto; no hay garantia documentada sobre calidad multimodal.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- El checkpoint depende de versiones concretas de vLLM y SGLang; la wheel estable de SGLang `1.0.0` fallo al cargar el tipo `qwen4_moe` en el entorno del autor.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar los terminos del repositorio original de Qwen antes de uso comercial.
- No se documentan datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El uso requiere `trust_remote_code=True` con el tokenizador original de Qwen, lo que implica ejecutar codigo remoto en el entorno de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency
- Revision `g128-original`: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency/tree/g128-original
- Modelo base Qwen/Qwen4-35B-A3B (BF16): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Modelo base Qwen/Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Revision LowLatency original: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency/tree/88253a3180805257573cc488a2d96cd314dafadb
- Evaluacion historica G128: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency/blob/5adb0e01e6f878e138f7fed72e864ba0e74b0733/evaluation/official-full-fp8-comparison.json
- Blog de vLLM sobre Qwen4: https://vllm.ai/blog/2026-12-04-qwen4-35b-a3b
- SGLang Qwen4 Cookbook: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
