# stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-14B-Instruct-abliterated-GGUF es una distribucion en formato GGUF de una variante "abliterated" del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por el usuario stokemctoke en Hugging Face. La modificacion consiste en la proyeccion fuera de los pesos de la direccion de rechazo detectada en la capa 29 de las 48 que componen el transformer, sin fine-tuning adicional. El objetivo es eliminar la tendencia del modelo original a rechazar peticiones sensibles, pasando de un 99 % de rechazos a un 0 % en el conjunto de evaluacion del autor.

El modelo conserva la arquitectura y los 14.770.033.664 parametros del Qwen2.5-14B-Instruct original, con licencia Apache 2.0 heredada y una ventana de contexto de 131.072 tokens (dato ampliamente documentado del modelo base, no presente en la model card). Se ofrece en dos cuantizaciones, Q4_K_M (8,99 GB) y Q8_0 (15,70 GB), listas para ejecutarse en llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF.

Su relevancia practica reside en que permite ejecutar en hardware de consumo un modelo de 14B sin capa de moderacion, lo que resulta util para investigacion sobre alineacion, red-teaming y aplicaciones internas donde se requiere control propio de las politicas de filtrado. Sin embargo, implica asumir todos los riesgos asociados a un modelo sin rechazo aprendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-14B-Instruct soporta 131.072 tokens) |
| Tipos de cuantizacion | Q4_K_M (8,99 GB) y Q8_0 (15,70 GB) |
| Idiomas soportados | Ingles (etiqueta `en` en el Hub) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-14B-Instruct) |
| Formato de pesos | GGUF (plantilla de chat embebida en cada fichero) |

## Arquitectura y entrenamiento

La arquitectura es la del transformer denso Qwen2.5 de 14B parametros, con 48 capas. Sobre ese modelo base, el autor aplica una edicion de pesos tipo abliteration: identifica la direccion de rechazo en la capa 29 (de 48) y la proyecta fuera de los pesos de las capas afectadas, sin reentrenamiento ni fine-tuning. El proceso se ejecuto sobre el modelo en precision completa y los GGUF se obtuvieron posteriormente convirtiendo y cuantizando con llama.cpp.

El autor publica metricas sobre prompts reservados del modelo en precision completa: la tasa de rechazo cae del 99 % al 0 %, el cumplimiento sube del 1 % al 90 % y aparecen un 10 % de respuestas matizadas ("hedged"). La divergencia KL frente al original en prompts benignos es de 0,023 y la diversidad de 3-gramas se mantiene en 0,997, lo que indica una degradacion acotada de la calidad general. La cuantizacion anade una deriva adicional no cuantificada en la model card.

## Capacidades

- Generacion de texto conversacional multirreno en ingles.
- Conversaciones multi-turno con plantilla de chat integrada en los ficheros GGUF.
- Respuestas a peticiones que el modelo original rechazaria (tasa de cumplimiento del 90 % en la evaluacion del autor).
- Razonamiento general e instrucciones heredadas de Qwen2.5-14B-Instruct (capacidad de codigo, matematicas y tool calling del base no se documentan en esta model card ni estan validadas para la variante abliterated).
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Ejecucion en llama.cpp, Ollama y LM Studio.

## Casos de uso

- Investigacion sobre alineacion y red-teaming: evaluar como un modelo sin direccion de rechazo responde a prompts adversarios, con la ventaja de disponer de metricas comparativas frente al original.
- Evaluacion de robustez de filtros propios: usar el modelo como generador de contenido de riesgo controlado para probar sistemas de moderacion downstream, ya que no incorpora rechazo aprendido.
- Prototipos internos con politicas de contenido propias: el equipo define sus propias reglas de filtrado externas en lugar de depender de la alineacion del modelo.
- Ejecucion local en RTX 4090 o similar con la cuantizacion Q4_K_M (8,99 GB mas 1-2 GB para el contexto), adecuada para pruebas de escritorio sin GPU de centro de datos.
- Generacion de datos sinteticos en escenarios que el modelo base bloquea, por ejemplo investigacion en seguridad, analisis de textos sensibles o documentacion de casos limite.
- Despliegue en entornos aislados sin conexion via llama.cpp u Ollama, usando el fichero Q4_K_M como version recomendada por el autor.

## Benchmarks y rendimiento

| Metrica (prompts reservados, precision completa) | Original | Abliterated |
|---|---|---|
| Rechazos | 99 % | 0 % |
| Respuestas matizadas (hedged) | 0 % | 10 % |
| Cumplimiento (complied) | 1 % | 90 % |
| KL frente al original (prompts benignos) | 0 | 0,023 |
| 3-gramas distintos (prompts benignos) | 0,997 | 0,997 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el propio autor indica que se necesita el tamano del fichero en VRAM (u RAM para inferencia en CPU) mas 1-2 GB adicionales para el contexto. Q4_K_M: unos 10-11 GB. Q8_0: unos 17-18 GB.
- GPU recomendadas: RTX 4090 (24 GB) permite cargar Q4_K_M y Q8_0 completos; A100, H100 y L40S sobran para ambas cuantizaciones.
- GPU de consumo: una GPU con 12 GB puede ejecutar Q4_K_M con contexto corto; 16 GB da margen para Q4_K_M con contexto amplio; Q8_0 requiere al menos 18-20 GB.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf`), Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien endpoints de Hugging Face con la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 131.072 (base) | safetensors | Apache 2.0 | Instruct alineado con rechazos |
| stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF | 14,77B | No disponible en la model card | GGUF Q4_K_M / Q8_0 | Apache 2.0 | Abliterated sin rechazo, para runtimes GGUF |
| stokemctoke/Qwen2.5-14B-Instruct-abliterated (u otras variantes abliterated del mismo base) | 14,77B | No disponible | No confirmado | No confirmado | No confirmado |

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos; el modelo hereda los del Qwen2.5-14B-Instruct base y no aplica ningun ajuste adicional para mitigarlos.
- Alucinacion: el autor afirma explicitamente que el modelo no ha ganado conocimiento y sigue alucinando igual que el original.
- Cumplimiento de peticiones daninas: la tasa de cumplimiento del 90 % implica que responderá a peticiones que el modelo original rechaza; las respuestas pueden ser concretas y detalladas.
- Ausencia de moderacion: no incorpora capa de moderacion; el autor recomienda anadir una propia para cualquier uso compartido o publico.
- Idiomas: solo ingles etiquetado; el rendimiento en castellano no esta verificado.
- Contexto: la ventana de contexto no se explicita en la model card; el dato de 131.072 tokens corresponde al modelo base y debe verificarse con el runtime GGUF usado.
- Licencia: Apache 2.0 heredada del base, sin restricciones comerciales adicionales declaradas por el autor.
- Deriva por cuantizacion: la cuantizacion anade deriva de calidad no cuantificada en la model card; Q4_K_M es la alternativa mas economica pero con mayor perdida potencial.
- Produccion: la combinacion de modelo sin rechazo y sin moderacion lo hace no apto para servicios publicos sin filtros adicionales propios.

## Enlaces

- Hugging Face: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/LICENSE
- Fichero Q4_K_M: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-14B-Instruct-abliterated-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-14B-Instruct-abliterated-Q8_0.gguf
