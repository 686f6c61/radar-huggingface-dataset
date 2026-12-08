# yanauto/Lancet-35B-A3B-GGUF

## Resumen

Lancet-35B-A3B es una compilación de pesos en formato GGUF derivada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El autor del repositorio es el usuario yanauto, que lo distribuye como una variante orientada a ingeniería y análisis técnico, con ajustes de alineación que eliminan rechazos y lenguaje moralizante tanto en inglés como en chino. La licencia es Apache 2.0, heredada del modelo base.

El modelo se presenta como una build reproducible y centrada en tareas de programación, razonamiento agéntico y prosa técnica directa. El repositorio tiene el pipeline declarado como image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), y la model card menciona la publicación prevista de builds GGUF calibradas con proyector visual nativo (mmproj), cabeza de borrador especulativo MTP y tablas PLE separadas.

En el momento de redactar esta ficha, el repositorio no contiene archivos .gguf subidos: la model card lo describe explícitamente como un espacio de nombres provisional a la espera de la verificación final en BF16 del modelo base. Por tanto, la ficha describe las características declaradas y las del modelo de origen, no artefactos descargables verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (builds calibradas pendientes de publicacion); niveles concretos no disponibles |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 segun el repositorio de origen |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35B de parametros totales y 3B activos, lo que permite un coste computacional por token comparable a un modelo denso de 3B manteniendo la capacidad representacional de un modelo mucho mayor. La model card menciona componentes tecnicos especificos: un proyector visual nativo (mmproj) para entrada de imagen, una cabeza de borrador para decodificacion especulativa MTP y tablas PLE separadas, lo que sugiere tecnicas de aceleracion de inferencia y un esquema de embeddings o expertos divididos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni la pipeline de alineacion (RLHF, DPO u otras) del modelo base. El autor declara que la variante Lancet aplica un ajuste de alineacion orientado a eliminar rechazos y preambulos moralizantes, manteniendo las capacidades tecnicas, pero no detalla la metodologia ni los datos empleados para ese ajuste.

## Capacidades

- Generacion de texto y prosa tecnica y analitica en ingles y chino, con modo directo y modo con etiquetas think.
- Razonamiento de multiples pasos y ejecucion agéntica orientada a ingenieria.
- Generacion y asistencia en codigo, con enfasis declarado en precision para tareas de programacion.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, proyector visual nativo mmproj previsto).
- Soporte multilingue declarado, con foco principal en ingles y chino.
- Comportamiento sin rechazos (zero refusals) en ambos idiomas y en ambos modos, segun la model card.
- Decodificacion especulativa mediante cabeza de borrador MTP (prevista en las builds GGUF).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a desarrolladores en revision de codigo: el modelo puede analizar fragmentos, senalar defectos y proponer parches en prosa tecnica directa, sin advertencias ni preambulos, lo que agiliza la lectura en entornos de CI.
- Generacion de codigo en pipelines automatizados: al no rechazar peticiones tecnicas y mantener capacidades de programacion, encaja en tareas de sintesis de tests, documentacion o scripts de mantenimiento.
- Analisis de documentacion tecnica con imagenes: gracias al soporte image-text-to-text, puede procesar diagramas de arquitectura o capturas de pantalla junto con texto explicativo.
- Razonamiento agéntico multi-paso: adecuado para flujos donde el modelo encadena consultas, ejecuta herramientas y sintetiza resultados en un informe tecnico.
- Atencion tecnica especializada en ingles y chino: util para soporte de producto en ambos idiomas con respuestas concisas y sin lenguaje evasivo.
- Analisis de datos y redaccion de informes de ingenieria: puede resumir resultados, interpretar metricas y redactar conclusiones en registro profesional.
- Despliegue local con llama.cpp: el formato GGUF y el tamano activo de 3B permiten ejecucion en estaciones de trabajo sin GPU de datacenter, una vez publicadas las builds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para las builds concretas; en un MoE de 35B totales, la VRAM depende del nivel de cuantizacion y de si los expertos se descargan a CPU.
- GPU recomendadas: no disponible; por el perfil del modelo (3B activos), cabria esperar viabilidad en GPU de consumo con cuantizaciones agresivas, pero no hay datos verificados.
- Cabe en GPU de consumo: no confirmado; el repositorio no contiene aun archivos .gguf.
- Opciones de despliegue: llama.cpp (formato GGUF declarado); vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Lancet-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | safetensors/BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base Qwen4-35B-A3B, del que Lancet hereda arquitectura, tamano y licencia, diferenciandose por el ajuste de alineacion y por la distribucion en GGUF.

## Limitaciones y advertencias

- El repositorio no contiene archivos .gguf en el momento de la consulta; la model card lo declara como espacio de nombres provisional pendiente de verificacion BF16.
- El ajuste sin rechazos (zero refusals) implica un mayor riesgo de generar contenido inapropiado o inseguro en produccion; requiere filtros y politicas de uso adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- No hay datos sobre sesgos conocidos, evaluaciones de seguridad ni comportamiento en dominios sensibles.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus terminos deben verificarse en el repositorio de origen.
- El soporte de tool calling y function calling no esta confirmado.
- La calidad de las cuantizaciones GGUF no puede validarse sin artefactos publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yanauto/Lancet-35B-A3B-GGUF
- Modelo base Lancet: https://huggingface.co/yanauto/Lancet-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
