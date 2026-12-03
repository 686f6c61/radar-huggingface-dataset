# shobsd/gemma-4-12B-it-qat-4bit-g32-mlx

## Resumen

gemma-4-12B-it-qat-4bit-g32-mlx es una conversión a formato MLX del modelo Gemma 4 de 12B parámetros en su variante instruction-tuned y entrenada con cuantización consciente (QAT, quantization-aware training). Lo publica el usuario shobsd a partir de los pesos oficiales de Google `google/gemma-4-12B-it-qat-q4_0-unquantized`, aplicando una cuantización afín de 4 bits con tamaño de grupo 32 para que el modelo pueda ejecutarse de forma nativa en el framework MLX de Apple (Apple Silicon). El problema que resuelve es la ausencia de una build MLX lista para usar de este Gemma 4 QAT, de modo que aplicaciones locales en dispositivos Apple pueden descargar los pesos ya convertidos sin tener que ejecutar el proceso de conversión y cuantización por su cuenta.

El modelo conserva los 11.959.730.224 parámetros del Gemma 4 de 12B original y el repo ocupa 7,6 GB, lo que refleja la compresión propia de la cuantización a 4 bits frente a los pesos en bf16. La model card indica que los pesos no se han modificado más allá de la cuantización y que esta es exactamente la build empleada como modelo escritor en iPads de 16 GB dentro de una aplicación de estudio offline sobre el Bhagavad Gita y los Upanishads, que ejecuta todos los modelos en el propio dispositivo.

La relevancia actual es doble: por un lado, demuestra un flujo de trabajo reproducible de conversión de pesos QAT de Google a MLX para inferencia local en Apple Silicon; por otro, es un ejemplo de distribución de modelos empaquetados para una aplicación concreta, con licencia Apache 2.0 heredada del modelo base. No obstante, la información publicada por el autor es mínima: no hay datos de benchmarks, idiomas, pipeline ni detalles de entrenamiento más allá de la procedencia de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; el tag del repo es `gemma4_unified`) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (affine), tamaño de grupo 32, formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `safetensors`) |
| Tamano del repo | 7,6 GB |
| Modelo base | google/gemma-4-12B-it-qat-q4_0-unquantized (revision b6ed86275a6a5735884e208bfed95b445a684ca2) |
| Libreria | MLX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 de Google y del tag `gemma4_unified` asociado al repositorio. Se sabe que el modelo base es la variante instruction-tuned de 12B parámetros entrenada por Google con cuantización consciente (QAT), es decir, que el entrenamiento incorpora la simulación de cuantización para que los pesos resultantes toleren mejor la compresión a 4 bits. El autor de esta conversión no aporta datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta ficha concreta no está en el entrenamiento sino en el empaquetado: se parte de los pesos QAT oficiales sin cuantizar (`q4_0-unquantized`) y se aplica una cuantización afín de 4 bits con grupo de 32 en MLX, manteniendo el resto de pesos sin cambios. El resultado es una build pensada para ejecutarse con la librería MLX en hardware Apple Silicon, lo que permite inferencia local en dispositivos con memoria unificada limitada, como un iPad de 16 GB. No se documentan técnicas adicionales como decodificación especulativa, atención lineal ni modos de razonamiento explícitos.

## Capacidades

- Generación de texto en modo instruction-tuned, heredada del modelo base Gemma 4 12B it.
- Razonamiento y conversación multi-turno, al ser una variante it (instruction-tuned).
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Cuantización a 4 bits con grupo de 32, orientada a reducir huella de memoria en dispositivos con memoria unificada.
- Uso como modelo escritor en una aplicación offline de estudio (según la model card, para textos del Bhagavad Gita y los Upanishads).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Aplicaciones de estudio offline en iPad: la model card indica que esta build se usa como modelo escritor en una app de estudio del Bhagavad Gita y los Upanishads que corre íntegramente en el dispositivo; encaja porque los pesos en 4 bits MLX caben en 16 GB de memoria unificada.
- Asistente de escritura local en Mac con Apple Silicon: al estar en formato MLX, se puede cargar con `mlx-lm` para generar y reescribir texto sin conexión, aprovechando la memoria unificada del chip.
- Prototipado de aplicaciones de chat privadas: al ejecutarse en local, los datos del usuario no salen del dispositivo, lo que resulta adecuado para entornos con requisitos de privacidad.
- Distribución de modelos dentro de apps iOS/iPadOS: el patrón de publicar la build en Hugging Face para que la app la descargue tras la instalación facilita actualizaciones de pesos sin recompilar la aplicación.
- Evaluación de pipelines de cuantización QAT en MLX: sirve como referencia para comparar la calidad de una conversión 4-bit grupo 32 frente a otras configuraciones de cuantización sobre el mismo modelo base.
- Generación de texto asistida en dispositivos con recursos limitados: para tareas de resumen, reescritura o preguntas y respuestas sobre documentos cortos donde no se dispone de GPU dedicada.
- Investigación sobre inferencia en el borde: útil para medir latencia y consumo de memoria de un modelo de 12B cuantizado en hardware Apple, aunque el autor no publica cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 7,6 GB en disco; en inferencia MLX la huella en memoria unificada será del orden del tamaño de los pesos más overhead de activaciones y caché KV, aunque el autor no publica cifras exactas.
- Hardware objetivo declarado: iPads con 16 GB de memoria unificada, según la model card.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4 y chips A-series recientes compatibles con MLX).
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: no es un formato para CUDA. En Apple Silicon, 16 GB de memoria unificada es el mínimo indicado por el autor.
- Opciones de despliegue: MLX (`mlx-lm`) y el ecosistema MLX para Apple; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no consumen pesos MLX de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| shobsd/gemma-4-12B-it-qat-4bit-g32-mlx | 11,96B | no disponible | 4-bit afín, grupo 32 | Apache 2.0 | MLX safetensors | Hugging Face, 37 descargas |
| google/gemma-4-12B-it-qat-q4_0-unquantized (base) | 11,96B | no disponible | sin cuantizar (QAT q4_0) | Apache 2.0 | safetensors | Hugging Face (oficial) |
| Otras builds MLX de Gemma 4 12B | no disponible | no disponible | variable | Apache 2.0 | MLX | no disponible |

La comparativa se limita al modelo base oficial, del que esta build deriva directamente. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría, por lo que no es posible establecer diferencias de calidad entre esta conversión y otras cuantizaciones del mismo Gemma 4.

## Limitaciones y advertencias

- La información publicada por el autor es mínima: no hay benchmarks, idiomas declarados, longitud de contexto ni detalles de entrenamiento, lo que dificulta evaluar su calidad antes de usarlo.
- Al ser una conversión de pesos de terceros, no está respaldada oficialmente por Google; la responsabilidad de la cuantización recae en el autor del repo.
- La cuantización a 4 bits puede degradar la calidad frente a los pesos QAT sin cuantizar, especialmente en tareas de razonamiento o código; el autor no aporta mediciones.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o en servidores x86 sin conversión adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje instruction-tuned; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google por si imponen condiciones adicionales no reflejadas en esta ficha.
- El modelo se publicó para un caso de uso muy concreto (una app de estudio offline); su idoneidad para producción general no está validada.
- El número de descargas (37) y la ausencia de likes sugieren una adopción muy limitada, sin comunidad que haya reportado problemas o mejoras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shobsd/gemma-4-12B-it-qat-4bit-g32-mlx
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Framework MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
