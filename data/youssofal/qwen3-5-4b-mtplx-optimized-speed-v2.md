# Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2

## Resumen

Qwen3.5-4B-MTPLX-Optimized-Speed-V2 es una cuantizacion optimizada del modelo Qwen/Qwen3.5-4B, publicada por el usuario Youssofal dentro del ecosistema MTPLX. No se trata de un modelo entrenado desde cero, sino de un paquete de pesos recalibrados que combina el modelo de lenguaje, el codificador de vision y una cabeza de prediccion multi-token (MTP) en una unica descarga de 4,52 GB. Su proposito es ejecutar Qwen 3.5 4B de forma local en Macs con Apple Silicon (M3, M4 y M5) con una perdida de cuantizacion muy reducida respecto al BF16 original.

El autor reporta una divergencia KL de 0,0029 y un 96,81% de coincidencia Top-1 frente al modelo base BF16, lo que supone una mejora sustancial respecto al pack "Optimized Speed" original (0,0803 de KL y 86,56% de Top-1). La propuesta incluye vision en BF16 completa (297 tensores) y decodificacion especulativa nativa mediante la cabeza MTP integrada, que propone hasta tres tokens por paso y los verifica con el modelo principal.

Es relevante porque demuestra un flujo de cuantizacion calibrada (rotacion de Hadamard con signo y ajuste por minimos cuadrados ponderados) orientado especificamente a hardware Apple y a un runtime propio (MTPLX), con soporte de servidor compatible con OpenAI y Anthropic para integrarse en herramientas de codificacion agente como Claude Code o Codex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision) con cabeza de prediccion multi-token; derivada de Qwen/Qwen3.5-4B |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 8 bits en atencion y proyecciones recurrentes, 4 bits afines en la cabeza MTP, BF16 en vision y proyeccion de entrada/normas de la MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx) |

Desglose de componentes del pack:

| Componente | Precision | Tamano |
|---|---|---|
| Modelo de lenguaje | Precision mixta con atencion y proyecciones recurrentes en 8 bits | 3,74 GB |
| Codificador de vision | BF16 | 0,67 GB |
| Cabeza MTP nativa | 4 bits afines con proyeccion de entrada y normas en BF16 | 0,09 GB |
| Total de la descarga | Paquete completo | 4,52 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo compacto de lenguaje y vision de Qwen orientado a chat, codigo y tareas de agente. Sobre esa base, el autor aplica un proceso de cuantizacion calibrada: una rotacion de Hadamard con signo y un ajuste por minimos cuadrados ponderados para reducir el error de redondeo en las capas feed-forward. Las capas mas sensibles a la cuantizacion se mantienen a mayor precision, mientras que la atencion y las proyecciones recurrentes se almacenan en 8 bits.

El pack incorpora ademas una cabeza de prediccion multi-token (MTP) nativa que propone hasta tres tokens por paso, verificados posteriormente por el modelo principal, lo que constituye una forma de decodificacion especulativa integrada. La vision se conserva en BF16 completa (297 tensores) y la proyeccion final del codificador sigue la rotacion del modelo de lenguaje. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredadas del modelo base Qwen 3.5 4B.
- Generacion de codigo, con soporte declarado para flujos de codificacion agente (Claude Code, Codex, OpenCode, Pi, Hermes).
- Vision e image-text-to-text: el pipeline declarado es image-text-to-text y se incluye el codificador de vision completo en BF16, lo que permite procesar capturas de pantalla e imagenes.
- Decodificacion especulativa mediante cabeza MTP integrada, con propuesta de hasta tres tokens por paso.
- Servidor local compatible con las APIs de OpenAI y Anthropic a traves de `mtplx serve`.
- Soporte de tool calling y function calling: no se detalla explicitamente en la model card, aunque las herramientas de agente mencionadas suelen requerirlo; no disponible como confirmacion directa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codificacion local en Mac: el pack esta pensado para integrarse con Claude Code, Codex u OpenCode mediante el servidor local de MTPLX, aprovechando la decodificacion especulativa para reducir la latencia en sesiones largas de generacion de codigo.
- Analisis de capturas de pantalla: al incluir el codificador de vision en BF16, el modelo puede describir o razonar sobre imagenes y screenshots en local, sin enviar datos a la nube.
- Chat conversacional privado en Apple Silicon: un unico paquete de 4,52 GB permite ejecutar un modelo 4B multimodal en un MacBook o Mac Studio con M3, M4 o M5, manteniendo los datos en el dispositivo.
- Prototipado de agentes con API compatible: `mtplx serve` expone endpoints compatibles con OpenAI y Anthropic, lo que facilita conectar frameworks de agentes existentes sin adaptar el codigo.
- Evaluacion de tecnicas de cuantizacion calibrada: el pack sirve como referencia practica de rotacion de Hadamard y ajuste por minimos cuadrados ponderados, con metricas de KL y Top-1 publicadas para comparar.
- Desarrollo offline en entornos sin conectividad: al ejecutarse localmente en macOS, es util para tareas de generacion de codigo y texto en equipos aislados o con requisitos de privacidad estrictos.
- Experimentacion con decodificacion especulativa: la cabeza MTP integrada permite medir el impacto de la prediccion multi-token en throughput sobre hardware Apple.

