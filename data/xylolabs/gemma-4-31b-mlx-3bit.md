# Xylolabs/gemma-4-31B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-31B-MLX-3bit` es una version cuantizada a 3 bits del modelo multimodal `google/gemma-4-31B` de Google DeepMind, publicada en formato MLX por Xylolabs (commit base `5bbc2fb1c1b2`). El modelo original pertenece a la familia Gemma 4, que procesa texto e imagen (con audio nativo en los tamanos E2B, E4B y 12B) y genera texto, con soporte de razonamiento configurable y function calling nativo. Esta release en concreto opera con la libreria `mlx` y esta pensada para entornos con memoria limitada: el repo ocupa 15,2 GB, por debajo del umbral de 4,5 bits por peso.

La relevancia practica esta en el compromiso entre huella de memoria y fidelidad al modelo BF16: segun la tabla de precision publicada por el autor, esta cuantizacion 3-bit obtiene una divergencia KL de 0,104 frente a BF16 en WikiText-2 con un 87,33% de acuerdo top-1, frente a 17,73 GB de la variante 4-bit (KL 0,0317, top-1 93,23%) y 32,60 GB de la variante 8-bit (KL 0,00209, top-1 97,67%). Es, por tanto, la opcion mas agresiva de ahorro de memoria de la serie, con una perdida medible de precision.

