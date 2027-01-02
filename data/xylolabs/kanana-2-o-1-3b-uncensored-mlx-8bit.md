# Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-8bit

## Resumen

Kanana 2 O 1.3B Uncensored MLX 8bit es una cuantización en 8 bits en formato MLX del modelo base kakaocorp/kanana-2-o-1.3b, publicada por el usuario Xylolabs. Se trata de un modelo de generación de texto conversacional de 1.300 millones de parámetros, orientado a ejecución local en hardware de Apple (Apple Silicon) mediante la librería MLX. El modelo original lo desarrolla Kakao Corp y se distribuye bajo la licencia kanana-open-license.

La versión aquí descrita aplica una cuantización de 8 bits y una modificación de tipo "uncensored" (eliminación o relajación de mecanismos de rechazo) sobre el modelo base, lo que la hace relevante para desarrolladores que buscan inferencia local compacta en Mac sin depender de GPU NVIDIA ni de servicios en la nube. El repositorio ocupa 1,5 GB y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargarlo.

No se dispone de información detallada sobre arquitectura interna, proceso de entrenamiento ni resultados de benchmarks en la documentación proporcionada. El identificador del modelo incluye la etiqueta step3p5, pero no se especifica su significado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta step3p5 en el modelo; sin detalles publicados) |
| Parametros totales | 1.3B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no indicado como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | kanana-open-license (tipo "other"; acceso restringido) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura en la información disponible. El identificador de la librería es mlx y el pipeline es text-generation con la tarea conversacional, lo que confirma que se trata de un modelo de lenguaje autoregresivo de uso general. La etiqueta step3p5 sugiere una variante o checkpoint concreto, pero no se documenta qué implica.

Tampoco hay información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La naturaleza "uncensored" indica que se ha retirado o reducido la capa de rechazo/alignamiento de seguridad respecto al modelo base kakaocorp/kanana-2-o-1.3b, aunque el método exacto (fine-tuning, abliteration u otro) no está documentado en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno.
- Soporte de idioma coreano e inglés.
- Capacidad de seguir instrucciones conversacionales (pipeline conversational).
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base filtraría.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Razonamiento matemático y generación de código: no documentado de forma específica.

## Casos de uso

- Asistente conversacional local en Mac: al ejecutarse vía MLX sobre Apple Silicon, puede integrarse en aplicaciones de escritorio sin conexión, manteniendo la conversación en local y sin enviar datos a servicios externos.
- Prototipado de chatbots bilingües coreano-inglés: sus idiomas soportados permiten atender a usuarios en coreano e inglés dentro de la misma conversación, útil para productos dirigidos al mercado surcoreano.
- Inferencia en portátiles con memoria unificada: con 1,5 GB de pesos en 8 bits, encaja en equipos Apple con 8 GB o más de RAM, lo que permite desplegar el modelo en entornos de desarrollo sin GPU dedicada.
- Investigación sobre modelos sin filtros: la variante uncensored permite estudiar el comportamiento de modelos al retirar mecanismos de rechazo, útil en trabajos de evaluación de seguridad y alineación.
- Generación de texto en pipelines de preprocesado offline: para tareas batch de resumen, reescritura o etiquetado en coreano e inglés donde la latencia no es crítica y se prioriza la privacidad.
- Demos y pruebas de concepto en entornos con acceso a modelos gated: al requerir aceptar la licencia kanana-open-license, sirve para equipos que ya operan bajo esa licencia y quieren una versión cuantizada lista para macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,5 GB en 8 bits; se estima un consumo de memoria unificado en torno a 1,5 a 2,5 GB durante la inferencia, dependiendo de la longitud de contexto y del overhead de MLX (estimación orientativa, no verificada).
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) por el uso de MLX; no está orientado a GPU NVIDIA.
- Cabe en GPU consumer: sí, en cualquier Mac con memoria unificada de 8 GB o superior. En GPU consumer NVIDIA no es el formato nativo (MLX está diseñado para Apple Silicon).
- Opciones de despliegue: MLX (librería nativa del repositorio); conversión a GGUF/llama.cpp u Ollama no está indicada en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana 2 O 1.3B Uncensored MLX 8bit | 1.3B (sin verificar) | No disponible | No disponible | kanana-open-license | Gated en Hugging Face |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | No disponible | No disponible | kanana-open-license | Base de este modelo |
| Otros modelos 1.3B (~similar tamaño) | ~1.3B | Variable | No disponible | Variable | No disponible |

No se dispone de datos comparativos de rendimiento ni de otros modelos equivalentes en MLX 8 bits en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: presente, como en cualquier modelo de 1.3B; la cuantización en 8 bits puede introducir degradación adicional frente a los pesos originales en precisión completa.
- La modificación "uncensored" implica ausencia o reducción de salvaguardas: puede generar contenido sensible o inapropiado; su uso en producción con usuarios finales requiere filtros externos.
- Limitaciones de idioma: solo se documentan coreano e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: kanana-open-license es de tipo "other" y el acceso está restringido (gated); es imprescindible revisar los términos antes de cualquier uso comercial.
- Longitud de contexto no documentada: hay que validar experimentalmente el contexto efectivo antes de desplegarlo en tareas con conversaciones largas.
- El recuento de parámetros no está verificado, y el formato MLX no es portable directamente a otros runtimes sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
