# WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all

## Resumen

Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all es una cuantizacion en un unico archivo del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario WaveCut. El paquete pesa 14,5 GB e incluye tres componentes comprimidos: el modelo de texto (3,3 bits por peso de media, 11,7 GB), la torre de vision y DFlash2, el modelo borrador que habilita decodificacion especulativa. Todos ellos se derivaron directamente de los pesos BF16 originales de Meta, no de otra cuantizacion.

El formato empleado es STQ (trellis-coded weight format del proyecto sushi), generado con el cuantizador OrbitQuant del autor, y solo es ejecutable con el runtime NInfer-all (libreria `ninfer`, con backend CUDA). El modelo procesa texto, imagenes y video, y con `--embedding-residency host` soporta 131.072 tokens de contexto con imagenes y borrador dentro de 16 GB de VRAM en Linux, medido en una RTX 4090.

Su relevancia radica en la relacion tamano-fidelidad: segun el autor, frente a nueve cuantizaciones alternativas, ninguna es a la vez mas pequena y mas cercana al modelo original en divergencia KL; solo Unsloth UD-Q3_K_XL (KL 0,026 frente a 0,035, 2,4 GB mas) y la version 4-bit de Meta (0,029, 4,7 GB mas) quedan mas cerca, a cambio de mayor peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal texto-imagen-video; incluye torre de vision y modelo borrador DFlash2 para decodificacion especulativa) |
| Parametros totales | 30.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (con `--embedding-residency host` en 16 GB); 65.536 en el ejemplo de despliegue estandar |
| Tipos de cuantizacion | STQ 3,3 bits por peso de media (texto 11,7 GB; archivo completo 14,5 GB / 13,50 GiB), precision mixta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer; un unico archivo `Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-ninferall-v4.ninfer`) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal de tipo image-text-to-text que acepta texto, imagenes y video. La cuantizacion conserva tres bloques dentro de un mismo archivo `.ninfer`: el modelo de texto (3,3 bits por peso de media, 11,7 GB), la torre de vision y el modelo borrador DFlash2 del release, tambien comprimidos. Los pesos se obtuvieron desde los BF16 originales de Meta.

