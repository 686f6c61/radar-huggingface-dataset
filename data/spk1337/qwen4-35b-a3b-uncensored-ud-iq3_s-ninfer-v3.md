# SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3 es una cuantización dinámica en formato propietario `.ninfer` del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La ficha corresponde al autor SPK1337 y deriva del modelo base `synthetic0x/Qwen4-35B-A3B-Heretic`, un ajuste "abliterated" (sin mecanismos de rechazo) de la familia Qwen4.

El paquete está diseñado específicamente para inferencia local en GPUs Ada Lovelace (SM89, como la RTX 4090) mediante el runtime NInfer v3, que expone una API compatible con OpenAI. Incorpora decodificación especulativa nativa (MTP y DFlash2), una tabla Engram compartida para recuperación de contexto largo y soporte de visión.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con contexto declarado de hasta 204.800 posiciones en una única RTX 4090, algo inusual para este tamaño, a cambio de depender de un runtime y un formato de pesos no estándar (no es GGUF ni safetensors de Transformers).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 204.800 posiciones (contexto probado según el autor) |
| Tipos de cuantizacion | UD-IQ3_S (variante de esta ficha), UD-IQ4_XS con MTP Q5_K o Q8_0; DFlash2 en Q8_0; tabla Engram en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` nativo (no GGUF ni safetensors de Transformers) |

Otros datos técnicos relevantes:

| Componente | Detalle |
|---|---|
| Tamaño en disco (UD-IQ3_S + DFlash2 Q8_0 + visión) | 19,73 GB |
| Tamaño con Engram IQ4_NL | 31,25 GB |
| Tamaño con Engram Q8_0 | 41,49 GB |
| Runtime | NInfer v3 (v0.1.20, diciembre de 2026) |
| Plataformas | Windows y Linux, CUDA (SM89 / Ada Lovelace) |
| Modelo base | synthetic0x/Qwen4-35B-A3B-Heretic |
| Tamaño del repositorio | 160,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamaño. Sobre el modelo base se aplicó el ajuste Heretic V2 DenseOnly, descrito por el autor como un proceso de "abliteration" que elimina los mecanismos de rechazo del modelo original; los pesos resultantes están fusionados (merged), por lo que no se necesita ningún LoRA adicional.

La cuantización es dinámica de Unsloth (UD), con precisión mixta por tensor en lugar de un ancho de bits uniforme. El autor reporta una prueba de perplejidad sobre un corpus rápido con 5,3573 para IQ4_XS frente a 5,4397 para IQ3_S (aproximadamente un 1,5 % menor en IQ4_XS), lo que respalda IQ4_XS como punto de partida, aunque el propio autor advierte que no es prueba de una ventaja universal en tasa de acierto en código. Además del modelo objetivo, el paquete incluye decodificación especulativa nativa (MTP, multi-token prediction) y DFlash2 en Q8_0, una tabla Engram compartida para búsqueda de contexto y componentes de visión. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Programación y "agentic coding", con etiquetas específicas del autor para flujos de código con agentes.
- Uso de herramientas (tool calling / function calling) mediante API compatible con OpenAI.
- Razonamiento multi-paso y soporte de agentes.
- Visión: los paquetes incluyen componentes de visión ("Vision" en el nombre de los ficheros).
- Contexto largo: hasta 204.800 posiciones declaradas y probadas por el autor.
- Decodificación especulativa nativa (MTP y DFlash2) para acelerar la generación.
- Modo "uncensored": el ajuste Heretic V2 elimina los mecanismos de rechazo del modelo base.
- Capacidades multilingües: no disponible (no se declaran idiomas en la ficha).

## Casos de uso

- Asistente de programación local en una RTX 4090: el modelo puede integrarse en un IDE o en un flujo tipo "qwen-code" mediante la API compatible con OpenAI de NInfer, aprovechando sus ~3B parámetros activos para mantener latencia baja en un único GPU de consumo.
- Agentes de código multi-paso: con tool calling y contexto de hasta 204.800 posiciones, puede mantener el estado de una tarea larga (varios ficheros, historial de comandos y resultados de tests) sin truncar el contexto.
- Análisis de repositorios grandes: la tabla Engram y el contexto extendido permiten indexar y consultar código o documentación extensa en local, sin enviar datos a servicios externos.
- Procesamiento de documentos con visión: al incluir componentes de visión, puede extraer información de capturas, diagramas o PDF renderizados en flujos de automatización local.
- Generación de código sin restricciones de contenido: el ajuste "uncensored" es adecuado para entornos de investigación o red teaming donde se necesita que el modelo no rechace peticiones por política de contenido.
- Inferencia offline en estaciones de trabajo Windows o Linux: al no requerir conexión a la nube y usar un runtime nativo para SM89, encaja en entornos con requisitos de confidencialidad o sin acceso a internet.
- Evaluación comparativa de cuantizaciones: el paquete ofrece tres variantes (IQ3_S, IQ4_XS Q5_K, IQ4_XS Q8_0) y dos tablas Engram, lo que permite medir el compromiso entre precisión y memoria en un mismo hardware.

## Benchmarks y rendimiento

El autor publica datos de rendimiento medidos en una RTX 4090 con NInfer v0.1.20 (Windows, CUDA 13.4), sobre un corpus fijo de C++/CUDA con DFlash2 y búsqueda de contexto:

| Metrica | Valor |
|---|---|
| Prefill a 200K de contexto | 8.669,8 tok/s (mediana) |
| Decode a 200K de contexto | 531,3 tok/s (mediana) |
| Perplejidad IQ4_XS (corpus rápido) | 5,3573 |
| Perplejidad IQ3_S (corpus rápido) | 5,4397 |

El propio autor advierte que estas cifras provienen de una carga de trabajo fija y no garantizan el rendimiento en un flujo de agente real. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo UD-IQ3_S ocupa 19,73 GB en disco; con la tabla Engram IQ4_NL (11,52 GB) el paquete suma 31,25 GB, y con Engram Q8_0 (21,76 GB) alcanza 41,49 GB. El autor indica que los tamaños son en GB decimales en disco y no equivalen al uso de VRAM; la tabla Engram Q8_0 añade 10,24 GB de almacenamiento y aproximadamente esa misma demanda de RAM cuando está residente.
- GPU recomendadas: RTX 4090 (SM89, Ada Lovelace) es el objetivo principal y el hardware sobre el que se han medido los datos de rendimiento. No se documentan otras GPU.
- GPU de consumo: sí, está pensado para una única RTX 4090. No se especifica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: runtime NInfer v3 (repositorio `spk-c/ninfer-all-rtx4090`), con API compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.ninfer` no es compatible con GGUF ni con checkpoints de Transformers.
- Latencia y throughput: 8.669,8 tok/s de prefill y 531,3 tok/s de decode a 200K de contexto en RTX 4090, según el autor, en la carga de trabajo descrita.
- No se requiere desbloqueo de GPU: el autor indica que las GPU estándar mantienen las rutas de kernel normales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, el modelo se posiciona frente a otras variantes de la misma familia Qwen4-35B-A3B (como el modelo base `synthetic0x/Qwen4-35B-A3B-Heretic` sin cuantizar o el paquete `SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3` con IQ4_XS), pero no se han facilitado cifras que permitan compararlos en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El ajuste "uncensored" (Heretic V2) elimina los mecanismos de rechazo del modelo base; esto implica un riesgo elevado de generar contenido dañino o inapropiado y requiere controles externos en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual en la información disponible.
- El formato `.ninfer` es propietario y solo funciona con el runtime NInfer; no es portable a vLLM, llama.cpp, Ollama ni a la pila estándar de Transformers.
- La compatibilidad está limitada a GPUs SM89 (Ada Lovelace) según la documentación; no se garantiza funcionamiento en otras arquitecturas.
- La sustitución de la tabla Engram puede provocar una advertencia de compatibilidad esperada: que la geometría y las constantes hash coincidan no implica valores cuantizados idénticos.
- Los datos de rendimiento publicados corresponden a una carga de trabajo fija (corpus C++/CUDA) y el propio autor advierte que no garantizan el throughput en flujos de agente reales.
- No se declaran idiomas soportados; el comportamiento multilingüe no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden introducir obligaciones o riesgos adicionales no detallados en la ficha.
- El tamaño del repositorio (160,9 GB) implica un coste de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3
- Repositorio del runtime NInfer: https://github.com/spk-c/ninfer-all-rtx4090
- Última release estable: https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Sitio web del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Guía de configuración para Qwen4: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Benchmarks completos: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/performance/rtx4090-v020-qwen4-q8-device-2026-12-08.md
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Paquete relacionado con IQ4_XS: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Tabla Engram de referencia (WaveCut): https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3/tree/92204f96be61cf515011bebe002f70685f4e0f5c
