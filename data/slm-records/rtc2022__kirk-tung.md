# SLM-Records/rtc2022__kirk-tung

## Resumen

Kirk Tung es un modelo de lenguaje de tipo Llama de tamano minimo (53,1 millones de parametros) desarrollado por el usuario SLM-Records (mencionado como Lopes en la model card). Se entrenó sobre el Corpus Kirkensis, un dataset alojado en Hugging Face bajo el identificador `rtc2022/corpus-kirkensis`, con el objetivo declarado de generar texto "entretenidamente absurdo" como experimento de uso de la arquitectura Llama a escala muy reducida.

El modelo emplea una arquitectura Llama estándar con 10 capas, 8 cabezas de atención y 2 cabezas KV (GQA), con una longitud de contexto de 1024 tokens y un vocabulario de 32.606 tokens. Fue entrenado durante 4 horas en una única GPU A100 sobre 1.100 millones de tokens, con un batch por dispositivo de 12 y acumulación de gradientes de 8.

Su relevancia es limitada desde el punto de vista de aplicaciones productivas: se trata de un modelo de investigación y experimentación con licencia CC-BY-SA 4.0, orientado a explorar el comportamiento de arquitecturas Llama en regime de datos restringidos y con un corpus de licencia libre. No está pensado para tareas de razonamiento, código o generación factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 53.111.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con 10 capas ocultas, `hidden_size` de 512, `intermediate_size` de 1728, 8 cabezas de atención y 2 cabezas KV (GQA), `tie_word_embeddings = True`, RoPE theta de 10000 y un vocabulario de 32.606 tokens. El modelo tiene 53,1 millones de parametros, lo que lo sitúa en la categoría de modelos "tiny".

El entrenamiento se realizó sobre 1.100 millones de tokens del Corpus Kirkensis durante 4 horas en una sola GPU A100. Los hiperparámetros publicados son: batch por dispositivo de 12, learning rate de 5e-4, scheduler coseno, weight decay de 0,1, 1 época y 8 pasos de acumulación de gradientes. No se menciona en la información disponible el uso de RLHF, DPO ni tecnicas de alineación; la model card indica simplemente que se trata de un experimento con la arquitectura Llama sobre un corpus de licencia libre. Tampoco se detalla la composición exacta del dataset ni si hubo filtrado de calidad.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Capacidad muy limitada de coherencia narrativa: los ejemplos de la model card muestran degradación rápida del sentido, repetición de frases y asociaciones sin continuidad lógica.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües: el campo `language` del Hub indica únicamente inglés.
- No se documentan capacidades de visión, audio, modo thinking ni decodificación especulativa.
- Uso previsto declarado: generación de texto "entretenidamente absurdo" como experimento.

## Casos de uso

- Experimentación académica con arquitecturas Llama a escala tiny: el modelo permite estudiar el comportamiento de la arquitectura con 53 M de parametros y 1,1 B de tokens de entrenamiento, útil para investigar leyes de escala o efectos de datos restringidos.
- Generación de texto creativo absurdo: el modelo produce continuaciones incoherentes pero gramaticalmente plausibles a nivel local, aprovechables en proyectos de arte generativo o demostraciones de modelos "weird".
- Pruebas de infraestructura de inferencia: por su tamano (0,2 GB de repo), sirve como caso de prueba ligero para pipelines de transformers, TGI o endpoints compatibles sin coste de GPU significativo.
- Estudio de sesgos y artefactos de corpus: al haberse entrenado sobre un corpus de licencia libre, puede usarse para analizar cómo un corpus concreto condiciona las salidas del modelo.
- Evaluación de metodologías de entrenamiento eficiente: los hiperparámetros publicados permiten reproducir el entrenamiento en una sola GPU A100 en unas 4 horas.
- Docencia sobre transformers: el modelo es lo bastante pequeño para cargarse en CPU y mostrar en aula el funcionamiento de un pipeline de generación de texto con Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB de pesos (53,1 M de parametros), fácilmente ejecutable en CPU o en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para entrenamiento se empleó una A100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: `transformers` pipeline (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kirk Tung | 53,1 M | 1024 | CC-BY-SA 4.0 | Hugging Face (`SLM-Records/rtc2022__kirk-tung`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (tiny Llama entrenados sobre corpus de licencia libre con fines experimentales) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo elevado de alucinación y de generación de texto sin sentido: los ejemplos de la model card muestran degradación rápida de coherencia, repetición y asociaciones sin relación.
- Contexto muy limitado (1024 tokens), insuficiente para conversaciones multi-turno largas o documentos extensos.
- Idiomas soportados: únicamente inglés; no se documenta capacidad multilingüe.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero impone atribución y licencia compartida (share-alike) sobre obras derivadas; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No se documenta alineación (RLHF/DPO) ni filtrado de seguridad, por lo que las salidas pueden contener contenido problemático o sesgado.
- Modelo de escasa difusión (0 descargas, 0 likes en el Hub en el momento de la consulta): no hay evidencia de uso en producción ni de evaluaciones independientes.
- No es apto para tareas de razonamiento, código, matemáticas ni generación factual fiable.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/rtc2022__kirk-tung
- Dataset Corpus Kirkensis: https://huggingface.co/datasets/rtc2022/corpus-kirkensis
- Apoyo al autor (Ko-Fi): https://ko-fi.com/hvilaverde
