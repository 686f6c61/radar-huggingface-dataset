# sebekblessing/moss-base-qnn-8elite

## Resumen

MOSS-Image Base para Snapdragon 8 Elite es una conversión del modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-Base, empaquetada como binarios de contexto QNN para la unidad neural Hexagon v79 del SoC Qualcomm Snapdragon 8 Elite. El autor, sebekblessing, no entrena ningún modelo nuevo: toma los pesos originales de MOSS-Image Base, los convierte a ONNX, los cuantiza a 4 bits y los compila para la NPU del teléfono, de modo que la inferencia de texto a imagen se ejecuta en el dispositivo móvil. El paquete incluye además un lector de prompts basado en Qwen 3.5 9B en formato GGUF Q4_K_M con matriz de importancia, ejecutado por llama.cpp sobre la misma unidad neural.

La relevancia del artefacto es fundamentalmente de despliegue: demuestra una ruta completa para llevar un modelo de difusión de unos 7.940 millones de parámetros a la NPU de un móvil de gama alta, con un peso de descarga de 11,1 GB (6,4 GB si el dispositivo ya tiene MOSS-Image, porque el lector de prompts se comparte entre ambos). Genera imágenes de 768x768 en 30 pasos con guía y prompt negativo, usando el muestreador ER-SDE y el decodificador de imágenes taef2.

Conviene subrayar que el autor indica explícitamente que el paquete no se ha probado todavía en un teléfono real: las piezas se construyeron y verificaron solo en un ordenador. Es, por tanto, un artefacto de conversión y compilación, no un modelo validado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto a imagen (base: MOSS-Image Base), compilado como binarios QNN para Hexagon v79 |
| Parametros totales | 7.936.684.544 (dato real de safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el lector de prompts es Qwen 3.5 9B; el contexto efectivo del pipeline no se especifica) |
| Tipos de cuantizacion | 4 bits (pesos del modelo de dibujo en bloques de 32; lector en GGUF Q4_K_M con matriz de importancia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios QNN de contexto (.bin), GGUF (lector de prompts), ficheros auxiliares de muestreo y manifiesto JSON |
| Resolución de salida | 768x768 |
| Pasos de muestreo | 30 |
| Muestreador | ER-SDE |
| Decodificador de imagen | taef2 |
| Tamano del repositorio | 11,1 GB (6,4 GB en dispositivo que ya tenga MOSS-Image) |
| Plataforma objetivo | Qualcomm Snapdragon 8 Elite (Hexagon v79); existe variante para Hexagon v81 |

## Arquitectura y entrenamiento

El modelo subyacente es MOSS-Image Base, un modelo de difusión para generación de imágenes condicionada por texto desarrollado por el equipo OpenMOSS. Esta ficha no dispone de detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) más allá de lo que declare la model card del modelo base, que no se incluye en la información proporcionada. No se han publicado datos de entrenamiento en la información disponible.

La innovación de este artefacto es el pipeline de conversión: los pesos del modelo de dibujo se convierten a ONNX, se cuantizan a 4 bits y se compilan para la unidad neural, dividiéndose en 42 bloques (md0.bin a md41.bin) más un fichero de decodificación (fdec.bin) y dos módulos de proyección (mtxt.bin, mtime.bin). El lector de prompts, derivado de Qwen 3.5 9B, se convierte a GGUF, se cuantiza a 4 bits y se poda de las partes que MOSS no utiliza. El lector se cierra antes de empezar a dibujar, de modo que ambos componentes nunca residen simultáneamente en memoria. El autor advierte que las imágenes pueden diferir ligeramente de las del modelo original.

## Capacidades