## Benchmarks y rendimiento

Calidad frente al modelo base BF16, medida sobre 10.240 posiciones de tokens reservadas en prosa, matematicas, Rust y uso de herramientas:

| Pack (Qwen 3.5 4B) | Divergencia KL | Coincidencia Top-1 |
|---|---:|---:|
| Upstream BF16 | 0,0000 | 100% |
| Optimized Speed | 0,0803 | 86,56% |
| Optimized Speed V2 (este pack) | 0,0029 | 96,81% |
| Optimized Quality | 0,0013 | 98,19% |

Velocidad medida en Apple M5 Max (GPU de 40 nucleos, 128 GB) con cache de prompt fria y modo Lossless; la prueba de codificacion genero los mismos 3.552 tokens en ambos motores:

| Pack (Qwen 3.5 4B BF16) | Motor | Decodificacion | Tiempo total |
|---|---|---:|---:|
| Optimized Speed V2 | MTPLX 3.0.1 | 138,9 tok/s | 25,69 s |
| Optimized Speed V2 (este pack) | MTPLX 3.1 development build | 212,2 tok/s | 16,87 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el paquete completo ocupa 4,52 GB en disco; en memoria, el modelo de lenguaje (3,74 GB), la vision (0,67 GB) y la cabeza MTP (0,09 GB) requieren al menos unos 5-6 GB de memoria unificada, mas el overhead del runtime (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: Apple Silicon M3, M4 y M5, incluidos MacBook Pro y Mac Studio; el autor cita explicitamente M5 Max con GPU de 40 nucleos y 128 GB.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se menciona soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime MTPLX (aplicacion de Mac y CLI `mtplx`), instalable via Homebrew (`brew install youssofal/mtplx/mtplx`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 212,2 tok/s de decodificacion y 16,87 s totales en M5 Max con la build 3.1 de MTPLX; 138,9 tok/s y 25,69 s con MTPLX 3.0.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-MTPLX-Optimized-Speed-V2 | 4B (no verificado) | no disponible | Si (BF16) | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Si | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-MTPLX-Optimized-Speed | 4B | no disponible | Si | Apache 2.0 | Hugging Face, runtime MTPLX |
| Qwen3.5-4B-MTPLX-Optimized-Quality | 4B | no disponible | Si | Apache 2.0 | Hugging Face, runtime MTPLX |

La comparativa se limita a los packs hermanos del mismo autor y al modelo base, ya que no se dispone de datos de rendimiento de modelos de terceros en la informacion proporcionada. En terminos de calidad, Optimized Quality obtiene mejor KL (0,0013) y Top-1 (98,19%) que este pack, mientras que Optimized Speed prioriza el menor tamano de descarga.

## Limitaciones y advertencias

- Es una cuantizacion, no el modelo original: introduce una divergencia KL de 0,0029 y un 3,19% de perdida de coincidencia Top-1 respecto al BF16, lo que puede afectar a tareas sensibles a la precision exacta.
- Dependencia del runtime MTPLX: el pack esta empaquetado para la libreria `mtplx` y no se documenta compatibilidad con vLLM, llama.cpp, Ollama u otros motores, lo que limita su portabilidad fuera de macOS y Apple Silicon.
- Plataforma restringida: orientado a Macs con M3, M4 y M5; no hay soporte declarado para GPU NVIDIA, AMD ni CPU generica.
- Idiomas soportados no disponibles: no se especifica la cobertura linguistica, por lo que no se puede garantizar un rendimiento uniforme fuera del ingles.
- Longitud de contexto no disponible: no se indica la ventana de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 4B; no se documentan evaluaciones de factualidad ni de sesgos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus derivados deben conservar los avisos correspondientes; conviene verificar las condiciones del modelo Qwen original.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion independiente de las metricas reportadas por el autor.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pack hermano Optimized Speed: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed
- Pack hermano Optimized Quality: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Quality
- Sitio de MTPLX: https://mtplx.com
