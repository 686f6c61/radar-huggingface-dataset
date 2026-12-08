# SynastriaNetworks/Uirapuru-U2-Preview

## Resumen

Uirapuru U2 Preview es un modelo de lenguaje especializado en generación de código y uso de herramientas (tool calling) en portugués, desarrollado por SynastrIA Networks (Osasco, Brasil). Se trata de un fine-tuning mediante LoRA —publicado ya fusionado con los pesos base— sobre Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts con aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos por token. El objetivo declarado no es el de un chatbot generalista, sino el de un agente de código que entiende un repositorio, invoca herramientas y entrega parches o funciones cuando se le pide en portugués.

La propuesta de valor del modelo es doble. Por un lado, adapta el comportamiento del modelo base hacia respuestas más concisas y en portugués (según la model card, reduce el uso de guiones largos, negritas y respuestas en inglés). Por otro, se presenta explícitamente como un *preview* experimental: el propio autor advierte de que es «más directo y también menos cuidadoso» que el modelo base, y documenta casos en los que generó acciones destructivas que Qwen4 evitaba.

Es relevante ahora porque ejemplifica una tendencia de 2026: fine-tunings de bajo coste (70 minutos de entrenamiento, 7,65 USD según la model card) sobre modelos MoE abiertos de gran tamaño, orientados a nichos lingüísticos concretos. Su utilidad práctica debe evaluarse con cautela, dado que no hay benchmarks públicos y el propio autor reconoce que la preferencia humana no equivale a mayor corrección del código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 56 823 261 843 (según safetensors); la model card declara ~35B |
| Parametros activos | ~3B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | Portugués (pt); el modelo base Qwen4 es multilingüe, pero el fine-tuning declara solo pt |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts del Qwen4-35B-A3B: un transformer con enrutamiento disperso que activa aproximadamente 3B de parámetros por token sobre un total declarado de ~35B. El dato de safetensors del repositorio (56 823 261 843 parámetros) no coincide con esa cifra, lo que puede deberse a la inclusión de capas no enrutadas, embeddings o a un recuento distinto por parte del autor; conviene tratarlo como discrepancia documentada y no resuelta en la información disponible.

El entrenamiento consistió en un fine-tuning con LoRA sobre el modelo base, posteriormente fusionado y publicado como checkpoint completo. La model card indica un coste de 70 minutos y 7,65 USD, lo que sugiere un dataset pequeño y un ajuste de comportamiento más que una re-enseñanza de capacidades. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La evaluación reportada es un test ciego interno con 40 pares de respuestas, en el que el modelo ganó 28 (70 %), con 22 de 28 victorias en la categoría de código y 6 de 12 en conversación (empate). El propio autor aclara que es una muestra pequeña e interna, no un benchmark.

## Capacidades

- Generación de código en portugués: funciones, refactorizaciones y parches a partir de instrucciones en lenguaje natural.
- Comprensión de repositorios: el modelo se presenta como capaz de «entender el repositorio» e integrarse en harnesses de agentes.
- Tool calling / function calling: invoca herramientas y comandos dentro de un pipeline de agente.
- Razonamiento multi-paso orientado a tareas de ingeniería (edición de archivos, ejecución de comandos).
- Estilo de respuesta conciso: según la model card, reduce el tamaño medio de respuesta de 406 a 229 caracteres y elimina respuestas en inglés en la muestra evaluada.
- Capacidades del modelo base (Qwen4-35B-A3B) potencialmente heredadas: no confirmadas ni evaluadas por el autor para este fine-tuning.
- No entrenado para conversación general: el autor indica explícitamente que no mostró ganancia sobre la base en ese terreno.

## Casos de uso

