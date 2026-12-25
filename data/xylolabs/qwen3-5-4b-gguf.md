# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen3.5-4B, desarrollado originalmente por Alibaba Qwen y convertido a llama.cpp por Xylolabs. El repositorio ofrece 18 variantes de cuantizacion (desde IQ1_S hasta Q8_0) junto con ficheros `mmproj` separados para el codificador de vision, permitiendo ejecutar el decodificador de texto en llama.cpp sobre CUDA, Metal o CPU. El modelo base cuenta con 4.205.751.296 parametros y una ventana de contexto configurable de hasta 32.768 tokens en la configuracion de ejemplo del autor.

La relevancia de esta publicacion radica en que pone a disposicion del ecosistema local un modelo de la familia Qwen3.5 —una arquitectura hibrida de Gated Delta Networks combinada con Mixture-of-Experts disperso y fusion temprana de tokens multimodales— en un formato optimizado para inferencia en hardware de consumo. La model card incluye una evaluacion detallada de divergencia KL frente a BF16 sobre WikiText-2, chat con plantilla Qwen y texto en coreano y codigo, lo que permite elegir la cuantizacion segun el presupuesto de memoria y el margen de degradacion aceptable.

Con licencia Apache 2.0, 38.109 descargas y actualizaciones recientes (24 de diciembre de 2026), el repositorio se posiciona como una opcion practica para desplegar un modelo conversacional multilingue con soporte de vision en entornos sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrida Gated Delta Networks + Mixture-of-Experts disperso (segun model card del modelo base) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama.cpp (`-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (rango 1.363 GB - 4.477 GB) |
| Idiomas soportados | en, ko (etiquetados en el repo); la model card del modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj Q8_0 y BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que combina Gated Delta Networks con Mixture-of-Experts disperso, disenada para reducir latencia y coste en inferencia de alto rendimiento. Incluye un codificador de vision entrenado con fusion temprana sobre tokens multimodales, lo que, segun la model card del base, alcanza paridad con Qwen3 y supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El decodificador de texto es el componente distribuido en estos GGUF; el codificador de vision se entrega aparte en ficheros `mmproj`.

El proceso de cuantizacion realizado por Xylolabs usa una importance matrix (`Qwen3.5-4B-Q4_K_M.imatrix.gguf`) y, segun el changelog del 17 de diciembre de 2026, reconstruyo 12 cuantizaciones de IQ1_S a Q4_K_S con tipos de tensor revisados y calibracion GPTQ. La evaluacion se hizo en NVIDIA H200 con llama.cpp `e4b620af` (`-ngl 99`) frente a BF16. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO, escalado de RL en entornos multiagente) se describen cualitativamente en la model card del base pero no se cuantifican en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat Qwen.
- Razonamiento y modo de pensamiento: la evaluacion del autor incluye 33 preguntas directas y 7 de razonamiento con etiquetas think.
- Vision: soportada al cargar un fichero `mmproj` adicional (`--mmproj mmproj-Qwen3.5-4B-Q8_0.gguf` o BF16).
- Programacion y generacion de codigo (evaluado en texto de codigo held-out).
- Multilingue: coreano e ingles etiquetados en el repo; 201 idiomas declarados para el modelo base.
- Compatible con `llama-server` y el ecosistema llama.cpp (CUDA, Metal, CPU); tag `endpoints_compatible`.
- Capacidades de agente y razonamiento multi-paso implicitas en la familia Qwen3.5 (escalado de RL en entornos multiagente segun la model card del base), aunque no hay evaluacion especifica en esta informacion.

## Casos de uso

- Asistente conversacional local en portatil o estacion de trabajo: con Q4_K_M (2.910 GB) o Q4_K_S (2.567 GB) se obtiene una divergencia KL inferior a 0.021 frente a BF16, adecuada para chat en tiempo real sobre `llama-server` sin GPU dedicada de datacenter.
- Atencion al cliente multilingue: el modelo base declara cobertura de 201 idiomas y el repo etiqueta ingles y coreano, permitiendo conversaciones multi-turno con 32.768 tokens de contexto para mantener historial y documentos de referencia.
- Analisis de imagenes combinado con texto: cargando el `mmproj` correspondiente se pueden procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Generacion asistida de codigo en editor: con cuantizaciones Q5_K_M o Q6_K (3.072 GB y 3.461 GB) la KL en texto de codigo held-out se mantiene por debajo de 0.0071, con latencia adecuada para autocompletado o chat de codigo.
- Despliegue en entornos con memoria muy limitada: las variantes IQ2_M (1.760 GB) o IQ3_M (2.169 GB) caben en GPUs de 4 GB o en CPU con RAM reducida, aceptando mayor divergencia KL (0.1786 y 0.0872 respectivamente).
- Prototipado de agentes con tool calling sobre llama.cpp: el tag `endpoints_compatible` y el soporte de `--jinja` en llama.cpp habilitan pipelines de agentes que ejecutan herramientas locales.
- Evaluacion comparativa de cuantizaciones: la tabla de KL por cuantizacion permite elegir la variante optima segun el presupuesto de VRAM en una integracion concreta.

## Benchmarks y rendimiento

La model card proporciona evaluacion de divergencia KL frente a BF16 en NVIDIA H200 con llama.cpp `e4b620af` (`-ngl 99`) y aciertos en 33 preguntas directas + 7 de razonamiento (BF16 obtiene 29 + 7):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Aciertos |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4.477 GB | 0.0017 | 0.0011 | 0.0010 | 29/33 + 6/7 |
| Q6_K | 3.461 GB | 0.0047 | 0.0032 | 0.0034 | 29/33 + 6/7 |
| Q5_K_M | 3.072 GB | 0.0077 | 0.0084 | 0.0071 | 29/33 + 6/7 |
| Q4_K_M | 2.910 GB | 0.0094 | 0.0090 | 0.0108 | 29/33 + 6/7 |
| IQ4_NL | 2.580 GB | 0.0219 | 0.0215 | 0.0235 | 30/33 + 6/7 |
| Q4_K_S | 2.567 GB | 0.0204 | 0.0207 | 0.0218 | 31/33 + 6/7 |
| IQ4_XS | 2.477 GB | 0.0230 | 0.0227 | 0.0237 | 30/33 + 5/7 |
| Q3_K_M | 2.293 GB | 0.0511 | 0.0673 | 0.0568 | 30/33 + 6/7 |
| IQ3_M | 2.169 GB | 0.0872 | 0.0948 | 0.0960 | 28/33 + 6/7 |
| IQ3_S | 2.146 GB | 0.0910 | 0.0962 | 0.0991 | 27/33 + 6/7 |
| IQ3_XXS | 1.949 GB | 0.1132 | 0.1449 | 0.1210 | 29/33 + 3/7 |
| Q2_K | 1.909 GB | 0.1472 | 0.1585 | 0.1628 | 28/33 + 5/7 |
| IQ2_M | 1.760 GB | 0.1786 | 0.1966 | 0.1968 | 29/33 + 7/7 |
| IQ2_S | 1.659 GB | 0.2798 | 0.3209 | 0.3159 | 28/33 + 2/7 |
| IQ2_XS | 1.637 GB | 0.2857 | 0.3970 | 0.3279 | 26/33 + 5/7 |
| IQ2_XXS | 1.520 GB | 0.3807 | 0.4882 | 0.4649 | 19/33 + 1/7 |
| IQ1_M | 1.430 GB | 1.1515 | 1.3484 | 1.6195 | 6/33 + 0/7 |
| IQ1_S | 1.363 GB | 1.7493 | 1.9556 | 2.4277 | 1/33 + 0/7 |

Las variantes por debajo de 4.5 bits por peso estan marcadas por el autor como destinadas a entornos con memoria limitada; IQ1_M e IQ1_S muestran degradacion severa (KL > 1.0 y muy pocos aciertos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead del contexto. Q4_K_M requiere ~2.9 GB de pesos; con contexto de 32.768 tokens hay que anadir la KV cache, no cuantificada por defecto en llama.cpp.
- GPU recomendadas: NVIDIA H200 es la plataforma usada para la evaluacion del autor; funciona tambien en cualquier GPU NVIDIA via CUDA, en Apple Silicon via Metal y en CPU.
- Cabe en GPU de consumo: si. Q4_K_M (2.910 GB) y Q4_K_S (2.567 GB) entran en GPUs de 4 GB o superiores (RTX 3050 6 GB, RTX 4060, RTX 4090); las variantes IQ3/IQ2 permiten 3-4 GB; Q8_0 (4.477 GB) cabe en 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 32768`), y por formato GGUF compatible con forks y wrappers basados en llama.cpp. La model card del modelo base indica compatibilidad de los pesos originales con Transformers, vLLM, SGLang y KTransformers, no aplicable a los GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor solo indica que Qwen3.5 busca alto rendimiento y baja latencia mediante la arquitectura hibrida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizado en GGUF | Vision | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-GGUF (este) | 4,20B | 32.768 (ejemplo) | Si (18 variantes) | Si (mmproj aparte) | Apache 2.0 |
| Qwen/Qwen3.5-4B (base BF16) | 4,20B | no disponible | No (Transformers) | Si (integrado) | Apache 2.0 |
| Qwen3-VL (referido por el autor) | no disponible | no disponible | no disponible | Si | no disponible |

