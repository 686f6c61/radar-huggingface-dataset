# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic, a su vez un derivado del Mistral Small 3.2 24B Instruct (versión 2506) de Mistral AI. El autor, richardyoung, ha aplicado técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) sobre el modelo base y ha publicado los pesos cuantizados para su uso con llama.cpp y Ollama. El modelo conserva la arquitectura transformer densa de Mistral Small 3.2, con 23.572.403.200 parámetros totales según los safetensors del modelo base.

El interés de esta ficha radica en que combina tres elementos poco habituales: un modelo de 24B de la familia Mistral Small, una modificación orientada a reducir los comportamientos de rechazo (etiquetada como "heretic" y "abliterated") y una distribución en GGUF con cuantización imatrix, pensada para inferencia local en hardware de consumo. El repositorio tiene 153 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

Es importante señalar que el acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, aunque la modificación heretic/abliterated puede afectar a las garantías y a la idoneidad para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3.2 24B Instruct 2506) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral Small 3.2 soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no detalladas en la informacion disponible) |
| Idiomas soportados | en (segun la model card; el modelo base es multilingue, pero la ficha solo declara ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de un derivado del Mistral Small 3.2 24B Instruct 2506. La arquitectura subyacente es un transformer denso de aproximadamente 23,57 mil millones de parámetros, sin mezcla de expertos. El autor ha aplicado una modificación de tipo "abliteration" (referida en los tags como "heretic" y "abliterated"), una técnica que identifica y elimina direcciones en el espacio de activaciones asociadas a respuestas de rechazo, con el objetivo de reducir la frecuencia con la que el modelo declina peticiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF o DPO en el modelo base o en el derivado. La cuantización se ha realizado con imatrix (matriz de importancia), un método que calibra los factores de cuantización por capa para preservar mejor la calidad en comparación con la cuantización uniforme. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct base.
- Razonamiento y respuesta a instrucciones en inglés (único idioma declarado en la model card).
- Reducción de comportamientos de rechazo gracias a la modificación abliterated/heretic, lo que amplía el rango de peticiones que el modelo atiende.
- Compatible con llama.cpp y Ollama, lo que permite ejecución local en CPU y GPU.
- Soporte de endpoints compatibles (tag endpoints_compatible), lo que facilita su integración en servicios con API tipo OpenAI.
- No se confirman en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Inferencia local en estación de trabajo: al estar en GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en una máquina con GPU de consumo, sin depender de servicios en la nube, lo que resulta adecuado para prototipado y experimentación.
- Investigación sobre alineación y rechazo: la modificación heretic/abliterated permite estudiar cómo cambia el comportamiento del modelo al eliminar direcciones de rechazo, un caso de uso académico concreto para investigadores de seguridad.
- Generación de texto creativo sin restricciones temáticas: para proyectos de escritura que requieren que el modelo no decline peticiones sobre temas sensibles, dentro de los límites legales aplicables.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en escenarios con información confidencial.
- Evaluación comparativa de cuantizaciones: el uso de imatrix permite medir la degradación de calidad frente al modelo en precisión completa, útil para quienes comparan métodos de cuantización.
- Integración en pipelines con API compatible: el tag endpoints_compatible sugiere que puede conectarse a clientes que esperan una API tipo OpenAI, facilitando pruebas de integración en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que no se detallan las variantes de cuantización. Como referencia, un modelo de 23,57 B en GGUF Q4 ocupa aproximadamente 13-14 GB, en Q5 unos 16-17 GB y en Q8 alrededor de 25 GB; estas cifras son estimaciones generales, no datos confirmados para este repositorio.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que las variantes Q4/Q5 funcionen en GPUs de consumo con 16-24 GB de VRAM (RTX 4080, RTX 4090) y que las variantes de mayor precisión requieran A100 o H100.
- Cabe en GPU de consumo: probablemente en las cuantizaciones más bajas, pero no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp y Ollama (declarados en los tags); también endpoints compatibles con API tipo OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF (este) | 23,57 B | no disponible | Apache 2.0 | GGUF | Derivado abliterated, acceso restringido |
| Mistral Small 3.2 24B Instruct 2506 (original) | ~24 B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base sin modificar, comportamiento de rechazo estándar |
| Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic (sin cuantizar) | 23,57 B | no disponible | Apache 2.0 | safetensors | Mismo derivado en precisión completa, base de esta cuantización |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La modificación abliterated/heretic reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es recomendable para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas de fidelidad para este derivado.
- La model card solo declara soporte de inglés, aunque el modelo base es multilingüe; el rendimiento en otros idiomas no está verificado.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en pipelines.
- La licencia Apache 2.0 se declara sobre el repositorio, pero la modificación heretic/abliterated puede plantear dudas sobre garantías y responsabilidad en uso comercial; conviene revisar los términos del modelo base de Mistral AI.
- Adopción muy baja (153 descargas, 0 likes): no hay evidencia comunitaria de estabilidad o calidad en producción.
- No se confirman capacidades de tool calling, agentes o visión, por lo que no debe asumirse su disponibilidad sin verificación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic
- Referencia arXiv citada en los tags: arxiv:2611.17846 (no verificada en la información disponible)
