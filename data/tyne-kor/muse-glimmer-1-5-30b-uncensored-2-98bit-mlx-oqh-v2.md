# Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2 es una cuantización de precisión mixta (peso medio de 2,98 bits por parámetro) del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario Tyne-kor en Hugging Face. El modelo original, de la organización OpenUncensored, es una variante "abliterated" y sin filtros de seguridad (uncensored) del modelo Muse-Glimmer 1.5 de 30.000 millones de parámetros, orientada a tareas de vision-language y vídeo, es decir, entrada de imagen o vídeo junto con texto y salida de texto (pipeline `image-text-to-text`).

Esta versión concreta está empaquetada para Apple Silicon con la librería MLX y emplea una técnica de cuantización propia denominada oQh v2 trellis: asigna 2, 3 y 4 bits a distintas matrices lineales (416 matrices principales) y busca combinaciones de signos en baldosas de 16 × 16 pesos para las 104 matrices más grandes. El resultado es un repositorio de 15,0 GB que, según el autor, ocupa 14,73 GB en pesos y se ejecuta en un Mac mini M4 Pro con 64 GB de memoria unificada.

El interés de la ficha radica en tres factores: es una forma práctica de ejecutar un modelo multimodal de 30B en un ordenador de escritorio Apple, incluye una aplicación de chat local (Muse R6.2, ZIP de 133 MB) con gestión de repeticiones, y demuestra que la cuantización trellis por bloques puede acercar el peso medio a ~3 bits frente a las conversiones afines de 2 bits convencionales en MLX. La licencia declarada es Apache 2.0, aunque el enlace de licencia de la model card apunta al repositorio del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text, soporte de vídeo) en formato MLX; arquitectura interna detallada no disponible |
| Parametros totales | 30B (según el nombre del modelo y el del modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta 2/3/4 bits (peso medio 2,98 bpp); 2/3/4-bit affine + T2 trellis (oQh v2) en baldosas de 16 × 16 |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (librería MLX); 53 fragmentos de modelo + borrador (draft) para decodificación especulativa |

## Arquitectura y entrenamiento

No se dispone de detalles sobre el entrenamiento del modelo base Muse-Glimmer 1.5 30B ni sobre el proceso de "abliteration" aplicado por OpenUncensored: la información proporcionada no incluye número de tokens, composición del dataset ni si se usaron RLHF, DPO u otras técnicas de alineamiento. Lo que sí documenta la model card es el proceso de cuantización: las matrices lineales se reparten por función en 2, 3 y 4 bits, y las 104 matrices principales se convierten mediante búsqueda de combinaciones de signo en bloques de 16 × 16 pesos (trellis oQh v2). El calibrado completo hasta el ensamblado tardó 11 h 10 min 50 s en un único Mac mini. El resultado son 416 matrices con un peso medio de 2,98 bits.

La distribución se acompaña de un "draft" (modelo borrador) para decodificación especulativa, lo que sugiere que el autor usa *speculative decoding* en el runtime. La aplicación Muse R6.2 incluye además un mapa de vocabulario acelerado para coreano y lógica de detección de repeticiones: si el razonamiento empieza a repetir el mismo tramo, se corta y se intenta responder; si el texto de salida entra en bucle, la petición termina con un error explícito.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Comprensión de imágenes (pipeline image-text-to-text): descripción, preguntas sobre una imagen y respuesta por chat.
- Entrada de vídeo (etiqueta `video` y `vision-language` en la model card).
- Razonamiento multi-paso con etiquetas think, con un mecanismo de corte de repeticiones para evitar bucles en el razonamiento.
- Llamada a herramientas sencilla (*simple tool calls*), según la experiencia del autor.
- Redacción y explicación de conceptos en coreano (ejemplo: explicación de capacidad y velocidad de memoria con una analogía en 201 caracteres).
- Variante sin filtros (*uncensored* / *abliterated*), lo que elimina rechazos temáticos típicos del modelo base.

## Casos de uso

- **Chat local multimodal en macOS**: el paquete incluye el ejecutor Muse R6.2 y `Start.command`; basta con aceptar el ZIP de 133 MB y los 16,51 GB de pesos para tener conversación de texto e imagen sin salida a la nube, adecuado para usuarios con Mac Apple Silicon y restricciones de privacidad.
- **Descripción accesible de imágenes y vídeos en escritorio**: el modelo acepta entrada de vídeo e imagen y responde en inglés o coreano; útil como asistente de generación de subtítulos y explicaciones para contenidos propios en un equipo sin GPU dedicada.
- **Asistente de redacción en coreano**: los ejemplos publicados muestran redacción de textos breves con control de longitud; la mediana de primera palabra es de 15,80 s y el tiempo total de 18,22 s en cuatro prompts de escritura sobre un M4 Pro de 64 GB.
- **Herramientas de agentes locales sencillas**: soporta *tool calling* básico y puede integrarse en flujos automatizados del propio equipo mediante el servidor local que arranca el lanzador (escucha solo en localhost, es decir, no expuesto a la red).
- **Prototipado de ideas y explicaciones técnicas para público no técnico**: el modelo fue probado exactamente en esa tarea (explicar capacidad frente a velocidad de memoria con ejemplos cotidianos) y resulta muy convincente para demos de extracción de ideas.
- **Validación de cuantizaciones trellis en investigación de compresión**: el repositorio incluye el parche del runtime y notas de carga (`LOADING.md`, `runtime/splash-r6.2.patch`), lo que permite estudiar el impacto de 2/3/4 bits y T2 trellis frente a la conversión afín de MLX en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo ofrece datos de latencia observados por el autor en un Mac mini M4 Pro con 64 GB de memoria unificada: mediana de 15,80 s hasta la primera palabra y 18,22 s hasta la finalización en cuatro prompts de escritura; en el ejemplo de la analogía con el armario, 16,85 s hasta la primera palabra y 18,49 s hasta terminar. En la página no aparece ningún dato de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otros modelos.

| Metrica (observada por el autor) | Valor |
|---|---|
| Plataforma de prueba | Mac mini M4 Pro, 64 GB de memoria unificada |
| Tiempo hasta la primera palabra (mediana, 4 prompts) | 15,80 s |
| Tiempo hasta finalizar la respuesta (mediana, 4 prompts) | 18,22 s |
| Peso del repositorio | 15,0 GB (14,73 GB en pesos según el autor) |
| Tiempo de cuantización | 11 h 10 min 50 s |

## Requisitos de hardware

- **Memoria**: el autor indica 64 GB de memoria unificada probados en un Mac mini M4 Pro y ~20 GB de espacio libre en disco; el ZIP de ejecución ocupa 133 MB y el modelo 16,51 GB de descarga.
- **CPU/GPU**: Apple Silicon M3+ con macOS 26.4+; no se documenta ejecución en GPU NVIDIA, AMD ni CPU x86.
- **Consumer GPU**: no aplica a GPU dedicadas; la plataforma objetivo es la memoria unificada de Apple Silicon. Con 64 GB queda margen para el modelo de 14,73 GB más el sistema.
- **Despliegue**: librería MLX y ejecutor propio Muse R6.2 (ZIP `Muse-R6.2-macOS-arm64.zip`, Python incluido). Otros ejecutores requieren soporte simultáneo de pesos T2 trellis y afines de 3/4 bits; `LOADING.md` describe esas condiciones. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- **Latencia**: 15,80 s de mediana hasta la primera palabra y 18,22 s hasta completar respuesta en los cuatro prompts de escritura citados. El throughput en tokens por segundo no está disponible.
- **Nota de seguridad**: el ZIP de la aplicación no está notarizado por Apple, por lo que macOS puede pedir aprobación manual; el lanzador escucha solo en local.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2 (este) | 30B | 2,98 bpp (oQh v2 trellis) | No disponible | apache-2.0 | MLX / Apple Silicon | 15,0 GB; runtime propio Muse R6.2 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | No disponible (pesos originales) | No disponible | No disponible (probablemente apache-2.0 por herencia) | Hugging Face, modelo base | Fuente de esta cuantización; variante uncensored |
| Modelo Muse-Glimmer-1.5-30B original (repositorio Meta) | 30B | No disponible | No disponible | Apache 2.0 (según el enlace de licencia) | Hugging Face, enlaces de Meta | No se detalla en la información disponible |
| Otras cuantizaciones MLX afines de 2 bits (conversión estándar) | Según modelo | 2-bit affine | No disponible | Según modelo | MLX | El autor indica que el enfoque oQh v2 trellis es distinto de la conversión afín ordinaria |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo **uncensored / abliterated**: no aplica filtros de seguridad típicos, por lo que puede generar contenido sensible o inapropiado; requiere revisión por parte del implementador antes de exponerlo a usuarios finales.
- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo derivado de Muse-Glimmer 1.5, hereda los sesgos del base, que no se describen.
- Riesgo de alucinación: no cuantificado, pero es un modelo de 30B cuantizado a ~3 bits de media, lo que puede degradar la fidelidad frente a los pesos originales.
- **Limitaciones lingüísticas**: solo inglés y coreano; no se garantiza castellano ni otros idiomas.
- **Restricciones de licencia**: la model card declara Apache 2.0, pero el campo `license_link` apunta a la licencia del repositorio `meta-models/Muse-Glimmer-1.5-30B`; conviene verificar la compatibilidad de licencias antes de uso comercial.
- **Compatibilidad del runtime**: solo macOS 26.4+ en Apple Silicon M3 o superior; el ZIP de la aplicación no está notarizado por Apple; el servidor solo escucha en local (no accesible desde la red) sin cambios en el código.
- La cuantización se realizó en un único Mac mini (11 h 10 min 50 s), por lo que no se ha reproducido en otras máquinas.
- Existen problemas conocidos de repetición en el razonamiento que R6.2 mitiga cortando y volviendo a intentar; en la salida final, el bucle termina con un error explícito, lo que puede interrumpir peticiones válidas.
- El tamaño de los pesos (16,51 GB de descarga) implica un uso importante de disco y, en máquinas de 64 GB, deja margen limitado para el sistema y otras aplicaciones.
- No se dispone de resultados de benchmarks que permitan acreditar calidad frente a alternativas.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2)
- [Modelo base en Hugging Face](https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored)
- [Guía de instalación para agentes (INSTALL.md)](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/raw/main/INSTALL.md)
- [Guía de instalación manual (runtime/README.md)](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/runtime/README.md)
- [Notas de carga y compatibilidad con otros ejecutores (LOADING.md)](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/LOADING.md)
- [Ejemplos reales de conversación (EXAMPLES.md)](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/EXAMPLES.md)
- [Notas de versión R6.2](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/runtime/R6.2.md)
- [Parche del runtime (splash-r6.2.patch)](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/runtime/splash-r6.2.patch)
- [Descarga del ZIP Muse R6.2 para macOS arm64](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/resolve/9a331c3eec713e3231c75c8a14f447bcc77e84ad/runtime/Muse-R6.2-macOS-arm64.zip?download=true)
- [Suma SHA-256 del ZIP](https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/runtime/Muse-R6.2-macOS-arm64.zip.sha256)
- [Enlace de licencia citado en la model card](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE)
