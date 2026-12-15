# SynastriaNetworks/Uirapuru-U2-Preview

## Resumen

Uirapuru U2 Preview es un modelo de lenguaje especializado en generacion de codigo y tareas de agente, desarrollado por SynastrIA Networks (Osasco, Brasil). Se trata de un fine-tuning mediante LoRA —publicado ya fusionado con los pesos base— del modelo Qwen4-35B-A3B, orientado a que un desarrollador pueda pedir tareas en portugues y el modelo entienda el repositorio, invoque herramientas y entregue codigo funcional. La model card lo describe explicitamente como una herramienta de trabajo, no como un chatbot generalista.

La arquitectura es Mixture-of-Experts (MoE) con aproximadamente 35B de parametros totales y unos 3B activos, lo que permite un coste de inferencia bajo en relacion con su capacidad. El entrenamiento del fine-tuning fue notablemente economico segun el autor: 70 minutos y 7,65 USD. El modelo se distribuye en formato safetensors bajo la libreria transformers, con un tamano de repositorio de 113,7 GB y metadatos del Hub que reportan 56.823.261.843 parametros en los pesos.

Su relevancia actual radica en la combinacion de tres factores: foco en portugues (idioma historicamente menos cubierto por los modelos de codigo), orientacion a agentes con tool calling dentro de harnesses, y un coste de adaptacion muy bajo sobre un modelo base abierto. La licencia no esta especificada en la informacion disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card indica "cerca de 35B" |
| Parametros activos | Aproximadamente 3B (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | Portugues (`pt`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (transformers) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 113,7 GB |
| Metodo de entrenamiento | Fine-tuning con LoRA, publicado ya fusionado |
| Coste de entrenamiento | 70 minutos, 7,65 USD (segun el autor) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo una fraccion de los parametros (aproximadamente 3B de los ~35B totales) se activa por token. Esta configuracion reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente, manteniendo la capacidad representacional de un modelo grande. Los metadatos del Hub reportan 56.823.261.843 parametros en los pesos, cifra que no coincide con los "cerca de 35B" mencionados en la model card; no se dispone de informacion adicional que resuelva esa discrepancia.

El entrenamiento consistio en un fine-tuning con LoRA sobre el modelo base, posteriormente fusionado en los pesos finales. El autor reporta un coste total de 70 minutos y 7,65 USD, lo que indica un ajuste ligero y muy acotado. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo en portugues, con foco en tareas de programacion.
- Comprension de repositorios y contexto de proyecto, segun la model card ("ele entende o repositório").
- Soporte de tool calling / invocacion de herramientas dentro de harnesses de agente.
- Capacidades de agente: ejecucion de tareas multi-paso orientadas a codigo.
- Estilo de respuesta ajustado: la model card reporta reduccion de travessões (19 a 1), negritas (12 a 4) y mezcla con ingles (3 a 0) frente al modelo base en una muestra interna de 40 respuestas.
- Capacidades multilingues: limitadas al portugues segun los metadatos (`pt`).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think), aunque el tag `image-text-to-text` aparece en los metadatos del Hub sin mas detalle.

## Casos de uso

- Asistencia a desarrolladores en portugues: el modelo recibe una peticion en portugues y devuelve codigo funcional, con un estilo de respuesta mas conciso y sin mezcla de ingles que el modelo base, lo que reduce la friccion para equipos lusofonos.
- Agentes de codigo dentro de harnesses: integrado en un entorno de agente (por ejemplo, un CLI o un IDE asistido), el modelo puede invocar herramientas para leer ficheros, ejecutar comandos y aplicar cambios en un repositorio.
- Automatizacion de tareas de refactorizacion: peticiones del tipo "renombra este simbolo en todo el proyecto" o "extrae esta logica a una funcion" aprovechando la comprension de repositorio declarada.
- Generacion de pruebas unitarias: el modelo puede producir tests a partir de funciones existentes, con la ventaja de que el coste de inferencia es bajo al activar solo ~3B parametros.
- Integracion en pipelines de CI/CD como revisor automatico: dado su soporte de tool calling, puede conectarse a APIs de revision de codigo para comentar diffs o sugerir correcciones.
- Educacion y formacion en programacion en portugues: respuestas concisas y sin anglicismos innecesarios lo hacen adecuado para entornos de aprendizaje lusofonos.
- Prototipado rapido de scripts: para tareas de scripting en portugues donde se prioriza velocidad de respuesta y coste bajo frente a maxima precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente una evaluacion interna:

| Medida | Qwen4 (base) | U2 Preview |
|---|---|---|
| Preferencia en test a ciegas (40 pares) | 12 | 28 (70%) |
| Aciertos en 28 tareas de codigo | 27 | 26 |
| Respuestas con travessão | 19 | 1 |
| Respuestas con negrita | 12 | 4 |
| Respuestas con ingles | 3 | 0 |
| Tamano medio (caracteres) | 406 | 229 |

El propio autor advierte que es una muestra pequena e interna, no un benchmark. En tareas de codigo el modelo base acerto una tarea mas que el fine-tune (27 frente a 26), por lo que la mejora se concentra en estilo y preferencia, no en correccion de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un MoE de ~35B totales y ~3B activos, en precision BF16 los pesos completos rondarian los 70 GB, aunque no se confirma este dato.
- GPU recomendadas: no disponible. Por el tamano del repositorio (113,7 GB) y los parametros reportados, se requeriria hardware de clase数据中心 (A100, H100 o similar) para cargar los pesos completos en BF16, si bien no se especifica.
- Cabe en consumer GPU: no disponible; no se documentan cuantizaciones GGUF ni versiones reducidas.
- Opciones de despliegue: transformers (unico metodo documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uirapuru U2 Preview | ~35B totales / ~3B activos (MoE) | No disponible | Codigo y agentes en portugues | No disponible | Hugging Face (135 descargas, 2 likes) |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (MoE) | No disponible | Proposito general | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente a su modelo base Qwen4-35B-A3B, con los resultados del test a ciegas interno recogidos en la seccion de benchmarks. No se dispone de informacion sobre otros modelos de codigo en portugues para establecer una comparativa adicional.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es un bloqueo potencial para produccion.
- El autor reconoce que el modelo "pode ser um pouco impreciso em código, assim como qualquer outra LLM".
- No se realizo evaluacion de sesgos ni de seguridad, segun la propia model card.
- Como agente con capacidad de ejecutar acciones con efecto real, el autor recomienda mantener supervision humana en el bucle.
- La evaluacion de mejora se basa en una muestra interna de 40 pares, sin benchmark publico; en tareas de codigo el modelo base obtuvo un acierto mas.
- Idiomas soportados limitados al portugues segun los metadatos; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para repositorios grandes.
- Discrepancia entre los parametros reportados en la model card (~35B) y los metadatos del Hub (56,8B).
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion especifica.
- El modelo esta marcado como "preview" en el ID, aunque la model card afirma "Isto é a versão final", lo que genera ambiguedad sobre su estado de madurez.

## Enlaces

- Hugging Face: https://huggingface.co/SynastriaNetworks/Uirapuru-U2-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