El contexto de la familia Gemma 4 alcanza 256K tokens en los modelos medianos (128K en los pequenos) e incluye atencion hibrida con ventana deslizante local y atencion global, sistema de prompts nativo con rol `system` y soporte declarado de mas de 140 idiomas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (ventana deslizante local intercalada con atencion global, ultima capa siempre global) |
| Parametros totales | 31B (heredados del modelo base `google/gemma-4-31B`; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de Gemma 4 (dato de familia; no se detalla por variante) |
| Tipos de cuantizacion | 3 bits (W3), con packing a menos de 4,5 bits por peso; la serie de Xylolabs incluye tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de Gemma 4 (no disponible desglose especifico para esta cuantizacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (15,19 GB) |
| Entrada / salida | image-text-to-text (entrada de texto e imagen, salida de texto) |
| Libreria de inferencia | mlx / mlx-lm |
| Tamano del repositorio | 15,2 GB |
| Fecha de creacion | 2026-12-08 |
| Fecha de actualizacion | 2026-12-24 |
| Descargas | 213 |

## Arquitectura y entrenamiento

El modelo base `gemma-4-31B` pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts (los cinco tamanos publicados son E2B, E4B, 12B, 26B A4B y 31B). Gemma 4 usa una atencion hibrida que intercala atencion de ventana deslizante local con atencion global completa y garantiza que la ultima capa sea global, lo que reduce el coste de memoria del contexto largo manteniendo acceso global en la salida. Incluye ademas soporte nativo del rol `system`, modos de razonamiento configurables y function calling nativo para flujos agenticos.

Esta release no es un entrenamiento nuevo: Xylolabs convierte y cuantiza los pesos de `google/gemma-4-31B` a 3 bits con su pipeline `tensix-bfp-gptq` y los empaqueta en formato MLX safetensors. No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF/DPO del modelo base; el informe tecnico esta referenciado como arXiv:2607.02770.

La evaluacion de precision de la cuantizacion se realizo con `mlx-lm` sobre NVIDIA H200 comparando contra BF16 en WikiText-2, chat y texto retenido ("held-out"), reportando divergencia KL y acuerdo top-1, mas una comprobacion de respuestas ("answer check", 7/7 en 3-bit y 6-bit).

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think segun la documentacion de Gemma 4).
- Entrada multimodal de imagen con soporte de relacion de aspecto y resolucion variables; el modelo base documenta video y audio nativo en E2B, E4B y 12B (no confirmado para el 31B en la informacion disponible).
- Generacion de codigo con mejoras notables en benchmarks de programacion segun Google.
- Function calling nativo y soporte de flujos agenticos y razonamiento multi-paso.
- Conversaciones estructuradas con rol `system` nativo.
- Multilingue: mas de 140 idiomas segun la familia Gemma 4.
- Ejecucion local en Apple Silicon mediante MLX, orientada a entornos con poca memoria unificada.

## Casos de uso

- Despliegue local en portatiles Apple Silicon con memoria unificada limitada: el objetivo de la cuantizacion 3-bit es el uso en entornos "memory-limited"; la release esta empaquetada para `mlx-lm` y ocupa 15,19 GB, por lo que cabe en maquinas con 24-32 GB de memoria unificada.
- Prototipado rapido de aplicaciones de razonamiento en macOS: con `mlx_lm.generate` se puede iniciar una generacion en un unico comando, lo que facilita pruebas de prompts y de modos de pensamiento sin infraestructura GPU.
- Asistentes de documentacion tecnica con imagenes: al ser un modelo image-text-to-text, permite describir capturas de pantalla, diagramas y tablas en informes internos ejecutandose localmente, sin enviar contenido sensible a la nube.
- Automatizacion agentica ligera: el modelo base incorpora function calling nativo y rol `system`, de modo que esta cuantizacion puede servir para experimentar con agentes multi-paso en local antes de escalar a hardware de servidor.
- Generacion de codigo en entornos aislados: util para asistentes de autocompletado o refactorizacion con datos que no pueden salir de la maquina, aceptando el coste de precision de la cuantizacion 3-bit.
- Analisis de texto multilingue: razonamiento y resumen sobre contenido en varios de los mas de 140 idiomas declarados para la familia, con la advertencia de que la cuantizacion 3-bit degrada mas el rendimiento que las variantes 4/6/8-bit.
- Evaluacion comparativa de cuantizacion: este repo resulta directamente util para medir la perdida de calidad frente a BF16 y frente a las variantes 4/6/8-bit de la misma serie usando las metricas KL y top-1 publicadas.
- Procesamiento por lotes en estaciones de trabajo con GPU discreta via MLX: el autor reporta mediciones en H200 con `mlx-lm`, lo que indica compatibilidad tambien en servidores con GPU, aunque el encuadre principal es Apple Silicon.

## Benchmarks y rendimiento

Datos de precision de cuantizacion publicados por el autor (medidos en NVIDIA H200 con `mlx-lm` frente a BF16; KL = divergencia Kullback-Leibler):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 15,19 GB | 0,104080 | 87,33% | 0,056169 | 90,75% | 0,114637 | 87,53% | 7/7 |
| Xylolabs MLX 4-bit | 17,73 GB | 0,031661 | 93,23% | 0,021049 | 94,20% | 0,032489 | 92,84% | no disponible |
| Xylolabs MLX 6-bit | 25,88 GB | 0,004053 | 97,15% | 0,002018 | 98,24% | 0,003243 | 97,22% | 7/7 |
| Xylolabs MLX 8-bit | 32,60 GB | 0,002090 | 97,67% | 0,001199 | 98,45% | 0,001777 | 97,94% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar de tarea (MMLU, HumanEval, GSM8K u otros). El autor referencia comparativas completas en su archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Memoria para los pesos: el repo ocupa 15,19 GB en 3-bit, por debajo de 4,5 bits por peso; a ello hay que sumar el coste del KV cache, que crece con el contexto y que no se puede estimar con los datos disponibles.
- Apple Silicon: es el destino natural del formato MLX; la cuantizacion 3-bit esta declarada para uso con memoria limitada, por lo que encaja en equipos con 24-32 GB de memoria unificada, eliminando (a este coste de precision) la necesidad de un 4-bit o 6-bit.
- GPU NVIDIA: el autor midio con `mlx-lm` sobre H200, aunque la informacion disponible no detalla tiempos de generacion ni throughput medidos (no disponibles).
- GPU de consumo: el dato de que el peso total sea de 15,19 GB lo hace compatible en principio con tarjetas de 24 GB (RTX 3090, RTX 4090) en el ecosistema MLX/GPU, pero no se aportan pruebas de rendimiento ni de que cualquiera de esas tarjetas haya sido probada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.server` seguramente para servidor, aunque no confirmado en la informacion). No se mencionan adaptaciones GGUF, vLLM, TGI, Ollama ni llama.cpp para esta release.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Tamano | Licencia | Precision frente a BF16 (WikiText-2 top-1) |
|---|---|---:|---|---:|---|---:|
| Xylolabs gemma-4-31B-MLX-3bit (este) | 31B | hasta 256K (familia) | MLX safetensors, 3-bit | 15,19 GB | Apache 2.0 | 87,33% |
| Xylolabs gemma-4-31B-MLX-4bit | 31B | hasta 256K (familia) | MLX safetensors, 4-bit | 17,73 GB | Apache 2.0 | 93,23% |
| Xylolabs gemma-4-31B-MLX-6bit | 31B | hasta 256K (familia) | MLX safetensors, 6-bit | 25,88 GB | Apache 2.0 | 97,15% |
| Xylolabs gemma-4-31B-MLX-8bit | 31B | hasta 256K (familia) | MLX safetensors, 8-bit | 32,60 GB | Apache 2.0 | 97,67% |
| google/gemma-4-31B (BF16) | 31B | hasta 256K (familia) | Safetensors BF16 | no indicado en la informacion | Apache 2.0 | referencia |

No se dispone en la informacion proporcionada de modelos comparables de otras series (por ejemplo, cuantizaciones GGUF de terceros o modelos de otro proveedor del mismo tamano y modalidad); por tanto, la comparativa se limita a las variantes de la propia serie.

## Limitaciones y advertencias

- Perdida de precision medible: la cuantizacion 3-bit rebaja el acuerdo top-1 con BF16 en WikiText-2 al 87,33% (frente a 93,23% en 4-bit y 97,67% en 8-bit) y aumenta la KL de 0,00209 a 0,104, lo que implica mas deriva distribucional en la generacion.
- Uso indicado por el autor: "for memory-limited use"; no es una release pensada para maxima calidad sino para maxima reduccion de huella.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasas de alucinacion especificas para esta cuantizacion; la degradacion de precision incrementa el riesgo respecto al BF16.
- Sesgos: no se documentan los sesgos del modelo base en la informacion disponible; deben consultarse las fichas de Gemma 4 y el informe tecnico.
- Cobertura de idiomas: los mas de 140 idiomas se acreditan a nivel de familia; el efecto de la cuantizacion 3-bit sobre lenguas de bajos recursos no esta medido y es previsible que sea mayor.
- Restricciones de licencia: la release se publica bajo Apache 2.0, pero la documentacion oficial de Gemma 4 enlaza a `ai.google.dev/gemma/docs/gemma_4_license`; conviene revisar los terminos de uso de Gemma antes de un despliegue comercial.
- Marmita de compatibilidad: esta release depende de la libreria MLX y no se ofrece en GGUF ni para motores como vLLM o TGI; su uso en servidores NVIDIA con `mlx-lm` solo esta documentado en las mediciones del autor, sin garantias de rendimiento.
- Sin datos de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que la evaluacion de calidad funcional queda pendiente.
- Recuento de parametros del repo sin verificar; el tamano de pesos y de VRAM debe inferirse del tamano del repo (15,2 GB) y no del recuento de parametros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Guia del model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-3bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
