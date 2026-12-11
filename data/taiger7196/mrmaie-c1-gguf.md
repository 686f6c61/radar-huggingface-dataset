# taiger7196/MrMaie-C1-GGUF

## Resumen

MrMaie C1 es un modelo publicado en Hugging Face por el usuario taiger7196 bajo el identificador `taiger7196/MrMaie-C1-GGUF`. La model card lo presenta como un "Frontier Model" con una arquitectura de enrutamiento disperso (MoE) y un camino rápido de reserva, con un conteo analítico de 1.980.372.992 parámetros totales, 571.086.848 activos en el camino rápido y 835.328.000 en el camino de calidad. Sin embargo, el propio autor aclara de forma explícita que los pesos publicados en el repositorio no corresponden a esa arquitectura de 1,98 mil millones de parámetros, sino a una pequeña red de referencia entrenada sobre 80 ejemplos verificados.

El dato de parámetros reportado por la plataforma (13.376) contradice tanto la cifra de la model card como la naturaleza declarada de los pesos, lo que apunta a un artefacto de muy pequeño tamano o a un problema de metadatos. El repositorio se distribuye únicamente en formato GGUF en cuatro ediciones (FP16, Q8_0, Q4_K_M equivalente e IQ2_XXS equivalente), con verificaciones de integridad SHA-256 declaradas.

La relevancia de esta ficha es fundamentalmente critica: el modelo no dispone de benchmarks publicados, no declara licencia, no declara idiomas y no cuenta con descargas ni interacciones. Se trata, por tanto, de un artefacto experimental o de demostración, no de un modelo apto para producción. La propia model card etiqueta como "proyectado" o "pendiente de validar" la mayor parte de sus capacidades anunciadas (contexto largo, rendimiento, entrenamiento a plena escala).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con enrutamiento disperso y camino rápido de reserva (segun model card, etiquetado como "proyectado"); los pesos publicados provienen de una red de referencia pequena |
| Parametros totales | 1.980.372.992 segun conteo analitico de la model card; 13.376 segun metadatos de la plataforma (dato contradictorio) |
| Parametros activos | 571.086.848 (camino rapido) y 835.328.000 (camino de calidad), segun model card |
| Longitud de contexto | 128k-256k tokens nativos, horizonte virtual hasta 1M (segun model card, etiquetado como "proyectado") |
| Tipos de cuantizacion | FP16, 8BIT (Q8_0), 4BIT (equivalente a Q4_K_M), 2BIT (equivalente a IQ2_XXS) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuatro ediciones); no se declaran safetensors en el repositorio |

## Arquitectura y entrenamiento

La model card describe una arquitectura que combina enrutamiento activo y disperso (MoE) con un camino rápido de reserva: las peticiones complejas activarian los expertos necesarios y las peticiones que requieren velocidad seguirian la ruta mas ligera. El conteo analitico declarado es de 1.980.372.992 parámetros, con dos regimenes de activacion (571 millones en el camino rápido y 835 millones en el de calidad). Esta descripcion esta marcada como "proyectada", es decir, no verificada sobre los pesos publicados.

El punto critico es que el propio autor reconoce que las cuatro ediciones del repositorio contienen los mismos pesos aprendidos por una red de referencia pequena, entrenada paso a paso sobre 80 ejemplos verificados. No son tensores aleatorios, pero tampoco son los pesos del modelo de 1,98 mil millones de parámetros. La model card indica que la perdida descendio durante el entrenamiento y que cada parámetro publicado proviene de esos pasos. Se declaran 101 pruebas verificadas, 80 ejemplos controlados, reanudacion determinista con discrepancia maxima de 0.0 y una cadena de checkpoints intacta. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La decodificacion especulativa se menciona como mecanismo de verificacion contra la referencia, con salida identica en sus comprobaciones.

## Capacidades

- Generacion de texto: la unica capacidad implicitamente respaldada por los pesos publicados, dado que provienen de una red de referencia entrenada sobre 80 ejemplos.
- Razonamiento, codigo y matematicas: anunciadas de forma implicita en la model card, pero sin benchmarks ni evaluaciones que las sustenten; deben considerarse no verificadas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card esta redactada en italiano, ingles y chino, pero no se declara el soporte linguistico del modelo; no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Contexto largo: 128k-256k nativos y hasta 1M virtual, segun la model card, etiquetado como "proyectado" y no validado.

## Casos de uso

