# rayenrgg/tilawa-v3-lite-c16-l256-int8

## Resumen
`tilawa-v3-lite-c16-l256-int8` es una copia sin modificar de un modelo de reconocimiento de voz especializado en recitación del Corán (tilawa), publicado en Hugging Face por el usuario `rayenrgg` bajo licencia MIT. El modelo original fue desarrollado por el proyecto Tilawa (`yazinsai/tilawa`) y corresponde a la variante `lite` de la generación v3, en formato ONNX y cuantizada a INT8, con un archivo `model.onnx` de 24.869.045 bytes (aproximadamente 23,7 MiB). Su propósito es transcribir audio de recitación coránica en tiempo real mediante un enfoque de streaming.

La relevancia de esta publicación es de mantenimiento: los autores originales retiraron los modelos v3 el 29 de diciembre de 2026 y dejaron de distribuirlos, por lo que esta copia permite que las aplicaciones construidas sobre la generación v3 sigan funcionando. El paquete se distribuyó dentro de `@tilawa/core` en las versiones 2.2 a 2.5. Para proyectos nuevos, el autor de la model card remite a los modelos actuales del proyecto original.

Se trata de un modelo de tamaño reducido (arquitectura Zipformer de streaming, etiquetada como `lite`), pensado para ejecución en entornos con recursos limitados y para reconocimiento de voz especializado, no como un modelo de propósito general. No se dispone de información sobre número de parámetros, contexto, idiomas declarados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer de streaming (según etiquetas de la model card; procedente de `k2-fsa/icefall`, Apache 2.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (sufijo `int8` del identificador; archivo ONNX cuantizado) |
| Idiomas soportados | no disponible (etiquetas: quran, speech-recognition, tilawa; no se declara campo de idiomas) |
| Licencia | MIT (copyright (c) 2026 yazinsai) |
| Formato de pesos | ONNX (`model.onnx`, 24.869.045 bytes, sha256 `532f6195f75e4801ce4f99797de891debc5dc6bde27d9cfc4d9a8ab87409533a`) |

## Arquitectura y entrenamiento
La model card indica que el modelo emplea la arquitectura Zipformer de streaming y sus herramientas de exportación procedentes de `k2-fsa/icefall` (Apache 2.0). El identificador `tilawa-v3-lite-c16-l256-int8` sugiere una variante ligera con configuración c16/l256 y cuantización a INT8, aunque la model card no detalla el significado de esos parámetros ni la profundidad de la red. El artefacto distribuido es un único archivo ONNX cuantizado a INT8, orientado a inferencia de bajo coste.

Los datos de entrenamiento citados por los autores proceden de fuentes de audio de recitación coránica con licencias abiertas: `tarteel-ai/tlog` (CC BY 4.0), `Salama1429/tarteel-ai-everyayah-Quran` (MIT), `azizbekphd/ikhlas_recitations` (MIT), `obadx/muaalem-annotated-v3` (MIT), `obadx/qdat` (MIT), `sobolev210/quran-recitation-errors` (MIT), `fawazahmed0/quran-audio` (CC0 1.0), `rabah2026/Quran-Ayah-Corpus` (Apache 2.0) y `zaibihassan/Quranic-Recitation-Data` (Apache 2.0), además de grabaciones aportadas con consentimiento en tilawa.dev que no se redistribuyen. No se informa del número de horas de audio, del procedimiento de optimización (RLHF, DPO u otros) ni de detalles del preprocesado.

## Capacidades
- Reconocimiento de voz en streaming para recitación del Corán (tilawa), orientado a transcripción de audio en tiempo real.
- Especialización en vocabulario y fonética de recitación coránica, según las etiquetas `quran`, `tilawa` y `speech-recognition`.
- Ejecución mediante runtime ONNX con pesos cuantizados a INT8, adecuada para entornos con memoria reducida.
- Integración con el ecosistema `@tilawa/core` (versiones 2.2 a 2.5), donde se distribuyó originalmente.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de propósito general ni modo de pensamiento (etiquetas think).
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso
- Aplicaciones móviles de recitación coránica ya existentes: mantener en producción apps construidas sobre `@tilawa/core` 2.2–2.5 que dependen del modelo v3, usando esta copia como reemplazo directo del artefacto retirado.
- Seguimiento de recitación en tiempo real: integrar el modelo de streaming para transcribir la recitación del usuario y compararla con el texto esperado, aprovechando su naturaleza Zipformer de bajo coste.
- Verificación de versículos en aplicaciones educativas: detectar qué ayah se está recitando en un flujo de audio continuo para sincronizar contenido educativo o resaltar texto.
- Herramientas de corrección de recitación: combinar la transcripción del modelo con lógica de comparación (el dataset de entrenamiento incluye `quran-recitation-errors`) para señalar errores en la recitación en dispositivos con recursos limitados.
- Procesado por lotes de grabaciones en servidor: ejecutar inferencia ONNX INT8 para transcribir archivos de audio de recitación sin necesidad de GPU.
- Prototipos de estudio de fonética coránica: usar el modelo como extractor de transcripciones de referencia en investigación sobre recitación, dado su tamaño reducido y su licencia MIT.
- Aplicaciones offline en navegador o edge: ONNX Runtime permite ejecutar el modelo en entornos web o embebidos, adecuado para funciones sin conexión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del artefacto: `model.onnx` ocupa 24.869.045 bytes (aproximadamente 23,7 MiB) en INT8, lo que implica requisitos de memoria muy bajos para los pesos.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del archivo, los pesos ocupan del orden de decenas de megabytes, pero no se detalla el consumo de activaciones ni el búfer de streaming.
- GPU recomendadas: no indicadas en la información disponible; el formato ONNX y la cuantización INT8 apuntan a ejecución en CPU o GPU modesta.
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño de los pesos, aunque no hay especificación oficial.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); el ecosistema de referencia es el paquete `@tilawa/core` (2.2 a 2.5). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tilawa-v3-lite-c16-l256-int8 (esta copia) | `model.onnx` de 24.869.045 bytes | ONNX, INT8 | no disponible | MIT | Copia comunitaria en Hugging Face; original retirado |
| Tilawa v3 original (familia) | no disponible | no disponible | no disponible | MIT | Retirado por los autores el 29/12/2026 |
| Modelos actuales del proyecto Tilawa | no disponible | no disponible | no disponible | no disponible | Distribuidos por el proyecto (`github.com/yazinsai/tilawa`) |
| Whisper (OpenAI) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las referencias mencionadas en la model card; no se dispone de datos de parámetros, contexto ni rendimiento de alternativas para una comparación cuantitativa.