- Generación de imágenes de 768x768 a partir de un prompt de texto en 30 pasos.
- Soporte de prompt negativo y guía (guidance) configurable a través de los ficheros sampler.txt y guide.txt.
- Lectura y codificación de prompts mediante un modelo de lenguaje Qwen 3.5 9B cuantizado a 4 bits.
- Ejecución íntegra en la NPU Hexagon v79 del Snapdragon 8 Elite, sin depender de la GPU.
- Empaquetado con manifiesto de descarga (manifest.json) con tamaños y SHA-256 para la app Anima.
- Compartición del lector de prompts con MOSS-Image para reducir el peso de descarga en dispositivos que ya lo tengan.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de imágenes en el propio dispositivo: el paquete permite crear imágenes de 768x768 a partir de texto sin enviar el prompt a un servidor, lo que resulta adecuado para aplicaciones de privacidad estricta donde el contenido no debe salir del teléfono.
- Integración en la app Anima para Android: los ficheros están diseñados específicamente para esa aplicación, que descarga el manifiesto y ejecuta el pipeline sobre la NPU; es el caso de uso principal y documentado.
- Prototipado de aplicaciones de arte generativo móvil: desarrolladores que quieran explorar generación de imágenes offline en Snapdragon 8 Elite pueden usar este paquete como referencia de compilación QNN y de cuantización a 4 bits.
- Investigación en eficiencia de NPU: el artefacto sirve para medir el rendimiento real de un modelo de difusión de casi 8.000 millones de parámetros en Hexagon v79, comparando latencia y consumo frente a ejecuciones en GPU o CPU.
- Reproducción del pipeline de conversión: los scripts en build/ permiten reconstruir los binarios desde los pesos originales, útil para adaptar el flujo a otros modelos de difusión o a otras versiones del SoC.
- Personalización creativa con prompt negativo: la inclusión de guía y prompt negativo permite controlar el estilo y evitar elementos no deseados en aplicaciones de ilustración o diseño, siempre que se valide primero en hardware real.
- Evaluación comparativa entre generaciones de SoC: junto con la variante para Hexagon v81 (Snapdragon 8 Elite Gen 5), permite comparar el rendimiento de la misma arquitectura en dos revisiones de la NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon v79 integrada en el Snapdragon 8 Elite; los binarios no funcionan en otras plataformas.
- Para el Snapdragon 8 Elite Gen 5 (Hexagon v81) existe una variante separada: moss-base-qnn-8elite-gen5.
- Almacenamiento: 11,1 GB de descarga completa, o 6,4 GB si el dispositivo ya tiene MOSS-Image instalado.
- Memoria: el lector de prompts se cierra antes de iniciar el dibujo, por lo que no se requiere mantener ambos modelos cargados a la vez; no se especifica la VRAM o RAM mínima exacta.
- No se documenta compatibilidad con GPU de escritorio (A100, H100, RTX 4090) ni con llama.cpp, vLLM, Ollama o TGI para el modelo de dibujo; el lector sí usa llama.cpp sobre la NPU.
- Latencia y throughput: no disponibles; el autor no ha probado el paquete en un teléfono real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sebekblessing/moss-base-qnn-8elite | 7.936.684.544 | No disponible | 768x768 | Apache 2.0 | Hugging Face, solo Hexagon v79 |
| OpenMOSS-Team/MOSS-Image-Base | 7.936.684.544 | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (modelo base) |
| sebekblessing/moss-base-qnn-8elite-gen5 | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face, solo Hexagon v81 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- El autor indica que el paquete no se ha probado en un teléfono real; solo se construyó y verificó en un ordenador. No hay garantía de que funcione en producción.
- Los binarios solo se ejecutan en Hexagon v79 (Snapdragon 8 Elite); no son portables a otras NPU ni a GPU de escritorio.
- La cuantización a 4 bits y la conversión a ONNX pueden introducir diferencias visuales respecto al modelo original, según advierte el propio autor.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base OpenMOSS-Team/MOSS-Image-Base mantiene la misma licencia y que la cuantización no introduce restricciones adicionales.
- El peso de descarga de 11,1 GB puede ser prohibitivo para dispositivos con almacenamiento limitado; la reducción a 6,4 GB depende de tener MOSS-Image previamente instalado.
- No se especifican requisitos mínimos de memoria del dispositivo, latencia ni consumo energético, lo que dificulta evaluar su viabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebekblessing/moss-base-qnn-8elite
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Variante para Snapdragon 8 Elite Gen 5: https://huggingface.co/sebekblessing/moss-base-qnn-8elite-gen5
- App Anima para Android: https://github.com/adiirfan/anima-android
- Scripts de construcción: https://huggingface.co/sebekblessing/moss-base-qnn-8elite/tree/main/build
