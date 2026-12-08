# richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-ARA-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Mistral-Small-Instruct-2409-ARA-heretic, una variante "abliterated" (también llamada "heretic") del Mistral-Small-Instruct-2409 de Mistral AI. El trabajo lo publica el usuario richardyoung y consiste en aplicar técnicas de eliminación de rechazo (refusal removal) sobre el modelo instruct original, con el objetivo de reducir los comportamientos de negativa del modelo ante determinadas peticiones. El resultado se distribuye exclusivamente en formato GGUF, pensado para su uso con llama.cpp y Ollama.

El modelo subyacente es un transformer denso de aproximadamente 22.250 millones de parámetros (22,25 B), según los datos reales de safetensors del modelo base. Se trata de la generación Mistral-Small de septiembre de 2024 (2409), que Mistral AI publicó bajo licencia MRL (Mistral Research License). Esta ficha cubre la versión cuantizada GGUF, por lo que las capacidades técnicas coinciden con las del modelo base, mientras que los detalles de cuantización y despliegue son específicos de este repositorio.

La relevancia de esta publicación es acotada y de carácter investigador: se enmarca en el debate técnico sobre si la eliminación de rechazo mediante abliteration resulta cada vez más difícil en modelos recientes. El repositorio tiene un uso limitado (114 descargas, 0 likes en el momento de la consulta), acceso restringido (gated) y una licencia que no es de código abierto permisiva. No debe confundirse con un modelo oficial de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Small-Instruct-2409) |
| Parametros totales | 22.247.282.688 (~22,25 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (repositorio de cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI (familia Mistral-Small, generación 2409) con unos 22,25 B de parámetros. Sobre ese modelo instruct se aplicó un proceso de "abliteration" o eliminación de rechazo, que consiste en identificar y modificar direcciones en el espacio de activaciones asociadas a las respuestas de negativa, de modo que el modelo deje de rechazar ciertas peticiones. La información disponible no detalla el método exacto (por ejemplo, si se usó directional ablation, LoRA quirúrgico u otras variantes), ni el conjunto de datos de calibración empleado.

La cuantización a GGUF se realizó presumiblemente con la herramienta de cuantización de llama.cpp; el tag "imatrix" sugiere el uso de matrices de importancia para calibrar la cuantización, aunque no se especifican los niveles publicados ni el dataset de calibración. No hay información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card oficial de Mistral-Small-Instruct-2409, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct de Mistral.
- Razonamiento y respuesta a instrucciones de complejidad media-alta, propio de un modelo de ~22 B.
- Generación de código y tareas de matemáticas (capacidades del modelo base; sin benchmarks específicos en esta ficha).
- Comportamiento de rechazo reducido respecto al modelo original, orientado a investigación sobre alineación y seguridad.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas específicamente.
- Capacidades multilingües: la model card solo declara inglés.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la eliminación de rechazo afecta al comportamiento del modelo y qué riesgos introduce, comparándolo con el Mistral-Small-Instruct original.
- Evaluación de técnicas de abliteration: permite reproducir y medir la eficacia del método "heretic" sobre un modelo de ~22 B en tareas controladas de laboratorio.
- Experimentación local con llama.cpp u Ollama: al estar en GGUF, se puede ejecutar en estaciones de trabajo con GPU de consumo para pruebas de inferencia sin infraestructura en la nube.
- Análisis de robustez de filtros de seguridad: útil para probar si los sistemas de moderación externos detectan respuestas que el modelo base habría rechazado.
- Generación de texto creativo sin restricciones en entornos de investigación: para estudiar sesgos y estilos de respuesta en dominios donde el modelo original mostraba negativas.
- Docencia y divulgación técnica: como ejemplo práctico de cuantización GGUF, uso de imatrix y despliegue con llama.cpp/Ollama en un modelo de tamaño medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~22,25 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 13-15 GB y las de 8 bits en torno a 24 GB, aunque estos valores son estimaciones generales y no datos publicados para este repositorio.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría esperar uso en RTX 4090 (24 GB) con cuantizaciones bajas, A100 o H100 para cuantizaciones altas o mayor contexto.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 24 GB con cuantizaciones de 4-5 bits, sujeto a verificación con los ficheros concretos del repositorio.
- Opciones de despliegue: llama.cpp, Ollama (tags del repositorio) y servidores compatibles con endpoints GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-ARA-heretic-GGUF (este) | ~22,25 B | no disponible | MRL | GGUF | Variante abliterated, acceso restringido, solo inglés |
| Mistral-Small-Instruct-2409 (original) | ~22 B | no disponible en esta ficha | MRL | safetensors | Modelo oficial de Mistral AI, con rechazo estándar |
| richardyoung/Mistral-Small-Instruct-2409-ARA-heretic | ~22,25 B | no disponible | MRL | safetensors | Modelo base de esta cuantización, mismo comportamiento |
| Otras variantes abliterated de la familia Mistral-Small | ~22 B | no disponible | MRL | GGUF / safetensors | Alternativas de investigación con enfoque similar |

## Limitaciones y advertencias

- La eliminación de rechazo puede aumentar la probabilidad de generar contenido dañino, sesgado o inexacto; no es apta para producción sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se ha evaluado específicamente en esta variante.
- Solo se declara inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia MRL (Mistral Research License): restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribución y automatización.
- Repositorio con pocas descargas y sin validación comunitaria; el autor no publica benchmarks ni detalles del proceso de abliteration o de cuantización.
- No se confirma soporte de tool calling, agentes ni contexto largo en esta variante; verificar con el modelo base antes de asumir capacidades.
- El tag "uncensored" y la naturaleza del proyecto implican que las salvaguardas del modelo original pueden estar desactivadas total o parcialmente.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF
- Modelo base de la cuantización: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic
- Referencia sobre abliteration y dificultad de eliminación de rechazo: resultado de búsqueda "Is Abliteration Getting Harder? Not Uniformly: Refusal Removal by..." (URL ofuscada en la información proporcionada; no verificable directamente)
- Modelo original de Mistral AI (Mistral-Small-Instruct-2409): no incluido en la información proporcionada; consultar el repositorio oficial de Mistral AI en Hugging Face.
