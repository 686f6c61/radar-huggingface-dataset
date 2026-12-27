# zenlm/zen-designer-gguf

## Resumen

Zen Designer 235B-A22B (GGUF) es la cuantización en formato GGUF del modelo especialista en visión y diseño de la familia Zen LM, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)). Se trata de un modelo multimodal de tipo Mixture-of-Experts (MoE) con 235.093.634.560 parámetros totales y un subconjunto activo de 22B por token, según la nomenclatura 235B-A22B del propio nombre del modelo.

El modelo está orientado a comprensión visual, OCR, entendimiento de documentos y flujos de trabajo de interfaz/diseño. Se distribuye como cuantización GGUF de 143,3 GB en el repositorio, pensada para inferencia local, y está etiquetado como "abliterated", lo que indica que se ha aplicado una técnica de eliminación de direcciones de rechazo.

Su relevancia actual radica en ofrecer una alternativa de pesos abiertos bajo licencia Apache-2.0 para tareas de visión y diseño en 8 idiomas (inglés, chino, japonés, coreano, francés, alemán, español y portugués), con compatibilidad con endpoints y despliegue local mediante GGUF. Con 4.661 descargas y 1 like en el Hub, es un modelo reciente (creado en febrero de 2026, actualizado en diciembre de 2026) con adopción moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, según etiquetas "moe", "vision", "multimodal"; detalles de capas y atención no disponibles |
| Parametros totales | 235.093.634.560 (235B) |
| Parametros activos | 22B (según nomenclatura A22B; no confirmado por metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene ficheros GGUF cuantizados; niveles concretos como Q4_K_M, Q8_0 no disponibles) |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 143,3 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una arquitectura Mixture-of-Experts (tag "moe") de tipo vision-language, con 235B parámetros totales y 22B activos (nomenclatura 235B-A22B). El modelo está especializado en comprensión visual, OCR, entendimiento de documentos y diseño de interfaces. La model card no detalla la composición de capas, el mecanismo de atención, ni si utiliza atención lineal o decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF/DPO. La etiqueta "abliterated" indica que se ha realizado una modificación posterior al entrenamiento para reducir las direcciones de rechazo del modelo. Existe una variante "Thinking" separada (Zen Designer 235B-A22B Thinking) con plantilla de razonamiento dedicada, según la model card, pero este repositorio GGUF corresponde a la familia Instruct/design generation.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Comprensión visual y multimodal (tareas de visión, OCR y entendimiento de documentos).
- OCR y extracción de texto de documentos e imágenes.
- Razonamiento sobre documentos e interpretación de interfaces y diseños.
- Capacidades multilingües en inglés, chino, japonés, coreano, francés, alemán, español y portugués.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue como servicio.
- Comportamiento "abliterated" (eliminación de rechazos), relevante para control de seguridad personalizado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible explícitamente; existe variante Thinking separada.
- Modo de razonamiento dedicado (etiquetas think): presente en la variante Thinking, no confirmado en este GGUF.

## Casos de uso

- OCR y digitalización de documentos: el modelo está etiquetado específicamente para OCR y entendimiento de documentos, por lo que puede extraer texto e información estructurada de imágenes y PDFs escaneados en despliegue local con GGUF.
- Revisión y comprensión de interfaces de usuario: la etiqueta "designer-instruct" y su enfoque en UI/design permiten analizar capturas de pantalla y maquetas para generar descripciones o retroalimentación de diseño.
- Automatización de atención al cliente multilingüe: el soporte de 8 idiomas y la naturaleza conversacional lo hacen adecuado para conversaciones de soporte con contexto visual (por ejemplo, diagnóstico a partir de capturas de error).
- Extracción de información de facturas y formularios: combinando OCR y comprensión de documentos, puede procesar formularios y facturas en varios idiomas en pipelines locales.
- Generación de código de interfaz a partir de diseños: como modelo de diseño de la familia Instruct, puede convertir descripciones o referencias visuales en componentes de UI (la model card menciona "design generation").
- Despliegue local con privacidad de datos: el formato GGUF permite ejecutar el modelo en infraestructura propia, útil para sectores donde los documentos no pueden salir a la nube.
- Procesamiento de documentos en entornos con requisitos multilingües: cubre desde inglés y europeo (fr, de, es, pt) hasta asiático (zh, ja, ko), útil para flujos documentales internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 235B parámetros totales y pesos GGUF de 143,3 GB, la inferencia completa requiere del orden de 150-180 GB o más de VRAM/RAM según la cuantización concreta (no disponible el detalle de cada nivel de cuantización).
- GPU recomendadas: modelos de 235B con 22B activos suelen requerir múltiples aceleradores de memoria alta (por ejemplo A100 80GB, H100 80GB) o sistemas con descarga a RAM/CPU. La model card no indica GPU concretas.
- GPU de consumo: no cabe en GPU de consumo estándar (24 GB) para el conjunto completo; el despliegue en RTX 4090 requeriría cuantización muy agresiva o ejecución mayoritariamente en CPU/RAM, dato no confirmado.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y Ollama (no indicado explícitamente en la model card); la model card menciona el runtime de Hanzo (`hanzo model serve -m zenlm/zen-designer-gguf --port 36900`). Compatibilidad con vLLM o TGI no confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen Designer 235B-A22B (GGUF) | 235B (22B activos) | no disponible | Apache-2.0 | GGUF, HF Hub | Multimodal, OCR, visión, 8 idiomas |
| Zen Designer 235B-A22B Instruct | 235B (22B) | no disponible | Apache-2.0 | Pesos completos | Variante de generación de diseño |
| Zen Designer 235B-A22B Thinking | 235B (22B) | no disponible | Apache-2.0 | Pesos completos | Variante de razonamiento |

No se dispone de información sobre modelos comparables de terceros (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como modelo generativo de gran tamaño, existe riesgo de alucinación en OCR, extracción de datos y descripciones visuales; conviene validar en producción.
- Estado "abliterated": la eliminación de direcciones de rechazo reduce las salvaguardas del modelo, lo que implica mayor responsabilidad en el filtrado de contenido por parte del despliegue.
- Sesgos: no se documentan sesgos conocidos en la model card; aplican los sesgos típicos de los datos de entrenamiento, no disponibles.
- Contexto: la longitud de contexto no está publicada, por lo que planificar documentos largos requiere validación empírica.
- Licencia: Apache-2.0 permite uso comercial, pero debe revisarse el `LICENSE` y `NOTICE` del repositorio.
- Tamaño de despliegue: 143,3 GB de pesos GGUF condicionan fuertemente la infraestructura necesaria para inferencia local.
- Documentación limitada: la model card no detalla cuantizaciones concretas, benchmarks ni requisitos de hardware, lo que dificulta la planificación en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen-designer-gguf
- Colección Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Variante Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Web oficial: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Instalador Hanzo: https://hanzo.sh
