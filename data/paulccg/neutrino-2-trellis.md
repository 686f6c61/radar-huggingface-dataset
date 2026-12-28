# paulccg/Neutrino-2-Trellis

## Resumen

Neutrino-2-Trellis es una cuantización en formato GGUF del modelo Neutrino-2, desarrollado por Fermion Research y convertido de forma independiente por el usuario paulccg. El objetivo de esta conversión es reducir drásticamente los requisitos de memoria del modelo original: el archivo GGUF ocupa unos 5,23 GB frente a los 18,65 GB de la versión Q5_0 para llama.cpp estándar, lo que permite ejecutarlo en equipos con 8 GB de RAM y CPU x86-64.

El modelo emplea una arquitectura de mezcla de expertos (mixture-of-experts) según las etiquetas del repositorio, con 1.671.217.392 parámetros de pesos completos según los metadatos del Hub. La cuantización Trellis está pensada para inferencia en CPU con instrucciones AVX2, FMA, F16C y SSE4.2, y requiere una compilación personalizada de llama.cpp o los binarios empaquetados por el autor de la conversión.

Su relevancia radica en hacer viable un modelo de algo más de 1.600 millones de parámetros en hardware de consumo sin GPU, con soporte opcional de Vulkan y de entrada de imagen mediante un proyector multimodal Inkling 2 Mini Q8_0. Es un ejemplo de cuantización agresiva orientada a portabilidad y despliegue local en Linux.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (según etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 1.671.217.392 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens según estimaciones de RAM del autor; no se ha verificado la precisión en contexto largo |
| Tipos de cuantizacion | Trellis (formato propietario de esta conversión); soporte de caché KV F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (5.230.688.960 bytes, 5,23 GB); requiere build personalizado de llama.cpp o binarios del autor |

## Arquitectura y entrenamiento

El modelo base, FermionResearch/Neutrino-2, se describe en las etiquetas del repositorio como una arquitectura de mezcla de expertos (mixture-of-experts) con el identificador interno "inkling2-loop". No se dispone de información detallada sobre el número de expertos, los parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documenta el número de tokens utilizados en el preentrenamiento.

La innovación principal de esta ficha concreta es la cuantización Trellis, una técnica de compresión aplicada por el autor de la conversión que reduce el peso del archivo a 5,23 GB, aproximadamente un 72 % menos que la versión Q5_0 de 18,65 GB. Esta cuantización exige un runtime modificado de llama.cpp con kernels optimizados para CPU x86-64 con AVX2, FMA, F16C y SSE4.2, distribuido en un paquete de 9,16 MB. También existe un kit Vulkan de 22,65 MB para descarga parcial de capas a GPU.

## Capacidades

- Generación de texto conversacional en inglés (único idioma verificado en las pruebas del autor; otros idiomas no disponibles).
- Razonamiento aritmético básico: el autor verifica que responde correctamente a "17 + 25" con el resultado 42.
- Modo de razonamiento configurable: el lanzador desactiva "thinking" por defecto, lo que implica que el modelo lo soporta mediante la etiqueta think.
- Entrada de imagen: mediante el proyector multimodal Inkling 2 Mini Q8_0 (346 MB adicionales), el autor reporta 16 aciertos de 16 en imágenes simples de dígitos, formas, colores y gráficos de barras.
- Servidor local de API compatible con endpoints en `127.0.0.1:8080` (sin autenticación).
- Ejecución en CPU sin GPU y opción de descarga de capas a GPU mediante Vulkan.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes multi-paso.

## Casos de uso

- Inferencia local en equipos con poca memoria: con 8 GB de RAM y aproximadamente 2 GB reservados al sistema, el autor estima que el modelo cabe a 32K de contexto usando caché KV Q8_0, lo que lo hace apto para estaciones de trabajo modestas sin GPU.
- Asistente conversacional offline: el binario incluye modo chat interactivo y servidor de API local, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a servicios externos.
- Procesamiento de documentos o chats de contexto medio: con 8.192 tokens de contexto el modelo requiere unos 5.639 MiB de RAM con caché F16, suficiente para conversaciones multi-turno o resúmenes de documentos de longitud moderada.
- Clasificación y descripción de imágenes simples: con el proyector Inkling 2 Mini Q8_0 puede leerse como componente de pipelines de visión básica (detección de dígitos, formas, colores y gráficos de barras) en entornos sin GPU.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye utilidades de verificación (`--verify`), pruebas de velocidad y calculadora de requisitos de RAM, útiles para investigadores que comparan esquemas de cuantización.
- Despliegue en contenedores Linux ligeros: el paquete CPU (9,16 MB) requiere solo glibc 2.34 o superior, libstdc++ y libgomp, lo que facilita integrarlo en imágenes Docker mínimas basadas en Ubuntu 22.04.
- Experimentación con aceleración Vulkan en GPUs de gama integrada: existe un port independiente de Daniel Oliveira con resultados reportados en una Radeon 8060S, útil para probar descarga de capas a GPU en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Los únicos datos de rendimiento cualitativo aportados por el autor son pruebas funcionales: respuesta correcta a una suma simple, 16 de 16 aciertos en imágenes sencillas y mediciones de memoria estimadas con `llama-fit-params` (5.443 MiB a 2K, 5.639 MiB a 8K, 6.409 MiB a 32K y 9.474 MiB a 131K con caché F16). No se han publicado cifras de throughput en tokens por segundo ni de latencia.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución CPU; con Vulkan se puede descargar parcialmente a GPU, aunque el autor no proporciona cifras de VRAM necesaria.
- RAM estimada para CPU con el archivo de 5,23 GB: 5.443 MiB a 2K de contexto, 5.639 MiB a 8K, 6.409 MiB a 32K y 9.474 MiB a 131K, con caché KV F16. Con caché Q8_0 a 32K la estimación baja a 5,70 GiB.
- CPU compatibles: x86-64 con AVX2, FMA, F16C y SSE4.2. Sistema operativo Linux con glibc 2.34 o superior. No se documenta soporte para Windows, macOS ni ARM.
- GPU recomendadas: no disponible. El autor ha probado Vulkan únicamente con el driver software sobre CPU (140 casos no soportados, 4.862 MiB de pesos permanecen en CPU). Un tercero reporta resultados en una Radeon 8060S.
- Cabe en equipos de 8 GB de RAM con precauciones: el autor indica que con 32K y Q8_0 quedan unos 0,30 GiB de margen tras descontar buffers, tokenizador, sistema operativo y aplicaciones.
- Opciones de despliegue: binarios empaquetados `neutrino-linux-avx2` (9,16 MB) y `neutrino-vulkan` (22,65 MB); build personalizado de llama.cpp desde el repositorio `paul-cch/which-gguf`; no es compatible con llama.cpp estándar ni con Ollama, vLLM o TGI sin modificaciones.
- Latencia y throughput: no disponibles. El autor ofrece una página de pruebas de tiempo en CPU, pero no publica cifras en la información suministrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-2-Trellis | 1.671.217.392 | Hasta 131.072 (no verificado en largo) | Sin benchmarks publicados; requiere build personalizado | Fermion Community License 1.1 | GGUF 5,23 GB en Hugging Face |
| Neutrino-2-GGUF Q5_0 | No disponible | No disponible | Sin benchmarks publicados; funciona con llama.cpp estándar | Fermion Community License 1.1 | GGUF 18,65 GB en Hugging Face |
| Neutrino-2 original (FermionResearch) | No disponible | No disponible | Sin benchmarks publicados | Fermion Community License 1.1 | Hugging Face (formato original) |

No se dispone de datos suficientes para comparar el rendimiento de Neutrino-2-Trellis con modelos de la misma categoría. La principal diferencia documentada entre las variantes es el tamaño del archivo (5,23 GB frente a 18,65 GB) y la necesidad de un runtime personalizado frente a llama.cpp estándar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta análisis de sesgos ni evaluación de seguridad.
- Riesgo de alucinación: no cuantificado. La única prueba de razonamiento documentada es una suma simple; no hay evaluación de fidelidad en tareas complejas.
- Contexto largo no verificado: el autor indica explícitamente que no ha probado la precisión en contexto largo, por lo que los 131.072 tokens son una estimación de memoria, no una capacidad validada.
- Idiomas: no se especifican idiomas soportados; las pruebas del autor son en inglés. No hay evidencia de buen rendimiento en castellano.
- Licencia: Fermion Community License 1.1. El autor recomienda leerla antes de usar el modelo. No se ha verificado en esta ficha si permite uso comercial; debe consultarse el archivo LICENSE.md del repositorio.
- Restricción de runtime: el archivo GGUF no es compatible con llama.cpp estándar; requiere binarios específicos o una compilación personalizada, lo que limita la portabilidad.
- Seguridad del servidor local: el modo servidor en `127.0.0.1:8080` no tiene autenticación; el autor recomienda mantenerlo local.
- Compatibilidad limitada: solo Linux x86-64 con AVX2, FMA, F16C y SSE4.2; no hay paquetes para Windows, macOS ni ARM.
- Cuantización agresiva: la reducción de 18,65 GB a 5,23 GB implica una pérdida de calidad no cuantificada frente al modelo original; no hay evaluación de la degradación.
- El autor no ha probado Vulkan en una GPU física; solo con driver software.
- Modelo con muy poca adopción en el Hub (1 like), lo que reduce la confianza en el mantenimiento y la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Neutrino-2-Trellis
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Versión Q5_0 para llama.cpp estándar: https://huggingface.co/paulccg/Neutrino-2-GGUF
- Descarga directa del GGUF: https://huggingface.co/paulccg/Neutrino-2-Trellis/resolve/v1.0/Neutrino-2-Trellis.gguf
- Licencia: https://huggingface.co/paulccg/Neutrino-2-Trellis/blob/main/LICENSE.md
- Calculadora de RAM y planes de cuantización: https://paul-cch.github.io/which-gguf/neutrino-cpu/
- Pruebas de velocidad en CPU: https://paul-cch.github.io/which-gguf/neutrino-cpu/#speed
- Tabla de requisitos de RAM en CSV: https://paul-cch.github.io/which-gguf/neutrino-cpu/cpu-fit.csv
- Evaluación de visión: https://paul-cch.github.io/which-gguf/neutrino-cpu/vision/
- Calculadora interactiva de memoria: https://paul-cch.github.io/which-gguf/quick/#repo=paulccg/Neutrino-2-Trellis&quant=Trellis&ctx=32768&memory=8&reserve=2&kv=q8_0&device=cpu&rev=1ffaf9b3d2eb8e69c1c874052a2a0835ea418215
- Repositorio de herramientas y scripts: https://github.com/paul-cch/which-gguf
- Paquete CPU Linux: https://github.com/paul-cch/which-gguf/releases/tag/neutrino-cpu-v1.0.0
- Código del runtime CPU: https://github.com/paul-cch/which-gguf/tree/neutrino-cpu-v1.0.0/tools/neutrino/packed
- Kit Vulkan: https://github.com/paul-cch/which-gguf/tree/neutrino-vulkan-v1.0.0/tools/neutrino/vulkan
- Mediciones y limitaciones de Vulkan: https://github.com/paul-cch/which-gguf/tree/neutrino-vulkan-v1.0.0/data/neutrino-2/packed
- Port Vulkan original de Daniel Oliveira: https://github.com/danslo/neutrino2-vulkan/tree/b2f73316b31148bb974b6c102c0ff1600ea58b9e
- Herramienta de visión (Python): https://github.com/paul-cch/which-gguf/tree/neutrino-vision-v1.0.0/tools/neutrino/vision
- Proyector multimodal Inkling 2 Mini Q8_0: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/blob/0bdc580634ceac4c4d921f452777bf44228de9af/mmproj-Inkling-2-Mini-Q8_0.gguf
