# orcarouter/Flint-abliterated-GGUF

## Resumen

Flint-abliterated-GGUF es una versión cuantizada en formato GGUF del modelo base RecursiveSI/flint, publicada por el usuario orcarouter en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de aproximadamente 39.800 millones de parámetros totales, con pesos en precisión mixta y cuantización generada mediante imatrix, pensado para su ejecución local a través de llama.cpp. La variante "abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo en el espacio de activaciones, orientada a reducir las negativas del modelo a responder determinados prompts.

El modelo está etiquetado para generación de texto, razonamiento, programación y flujos agénticos, con soporte declarado de inglés y chino. Su relevancia actual radica en que ofrece un MoE de casi 40.000 millones de parámetros en un formato que puede desplegarse en infraestructura local sin depender de APIs propietarias, aunque el repositorio está restringido (gated) y requiere aceptar condiciones de acceso en Hugging Face.

La ficha se basa exclusivamente en los metadatos públicos del repositorio. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens procesados ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según etiquetas del repositorio; detalles de capas no disponibles |
| Parámetros totales | 39.785.287.456 (~39,8 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con precisión mixta e imatrix; niveles concretos (Q4_K_M, Q5_K_M, etc.) no disponibles |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio identifica el modelo como MoE y lo deriva del checkpoint RecursiveSI/flint mediante cuantización GGUF con precisión mixta e imatrix. La etiqueta "abliterated" señala que se ha practicado una ablación de la dirección de rechazo sobre el modelo base, una técnica que modifica las activaciones internas para eliminar el comportamiento de negativa ante ciertas categorías de prompts. No se especifican en la información disponible el número de expertos, el enrutador, la dimensión oculta, el número de capas ni la ventana de contexto nativa.

Tampoco hay datos públicos en el repositorio sobre el volumen de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni innovaciones técnicas del modelo base más allá de las etiquetas que mencionan razonamiento, programación y capacidades agénticas. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Razonamiento y resolución de problemas, indicado por la etiqueta "reasoning".
- Generación y asistencia en programación ("coding").
- Flujos agénticos y razonamiento multi-paso ("agentic").
- Soporte declarado de inglés y chino.
- Comportamiento "uncensored" derivado de la ablación, orientado a reducir rechazos en prompts sensibles.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere despliegue mediante servidores compatibles con la API de OpenAI a través de llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue local de un asistente conversacional: al estar en formato GGUF y ser compatible con llama.cpp, puede ejecutarse en estaciones de trabajo con GPU de consumo o en servidores propios, manteniendo las conversaciones fuera de APIs de terceros.
- Generación de código en entornos con requisitos de privacidad: el modelo puede integrarse en editores o pipelines internos donde el código no debe salir de la infraestructura de la organización, aprovechando su orientación a programación.
- Prototipado de agentes autónomos: la etiqueta "agentic" y el formato GGUF permiten montar bucles de razonamiento multi-paso con llama.cpp como backend en entornos de investigación.
- Investigación sobre alineación y filtros de seguridad: la variante abliterated es útil para estudiar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo en comparación con el base.
- Procesamiento bilingüe inglés-chino: tareas de traducción, resumen o atención al cliente en mercados que requieran ambos idiomas, dentro de las capacidades declaradas.
- Experimentación con arquitecturas MoE en hardware limitado: al ser un MoE cuantizado, permite estudiar el comportamiento de modelos de este tipo sin disponer de clústeres de GPU de gran escala, aunque el rendimiento real dependerá de los parámetros activos, que no se han publicado.
- Entornos de evaluación con restricciones de contenido: para equipos que necesitan medir la robustez de sus propios filtros externos sin que el modelo añada rechazos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~39,8 mil millones de parámetros totales, una cuantización de 4 bits requeriría del orden de 20-24 GB solo para los pesos, más overhead de contexto y caché KV; una cuantización de 8 bits superaría los 40 GB. Los niveles exactos publicados no están disponibles.
- GPU recomendadas: no disponibles de forma oficial. Por tamaño, un despliegue completo encajaría en A100 40/80 GB, H100 o configuraciones multi-GPU. En GPU de consumo, una RTX 4090 (24 GB) podría alojar cuantizaciones de 4 bits ajustadas, con posible offload a RAM.
- GPU de consumo: viable en el límite con cuantizaciones bajas y contexto reducido; en tarjetas de 16 GB o menos probablemente requerirá offload parcial a CPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, servidores compatibles con la API de OpenAI); la etiqueta "endpoints_compatible" apunta a este tipo de servidores. vLLM y TGI no están confirmados para este repositorio GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros activos que permitan una comparación rigurosa con alternativas. La siguiente tabla recoge únicamente lo verificable a partir de los metadatos.

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-abliterated-GGUF (este) | ~39,8 B (MoE) | no disponible | Apache 2.0 | GGUF | Variante abliterated, acceso restringido |
| RecursiveSI/flint (base) | no disponible | no disponible | no disponible | safetensors (presumible) | Modelo original sin ablación |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | Sin datos para comparar |

## Limitaciones y advertencias

- La ablación de rechazo puede aumentar la probabilidad de respuestas dañinas, inexactas o inapropiadas; no debe desplegarse en producción orientada a usuarios finales sin filtros externos robustos.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos de evaluación que permitan cuantificarlo.
- Idiomas limitados a inglés y chino según el repositorio; el rendimiento en castellano no está garantizado.
- Longitud de contexto desconocida, lo que impide planificar aplicaciones con documentos largos.
- El repositorio es de acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base RecursiveSI/flint, ya que la licencia del derivado puede estar condicionada por la del original.
- No se especifican parámetros activos del MoE, por lo que las estimaciones de rendimiento y latencia son inciertas.
- Ausencia de benchmarks publicados: no hay evidencia verificable de su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Flint-abliterated-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- llama.cpp (runtime compatible): https://github.com/ggerganov/llama.cpp
