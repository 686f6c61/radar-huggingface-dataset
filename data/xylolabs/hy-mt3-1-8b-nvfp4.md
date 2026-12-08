# Xylolabs/Hy-MT3-1.8B-NVFP4

## Resumen

Hy-MT3-1.8B-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo tencent/Hy-MT3-1.8B, publicada por Xylolabs. El modelo base pertenece a la familia Hunyuan de Tencent y emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de aproximadamente 1.790 millones de parametros orientado a generacion de texto y conversacion. La cuantizacion la ha realizado Xylolabs mediante el toolchain ModelOpt de NVIDIA, con un pipeline propietario de GPTQ por bloques.

La relevancia de esta publicacion es practica: reduce el peso del modelo a 1,363 GB en FP4, lo que permite ejecutarlo en GPU de consumo con requisitos de VRAM muy contenidos. El checkpoint esta pensado para inferencia con vLLM 0.34.0 o superior usando el backend `modelopt_fp4`, y esta etiquetado como compatible con endpoints. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

No obstante, conviene ser cauto: la model card reporta una divergencia temprana respecto a BF16 en generacion greedy (3 y 7 tokens coincidentes en dos prompts de prueba) y una degradacion medible en KL y top-1 frente al modelo original. Es, por tanto, un checkpoint para prototipado y despliegues con restricciones de memoria, no para tareas que exijan fidelidad alta al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (4 bits), variantes W4A16 y W4A4; escalas de bloque con grupos de 16 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt, tag `nvfp4`, 8-bit en metadatos) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan v1, con 1.791 millones de parametros en precision completa. Xylolabs no ha reentrenado el modelo: ha aplicado una cuantizacion post-entrenamiento con ModelOpt NVFP4, usando Full-Hessian Block-OBS combinado con GPTQ intra-bloque y grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten escalas FP4 globales, un detalle de implementacion que evita inconsistencias numericas al ejecutar las capas fusionadas.

El checkpoint soporta dos modos de ejecucion. En W4A16 los pesos van en FP4 y las activaciones en BF16, lo que funciona en arquitecturas Hopper mediante `HummingNvFp4LinearKernel` (GEMM weight-only). En W4A4, pesos y activaciones se cuantizan a FP4, pero la aceleracion nativa requiere NVIDIA Blackwell. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Hy-MT3-1.8B.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`), pensada para servir via vLLM.
- Ejecucion con decodificacion greedy verificada por el autor (dos prompts, con divergencia temprana respecto a BF16).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no detalla idiomas.

## Casos de uso

- Prototipado rapido en GPU de consumo: con 1,363 GB de pesos, el modelo cabe en tarjetas de 8-12 GB y permite iterar sobre prompts y plantillas de chat sin aprovisionar hardware de datacenter.
- Servicio de generacion de texto a baja latencia en vLLM: el backend `modelopt_fp4` con W4A16 en Hopper reduce el ancho de banda de memoria frente a BF16, adecuado para cargas de chat con respuestas cortas.
- Clasificacion y etiquetado de texto por lotes: tareas de extraccion de entidades o categorizacion donde pequenas variaciones en la salida no comprometen el resultado.
- Generacion de resumenes y reescritura de documentos internos: el modelo puede procesar fragmentos de hasta 1024 tokens con la configuracion de ejemplo, suficiente para parrafos y secciones.
- Base para experimentos de cuantizacion: util como referencia para comparar W4A16 frente a W4A4 y medir el impacto de la cuantizacion de activaciones en Blackwell.
- Entornos de demostracion y evaluacion de agentes: al ser compatible con endpoints, se puede integrar en orquestadores de agentes para pruebas de flujo sin coste elevado de infraestructura.
- Fine-tuning ligero o adaptadores sobre el modelo cuantizado: no recomendado directamente sobre FP4, pero el checkpoint sirve para validar pipelines antes de pasar a BF16.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas por el autor con self-KL sobre WikiText-2, texto de chat y texto held-out.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 1,363 GB | 0,046486 | 88,48 % | 0,046118 | 89,36 % | 0,079130 | 86,68 % | 0,057245 | 18/33 |
| NVFP4 W4A4 | 1,363 GB | 0,139770 | 80,06 % | 0,139092 | 82,09 % | 0,217663 | 78,52 % | 0,165509 | 19/33 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La comparacion con GGUF se remite a BENCHMARKS.md del repositorio, pero no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB solo para pesos en FP4; con cache KV y overhead de runtime, el consumo real es mayor y depende de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: el tamano de pesos permite ejecucion en tarjetas de 8 GB o mas, aunque el soporte del kernel NVFP4 en GPUs consumer no esta documentado en la informacion disponible.
- Opciones de despliegue: vLLM 0.34.0 o superior con `--quantization modelopt_fp4`; no se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card solo indica que se ejecuto en Hopper y que genero texto coherente en dos prompts greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-NVFP4 | 1,79 B | no disponible | NVFP4 W4A16/W4A4 | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-1.8B (base) | 1,79 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de ~1-2 B en FP4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base en BF16: misma arquitectura y numero de parametros, pero el NVFP4 ocupa 1,363 GB y presenta una perdida de fidelidad cuantificada en la tabla anterior. No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de fidelidad: el KL medio es 0,057 en W4A16 y 0,166 en W4A4, con top-1 del 86-89 % y 78-82 % respectivamente; no es un reemplazo exacto del modelo BF16.
- Divergencia en generacion: en dos prompts greedy solo coincidieron 3 y 7 tokens antes de divergir del BF16, lo que sugiere alta sensibilidad en tareas de respuesta exacta.
- W4A4 requiere Blackwell para aceleracion nativa; en otras arquitecturas el modo no aporta la ventaja de rendimiento esperada.
- La configuracion de ejemplo limita `--max-model-len` a 1024; no se documenta la longitud de contexto real del modelo base.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificacion.
- Riesgo de alucinacion inherente a un modelo de 1,8 B, agravado por la cuantizacion agresiva a 4 bits.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la model card.
- Uso comercial permitido por Apache 2.0, pero conviene revisar las notices incluidas y la licencia de la revision upstream fijada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revision upstream fijada: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-1.8B/blob/3e6f986e50bc409f31168973183bf653b236174d/README.md
- Repositorio del toolchain de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4/blob/main/BENCHMARKS.md
