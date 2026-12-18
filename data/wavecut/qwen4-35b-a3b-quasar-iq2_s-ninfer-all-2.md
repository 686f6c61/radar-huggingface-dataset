# WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all

## Resumen
Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all es un artefacto GGUF cuantizado de tipo mixto derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. Lo publica el usuario WaveCut sobre el checkpoint QAT de QUASAR-QAT y esta empaquetado especificamente para NInfer-all, un fork del motor de inferencia NInfer (rama `master` de iamwavecut/ninfer-all). El modelo conserva la torre de vision y un bloque MTP, por lo que soporta entrada de imagen y texto.

El artefacto aplica cuantizacion consciente de cuantizacion (QAT) con un tipo ggml distinto por tensor: los expertos enrutados de las 40 capas se reparten entre IQ2_XS, IQ2_S, IQ3_XXS y Q2_K segun capa y proyeccion, mientras que las capas de atencion dispersa y las Gated DeltaNet usan IQ4_XS, Q5_K, Q6_K y Q8_0. El resultado pesa 13,93 GiB y esta pensado para ejecutarse en GPUs de consumo como la RTX 4090, un caso de uso poco habitual para un MoE de 35B.

Su relevancia actual es doble: por un lado demuestra que un MoE de 35B con vision puede caber en 24 GB de VRAM con calidad razonable gracias a QAT; por otro, es un ejemplo de cuantizacion agresiva acoplada a un motor concreto, con drafters adicionales (cabeza MTP ajustada y DFlash2) para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 40 capas: 30 Gated DeltaNet y 10 de atencion dispersa (QSA), 256 expertos enrutados por capa, 8 activos mas 1 compartido, torre de vision y bloque MTP |
| Parametros totales | 35B (aproximadamente) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta por tensor: IQ2_XS, IQ2_S, IQ3_XXS, Q2_K, IQ4_XS, IQ4_NL, Q5_K, Q6_K, Q8_0, BF16 y FP32 en routers, normas y controles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3), con torre de vision en `mmproj` BF16 de 0,9 GB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una arquitectura hibrida: 30 de sus 40 capas usan Gated DeltaNet (una variante de atencion lineal con estado recurrente) y las 10 restantes emplean atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token junto a un experto compartido, lo que da unos 3B de parametros activos. Ademas incorpora un embedding de n-gramas con hash (PLE), una torre de vision y un bloque MTP (multi-token prediction) para decodificacion especulativa.

El checkpoint del que deriva fue entrenado con QAT por QUASAR-QAT, de modo que los pesos ya estan adaptados a la cuantizacion de baja precision. Este artefacto de WaveCut mantiene cada matriz de las 40 capas en sus bloques ggml byte a byte y el motor NInfer-all multiplica esos bloques in situ, sin descomprimir. La cabeza de propuesta del MTP se sustituye por la de fussraider/Qwen4-35B-A3B-MTP-Tuned (26 tensores entrenados), y se anaden los drafters DFlash2 de OceanZ. Los routers se conservan en BF16 (los valores F32 originales son exactos en BF16) y las proyecciones de hiperconexion en Q8_0.

## Capacidades
- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imagen y video mediante la torre de vision en BF16 y los preprocesadores incluidos en el release.
- Decodificacion especulativa con bloque MTP ajustado y DFlash2, que acelera la generacion en el motor NInfer-all.
- Razonamiento multi-paso y uso como modelo base de agentes (capacidad heredada de la familia Qwen4-35B-A3B; no se detalla en la model card).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en RTX 4090: el artefacto pesa 13,93 GiB, por lo que cabe en 24 GB de VRAM junto con el `mmproj` de vision (0,9 GB) y deja margen para el contexto. Es el escenario principal declarado por el autor.
- Asistente multimodal de escritorio: al incluir torre de vision y preprocesadores de imagen y video, permite describir capturas, diagramas o fotogramas en una aplicacion local sin depender de la nube.
- Prototipado de agentes con decodificacion especulativa: el bloque MTP ajustado y DFlash2 reducen la latencia de generacion en NInfer-all, lo que resulta util para bucles de razonamiento multi-paso donde cada token cuenta.
- Evaluacion de tecnicas de cuantizacion: al conservar los bloques ggml originales y compararse con la variante GSQ-RCO IQ2_S del mismo autor (13,94 GiB), sirve para medir el impacto de distintas estrategias QAT sobre calidad y velocidad.
- Investigacion sobre arquitecturas hibridas: combina Gated DeltaNet y atencion dispersa QSA en un mismo modelo, lo que lo hace interesante para estudiar el equilibrio entre coste de contexto y calidad.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial, siempre que se cumplan las condiciones del motor NInfer-all.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor si aporta datos de velocidad comparativos: frente a la variante GSQ-RCO IQ2_S (mismo tamano, 13,93 frente a 13,94 GiB), este artefacto decodifica entre un 8 % y un 9 % mas lento sin drafters, a cambio de mantenerse mas cerca del modelo original. No se especifican tokens por segundo ni latencias absolutas.

## Requisitos de hardware
- VRAM estimada: 13,93 GiB de pesos mas 0,9 GB de torre de vision; con contexto y buffers de inferencia, el total ronda los 16-20 GB, por lo que encaja en GPUs de 24 GB.
- GPU recomendadas: RTX 4090 (objetivo declarado en los tags), y por extension cualquier GPU con 24 GB o mas como RTX 3090, RTX 4090, L40S, A100 o H100.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090; no cabe en GPUs de 12-16 GB sin descargar capas a RAM.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all), en binario desde GitHub releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream rechaza el archivo porque la familia de modelo y los formatos `gguf_*` solo existen en el fork. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras absolutas; solo la comparativa relativa del 8-9 % de decodificacion mas lenta sin drafters frente a GSQ-RCO IQ2_S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all | 35B totales / ~3B activos | No disponible | 8-9 % mas lento que GSQ-RCO IQ2_S sin drafters | Apache 2.0 | Solo NInfer-all |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | 35B totales / ~3B activos | No disponible | Referencia de velocidad; mismo tamano (13,94 GiB) | Apache 2.0 | Solo NInfer-all |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | GGUF estandar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Repositorio oficial de Qwen |

## Limitaciones y advertencias
- Dependencia total de NInfer-all: el NInfer upstream no soporta este archivo y los motores habituales (llama.cpp, vLLM, Ollama) no pueden cargarlo. Requiere la build compatible 2026-12-17.4 o la imagen Docker del fork.
- Cuantizacion muy agresiva: los expertos enrutados usan IQ2_XS, IQ2_S, IQ3_XXS y Q2_K, lo que puede degradar la calidad en tareas sensibles a precision, aunque el entrenamiento QAT mitiga el efecto.
- Sin benchmarks publicados: no hay datos objetivos de MMLU, HumanEval, GSM8K ni similares para validar la calidad frente al modelo original.
- Idiomas y contexto no documentados: la model card no especifica cobertura linguistica ni longitud de contexto.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion; al ser una cuantizacion de un modelo de terceros, hereda los riesgos del modelo base sin analisis adicional.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los componentes derivados (bloque MTP de fussraider, DFlash2 de OceanZ) antes de redistribuir.
- Proyecto mantenido por un unico autor con financiacion propia: el autor pide patrocinadores porque paga las GPUs de su bolsillo, lo que introduce riesgo de continuidad en el mantenimiento del fork y del artefacto.

## Enlaces
- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Variante GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Modelo base cuantizado: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bloque MTP ajustado: https://huggingface.co/fussraider/Qwen4-35B-A3B-MTP-Tuned
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
