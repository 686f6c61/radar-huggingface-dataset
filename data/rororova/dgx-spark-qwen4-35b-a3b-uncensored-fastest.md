# rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest

## Resumen

DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), publicada por el usuario rororova y empaquetada para ejecutarse en una unica maquina NVIDIA DGX Spark con GPU GB10. El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

El objetivo del repositorio no es ofrecer un modelo nuevo, sino un artefacto de despliegue: pesos en NVFP4 para los expertos enrutados, capas densas en FastQ de 4 bits, cache KV de 8 bits y un motor de inferencia (Infernix) afinado para GB10 con decodificacion especulativa mediante la cabeza MTP propia de Qwen4 y drafting por n-gramas. El resultado declarado es de 138 tokens por segundo en generacion de codigo con un solo usuario, frente a los aproximadamente 50 tok/s de llama.cpp con Q8_0 sobre el mismo modelo.

Es relevante ahora porque demuestra una via practica para servir un MoE de 35B multimodelo en hardware de escritorio profesional (GB10, 128 GB de memoria unificada) con una API compatible con OpenAI y en unos 25 minutos de puesta en marcha. El precio es un aumento medible de perplejidad (+1,7 %), documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal, cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B por token (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 4 bits en expertos enrutados con activaciones de 4 bits (A4=1); FastQ 4 bits (Hadamard, grupos de 16) en capas densas; cache KV de 8 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos propietarios del motor Infernix (repo de 43,1 GB); no se indica GGUF ni safetensors |
| Hardware objetivo | NVIDIA DGX Spark / GB10 (ASUS Ascent GX10, Dell Pro Max GB10) |
| API | Compatible con OpenAI en http://127.0.0.1:8000/v1 |
| Modalidad | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de pesos y unos 3B activos por token, e incorpora atencion lineal ademas de atencion estandar, un experto compartido y una cabeza de prediccion multi-token (MTP) que actua como modelo borrador para decodificacion especulativa. La variante Uncensored procede de OpenUncensored, que aplica una edicion de tipo abliteration sobre 78 tensores del modelo original para eliminar rechazos; segun la model card, el proceso de cuantizacion de este repositorio preserva esa edicion reemplazando unicamente esos 78 tensores.

El autor no documenta el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a Qwen4 y no se incluye en el repositorio. Lo que si se detalla es el proceso de cuantizacion: los expertos enrutados usan los pesos NVFP4 calibrados de RadixArk, con 26 capas de expertos recuantizadas con el mismo esquema (error 0,086, identico al de RadixArk), y las capas densas (atencion, atencion lineal, experto compartido y cabeza de salida) se cuantizan a 4 bits con rotacion de Hadamard en grupos de 16 para repartir valores atipicos. La innovacion de rendimiento es la combinacion de MTP, drafting n-gramas, cache KV de 8 bits y kernels ajustados a GB10.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion de codigo: 12 de 12 tareas de programacion superan sus tests unitarios a temperatura 0, segun el autor.
- Llamada a herramientas (tool calling / function calling): 4 de 4 llamadas correctas en las pruebas del autor.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Modo "uncensored": 0 de 8 rechazos en prompts limite que el Qwen original rechaza.
- Servidor compatible con OpenAI, apto para integracion con clientes y frameworks existentes.
- Decodificacion especulativa integrada (cabeza MTP mas n-gramas) para reducir latencia.
- Soporte multiusuario: el autor reporta 215 tok/s agregados con 4 usuarios en codigo.

## Casos de uso

- Asistente de codigo local: el modelo genera codigo y supera pruebas unitarias en el 100 % de las tareas reportadas; con 138 tok/s en codigo es viable como autocompletado o chat de programacion en una estacion de trabajo sin conexion a la nube.
- Agente con herramientas en local: al soportar function calling y una API compatible con OpenAI, puede conectarse a frameworks de agentes que ya hablan ese protocolo y ejecutar tareas de varios pasos sobre datos que no deben salir de la maquina.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas o documentos escaneados dentro de un flujo local.
- Laboratorio de seguridad y red teaming: la variante abliterated, con 0 de 8 rechazos en prompts limite, sirve para estudiar comportamiento sin filtros y evaluar riesgos de modelos sin alineamiento.
- Prototipado de productos sobre DGX Spark: el arranque en unos 25 minutos y la API compatible con OpenAI permiten levantar un entorno de pruebas completo en una sola maquina GB10.
- Investigacion sobre cuantizacion: el repositorio publica perplejidad, KL y tasa de acuerdo top-1 frente a la referencia de 16 bits, lo que lo convierte en un caso de estudio reproducible de cuantizacion NVFP4 con activaciones de 4 bits.
- Servicio multiusuario ligero: con 215 tok/s agregados en codigo para 4 usuarios, puede atender un equipo pequeno en tareas de codigo y prosa sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son de velocidad y de calidad de cuantizacion.

| Metrica | Este repo (1 usuario) | Fast + High Quality (1 usuario) | llama.cpp Q8_0 (1 usuario) |
|---|---:|---:|---:|
| Tokens/s en codigo | 138 | 112 | ~50 |
| Tokens/s en prosa | 115 | 96 | ~50 |
| Tokens/s tras documento de 8K | 121 | 96 | no disponible |
| Tokens/s con A4=0 | 126 (codigo) / 106 (prosa) | no disponible | no disponible |
| Total con 4 usuarios (codigo) | 215 | no disponible | no disponible |

| Build | Perplejidad | KL medio | Acuerdo top-1 |
|---|---:|---:|---:|
| Referencia (expertos NVFP4, resto 16 bits, KV 16 bits) | 4,712 | no disponible | no disponible |
| NVFP4 exacto + KV 8 bits (suelo) | 4,713 | 0,0112 | 96,1 % |
| Este repo | +1,7 % sobre referencia | no disponible | no disponible |

## Requisitos de hardware

- GPU: NVIDIA DGX Spark u otra maquina GB10 (ASUS Ascent GX10, Dell Pro Max GB10). No se contempla otro hardware.
- Sistema: DGX OS o Ubuntu 24.04 con driver CUDA 13.0 o superior.
- Disco: aproximadamente 48 GB libres (el repo pesa 43,1 GB).
- Memoria: aproximadamente 70 GB libres durante la ejecucion (memoria unificada del GB10, 128 GB en total).
- Usuario en el grupo docker; la instalacion no requiere sudo.
- Despliegue: motor Infernix en Docker, con scripts install.sh y serve.sh (start, stop, restart, status, logs).
- VRAM estimada en GPU discreta: no disponible; el modelo esta disenado para memoria unificada GB10.
- Latencia: servidor listo en 1-3 minutos tras el arranque; instalacion inicial de unos 20 minutos.
- Throughput: 138 tok/s en codigo y 115 tok/s en prosa con un usuario; 215 tok/s agregados con 4 usuarios en codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad en Spark | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B Uncensored, 4 bits) | 35B totales / 3B activos | no disponible | 138 tok/s (codigo) | apache-2.0 | Unica build con todo a 4 bits; +1,7 % perplejidad |
| Fast + High Quality (mismo modelo) | 35B / 3B | no disponible | 112 tok/s | apache-2.0 | Misma calidad que NVFP4 exacto, 19 % mas lento |
| Qwen4-35B-A3B en NVFP4 plano | 35B / 3B | no disponible | 78 tok/s | apache-2.0 | Expertos 4 bits, resto 16 bits |
| Qwen4-35B-A3B en llama.cpp Q8_0 | 35B / 3B | no disponible | ~50 tok/s | apache-2.0 | Buena calidad, mucho mas lento |
| Qwen4-35B-A3B en BF16 | 35B / 3B | no disponible | no disponible | apache-2.0 | 114 GB, apenas cabe en 128 GB |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- La variante uncensored elimina rechazos de seguridad: puede generar contenido danino, y su uso en produccion exige filtros y politicas propias.
- La cuantizacion introduce una deriva medible: +1,7 % de perplejidad (o +1,0 % con A4=0) frente a la referencia de 16 bits.
- Dependencia total del hardware GB10 y del motor Infernix: no hay pesos GGUF ni safetensors publicados, por lo que no se puede ejecutar en vLLM, llama.cpp u Ollama.
- La licencia apache-2.0 se declara en el repositorio, pero conviene verificar la licencia del modelo base y de la variante Uncensored antes de uso comercial.
- Riesgo de alucinacion no cuantificado; el autor no publica benchmarks de fidelidad.
- La longitud de contexto no se especifica; el rendimiento se mide tras un documento de 8K tokens, pero no se indica el maximo soportado.
- El repositorio tiene 61 descargas y 1 like, por lo que la validacion externa es practicamente inexistente; los datos de calidad y velocidad proceden del propio autor.
- La model card esta truncada en la informacion disponible; faltan los datos completos de perplejidad y KL de este build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
- Build Fast + High Quality: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release previo del mismo autor para DGX: https://huggingface.co/rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference
