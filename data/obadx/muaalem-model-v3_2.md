# obadx/muaalem-model-v3_2

## Resumen

Muaalem Model v3.2 es un modelo de reconocimiento automático del habla (ASR) especializado en la evaluación de la recitación del Corán, desarrollado por el autor obadx. Se trata de un ajuste fino del modelo base facebook/w2v-bert-2.0, orientado a la detección y corrección de errores de pronunciación (tajwid) en aprendices de recitación coránica.

El modelo emplea una arquitectura de tipo W2v-BERT 2.0 con una cabeza multi-nivel basada en CTC (multi_level_ctc), lo que le permite producir alineamientos y predicciones a varios niveles de granularidad fonética. Con 605.754.251 parámetros, un tamaño de repositorio de 2,4 GB y soporte exclusivo para árabe, está diseñado para un caso de uso muy concreto: servir como herramienta de asistencia al aprendizaje de la recitación.

Es relevante ahora porque acompaña a un artículo académico (arXiv:2509.00094) sobre detección automática de errores de pronunciación en el Corán, y porque su licencia QML 1.1 introduce condiciones específicas de uso comercial, transparencia con el usuario final y acceso gratuito en economías de renta baja y media-baja. El modelo acumula 29.463 descargas y 18 likes en Hugging Face, y ha sido actualizado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W2v-BERT 2.0 (ajuste fino de facebook/w2v-bert-2.0) con cabeza multi-nivel CTC |
| Parametros totales | 605.754.251 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | QML 1.1 (Quran Muaalem License 1.1, Apache 2.0 con condiciones adicionales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/w2v-bert-2.0, un modelo de representaciones auto-supervisadas para voz basado en la combinación de Wav2Vec 2.0 y BERT, y lo ajusta para una tarea de reconocimiento automático del habla con una cabeza de tipo multi-nivel CTC. Esta cabeza multi-nivel permite generar predicciones y alineamientos fonéticos a distintos niveles de granularidad, lo que resulta adecuado para diagnosticar errores de pronunciación finos en la recitación coránica.

El ajuste se ha realizado sobre el conjunto de datos obadx/muaalem-annotated-v3, anotado para la tarea de corrección de recitación. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (habituales en modelos de lenguaje, pero no aplicables de forma estándar a un modelo ASR). La innovación técnica principal es, por tanto, el enfoque multi-nivel CTC aplicado a la evaluación de la pronunciación, documentado en el artículo arXiv:2509.00094.

## Capacidades

- Reconocimiento automático del habla en árabe, con foco en la recitación del Corán.
- Detección de errores de pronunciación (tajwid) y corrección de la recitación de aprendices.
- Predicción y alineamiento multi-nivel mediante cabeza CTC (multi_level_ctc).
- Métrica de evaluación declarada: CER (Character Error Rate).
- Integración con la librería transformers y endpoints compatibles del Hub.
- Capacidades multilingües: no disponibles (solo árabe).
- Tool calling, function calling, agentes o razonamiento multi-paso: no aplicables a este tipo de modelo.
- Modo de pensamiento, visión o audio más allá del ASR: no disponible.

## Casos de uso

- Evaluación de la recitación en plataformas educativas: el modelo transcribe la recitación del aprendiz y, gracias a la cabeza multi-nivel CTC, señala errores de pronunciación concretos para que el estudiante los corrija antes de una sesión con un profesor autorizado.
- Aplicaciones móviles de aprendizaje del Corán: integrado mediante transformers o un endpoint, permite dar retroalimentación inmediata sobre la recitación fuera del aula.
- Herramientas de corrección automática de tajwid: el alineamiento multi-nivel del modelo facilita detectar desviaciones en reglas de pronunciación específicas y presentarlas al usuario con una explicación.
- Investigación académica en ASR para árabe coránico: el modelo sirve como línea base reproducible para experimentos de detección de errores de pronunciación, con el artículo arXiv:2509.00094 como referencia.
- Sistemas de seguimiento del progreso del estudiante: al medir CER de forma automática sobre grabaciones periódicas, se puede trazar la evolución del aprendiz a lo largo del tiempo.
- Asistencia a profesores de recitación: el modelo preclasifica las grabaciones de los alumnos y resalta los errores más frecuentes, permitiendo al docente priorizar su tiempo en los casos más problemáticos.
- Generación de avisos y transcripciones accesibles: transcripción de recitaciones para su publicación como texto, siempre con la advertencia de IA exigida por la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara CER como métrica de evaluación, pero no incluye valores numéricos ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 605.754.251 parámetros, en fp16 se necesitan aproximadamente 1,2 GB solo para los pesos, más el estado de activaciones y el buffer de audio; cabe con holgura en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060/4070 o superiores.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles del Hub; no se documentan en la información disponible integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje, no a este tipo de ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| obadx/muaalem-model-v3_2 | 605,7 M | no disponible | arabe | QML 1.1 | ASR coranico con head multi-nivel CTC |
| facebook/w2v-bert-2.0 | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Modelo base del que parte el ajuste |
| Alternativas ASR arabes (genericas) | no disponible | no disponible | arabe/multilingue | no disponible | No se dispone de datos concretos en la informacion proporcionada |

La comparativa con otras alternativas específicas de ASR para árabe o recitación coránica no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base facebook/w2v-bert-2.0, del que este modelo hereda la arquitectura.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre un dataset específico de recitación coránica, su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: la licencia exige una advertencia explícita al usuario final indicando que el modelo puede equivocarse y que es solo una ayuda, no un sustituto de un profesor autorizado (mushafahah).
- Limitaciones de contexto e idioma: soporta exclusivamente árabe y está especializado en el dominio coránico; no está pensado para ASR general en árabe ni para otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: QML 1.1 es Apache 2.0 más condiciones adicionales que no pueden eliminarse. Exige aviso de IA al usuario final, uso conforme a la Sharia, prohibición de anuncios y rastreo, acceso gratuito cuando aplique, y, si se cobra por el acceso, mostrar una opción visible de "I cannot pay" antes de solicitar pago, con acceso gratuito inmediato (sin revisión humana) en economías de renta baja y media-baja del Banco Mundial y en 24 horas para el resto, sin solicitar datos de pago ni cobrar mientras la solicitud está pendiente. Las copias obtenidas bajo QML 1.0 conservan los derechos de dicha versión.
- Caveats para producción: el uso principal es asistencial y educativo; no debe presentarse como reemplazo de un docente autorizado. La model card está generada automáticamente y muchos campos (autoría, financiación, detalles de entrenamiento) permanecen como "More Information Needed".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obadx/muaalem-model-v3_2
- Artículo principal: https://huggingface.co/papers/2509.00094
- Artículo de referencia (W2v-BERT): https://arxiv.org/abs/1910.09700
- Dataset de entrenamiento: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- FAQ de licencia: https://github.com/obadx/quran-muaalem/blob/main/README_EN.md#license-faq
- Repositorio del proyecto: https://github.com/obadx/quran-muaalem
