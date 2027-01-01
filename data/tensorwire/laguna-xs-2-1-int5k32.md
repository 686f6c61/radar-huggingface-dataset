# tensorwire/Laguna-XS-2.1-int5k32

## Resumen

Laguna-XS-2.1-int5k32 es una cuantización a 5 bits del modelo base poolside/Laguna-XS-2.1, realizada por el usuario Tensorwire y publicada en Hugging Face. El modelo original lo desarrolla poolside y la versión cuantizada conserva la licencia OpenMDW-1.1 del original. El pipeline declarado es text-generation, con etiquetas que indican uso conversacional y de código, y está distribuido en 40 ficheros safetensors, uno por capa, más un fichero skeleton con embeddings y cabecera de salida.

La relevancia de esta ficha radica en que no es un modelo nuevo sino un formato de pesos propietario orientado exclusivamente al motor Tensorwire: los ficheros safetensors se pueden abrir con cualquier lector de safetensors, pero transformers y vLLM no pueden cargar este layout como modelo. El tamaño total del repositorio es de 23,62 GB, con 30 312 tensores en formato int5k32 (22,85 GB) y 201 tensores en F16 (0,41 GB).

La cuantización emplea una estructura de bloques inspirada en Q5_K de llama.cpp: grupos de 256 pesos divididos en 8 bloques de 32, con enteros de 5 bits por peso, escala y mínimo de 6 bits por bloque y dos factores FP16 por grupo, lo que resulta en 5,5 bits por peso de media. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto del modelo original en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es poolside/Laguna-XS-2.1; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño de los pesos) |
| Parametros activos | no disponible (no se indica que sea MoE, aunque se mencionan "expertos" y "router" en la descripción de la cuantización) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso) y F16 para embeddings, normas y bias del router |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors por capas (L00000.safetensors a L00039.safetensors) más skeleton.safetensors; requiere el motor Tensorwire |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base poolside/Laguna-XS-2.1 ni sus datos de entrenamiento. La información disponible se limita al proceso de cuantización aplicado por Tensorwire: se cuantizaron a int5k32 las capas lineales, los expertos, el router y la cabecera de salida, mientras que los embeddings, las normas y el pequeño bias del router se mantuvieron en FP16. Los valores BF16 de los tensores FP16 se truncaron a FP16, con pérdida de bits en valores muy pequeños.

El formato int5k32 replica la estructura de bloques de Q5_K de llama.cpp pero con un orden de bytes propio: cada fila de una matriz de pesos se corta en grupos de 256 pesos, cada grupo en 8 bloques de 32, cada peso es un entero de 5 bits, cada bloque tiene una escala y un mínimo de 6 bits, y cada grupo tiene dos factores FP16 para esos parámetros. El resultado son 5,5 bits por peso. Los tensores se reorganizaron en un fichero por capa. No se ha publicado información sobre RLHF, DPO, número de tokens de entrenamiento ni innovaciones técnicas del modelo original.

## Capacidades

- Generación de texto en pipeline text-generation.
- Uso conversacional según las etiquetas del repositorio.
- Capacidades de código, también según las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo de pensamiento, visión o audio: no disponible.
- Carga en transformers y vLLM: no soportada con este layout; requiere el motor Tensorwire.

## Casos de uso

- Inferencia con el motor Tensorwire en entornos controlados: el formato está diseñado exclusivamente para ese motor, por lo que su uso principal es servir el modelo a través de él, aprovechando la reducción a 5,5 bits por peso para disminuir el espacio de almacenamiento respecto al modelo original en BF16.
- Despliegue en infraestructura con restricciones de memoria: al ocupar 23,62 GB en disco frente al tamaño del modelo original, puede encajar en nodos con menos memoria que los necesarios para la versión sin cuantizar, siempre que se use Tensorwire como runtime.
- Evaluación comparativa de cuantizaciones: sirve para medir la degradación de calidad de int5k32 frente al modelo original, verificando si las respuestas difieren en tareas de código o conversación.
- Integración en pipelines de generación de código: la etiqueta code sugiere uso en asistencia de programación, aunque la ausencia de datos de benchmarks impide garantizar su rendimiento en producción.
- Verificación de integridad de artefactos: el repositorio incluye MANIFEST.md5, lo que permite validar copias en entornos de despliegue con `md5sum -c MANIFEST.md5`.
- Archivado y distribución de pesos: al estar dividido en un fichero por capa, facilita la descarga y el almacenamiento parcial o distribuido en sistemas de ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmark de la tarjeta original pertenecen a los pesos originales en el software del creador y no a esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; el repositorio ocupa 23,62 GB en disco y el recuento de parámetros no está verificado, por lo que no se debe inferir la VRAM a partir de él. Como referencia orientativa, el almacenamiento de los pesos en int5k32 es de 22,85 GB más 0,41 GB en F16, y la inferencia requiere además memoria para el contexto y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del motor Tensorwire y del tamaño real de parámetros, que no está verificado.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es un fichero GGUF y no se puede cargar con llama.cpp; transformers y vLLM no pueden cargar este layout, por lo que para esos programas hay que usar el repositorio original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Laguna-XS-2.1-int5k32 | no disponible | no disponible | no disponible | openmdw-1.1 | Hugging Face, requiere motor Tensorwire |
| poolside/Laguna-XS-2.1 (original) | no disponible | no disponible | no disponible | openmdw-1.1 | Hugging Face, compatible con transformers y vLLM |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | openmdw-1.1 | no disponible |

La comparación más directa es con el modelo original poolside/Laguna-XS-2.1: misma licencia y mismo origen, pero con pesos sin cuantizar y compatibilidad con los runtimes estándar. No se dispone de información sobre otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos de 5 bits son cercanos a los originales pero no idénticos; las respuestas pueden diferir de las del modelo original.
- El truncado de BF16 a FP16 en los tensores FP16 provoca pérdida de bits en valores muy pequeños.
- Los benchmarks publicados en la tarjeta del modelo original no son aplicables a esta versión cuantizada.
- El formato solo funciona con el motor Tensorwire; no es GGUF para llama.cpp y transformers y vLLM no pueden cargarlo.
- Las limitaciones, riesgos y recomendaciones de uso de la tarjeta original también aplican aquí.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la documentación disponible.
- Restricciones de licencia: OpenMDW-1.1, la misma que el original; el fichero LICENSE es el del creador original. Tensorwire realizó los cambios descritos y poolside no los ha revisado.
- Idioma y contexto: no se declaran idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en producción sin una evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Laguna-XS-2.1-int5k32
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- Repositorio de origen citado: revisión c5f36269bbdbd3f27fddc9a9f9dbae0cf2cf57db de poolside/Laguna-XS-2.1
- Licencia OpenMDW-1.1: fichero LICENSE incluido en el repositorio
