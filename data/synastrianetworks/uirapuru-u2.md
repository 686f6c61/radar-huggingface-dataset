# SynastriaNetworks/Uirapuru-U2

## Resumen

Uirapuru U2 Preview es un ajuste fino (fine-tuning) del modelo Qwen4-35B-A3B desarrollado por SynastrIA Networks, un estudio con sede en Osasco (Brasil). El modelo está especializado en generación de código y flujos de trabajo con agentes en portugués: la propuesta del autor es que el usuario formule la petición en portugués y el modelo interprete el repositorio, invoque herramientas y entregue código, en lugar de comportarse como un chatbot generalista.

Arquitectónicamente hereda la estructura Mixture-of-Experts (MoE) del modelo base, con aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos por token. El entrenamiento se realizó mediante LoRA y los pesos resultantes se publicaron ya fusionados (merged) en el repositorio, con un coste declarado de 70 minutos y 7,65 dólares estadounidenses. El checkpoint real almacenado en safetensors suma 56 823 261 843 parámetros, un dato que conviene contrastar con la cifra de "unos 35B" que indica la model card.

El modelo se publica como preview, es decir, versión de vista previa no final, y el propio autor advierte de que es más directo pero también menos cuidadoso que el modelo base. Su relevancia actual reside en que ejemplifica una tendencia de ajustes finos de bajo coste sobre modelos MoE abiertos para dominios muy concretos (código y agentes en portugués), aunque la información pública disponible es todavía muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, derivada de Qwen4-35B-A3B |
| Parámetros totales | 56 823 261 843 (según safetensors); la model card declara "unos 35B" |
| Parámetros activos | Aproximadamente 3B (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | Portugués (etiqueta `pt`); el ajuste busca eliminar respuestas en inglés |
| Licencia | No disponible |
| Formato de pesos | Safetensors (transformers) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamaño del repositorio | 113,7 GB |
| Modalidad | Texto e imagen a texto (image-text-to-text según etiquetas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo una fracción de los parámetros (unos 3B) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. SynastrIA Networks aplicó un fine-tuning con LoRA sobre este modelo base y publicó los pesos ya fusionados, de modo que el usuario no necesita cargar adaptadores por separado. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El autor sí aporta datos sobre el proceso y la evaluación: el entrenamiento costó 70 minutos y 7,65 dólares, y la validación se hizo con un test ciego interno de 40 pares de respuestas en el que U2 Preview resultó preferido en 28 casos (70 %). En esas mismas 40 respuestas, el ajuste redujo el uso de guiones largos (de 19 a 1), de negritas (de 12 a 4) y de respuestas en inglés (de 3 a 0), y acortó la longitud media de 406 a 229 caracteres. El propio autor aclara que esta preferencia no implica mayor corrección del código: en 28 tareas de código revisadas, U2 Preview acertó 26 frente a 27 del Qwen4 base, y califica la muestra como pequeña e interna, no como benchmark.

## Capacidades

- Generación de código en portugués, con foco en tareas de repositorio y edición de archivos.
- Uso de herramientas y function calling dentro de harnesses de agentes (etiqueta `agent`).
- Razonamiento multi-paso orientado a tareas de ingeniería de software.
- Comprensión de imagen y texto (etiqueta `image-text-to-text`), aunque no se detalla su alcance.
- Estilo de respuesta conciso: menos negritas, menos guiones largos y menos respuestas en inglés que el modelo base.
- Capacidad multilingüe limitada en la práctica: el ajuste está orientado al portugués y el autor reporta cero respuestas en inglés en su muestra.
- Modo preview: no se documentan capacidades de thinking explícitas ni etiquetas think en la model card.

## Casos de uso

- Agente de código sobre repositorios Git: el modelo puede interpretar la estructura del proyecto, proponer cambios y ejecutar herramientas dentro de un harness, siempre que se trabaje sobre una copia con commits previos y en sandbox, como recomienda el autor.
- Asistencia a desarrolladores lusófonos: al responder en portugués y con un estilo más directo, encaja en equipos que quieren evitar respuestas mezcladas con inglés en la revisión de código.
- Automatización de tareas de refactorización: peticiones en portugués del tipo "elimina duplicados sin cambiar el orden" o "renombra esta función en todo el módulo" se traducen en ediciones concretas de archivos.
- Generación de tests y documentación: el modelo puede redactar pruebas unitarias o docstrings en portugués a partir del código existente, integrándose en pipelines de CI.
- Integración en pipelines de CI/CD: mediante tool calling puede ejecutar comandos de build o lint y devolver un resumen de errores en portugués, aunque requiere confirmación humana antes de comandos destructivos.
- Prototipado rápido de scripts: para tareas de automatización pequeñas (procesado de listas, ficheros, parseo), el modelo entrega fragmentos cortos y funcionales con menos ruido de formato.
- Soporte interno de equipos de datos: generación de consultas y transformaciones de datos descritas en portugués, con revisión posterior por parte de una persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo aporta una evaluación interna y cualitativa:

| Medida (40 respuestas) | Qwen4 base | U2 Preview |
|---|---|---|
| Preferencia en test ciego | 12 | 28 (70 %) |
| Respuestas con guion largo | 19 | 1 |
| Respuestas con negrita | 12 | 4 |
| Respuestas con inglés | 3 | 0 |
| Longitud media (caracteres) | 406 | 229 |
| Aciertos en 28 tareas de código | 27 | 26 |

El propio autor advierte de que se trata de una muestra pequeña e interna, no de un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56 823 millones de parámetros en safetensors, la inferencia en precisión completa (BF16) requeriría del orden de 110 GB o más, lo que exige múltiples GPU o cuantización.
- Al ser MoE con unos 3B activos, la memoria necesaria viene dominada por el almacenamiento de todos los expertos, no por el coste por token; una cuantización a 4 bits podría reducir el requisito a la franja de 30-35 GB, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible. Por tamaño, un despliegue en BF16 necesitaría configuraciones multi-GPU tipo A100/H100; en consumer GPU solo sería viable con cuantización agresiva (por ejemplo, RTX 4090 de 24 GB con cuantización de 4 bits, sujeto a verificación).
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Uirapuru U2 Preview | 56,8B (safetensors) | ~3B | No disponible | No disponible | Código y agentes en portugués |
| Qwen4-35B-A3B (base) | ~35B | ~3B | No disponible | No disponible | Generalista, multilingüe |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar con el modelo base, del que U2 Preview es un ajuste fino. No se dispone de datos de otros modelos comparables de la misma categoría (ajustes de código en portugués sobre MoE abiertos) en la información proporcionada.

## Limitaciones y advertencias

- Es una versión preview: el autor advierte de que es menos cuidadoso que el modelo base y de que puede ser impreciso en código, como cualquier LLM.
- Riesgo de acciones destructivas: como agente puede borrar o sobrescribir archivos; se recomienda trabajar con Git, hacer commit antes, usar sandbox y exigir confirmación para comandos y ediciones.
- No se han realizado evaluaciones de sesgos ni de seguridad más allá de las pruebas descritas.
- La evaluación de calidad se basa en 40 pares de respuestas de un test interno, sin benchmarks públicos; los resultados no son extrapolables.
- Idiomas: el ajuste está orientado al portugués; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no documentada, lo que impide planificar tareas sobre repositorios grandes con garantías.
- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones de redistribución.
- Discrepancia en el recuento de parámetros (56,8B en safetensors frente a "unos 35B" en la model card) que conviene verificar antes de dimensionar infraestructura.
- No dar acceso a producción ni a archivos sin copia de seguridad, según las propias recomendaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynastriaNetworks/Uirapuru-U2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor (SynastrIA Networks): no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
