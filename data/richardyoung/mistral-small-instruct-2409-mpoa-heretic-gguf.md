# richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF

## Resumen

Este repositorio contiene una cuantización en formato GGUF del modelo Mistral-Small-Instruct-2409-MPOA-heretic, una variante "abliterated"/"uncensored" del Mistral Small Instruct 2409 de Mistral AI, publicada por el usuario richardyoung. El modelo base parte de los 22.247.282.688 parámetros (aproximadamente 22,2 mil millones) del Mistral Small original, un transformer denso con 32.000 tokens de ventana de contexto, y le aplica una técnica de "ablación" de las direcciones de rechazo (refusal directions) para eliminar los comportamientos de negativa ante peticiones consideradas sensibles. El resultado es un modelo de investigación sin los filtros de seguridad alineados del original.

El repositorio ofrece únicamente pesos cuantizados en GGUF, pensados para ejecución local con llama.cpp y Ollama, e incluye variantes generadas con imatrix (matriz de importancia) para optimizar la calidad de cuantización. La etiqueta "MPOA" hace referencia al pipeline de modificación aplicado por el autor, que combina la ablación de rechazo con ajustes posteriores.

Es relevante como caso de estudio de las técnicas de "abliteration" aplicadas a modelos de 22B con contexto de 32K, y como ejemplo de los riesgos y consideraciones éticas que rodean a las variantes sin censura de modelos comerciales. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es la Mistral Research License (mrl), que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small Instruct 2409) |
| Parametros totales | 22.247.282.688 (~22,2B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Mistral Small original soporta 32.000 tokens) |
| Tipos de cuantizacion | GGUF con variantes imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo base es el Mistral Small Instruct 2409, un transformer denso de aproximadamente 22,2 mil millones de parámetros con atención estándar y una ventana de contexto de 32.000 tokens en su versión original. Sobre ese checkpoint, el autor aplica una técnica de "abliteration" (ablación de rechazo) que identifica y sustrae las direcciones en el espacio de activaciones asociadas a respuestas de negativa, eliminando el comportamiento de rechazo sin reentrenamiento completo. El pipeline "MPOA" del autor añade ajustes posteriores documentados en la model card del modelo base (no incluidos en la información disponible).

Los pesos publicados aquí son exclusivamente cuantizaciones GGUF, generadas con llama.cpp y optimizadas mediante imatrix (matriz de importancia calculada a partir de un corpus de calibración). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de calibración ni si hubo fases de RLHF o DPO en el modelo base más allá de las del Mistral Small Instruct oficial. La innovación técnica destacable es la propia ablación de rechazo y la cuantización con imatrix para preservar calidad a bajos bits.

## Capacidades

- Generación de texto conversacional en inglés, con capacidad de mantener diálogos multi-turno.
- Razonamiento y respuesta a instrucciones heredadas del Mistral Small Instruct 2409.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta variante).
- Sin filtros de rechazo alineados: responde a peticiones que el modelo original rechazaría (comportamiento "uncensored").
- Soporte de tool calling / function calling: no confirmado en esta variante; el modelo base lo soporta, pero la ablación puede afectar al formato.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en esta variante.
- Multilingüe: limitado a inglés según la etiqueta de idiomas del repositorio.
- Sin modo thinking explícito ni capacidades de visión o audio.

## Casos de uso

- Investigación sobre alineación y seguridad: estudiar cómo la ablación de rechazo afecta al comportamiento del modelo en dominios sensibles, comparando respuestas con el Mistral Small original.
- Evaluación de técnicas de abliteration: analizar la degradación o preservación de capacidades (código, matemáticas, razonamiento) tras eliminar las direcciones de rechazo.
- Despliegue local en estaciones de trabajo: al ser GGUF, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, útil para experimentación sin conexión.
- Pruebas de robustez de filtros: generar corpus de respuestas sin censura para entrenar o evaluar clasificadores de seguridad.
- Investigación sobre sesgos: examinar qué tipo de contenido emerge cuando se eliminan las negativas alineadas, como estudio de sesgos latentes.
- Benchmarking de cuantización: comparar la calidad de las variantes imatrix frente a cuantizaciones estándar del mismo modelo base en tareas de generación.
- Docencia y divulgación: demostrar de forma práctica qué es la abliteration y sus implicaciones, en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en cuantización Q4_K_M, 18-20 GB en Q5, 24-26 GB en Q8 y en torno a 44 GB en FP16 (estimación a partir de los 22,2B parámetros; los niveles exactos de cuantización del repo no están detallados).
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5, A100 40 GB o H100 para Q8 y FP16, RTX 3090 (24 GB) para cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con cuantizaciones más agresivas (Q3 o inferiores) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; no se indica soporte nativo para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Mistral-Small-Instruct-2409-MPOA-heretic-GGUF) | ~22,2B | no disponible (32K en el base) | mrl | GGUF | Variante abliterated, solo inglés, acceso gated |
| Mistral Small Instruct 2409 (original) | ~22,2B | 32K | mrl | safetensors, GGUF | Modelo alineado con filtros de seguridad |
| Mistral NeMo 12B | 12B | 128K | Apache 2.0 | safetensors, GGUF | Menor tamaño, mayor contexto, licencia permisiva |
| Qwen2.5 14B Instruct | 14B | 32K (128K en algunas variantes) | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Modelo "uncensored": la ablación de rechazo elimina los filtros de seguridad, por lo que puede generar contenido dañino, ilegal o éticamente problemático; no apto para producción sin moderación externa.
- Sesgos conocidos: hereda los sesgos del Mistral Small Instruct 2409 y la ablación puede amplificar respuestas sesgadas o estereotipadas.
- Riesgo de alucinación: elevado en tareas factuales, como en cualquier LLM de este tamaño; la ablación no corrige este problema.
- Limitaciones de idioma: solo inglés según la etiqueta del repositorio; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Mistral Research License (mrl) restringe el uso comercial; además, el acceso es gated y requiere aceptar condiciones.
- Caveat para producción: la cuantización GGUF puede degradar ligeramente la calidad frente a los pesos originales; las variantes imatrix mitigan pero no eliminan esta pérdida.
- El pipeline "MPOA" y los detalles de la ablación no están documentados en la información disponible; la reproducibilidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF
- Modelo base (Hugging Face): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic
- Mistral Small Instruct 2409 (original): https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
