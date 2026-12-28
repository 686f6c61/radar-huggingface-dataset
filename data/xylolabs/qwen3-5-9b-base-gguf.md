# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Qwen3.5-9B-Base-GGUF es la publicacion en formato GGUF de los pesos base de Qwen3.5-9B-Base, un modelo multimodal (texto e imagen) de 9.197 millones de parametros desarrollado originalmente por Qwen (Alibaba) y cuantizado por Xylolabs mediante un pipeline propio (repositorio tensix-bfp-gptq). El paquete incluye el fichero de texto `Qwen3.5-9B-Base-Q4_K_M.gguf` (5,780 GB) y un proyector multimodal `mmproj-Qwen3.5-9B-Base-Q8_0.gguf` para procesar imagenes con `llama.cpp`.

El modelo emplea una arquitectura hibrida con Gated Delta Networks (atencion lineal) combinadas con atencion gated clasica y una capa Mixture-of-Experts dispersa en el bloque FFN, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000. Esta pensado para fine-tuning, aprendizaje en contexto e investigacion, y su empaquetado en GGUF permite ejecutarlo en GPUs de consumo mediante `llama.cpp` manteniendo un 92,3 % de acuerdo en la prediccion del siguiente token top-1 respecto al modelo BF16 de referencia.

La relevancia practica de esta publicacion radica en la combinacion de contexto muy largo, entrada multimodal y un perfil de memoria contenido: con Q4_K_M cabe en 12 GB de VRAM con 128K de contexto y con el proyector Q8_0 necesita unos 12 GB para un contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated Delta Networks (atencion lineal), atencion gated y FFN con Mixture-of-Experts dispersa; encoder de vision con fusion temprana |
| Parametros totales | 9.197.093.888 (9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos de texto), proyector multimodal Q8_0 |
| Idiomas soportados | en, ko segun metadatos de esta ficha; la model card del modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-Base-Q4_K_M.gguf` y `mmproj-Qwen3.5-9B-Base-Q8_0.gguf`) |

Especificaciones adicionales del modelo base: dimension oculta 4096, 32 capas con layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), embedding de tokens de 248.320 (con padding), FFN de dimension intermedia 12288, 32 cabezas de atencion lineal para V y 16 para QK (dimension 128), 16 cabezas de atencion para Q y 4 para KV en la atencion gated (dimension 256, RoPE 64), MTP entrenado con multiples pasos.

## Arquitectura y entrenamiento

El modelo parte de una fundacion vision-lenguaje unificada con fusion temprana sobre tokens multimodales, lo que segun la card del modelo base le permite igualar a Qwen3 en razonamiento, codigo y agentes y superar a Qwen3-VL en benchmarks de comprension visual. El bloque central alterna capas de Gated DeltaNet (atencion lineal que busca reducir el coste de memoria y latencia frente a atencion cuadratica) con atencion gated estandar en una proporcion de 3 a 1, y cada bloque se completa con una FFN de tipo Mixture-of-Experts dispersa.

El entrenamiento se estructuro en pre-entrenamiento y post-entrenamiento. La informacion disponible menciona entrenamiento de refuerzo escalado en entornos de agentes masivos (millones de agentes) con distribuciones de tareas progresivamente mas complejas, y una infraestructura de RL asincrona. Las etiquetas think (control tokens de chat como `<|im_start|>` y `<|im_end|>`) se entrenaron para permitir PEFT tipo LoRA eficiente con la plantilla de chat oficial, reduciendo la necesidad de ajustar los embeddings. No se detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La cuantizacion de Xylolabs produce un GGUF Q4_K_M de 5,780 GB. Segun sus mediciones en WikiText-2, el fichero presenta una divergencia KL de 0,0245 y un acuerdo top-1 del 92,3 % frente al GGUF en BF16; en texto held-out, KL de 0,0279 y acuerdo top-1 del 92,3 %.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prefijos (`llama-completion` con fichero de prompt).
- Entrada de imagen mediante proyector multimodal Q8_0 y utilidad `llama-mtmd-cli` de `llama.cpp` (pipeline image-text-to-text).
- Modelo base preparado para fine-tuning y aprendizaje en contexto; no es un modelo instruct optimizado para dialogo directo.
- Tokenizador con vocabulario de 248.320 entradas y tokens de control compatibles con plantilla de chat oficial para LoRA/PEFT.
- Capacidades heredadas del modelo base: razonamiento, codigo, agentes y comprension visual.
- Contexto muy largo: 262.144 tokens nativos, ampliable hasta 1.010.000.
- MTP (multi-token prediction) entrenado con multiples pasos para acelerar decodificacion.
- Multilingue: metadatos en en y ko; el modelo base declara 201 idiomas y dialectos.

## Casos de uso

- Analisis de documentos extensos en local: con 262K tokens nativos de contexto el modelo puede resumir o extraer datos de libros tecnicos o informes completos en una sola pasada, dentro de los 12 GB de VRAM del Q4_K_M.
- Procesamiento de imagenes con descripcion o extraccion de contenido: combinando el GGUF de texto con el proyector Q8_0 y `llama-mtmd-cli` se pueden generar descripciones de capturas, diagramas o documentos escaneados en hardware de consumo.
- Base para fine-tuning con LoRA: al ser un modelo base con tokens de chat entrenados, es adecuado para especializacion PEFT en dominios como soporte tecnico o analisis juridico sin reentrenar embeddings.
- Investigacion en agentes y razonamiento multi-paso: la ventana de contexto amplia permite almacenar historiales largos y observaciones de entorno en experimentos de planificacion.
- Generacion de codigo asistida en pipelines locales: aunque es un modelo base, tras ajuste fino puede integrarse en flujos de autocompletado o revision en entornos sin conectividad.
- Experimentos de aprendizaje en contexto (few-shot): apropiado para evaluar tecnicas de prompting con muchos ejemplos sin reentrenamiento.
- Evaluacion comparativa de cuantizaciones: el paquete incluye graficos de KL y top-1 frente al BF16, util para estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la tabla comparativa contra BF16 por tamano de fichero:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 5,780 | 0,0245 | 92,3 % | 0,0279 | 92,3 % |

## Requisitos de hardware

- Q4_K_M con 128K de contexto: aproximadamente 12 GB de VRAM.
- Q4_K_M con proyector Q8_0 y 32K de contexto: aproximadamente 12 GB de VRAM.
- GPUs recomendadas: NVIDIA RTX 4090 / L40S / A100 / H100 y similares con 12 GB o mas de VRAM. El autor no especifica modelos concretos.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 5080) y con 12 GB exactos (RTX 3060 12 GB, RTX 4070 Ti). En GPUs de 8 GB no esta garantizado.
- Despliegue: `llama.cpp` desde el commit cd959ba o posterior; comandos `llama-completion` (texto) y `llama-mtmd-cli` (imagen). Otros runtimes GGUF como Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible. El modelo base incluye MTP multi-step, pero el paquete cuantizado no indica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-GGUF | 9,197B | 262.144 (hasta 1.010.000) | Apache 2.0 | GGUF Q4_K_M + proyector Q8_0 |
| Qwen/Qwen3.5-9B-Base (BF16) | 9B | 262.144 (hasta 1.010.000) | Apache 2.0 | Transformers, compatible con vLLM y SGLang |
| Qwen3 / Qwen3-VL | no disponible | no disponible | no disponible | no disponible |

La informacion disponible menciona comparaciones cualitativas del modelo base frente a Qwen3 y Qwen3-VL, pero no incluye cifras de rendimiento de esos modelos en esta ficha.

## Limitaciones y advertencias

- Es un modelo base (pre-entrenado), no instruct: no esta disenado para interaccion directa y puede responder de forma no alineada en tareas conversacionales.
- El acuerdo top-1 del 92,3 % respecto al BF16 implica una degradacion medible: aproximadamente 1 de cada 13 predicciones del siguiente token difiere del modelo original.
- La informacion disponible no especifica sesgos conocidos ni tasas de alucinacion del modelo base.
- Aunque la card del modelo base declara 201 idiomas, los metadatos de este paquete solo listan en y ko; el soporte real de espanol no esta confirmado en esta informacion.
- La cuantizacion Q4_K_M puede degradar especialmente tareas sensibles a precision numerica (matematicas, codigo) mas que la media de textos de WikiText-2.
- Requiere `llama.cpp` en un commit concreto o posterior (cd959ba) para cargar los ficheros correctamente.
- Licencia Apache 2.0 (permisiva, uso comercial permitido con atribucion), pero al derivar del modelo base de Qwen hay que respetar tambien los terminos del autor original.
- El uso de contexto de 128K exige 12 GB de VRAM solo para texto; con imagenes el presupuesto crece y puede forzar residencia parcial en CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog del modelo Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-gguf/
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- `llama.cpp` (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md