## Limitaciones y advertencias
- Copia no oficial: la model card declara que esta copia no está hecha ni soportada por los autores de Tilawa; cualquier incidencia debe asumirse por el usuario.
- Modelo retirado: los autores originales dejaron de distribuir y mantener los modelos v3 el 29 de diciembre de 2026; no cabe esperar actualizaciones ni correcciones sobre esta versión.
- Dominio estrecho: el modelo está especializado en recitación coránica; su rendimiento fuera de ese dominio no está documentado y no debe asumirse.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada, pero el modelo está entrenado exclusivamente con audio de recitación coránica, lo que sesga su distribución de entrada.
- Alucinación: no hay datos publicados sobre tasas de error de transcripción; como cualquier sistema ASR, puede producir transcripciones incorrectas, especialmente con audio ruidoso o fuera de dominio.
- Idiomas y contexto: no se declara lista de idiomas ni longitud de contexto; el soporte de árabe coránico se infiere del dominio, pero no está formalizado en metadatos.
- Licencia: MIT, que permite uso comercial y modificación con atribución; nótese que las grabaciones de tilawa.dev no se redistribuyen y los componentes de `k2-fsa/icefall` están bajo Apache 2.0.
- Para producción: no hay benchmarks públicos, repositorio de tamaño 0.0 GB según la API de Hugging Face y cero descargas en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/rayenrgg/tilawa-v3-lite-c16-l256-int8
- Proyecto original (modelos actuales): https://github.com/yazinsai/tilawa
- Aviso de los autores sobre los modelos v3: https://github.com/yazinsai/tilawa/blob/0a676db51374026bdae421204ea22718fced4a4f/NOTICE.md
- Model card original: https://github.com/yazinsai/tilawa/blob/0a676db51374026bdae421204ea22718fced4a4f/docs/model-card.md
- Arquitectura y herramientas (Icefall): https://github.com/k2-fsa/icefall
- Datasets citados: `tarteel-ai/tlog`, `Salama1429/tarteel-ai-everyayah-Quran`, `azizbekphd/ikhlas_recitations`, `obadx/muaalem-annotated-v3`, `obadx/qdat`, `sobolev210/quran-recitation-errors`, `fawazahmed0/quran-audio`, `rabah2026/Quran-Ayah-Corpus`, `zaibihassan/Quranic-Recitation-Data` (todos en Hugging Face)
