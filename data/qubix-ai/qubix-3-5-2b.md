# qubix-ai/qubix-3.5-2b

## Resumen

Qubix 3.5 2B es un repositorio de staging en formato GGUF publicado por qubix-ai que, en el momento de su creacion, contiene una copia sin modificar del modelo base Qwen/Qwen3.5-2B cuantizado a 2 bits (variante UD-IQ2_XXS). No se trata de un modelo entrenado por Qubix: la propia model card indica explicitamente que es un GGUF de staging no fine-tuneado, seleccionado por tamano minimo de descarga y no por calidad. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del base, aunque no se documentan detalles adicionales.

El modelo cuenta con 1.881.825.088 parametros totales segun los metadatos del Hub, un unico archivo de 768.270.592 bytes (aproximadamente 0,715 GiB) y licencia Apache-2.0. Su relevancia actual es limitada: sirve como punto de partida para un futuro fine-tuning sobre un dataset Qubix que aun no se ha realizado, y como referencia de cuantizacion extrema para entornos con restricciones severas de memoria. Cualquier uso en produccion deberia evaluarse frente a cuantizaciones de mayor calidad del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (2 bits, imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la informacion disponible; el repositorio es una copia cuantizada del modelo base Qwen/Qwen3.5-2B, por lo que sus caracteristicas arquitectonicas corresponden a dicho modelo. La cuantizacion aplicada es UD-IQ2_XXS, una cuantizacion de clase 2 bits generada con imatrix, extraida del repositorio unsloth/Qwen3.5-2B-GGUF.

No se ha realizado ningun entrenamiento ni fine-tuning sobre el dataset Qubix. La model card advierte que no debe describirse como un modelo Qubix entrenado hasta que se completen entrenamiento, evaluacion y exportacion. Para fine-tuning se recomienda partir del checkpoint original Qwen/Qwen3.5-2B con un flujo de Unsloth, y no editar el GGUF con un editor de metadatos. La plantilla de chat original de Qwen debe mantenerse: define la serializacion de mensajes y no debe sustituirse por un prompt largo de instrucciones Qubix.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado y la plantilla de chat de Qwen.
- Procesamiento image-text-to-text (pipeline declarado), aunque sin detalles documentados sobre el soporte multimodal efectivo.
- Soporte de etiquetas think heredado del modelo base (la model card no lo detalla).
- Tool calling: no ejecutado por los pesos. La model card indica que las herramientas deben implementarse en el runtime anfitrion, que valida comandos contra su registro activo, comprueba permisos, ejecuta operaciones aprobadas y devuelve resultados reales.
- El modelo no debe inventar resultados de herramientas ni afirmar que una accion ha tenido exito sin un resultado exitoso del runtime.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de cuantizacion extrema: usar el archivo UD-IQ2_XXS para medir la degradacion de calidad frente a cuantizaciones de mayor precision del mismo modelo base antes de decidir una cuantizacion de produccion.
- Entornos con memoria muy restringida: desplegar el modelo en dispositivos con menos de 1 GB de RAM disponible para tareas de generacion de texto simple, asumiendo la perdida de calidad de una cuantizacion de 2 bits.
- Base para fine-tuning futuro: emplear el checkpoint original Qwen/Qwen3.5-2B con Unsloth como punto de partida para entrenar la identidad Qubix, reglas de runtime, comportamiento de herramientas y permisos mediante un dataset multi-turno.
- Prototipado de pipelines image-text-to-text: probar la integracion del pipeline declarado en un entorno de desarrollo antes de sustituir los pesos por una version de mayor calidad.
- Pruebas de integracion de runtime de herramientas: validar que el host implementa correctamente la validacion de comandos, permisos y devolucion de resultados reales, dado que el modelo no ejecuta herramientas por si mismo.
- Referencia de staging en CI: incluir el repositorio en comprobaciones automatizadas de descarga, carga en llama.cpp y verificacion de metadatos GGUF antes de publicar la version fine-tuneada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card recomienda evaluar esta cuantizacion frente a una de mayor calidad antes de su publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en UD-IQ2_XXS (archivo de 768.270.592 bytes, aproximadamente 0,715 GiB), mas el overhead de contexto y runtime.
- GPU recomendadas: no disponible; por tamano, cabe en practicamente cualquier GPU consumer, incluida una RTX 3060 o inferior, y tambien en CPU.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); vLLM y TGI no estan confirmados para esta cuantizacion en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qubix-ai/qubix-3.5-2b | 1.881.825.088 | no disponible | GGUF UD-IQ2_XXS (2 bits) | Apache-2.0 | Hugging Face (133 descargas) |
| Qwen/Qwen3.5-2B | no disponible | no disponible | checkpoint original | Apache-2.0 (segun repo) | Hugging Face |
| unsloth/Qwen3.5-2B-GGUF | no disponible | no disponible | multiples GGUF (incluye UD-IQ2_XXS) | Apache-2.0 (segun repo) | Hugging Face |

El repositorio qubix-ai/qubix-3.5-2b es, en la practica, una copia del archivo UD-IQ2_XXS de unsloth/Qwen3.5-2B-GGUF; la diferencia principal es el nombre del repositorio y la intencion declarada de alojar en el futuro un modelo fine-tuneado.

## Limitaciones y advertencias

- No es un modelo entrenado por Qubix: es una copia sin modificar del modelo base cuantizado. No debe presentarse como modelo Qubix en produccion.
- La cuantizacion UD-IQ2_XXS es de 2 bits y fue elegida por tamano minimo, no por calidad; se espera una degradacion notable frente a cuantizaciones de 4 u 8 bits.
- Los pesos GGUF no ejecutan herramientas: cualquier accion debe implementarse y validarse en el runtime anfitrion.
- Riesgo de alucinacion de resultados de herramientas si el runtime no impone la devolucion de resultados reales.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- La plantilla de chat original de Qwen debe conservarse; no debe sustituirse por un prompt de instrucciones Qubix.
- Licencia Apache-2.0 sujeta a los terminos del modelo upstream.
- Repositorio en estado de staging: se actualizara con el GGUF fine-tuneado y su informe de evaluacion solo tras superar las comprobaciones acordadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qubix-ai/qubix-3.5-2b
- GGUF upstream: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
