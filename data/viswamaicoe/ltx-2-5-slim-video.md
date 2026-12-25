# viswamaicoe/ltx-2.5-slim-video

## Resumen

LTX-2.5 slim (video-only) es una versión podada y cuantizada en fp8 del transformer destilado de LTX-2.5, el modelo de generación de vídeo de Lightricks. La publica el usuario viswamaicoe como derivado del modelo original, con el objetivo de reducir drásticamente los requisitos de memoria y disco para poder ejecutar generación de vídeo imagen-a-vídeo en equipos con 32 GB o menos de memoria, como un Mac con Apple silicon.

Frente al transformer original de 42 GB en bf16, esta versión ocupa 12,5 GB en fp8, elimina por completo la rama de generación de audio y prescinde del codificador de texto en tiempo de render: los prompts se pre-codifican fuera con Gemma 12B (24 GB) y se cargan como embeddings. Además, poda los MLP de los bloques 3 a 16 conservando entre el 25 y el 50 % de las neuronas según estadísticas de activación sobre 7 planos de ejemplo (escenas de aldea y arrozal), de forma que las neuronas retenidas concentran el 92-99,8 % del peso de salida de cada MLP.

Es relevante porque hace viable la inferencia de un modelo de vídeo de 22 000 millones de parámetros en hardware de consumo, a costa de restricciones severas: solo vídeo, prompts pre-codificados y calidad validada únicamente en las escenas de ejemplo. El repositorio contiene únicamente código de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (LTX-2.5 destilado, 22B) con MLP podados en bloques 3-16 y cuantización fp8; VAE de vídeo bf16 sin cambios |
| Parametros totales | 22 000 millones (denominación del fichero `ltx-2.5-22b-slim-video-mlptrim.safetensors`); recuento tras poda no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 para el transformer; bf16 para VAE de vídeo, VAE de audio y upscaler latente |
| Idiomas soportados | no disponibles (prompts de ejemplo en inglés) |
| Licencia | ltx-2.x-community-license (con restricciones de Attachment A; entidades comerciales con ≥ 10 M USD de ingresos anuales requieren licencia de pago de Lightricks) |
| Formato de pesos | safetensors (transformer fp8 de 12,5 GB, VAE vídeo 1,5 GB, VAE audio 0,4 GB, upscaler 1,0 GB, stub de Gemma 32 MB, embeddings de prompts 126 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión destilado (LTX-2.5 de Lightricks, denominación 22B) modificado en tres frentes: cuantización del transformer a fp8 (de 42 GB en bf16 a 12,5 GB), eliminación de la rama de audio y poda estructurada de los MLP de los bloques 3 a 16. La poda se derivó de estadísticas de activación calculadas sobre 7 planos de ejemplo (escenas de aldea y arrozal), seleccionando las neuronas que acumulan el 92-99,8 % del peso de salida de cada MLP; se conserva entre el 25 % y el 50 % de las neuronas por bloque.

No se ha realizado entrenamiento adicional: es un proceso de cuantización y poda sobre pesos ya entrenados del modelo destilado. Tampoco se ha re-entrenado el recuperador de calidad tras la poda. El listado de ficheros incluye un kernel de decodificación CUDA y parches de inferencia; el modelo se carga una vez por plano, se mantiene durante las 11 pasadas de denoising y se libera antes de la decodificación de vídeo, que constituye el pico de memoria. El codificador de texto Gemma 12B no se incluye: los prompts deben pre-codificarse con los ficheros completos de Lightricks/LTX-2.5 (`gemma4-12b-with-proj-ltx-2.5-bf16.safetensors` y el transformer destilado bf16) y pasarse mediante `--embeds-in`.

## Capacidades

- Generación de vídeo imagen-a-vídeo (pipeline `image-to-video`) a partir de prompts pre-codificados y keyframes opcionales.
- Renderizado de planos de vídeo musical definidos en un plan JSON (`shots` con `i`, `start`, `end`, `dur`, `prompt` y `key` opcional).
- Decodificación con kernel Triton en CUDA y `torch.compile`, desactivados automáticamente en máquinas sin CUDA.
- Ejecución en equipos con 32 GB o menos de memoria (medido en NVIDIA GB10 con 16,0 GB de pico).
- Se incluyen 10 prompts de ejemplo pre-codificados (`mac/o_maina_prompts.safetensors`) y un plan de ejemplo con keyframes.
- No genera audio: la rama de audio está eliminada.
- No acepta texto libre en tiempo de render: es obligatorio pasar embeddings pre-codificados.
- Capacidades multilingües y de tool calling: no disponibles (modelo de generación de vídeo sin soporte descrito).

## Casos de uso

- Renderizado de planos de vídeo musical en Mac con Apple silicon: el plan JSON define inicio, duración, prompt y keyframe por plano, y los scripts incluidos ejecutan el render con 16 GB de pico de memoria, encajando en el límite de 32 GB.
- Prototipado de ideas de vídeo en portátiles: con el transformer fp8 de 12,5 GB y sin codificador de texto en memoria, el flujo de trabajo cabe en hardware de consumo y permite iterar sobre planes y keyframes antes de pasar a producción con el modelo completo.
- Generación de vídeo de corta duración a partir de una imagen clave: el campo `key` del plan permite fijar el fotograma inicial y mantener la composición mientras el modelo genera el movimiento.
- Evaluación de poda y cuantización en un pipeline real: el repositorio permite reproducir el resultado de la poda (92-99,8 % del peso de salida de los MLP con el 25-50 % de neuronas) y medir el impacto visual en escenas nuevas.
- Procesamiento por lotes de planos independientes: cada plano se carga y libera el transformer de forma aislada, lo que facilita secuencias largas troceadas sin acumular estado en memoria.
- Experimentación con atención y decodificación en entornos CUDA: el script activa un kernel Triton de decodificación y `torch.compile` cuando hay CUDA, con un plano de 81 fotogramas renderizado en 42-53 s en una NVIDIA GB10.
- Integración en un flujo de previsualización: al requerir embeddings pre-codificados, se puede precalcular el trabajo del codificador de texto en una máquina con los ficheros completos y distribuir el render ligero a varias máquinas con 32 GB o menos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados son de inferencia, no de calidad: una medición en NVIDIA GB10 con configuración de Mac (sin compilación, decodificación eager) sobre un plano de 81 fotogramas arroja 16,0 GB de memoria pico (RAM + GPU) y 12,5 GB de lectura de disco por plano; con CUDA, kernel Triton y `torch.compile` activados, el mismo plano tarda 42-53 s. El autor indica que no se ha ejecutado todavía en un Mac real y que la velocidad en Apple silicon es desconocida.

## Requisitos de hardware

- Memoria pico medida: 16,0 GB (RAM + GPU) en NVIDIA GB10 con ajustes de Mac, sobre un plano de 81 fotogramas a la resolución del ejemplo.
- Disco: ~15,5 GB de repositorio; lectura de disco de 12,5 GB por plano (el transformer se carga una vez por plano y se libera antes de decodificar el vídeo, que es el pico).
- Equipos objetivo: máquinas con 32 GB o menos, incluidos Mac con Apple silicon; en MPS los pesos fp8 se guardan como bytes y se convierten en CPU.
- Consumer GPU: el autor no documenta pruebas en RTX 4090 u otras tarjetas; la única GPU mencionada es NVIDIA GB10. La viabilidad en consumer GPU no está confirmada.
- Aceleración CUDA: kernel Triton de decodificación y `torch.compile` se desactivan automáticamente en máquinas sin CUDA.
- Despliegue: scripts de inferencia propios sobre el código de Lightricks/LTX-2 (checkout fijado a `c3a7efb18256cba2d76cc32f5b47811d7c9ad642`, dependencias con `uv sync`; en macOS `natten` se omite automáticamente). No se documentan soportes en vLLM, llama.cpp, Ollama ni TGI.
- Pre-codificación de prompts: requiere una máquina aparte con `gemma4-12b-with-proj-ltx-2.5-bf16.safetensors` (~24 GB) y el transformer destilado bf16 completo.
- Latencia: 42-53 s por plano de 81 fotogramas en NVIDIA GB10 con CUDA; en Apple silicon, no disponible.

## Comparativa con modelos similares

| Modelo | Transformer | Audio | Text encoder en render | MLP bloques 3-16 | Licencia | Ejecución en ≤ 32 GB |
|---|---|---|---|---|---|---|
| LTX-2.5 distilled (Lightricks) | 42 GB bf16 | Sí | Gemma 12B (24 GB) | Completos | LTX-2.x Community License | No documentado; requiere los 42 GB más el codificador |
| LTX-2.5 slim video (este repo) | 12,5 GB fp8 | No (rama eliminada) | Ninguno (embeddings pre-codificados) | Podados al 25-50 % | LTX-2.x Community License (derivado) | Sí: 16,0 GB pico medidos en NVIDIA GB10 |
| Otros derivados cuantizados de vídeo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia cuantificable respecto al original es de 42 GB a 12,5 GB de transformer (-70 %), la eliminación de ~24 GB de codificador de texto en tiempo de render y la retirada completa de la rama de audio. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Calidad validada solo en las escenas de ejemplo: la poda se derivó de 7 planos de aldea y arrozal y el resultado se comparó a ojo con el modelo completo en esos planos, con pequeñas diferencias de movimiento; otros tipos de escena no se han probado.
- Eliminación del audio: el modelo no puede generar pistas de audio; la rama está retirada del repositorio.
- Sin codificador de texto: no admite prompts en texto en el momento del render. Cualquier prompt nuevo exige pre-codificarlo en una máquina con los ficheros completos de Lightricks/LTX-2.5 y el transformer bf16.
- No ejecutado en Mac real: el rendimiento en Apple silicon es desconocido; las medidas proceden de una NVIDIA GB10 con ajustes de Mac (sin compilación, decodificación eager).
- Cuantización fp8 con conversión en CPU bajo MPS: la ruta de Apple silicon implica conversión de bytes fp8 en CPU, sin datos de velocidad ni de posible degradación numérica.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: sin evidencia de uso comunitario ni validación independiente.
- Licencia restrictiva: LTX-2.x Community License con las restricciones de uso del anexo A; las entidades comerciales con ingresos anuales de 10 M USD o más necesitan licencia de pago de Lightricks. El fichero `NOTICE.md` documenta los cambios respecto al original.
- Contenido de ejemplo: el autor indica que los keyframes y prompts se generaron para el proyecto y no muestran personas reales; no se detallan sesgos ni riesgos de alucinación específicos del modelo de vídeo.
- Solo incluye código de inferencia: no hay scripts de entrenamiento, evaluación ni métricas de calidad publicadas.
- Riesgo de dependencia de versión: los scripts se probaron contra un commit concreto de Lightricks/LTX-2 (`c3a7efb`); otras versiones pueden romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/viswamaicoe/ltx-2.5-slim-video
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia (fichero en el repo): https://huggingface.co/viswamaicoe/ltx-2.5-slim-video/blob/main/LICENSE-2_x
- Repositorio de código de Lightricks: https://github.com/Lightricks/LTX-2
- Commit de referencia probado: `c3a7efb18256cba2d76cc32f5b47811d7c9ad642` en https://github.com/Lightricks/LTX-2
