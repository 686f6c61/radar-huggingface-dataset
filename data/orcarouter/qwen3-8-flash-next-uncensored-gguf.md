# orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3.8-Flash-Next, publicada por el usuario orcarouter en Hugging Face. Se trata de una variante "abliterated" (sin censura), en la que se han eliminado o atenuado los mecanismos de rechazo del modelo base mediante técnicas de abliteration, orientada a tareas de red teaming, evaluación de seguridad y generación de contenido sin filtros. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con aproximadamente 176.900 millones de parámetros totales, y capacidades multimodales de imagen-texto a texto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de gran escala con arquitectura MoE, soporte de visión y function calling, y una modificación deliberada de los comportamientos de seguridad. El repositorio tiene un tamaño de 2.465,6 GB, lo que refleja la inclusión de múltiples cuantizaciones GGUF, además de un fichero mmproj para el proyector multimodal. Requiere acceso restringido (gated) en Hugging Face, es decir, es necesario aceptar condiciones antes de descargarlo.

El modelo está etiquetado con licencia Apache 2.0, soporta inglés y chino, y está diseñado para ejecutarse con llama.cpp y entornos compatibles con endpoints. Su volumen de descargas (396.256) y de likes (1.605) indica una adopción significativa en la comunidad de experimentación con modelos sin censura y evaluación de riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text), con proyector mmproj |
| Parametros totales | 176.943.899.520 (~176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (múltiples niveles de cuantización incluidos en el repo; niveles concretos no especificados) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para visión), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura transformer con mezcla de expertos (MoE), según las etiquetas del repositorio. La variante publicada por orcarouter es una conversión a GGUF con cuantización asistida por imatrix, lo que permite ejecutar el modelo en llama.cpp y en entornos compatibles con endpoints. El repositorio incluye además un fichero mmproj, necesario para habilitar las capacidades de visión en el pipeline image-text-to-text.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada. La modificación principal respecto al modelo original es la abliteration: una intervención sobre los pesos orientada a suprimir las direcciones de activación asociadas a los comportamientos de rechazo, lo que da lugar a la variante "uncensored". Esta técnica no reentrena el modelo, sino que altera sus representaciones internas, por lo que las capacidades subyacentes se mantienen en gran medida, aunque pueden verse afectadas la coherencia y la calidad en dominios sensibles.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento (etiqueta "reasoning") y resolución de problemas de varios pasos.
- Generación y asistencia de código, con soporte de function calling / tool calling.
- Capacidades de agente y razonamiento multi-paso (etiqueta "function-calling", "reasoning").
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, fichero mmproj incluido).
- Comportamiento "uncensored": ausencia o atenuación de rechazos ante peticiones que el modelo base declinaría.
- Orientación a red teaming y evaluación de seguridad (etiquetas "ai-red-team", "red-teaming").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y ejecución local vía llama.cpp.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, lo que facilita la construcción de conjuntos de prueba adversariales y la evaluación de clasificadores de contenido en pipelines de moderación.
- Investigación sobre alineación y abliteration: comparar las respuestas del modelo base con las de esta variante permite estudiar qué comportamientos se ven afectados por la eliminación de direcciones de rechazo y cuantificar la degradación de calidad.
- Pruebas de robustez de guardarraíles: integrar el modelo como generador adversario en un banco de pruebas que evalúe filtros de entrada y salida de un sistema de producción.
- Asistencia de código en entornos controlados: gracias al soporte de function calling y tool calling, puede integrarse en pipelines internos de generación de código donde no se requieren filtros de contenido, con validación posterior mediante tests automáticos.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text y el fichero mmproj permiten extraer información de capturas, diagramas o formularios escaneados en flujos de digitalización, combinando OCR implícito con razonamiento sobre el contenido.
- Generación de datos sintéticos para entrenamiento: útil para producir corpus diversos en inglés y chino, incluyendo dominios que los modelos alineados evitan, siempre con revisión humana posterior.
- Experimentación local con modelos MoE de gran escala: la disponibilidad de múltiples cuantizaciones GGUF con imatrix permite desplegar el modelo en hardware de gama alta de consumo y estudiar el equilibrio entre calidad y tamaño de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~176,9 mil millones de parámetros, una cuantización Q4 requiere del orden de 90-100 GB de VRAM o memoria unificada; Q8 se aproxima a los 180 GB. Los niveles concretos incluidos en el repositorio no están especificados.
- GPU recomendadas: para cuantizaciones altas, múltiples A100 80 GB o H100 80 GB; para cuantizaciones bajas, configuraciones multi-GPU con 2-4 RTX 4090 (24 GB cada una) o una RTX 6000 Ada.
- GPU de consumo: no cabe en una única GPU de consumo. Es viable en configuraciones multi-GPU o en sistemas con memoria unificada grande (por ejemplo, Apple Silicon con 128 GB o más) usando cuantizaciones agresivas.
- Despliegue: llama.cpp es el soporte nativo del formato GGUF; también es compatible con entornos de endpoints según la etiqueta del repositorio. No se indica soporte explícito de vLLM o TGI para esta conversión.
- Latencia y throughput: no disponibles. Al ser un MoE, el rendimiento depende del número de parámetros activos, dato no publicado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-GGUF (este) | ~176,9 mil M (MoE) | no disponible | Apache 2.0 | GGUF + mmproj | Variante abliterated, multimodal, acceso gated |
| Qwen3.8-Flash-Next (base) | ~176,9 mil M (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original con alineación de seguridad intacta |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | variable | GGUF | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros desarrolladores en la misma categoría (MoE multimodal de gran escala sin censura).

## Limitaciones y advertencias

- La abliteration degrada potencialmente la coherencia y la calidad en tareas sensibles; no es un modelo equivalente al base en todos los dominios.
- Riesgo elevado de generar contenido dañino, ilegal o inexacto: no debe desplegarse en aplicaciones de cara al público sin capas adicionales de moderación.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala, agravado por la reducción de rechazos.
- Sesgos heredados del corpus de entrenamiento del modelo base, no corregidos por la cuantización ni por la abliteration.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Aunque la licencia es Apache 2.0, el acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones; conviene revisar los términos del modelo base Qwen3.8-Flash-Next antes de uso comercial.
- El tamaño del repositorio (2.465,6 GB) implica requisitos de almacenamiento considerables y descargas largas.
- No se han publicado benchmarks específicos de esta variante, por lo que no hay evidencia cuantitativa de su rendimiento frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
