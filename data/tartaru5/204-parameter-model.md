# tartaru5/204-parameter-model

## Resumen

`tartaru5/204-parameter-model` es un modelo experimental de 204 parámetros publicado por el usuario tartaru5 en Hugging Face. Su propósito no es la generación de texto general, sino resolver una tarea sintética muy concreta: completar palíndromos de cuatro caracteres a partir de dos caracteres de contexto, usando un vocabulario cerrado de ocho tokens (seis caracteres chinos, más tokens de inicio y fin de secuencia).

Se trata de una demostración minimalista de arquitectura transformer moderna con un único bloque, sin atención multi-cabeza, con RMSNorm, RoPE, SwiGLU y pesos compartidos entre embedding y capa de salida (sin LM Head dedicado). El entrenamiento cubre de forma exhaustiva las 36 combinaciones posibles de dos caracteres, por lo que el modelo está sobreajustado a la tarea por diseño.

Su relevancia es fundamentalmente didáctica: sirve para ilustrar conceptos de arquitectura transformer moderna con un presupuesto de parámetros ridículo, y para experimentar con inferencia en el navegador mediante un archivo HTML autocontenido. No es un modelo apto para aplicaciones de producción ni para usuarios finales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de una sola capa, sin atención multi-cabeza, con RMSNorm, RoPE, SwiGLU y pesos compartidos (sin LM Head) |
| Parámetros totales | 204 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la tarea usa 2 tokens de contexto y genera 2) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | `weights.json` (JSON) y embebido en un HTML |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer moderna pero extremadamente reducida: un único bloque transformer sin atención multi-cabeza, con normalización RMSNorm, codificación posicional rotatoria (RoPE) y red feed-forward SwiGLU. Para ahorrar parámetros, la capa de puntuación comparte pesos con los embeddings, de modo que no existe un LM Head independiente. El vocabulario consta de ocho tokens: los caracteres 起 (inicio/BOS), 山, 水, 风, 月, 花, 雪 y 止 (fin/EOS).

El entrenamiento utiliza un corpus de cobertura completa: como hay seis caracteres posibles para cada una de las dos posiciones de contexto, existen 6 × 6 = 36 casos, todos incluidos en el conjunto de entrenamiento. No se documenta el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación destacable es precisamente la minimalidad: demostrar que una arquitectura transformer moderna puede aprender una tarea determinista con 204 parámetros.

## Capacidades

- Generación de palíndromos de cuatro caracteres a partir de dos caracteres de contexto (por ejemplo, `[花月]` produce `[花月月花]`).
- Manejo de tokens especiales de inicio (起) y fin (止) de secuencia.
- Inferencia en navegador mediante un archivo HTML autocontenido con los pesos embebidos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al chino y a un vocabulario de ocho tokens.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Demostración didáctica de arquitectura transformer moderna: el modelo permite explicar RMSNorm, RoPE, SwiGLU y weight tying con un ejemplo ejecutable de 204 parámetros, sin necesidad de infraestructura de GPU.
- Experimentación con inferencia en el navegador: al cargar `回文推理.html` en un navegador se puede ejecutar el modelo sin servidor ni dependencias, lo que resulta útil para talleres y charlas introductorias.
- Prueba de conceptos de tokenización cerrada: sirve para validar pipelines de tokenización y decodificación con un vocabulario de ocho tokens y tokens BOS/EOS explícitos.
- Verificación de implementaciones de RoPE y SwiGLU: al ser tan pequeño, cualquier error en la implementación de estas capas se detecta fácilmente comparando la salida esperada en las 36 combinaciones.
- Benchmark de sobreajuste controlado: el corpus exhaustivo de 36 casos permite estudiar cómo un modelo diminuto memoriza una función determinista y comprobar la exactitud del 100 % en el conjunto de entrenamiento.
- Material de evaluación para docentes: se puede usar como ejercicio de aula en el que el alumnado predice la salida del modelo antes de ejecutarlo y luego comprueba el resultado en el HTML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo cabe holgadamente en cualquier dispositivo, incluido un navegador.
- GPU recomendadas: no se requiere GPU; la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y también en móvil o navegador.
- Opciones de despliegue: ejecución directa en navegador mediante el archivo HTML proporcionado por el autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de 204 parámetros con la misma tarea de palíndromos; los modelos transformer habituales parten de millones de parámetros y no son equivalentes en propósito.

## Limitaciones y advertencias

- El modelo está sobreajustado por diseño a las 36 combinaciones de entrenamiento; no generaliza fuera de ese dominio.
- El vocabulario está restringido a ocho tokens, por lo que no puede procesar texto general ni mantener conversaciones.
- La licencia no está especificada, lo que impide determinar si se permite el uso comercial.
- No se documentan sesgos, pero la ausencia de información sobre el entrenamiento impide evaluar riesgos.
- El pipeline no está definido en Hugging Face, por lo que no se puede cargar con `transformers` de forma estándar.
- No es apto para producción ni para usuarios finales; su uso es exclusivamente educativo y experimental.
- La fecha de creación indicada (2026) y el escaso número de descargas y likes sugieren que se trata de un experimento personal sin mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tartaru5/204-parameter-model
- ModelScope (referenciado en la model card): https://modelscope.cn/models/tartaru5/palindrome-204
- Archivo de inferencia en navegador (referenciado en la model card): https://modelscope.cn/models/tartaru5/palindrome-204/resolve/master/回文推理.html