- Evaluacion de pipelines GGUF: el modelo puede emplearse para probar la carga, el parseo y la ejecucion de ficheros GGUF en herramientas como llama.cpp u Ollama, verificando la compatibilidad de las cuatro ediciones publicadas. Es adecuado porque el propio autor declara que la compatibilidad con runtimes externos esta pendiente de validar.
- Pruebas de integridad de artefactos: sirve para validar flujos de verificacion SHA-256 y cadenas de checkpoints, dado que el repositorio declara huellas por fichero y reanudacion determinista.
- Docencia sobre cuantizacion: util como ejemplo practico de las diferencias entre FP16, Q8_0, Q4_K_M e IQ2_XXS en terminos de tamano de fichero y fidelidad, sin expectativas de calidad de salida.
- Investigacion sobre comunicacion tecnica responsable: la model card separa explicitamente lo verificado, lo proyectado y lo pendiente de validar, lo que la convierte en un caso de estudio sobre como documentar limitaciones.
- Prototipado de interfaces de inferencia: permite montar una demo local de extremo a extremo (descarga, carga, generacion) sin coste de GPU, al tratarse de pesos de muy pequeno tamano.
- Pruebas de regresion de herramientas: util para comprobar que un cliente de inferencia maneja correctamente modelos con metadatos incompletos (sin licencia, sin idiomas, sin pipeline declarado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona como pendientes de validar la comparacion con Qwen4-35B-A3B, el rendimiento sostenido de 100+ tokens por segundo y la calidad a 1M tokens; ninguno de estos datos se aporta.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Con 13.376 parámetros reportados por la plataforma, la huella seria inferior a 1 MB en FP16; con la cifra de la model card (1,98 mil millones), la estimacion teorica seria de unos 4 GB en FP16, 2 GB en Q8_0, 1,2 GB en Q4_K_M y 0,6 GB en IQ2_XXS. Estas cifras son calculos teoricos, no mediciones.
- GPU recomendadas: la model card menciona un plan para GPU de 6-8 GB, etiquetado como "proyectado".
- GPU de consumo: segun el plan declarado, cabria en tarjetas de 6-8 GB (por ejemplo, RTX 3060, RTX 4060); no verificado.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para formato GGUF; la compatibilidad con vLLM o TGI no esta declarada y la model card indica que la compatibilidad con runtimes externos esta pendiente de validar.
- Latencia y throughput: no disponible. La cifra de 100+ tokens por segundo aparece como pendiente de validar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MrMaie C1 | 13.376 (metadatos) / 1,98 B (model card, no verificado) | 128k-256k nativo, 1M virtual (proyectado) | no disponible | GGUF en Hugging Face | Sin benchmarks; pesos de red de referencia |
| Qwen2.5-1.5B | 1,5 B | 32k (128k con RoPE) | Apache 2.0 | safetensors y GGUF | Benchmarks publicados; referencia de la misma escala nominal |
| Llama 3.2 1B | 1,24 B | 128k | Llama 3.2 Community License | safetensors y GGUF | Benchmarks publicados; uso comercial con restricciones |
| SmolLM2-1.7B | 1,7 B | 8k | Apache 2.0 | safetensors y GGUF | Benchmarks publicados; orientado a dispositivos de borde |

La comparacion con Qwen4-35B-A3B que menciona la model card no puede contrastarse porque no se aportan resultados.

## Limitaciones y advertencias

- Los pesos publicados no corresponden al modelo de 1,98 mil millones de parámetros descrito; son los de una red de referencia entrenada sobre 80 ejemplos. Cualquier expectativa de calidad de un modelo de esa escala es infundada.
- Existe una contradiccion directa entre los metadatos de la plataforma (13.376 parámetros) y la model card (1.980.372.992), lo que impide determinar el tamano real del artefacto sin inspeccionar los ficheros.
- No se declara licencia: no hay autorizacion explicita para uso comercial ni para redistribucion.
- No se declaran idiomas soportados, sesgos conocidos ni evaluaciones de alucinacion; no hay datos para estimar ninguno de estos riesgos.
- La mayor parte de las capacidades anunciadas (contexto largo, rendimiento, calidad a 1M tokens, comparacion con otros modelos) estan etiquetadas como "proyectadas" o "pendientes de validar" por el propio autor.
- La compatibilidad de las ediciones de 4 y 2 bits con runtimes externos esta pendiente de validar; podrian no cargar correctamente en llama.cpp u Ollama.
- Sin descargas ni interacciones registradas: no existe validacion independiente por parte de la comunidad.
- No apto para produccion en su estado actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taiger7196/MrMaie-C1-GGUF
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados al modelo.