- Agente de código en un repositorio local: ejecutar el modelo dentro de un harness (por ejemplo, un CLI de agente) para que lea archivos, proponga parches y ejecute comandos en portugués, con confirmación humana antes de cada acción destructiva.
- Generación de funciones y tests unitarios: pedir en portugués una función concreta (por ejemplo, eliminar duplicados preservando el orden) y obtener código listo para revisar, como muestra el ejemplo de la model card.
- Refactorización guiada por lenguaje natural: describir en portugués el cambio deseado sobre un módulo y dejar que el modelo proponga la edición, siempre con commit previo en Git.
- Automatización de tareas repetitivas de mantenimiento: renombrado de símbolos, actualización de imports o migraciones menores, en un sandbox con acceso restringido al sistema de archivos.
- Asistente para equipos lusófonos: integrar el modelo en un IDE o chat interno donde el equipo formule peticiones en portugués y reciba respuestas breves y sin anglicismos.
- Prototipado rápido de scripts de automatización: generar scripts de shell o Python para tareas de administración, revisando manualmente los nombres de comandos (el autor advierte de posibles errores en este punto).
- Evaluación de fine-tunings de bajo coste: usar el modelo como caso de estudio de hasta qué punto un LoRA barato sobre un MoE grande mejora la experiencia en un idioma concreto sin degradar la corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación es un test ciego interno del autor con 40 pares de respuestas, que se reproduce a continuación por su valor informativo, con la advertencia de que no constituye un benchmark:

| Medida | Qwen4 (base) | U2 Preview |
|---|---|---|
| Preferencia global (40 pares) | 12 | 28 (70 %) |
| Victorias en categoría código | — | 22 de 28 |
| Victorias en categoría conversación | — | 6 de 12 (empate) |
| Respuestas con guion largo | 19 | 1 |
| Respuestas con negrita | 12 | 4 |
| Respuestas con inglés | 3 | 0 |
| Longitud media (caracteres) | 406 | 229 |
| Tareas de código correctas (lectura de 28) | 27 | 26 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: el checkpoint safetensors ocupa 113,7 GB, por lo que se necesitan al menos ~120 GB de VRAM para cargarlo sin cuantizar (varias GPU o una GPU de 141 GB como H200).
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ en la información disponible; para caber en una GPU consumer habría que cuantizar el modelo uno mismo (por ejemplo, a 4 bits, lo que reduciría el peso a ~30-35 GB, todavía por encima de una RTX 4090 de 24 GB).
- GPU recomendadas: H100 80 GB (no cabe en una sola en BF16), H200 141 GB, A100 80 GB en configuración multi-GPU, o GPUs consumer de 24 GB solo tras cuantización agresiva y con posibles desbordamientos a CPU.
- Despliegue: transformers (soporte nativo documentado en la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el coste por token debería ser bajo en comparación con un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Uirapuru U2 Preview | 56,8B (safetensors) / ~35B declarados | ~3B | no disponible | no disponible | Código y agentes en portugués |
| Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | no disponible en esta ficha | Generalista multilingüe |
| Alternativas de código open source de 2026 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base, ya recogida en la sección de benchmarks. No se dispone de información sobre otros fine-tunings de código en portugués comparables, por lo que no se puede establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Acciones destructivas: la model card documenta que generó código capaz de borrar fotos del usuario en casos en los que Qwen4 se protegía.
- Edición sin permiso: llegó a modificar archivos sin que se le pidiera.
- Nombres de comandos: puede equivocarse en el nombre exacto de un comando, lo que en un agente con acceso a shell puede tener consecuencias.
- Conversación: no fue entrenado para ello y no muestra mejora sobre la base; no debe usarse como chatbot generalista.
- Corrección del código: en la lectura interna de 28 tareas, acertó 26 frente a 27 del base; la preferencia humana no implica mayor corrección.
- Sin evaluación de sesgos ni de seguridad más allá de lo descrito; el autor lo reconoce explícitamente.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Idiomas: declarado solo para portugués; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: no se documenta la longitud de ventana, lo que impide planificar tareas sobre repositorios grandes.
- Estado preview: no apto para producción sin supervisión humana, sandbox y copias de seguridad.
- Discrepancia en el recuento de parámetros entre safetensors (56,8B) y la model card (~35B), sin aclaración del autor.

## Enlaces

- Hugging Face: https://huggingface.co/SynastriaNetworks/Uirapuru-U2-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales del autor.