La innovacion tecnica principal es el pipeline de cuantizacion: STQ, formato de pesos con codificacion trellis del proyecto sushi, generado con OrbitQuant. Al incluir el borrador DFlash2 en el mismo paquete se habilita decodificacion especulativa, lo que reduce la latencia de generacion. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto y comprension multimodal de imagenes y video (pipeline `image-text-to-text`).
- Decodificacion especulativa integrada mediante el modelo borrador DFlash2 incluido en el archivo.
- Ventana de contexto larga de hasta 131.072 tokens con imagenes y borrador en configuracion con residencia de embeddings en host.
- Control de esfuerzo de razonamiento en la API (`reasoning_effort: "low"` en el ejemplo de peticion).
- Servidor HTTP compatible con el endpoint `/v1/chat/completions` estilo OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y uso como agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes y video con contexto largo: el modelo acepta imagenes y video junto a texto y mantiene hasta 131.072 tokens de contexto, lo que permite analizar documentos visuales extensos o transcripciones de video con su material grafico asociado en una sola sesion.
- Generacion de texto asistida por razonamiento configurable: el parametro `reasoning_effort` permite ajustar el coste de computo segun la tarea, usando el nivel bajo para respuestas rapidas y niveles superiores para problemas complejos.
- Despliegue en estaciones de trabajo con GPU de 16 GB: el paquete completo cabe en una RTX 4090 con `--embedding-residency host`, lo que habilita prototipos de investigacion multimodal sobre hardware consumer.
- Inferencia de baja latencia con decodificacion especulativa: el borrador DFlash2 empaquetado acelera la generacion en modelos de 30B cuantizados a 3,3 bits, adecuado para demos interactivas y pilotos de producto.
- Integracion en servicios propios: NInfer-all expone una API compatible con OpenAI (`/v1/chat/completions`), de modo que aplicaciones existentes pueden sustituir el backend sin reescribir el cliente.
- Entornos contenedorizados reproducibles: la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` permite desplegar el modelo y su servidor en infraestructura aislada con `--gpus all`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad proporcionado es la divergencia KL respecto al modelo original BF16:

| Cuantizacion | Divergencia KL | Diferencia de tamano frente a esta version |
|---|---|---|
| WaveCut OrbitQuant STQ 3,3bit (esta) | 0,035 | referencia (texto: 11,7 GB) |
| Unsloth UD-Q3_K_XL | 0,026 | +2,4 GB |
| Release 4-bit de Meta | 0,029 | +4,7 GB |

Segun el autor, el texto cuantizado comprime 30B a 11,7 GB con un error menor que cualquier otra cuantizacion igual o mas pequena de las nueve comparadas.

## Requisitos de hardware

- VRAM: 16 GB suficientes bajo Linux con `--embedding-residency host` para 131.072 tokens de contexto con imagenes y borrador (medido en RTX 4090); la torre de vision queda en RAM del host. Sin esa opcion, el ejemplo recomendado es `--max-context 65536`.
- GPU recomendadas: RTX 4090 (medida por el autor); Pascal y Volta requieren la imagen Docker `cuda12.9` en lugar de `cuda13.4`.
- Para tarjetas de 24 GB, el autor recomienda su version OrbitQuant STQ 4bit (+2,6 GB, un tercio del error de KL).
- Despliegue: exclusivamente con el runtime NInfer-all (build posterior a 2026-12-27.17, rama master o releases; binarios para Linux y Windows) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 reduce la latencia segun el autor, pero no se publican cifras.
- Compatibilidad: `llama.cpp`, Ollama, vLLM y TGI no son compatibles con el formato `.ninfer`; el modelo indica explicitamente que solo se ejecuta en NInfer-all.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Fidelidad (KL) | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Este (WaveCut STQ 3,3bit NInfer-all) | 30B | 131.072 tokens | 14,5 GB (texto 11,7 GB) | 0,035 | Apache 2.0 | NInfer-all |
| Unsloth UD-Q3_K_XL | 30B | no disponible | +2,4 GB frente a este | 0,026 | no disponible | llama.cpp (GGUF) |
| Release 4-bit de Meta | 30B | no disponible | +4,7 GB frente a este | 0,029 | no disponible | no disponible |
| WaveCut OrbitQuant STQ 4bit NInfer-all | 30B | no disponible | +2,6 GB frente a este | un tercio del error de este | no disponible | NInfer-all |

Los tres primeros son cuantizaciones del mismo modelo base, por lo que comparten capacidades; la comparacion se centra en tamano, fidelidad y runtime.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el archivo `.ninfer` no se puede cargar en GGUF, vLLM, llama.cpp ni otros runtimes; ademas exige una build concreta (posterior a 2026-12-27.17) o compilar la rama master.
- La divergencia KL de 0,035 indica una deriva medible respecto a los pesos BF16 originales; tareas sensibles a precision (codigo, matematicas estrictas) deberian validarse contra el modelo original o la version 4bit.
- El rendimiento en contexto largo con imagenes depende de `--embedding-residency host` y de memoria del host; con 16 GB sin esa opcion el contexto se reduce.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la model card; se heredan los del modelo base de Meta.
- Idiomas soportados no documentados: no hay garantia de calidad fuera de los idiomas que maneje el modelo base.
- Licencia Apache 2.0 sobre la cuantizacion; conviene verificar los terminos del modelo base de Meta antes de uso comercial, ya que la card solo referencia la licencia de la cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente; las cifras de fidelidad son mediciones del propio autor con su propio runtime.
- El autor solicita patrocinio para costear las GPU del proyecto, lo que indica que el runtime depende de fondos externos para su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all
- Archivo de pesos: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-ninferall-v4.ninfer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version 4bit: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guia de Muse Glimmer en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#orbitquant-stq
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Contacto del autor: https://selit.ski/#contact
