# Thi2011/HPKIA-Qwen2.5-7B-p2

## Resumen

HPKIA-Qwen2.5-7B-p2 es un artefacto de cuantizacion publicado por el usuario Thi2011 que empaqueta los pesos del modelo Qwen2.5-7B-Instruct de Alibaba Qwen en un formato binario propietario denominado `.hpkia v2.0`. No se trata de un modelo entrenado desde cero, sino de una compresion del checkpoint original mediante el motor de referencia abierto HPKIA v2.0, que combina la transformada rapida de Walsh-Hadamard (FWHT128), cuantizacion vectorial residual asimetrica (RVQ) y un runtime Triton adaptado al hardware. El objetivo declarado es reducir el peso en disco hasta unos 4,34 GB para permitir la inferencia en GPUs de consumo con 8 GB de VRAM.

El modelo subyacente, Qwen2.5-7B-Instruct, es un transformer denso de 7.600 millones de parametros con atencion por grupos de consultas (GQA) y una ventana de contexto nativa de 32.768 tokens, ampliable a 131.072 mediante configuracion. La contribucion de esta ficha es, por tanto, el perfil de compresion `p2`, que aplica FP8 a las proyecciones de atencion y RVQ con G=4 y L=2 a las capas feed-forward, reservando L=3 para el bloque 0 y la capa de salida.

La relevancia actual del artefacto es limitada pero informativa: demuestra una via de despliegue de modelos de 7B en hardware modesto (el autor reporta 29,5-30,1 tok/s de decodificacion en una RTX 5060 de 8 GB bajo Windows WDDM) sin recurrir a GGUF ni a llama.cpp. La ficha debe leerse con cautela: el repositorio no incluye model card detallada, no hay benchmarks estandar publicados y el formato requiere el runtime especifico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Qwen2), atencion GQA, RoPE; comprimido con FWHT128 + RVQ asimetrica |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 configurables en el modelo base; el runtime HPKIA reporta pruebas con max_seq=8192 |
| Tipos de cuantizacion | Perfil p2: FP8 en atencion + RVQ G=4 L=2 en FFN (L=3 en bloque 0 y salida); KV cache en BF16 o FP8 |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base (multilingue, con especial enfasis en ingles y chino) |
| Licencia | Apache-2.0 (motor y pesos base; los pesos derivados conservan la licencia del modelo original) |
| Formato de pesos | Cartucho binario `.hpkia` v2.0 (sin pickle, compatible con mmap); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct sigue la arquitectura Qwen2: transformer decoder-only con 28 capas, atencion por grupos de consultas (GQA) con 28 cabezas de consulta y 4 de clave/valor, normalizacion RMSNorm pre-atencion, activacion SwiGLU en el FFN y embeddings de posicion rotatorios (RoPE). El entrenamiento original de Qwen2.5 combino preentrenamiento sobre aproximadamente 18 billones de tokens con una fase de ajuste supervisado y optimizacion por preferencias (DPO), segun la documentacion publica de Alibaba Qwen.

La innovacion de este artefacto no reside en el entrenamiento sino en la compresion. HPKIA v2.0 aplica una transformada rapida de Walsh-Hadamard de bloque 128 (FWHT128) para rotar la base de los tensores y reducir la curtosis de las activaciones, seguida de cuantizacion vectorial residual asimetrica (RVQ) con G=4 grupos y L=2 niveles de residual en las capas feed-forward, y L=3 en el bloque 0 y la capa de salida para preservar la fidelidad en los extremos de la red. Las proyecciones de atencion se almacenan en FP8. El runtime asociado esta escrito en Triton y ajusta dinamicamente la configuracion de KV cache (BF16/FP8) y el modo de prefill (Full o Chunk512). No se documenta en la model card ningun proceso de destilacion, calibracion con datos ni evaluacion de la perdida de calidad respecto al checkpoint original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados de Qwen2.5-7B-Instruct.
- Razonamiento matematico basico y deteccion de premisas falsas (el autor reporta pruebas cualitativas con resultados exactos).
- Recuperacion exacta de informacion en contexto largo (needle retrieval verificado a 8.192 tokens segun la model card).
- Generacion de codigo y soporte de tool calling / function calling, siempre que el runtime HPKIA preserve el chat template de Qwen2.5.
- Capacidades multilingues del modelo base (no verificadas en esta compresion).
- Modo de prefill configurable (Full o Chunk512) para gestionar picos de memoria.
- No se documenta soporte de vision, audio ni un modo de razonamiento explicito con etiquetas think en la model card.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 8 GB: el cartucho de 4,34 GB permite cargar un modelo de 7B en una RTX 3060, 4060 o 5060, algo inviable con el checkpoint BF16 original (unos 15 GB).
- Asistente de codigo en local para equipos con hardware limitado: el modelo base destaca en generacion de codigo y el runtime Triton ofrece un CLI de chat listo para usar sin infraestructura adicional.
- Procesamiento de documentos con contexto medio: el runtime admite max_seq=8192 con KV cache en BF16, suficiente para resumir contratos, informes o articulos tecnicos en una sola pasada.
- Prototipado de agentes con tool calling: Qwen2.5-7B-Instruct soporta function calling de forma nativa y el formato comprimido mantiene la interfaz de chat, lo que facilita integrarlo en pipelines de agentes ligeros.
- Investigacion sobre cuantizacion: el artefacto sirve como banco de pruebas reproducible para estudiar el impacto de FWHT + RVQ frente a tecnicas como GPTQ, AWQ o GGUF K-quants.
- Educacion y demos offline: al ser un unico fichero binario con mmap, se puede distribuir en entornos sin conectividad y arrancar con un solo comando.
- Evaluacion comparativa de runtimes: util para medir throughput y latencia de un motor Triton propietario frente a vLLM, llama.cpp u Ollama con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de velocidad y pruebas cualitativas:

| Metrica | Valor reportado | Entorno |
|---|---|---|
| Decodificacion | 29,5 - 30,1 tok/s | RTX 5060 8 GB, Windows WDDM, max_seq=8192, KV BF16 |
| Aritmetica paso a paso | Exacta (10 motos, 8 carros) | Suite cualitativa CLI |
| Deteccion de premisa falsa | Exacta (0 litros) | Suite cualitativa CLI |
| Needle retrieval | Exacto (14 mm, Lote 412) | Suite cualitativa CLI |
| Tamano del cartucho | 4.338,25 MB | Fichero qwen25_7b_p2.hpkia |

No se aportan datos de prefill, latencia de primer token ni comparacion con el modelo base sin comprimir.

## Requisitos de hardware

- VRAM estimada: unos 4,5 GB para los pesos del cartucho; con KV cache BF16 a 8.192 tokens y overhead del runtime, el consumo total ronda los 6-7 GB, lo que encaja en GPUs de 8 GB.
- GPU recomendadas: RTX 5060 8 GB (configuracion validada por el autor), RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas, siempre que se use el runtime HPKIA v2.0 (no es compatible con llama.cpp, Ollama ni vLLM).
- Opciones de despliegue: exclusivamente el motor HPKIA v2.0 (`python -m engine.v2_triton chat` o `bench`); requiere clonar el repositorio, instalar con `pip install -e .` y disponer de Triton.
- Latencia y throughput: 29,5-30,1 tok/s de decodificacion en RTX 5060 8 GB; no se reportan datos de prefill ni de otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen2.5-7B-p2 | 7,6 B | 32.768 (runtime probado a 8.192) | `.hpkia` 4,34 GB | Apache-2.0 | HF, runtime propio |
| Qwen2.5-7B-Instruct (original) | 7,6 B | 32.768 (131.072 configurables) | safetensors ~15 GB | Apache-2.0 | HF, vLLM, TGI, llama.cpp |
| Qwen2.5-7B-Instruct GGUF Q4_K_M | 7,6 B | 32.768 | GGUF ~4,7 GB | Apache-2.0 | HF, llama.cpp, Ollama |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | safetensors ~14,5 GB | Apache-2.0 | HF, amplio soporte |

La comparativa relevante es con las cuantizaciones GGUF Q4_K_M y AWQ/GPTQ del mismo Qwen2.5-7B-Instruct: ofrecen tamanos similares (4-5 GB) pero con ecosistema de despliegue mucho mas amplio (llama.cpp, Ollama, vLLM, TGI). El artefacto HPKIA solo es competitivo si se valora el runtime Triton especifico o se investiga la tecnica FWHT + RVQ.

## Limitaciones y advertencias

- Sin evaluacion de calidad publicada: no hay datos que cuantifiquen la perdida de precision frente al checkpoint BF16 original; las pruebas del autor son cualitativas y de alcance reducido.
- Ecosistema cerrado: el formato `.hpkia` solo se carga con el motor HPKIA v2.0, lo que descarta vLLM, TGI, llama.cpp, Ollama y cualquier herramienta estandar de serving.
- Madurez del proyecto: repositorio con 0 descargas y 0 likes en el momento de la consulta; el runtime y el formato deben considerarse experimentales.
- Riesgo de alucinacion: inherente a Qwen2.5-7B-Instruct y potencialmente agravado por la compresion RVQ, sin medicion disponible.
- Sesgos: los del modelo base (sesgos de genero, culturales y linguisticos del corpus de Alibaba Qwen), no reevaluados en esta version.
- Idiomas: la model card no declara cobertura linguistica; la calidad en castellano depende del modelo base y no ha sido verificada tras la compresion.
- Contexto practico: aunque el modelo base soporta 32.768 tokens, el autor solo valida 8.192; a mayor longitud el KV cache BF16 puede exceder los 8 GB de VRAM.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar que la redistribucion del cartucho comprimido cumpla las condiciones del modelo base y del motor.
- Soporte y mantenimiento: sin garantias de actualizacion, issues resueltos ni compatibilidad futura con versiones de Triton o drivers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-7B-p2
- Motor HPKIA v2.0 (GitHub): https://github.com/thiag02011/HPKIA
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