El autor declara que Qwen3.5 supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual, pero no se aportan numeros concretos de esa comparacion en la informacion disponible. No se han identificado otros repositorios GGUF publicados de Qwen3.5-4B en los datos ofrecidos.

## Limitaciones y advertencias

- Riesgo de alucinacion estandar en modelos causales de 4B; el autor no publica evaluacion especifica de factualidad.
- Las cuantizaciones por debajo de 4.5 bpw (marcadas con asterisco en la tabla) degradan notablemente la calidad: IQ3_XXS, Q2_K e inferiores muestran KL crecientes y reduccion de aciertos; IQ1_M e IQ1_S son practicamente inservibles para razonamiento.
- La cuantizacion GGUF solo cubre el decodificador de texto; la vision requiere cargar un `mmproj` separado, por lo que sin ese fichero no hay capacidad multimodal.
- El repo etiqueta solo en y ko aunque el modelo base declara 201 idiomas; la calidad fuera de esos idiomas no esta verificada en este repositorio.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar el fichero `LICENSE` incluido y la licencia del modelo base.
- Requiere llama.cpp en el commit `cd959ba` o posterior; versiones anteriores pueden no interpretar correctamente los tipos de tensor revisados en el changelog del 17 de diciembre de 2026.
- Los datos de benchmark publicados son KL frente a BF16, no metricas absolutas de calidad (MMLU, HumanEval); no sustituyen una evaluacion propia en la tarea objetivo.
- No hay informacion sobre sesgos conocidos, toxicidad o datos de entrenamiento detallados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-gguf/
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio ggml-org/llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
