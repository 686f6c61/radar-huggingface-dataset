# SynastriaNetworks/Uirapuru-U2-FP8

## Resumen

Uirapuru U2 Preview (FP8) es un ajuste fino del modelo Qwen4-35B-A3B, desarrollado por SynastrIA Networks (Osasco, Brasil), orientado especificamente a tareas de agente de codigo en portugues. El modelo parte de la arquitectura Mixture-of-Experts del modelo base, con aproximadamente 35B de parametros totales y 3B activos por token, y se distribuye ya cuantizado en FP8 mediante la libreria compressed-tensors. El repositorio declara 56.823.261.843 parametros reales en safetensors y un tamano de 81,5 GB.

El modelo se presenta como un preview: el autor advierte explicitamente de que es mas directo y menos cuidadoso que el modelo base, y que debe revisarse su output antes de aceptarlo, especialmente en operaciones destructivas sobre ficheros. El entrenamiento consistio en un fine-tuning con LoRA publicado ya fusionado, con un coste declarado de 70 minutos y 7,65 USD. La model card indica que el modelo esta pensado para trabajar dentro de harnesses de agentes, no como chatbot generalista.

La relevancia actual del modelo es limitada pero concreta: cubre el nicho de agentes de codigo en portugues, un idioma con poca representacion en modelos de codigo especializados. No obstante, la informacion publica es escasa (sin licencia declarada, sin benchmarks formales, sin evaluacion de sesgos) y el modelo acumula solo 42 descargas, por lo que debe tratarse como un experimento preliminar y no como una opcion de produccion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (segun safetensors); ~35B segun la model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Portugues (pt); la model card no declara otros idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts del Qwen4-35B-A3B: un transformer con enrutamiento disperso que activa aproximadamente 3B de los ~35B parametros totales por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Sobre esta base se aplico un fine-tuning con LoRA, posteriormente fusionado en los pesos publicados, y una cuantizacion a FP8 mediante compressed-tensors. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El autor reporta un entrenamiento de 70 minutos con un coste de 7,65 USD, lo que sugiere un ajuste ligero y acotado, coherente con el uso de LoRA. La evaluacion interna consistio en un test a ciegas con 40 pares de respuestas, en el que el modelo gano 28 (70%). En estilo, sobre esas mismas 40 respuestas, el ajuste redujo el uso de guiones largos (de 19 a 1), negritas (de 12 a 4) e ingles (de 3 a 0), y acorto las respuestas de 406 a 229 caracteres de media. El propio autor senala que la preferencia no implica mayor correccion del codigo: en las 28 tareas de codigo, el U2 Preview acerto 26 frente a 27 del Qwen4 base.

## Capacidades

- Generacion de codigo en portugues, con foco en tareas dentro de repositorios y harnesses de agentes.
- Comprension de repositorios y llamada a herramientas (tool calling / function calling) segun la descripcion del autor.
- Ejecucion de flujos de agente multi-paso orientados a editar y crear codigo.
- Entrada multimodal image-text-to-text, heredada del pipeline declarado en los tags del repositorio.
- Generacion de texto general (pipeline text-generation).
- Respuestas concisas y en portugues, sin deriva al ingles en la muestra evaluada.
- No se documentan capacidades de audio, thinking mode explicito ni otras modalidades.

## Casos de uso

- Agente de codigo en repositorios portugueses: el modelo puede recibir instrucciones en portugues, inspeccionar el repositorio, invocar herramientas y proponer o aplicar cambios, gracias a su orientacion especifica a harnesses de agentes.
- Automatizacion de tareas de refactorizacion en equipos lusofonos: al responder en portugues y con estilo conciso, encaja en flujos donde el equipo trabaja integramente en ese idioma y no quiere prompts en ingles.
- Asistente de revision de codigo en CI/CD: puede integrarse como paso de analisis que llama a herramientas del pipeline y devuelve sugerencias en portugues, siempre con revision humana antes de aplicar cambios.
- Generacion de tests y documentacion tecnica: su tendencia a respuestas cortas (229 caracteres de media en la muestra) lo hace util para artefactos breves como docstrings y casos de prueba.
- Prototipado de agentes con tool calling: sirve para validar disenos de harness y esquemas de funciones antes de pasar a un modelo mayor, dado su bajo coste de entrenamiento y su tamano activo reducido (3B).
- Educacion y soporte a desarrolladores noveles en portugues: puede explicar fragmentos de codigo y proponer correcciones en su idioma, con la advertencia de revisar siempre el output.
- Investigacion sobre ajuste fino eficiente: el caso documenta un LoRA de 70 minutos y 7,65 USD sobre un MoE, util como referencia reproducible para experimentos de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es un test a ciegas interno con 40 pares de respuestas, que el autor califica explicitamente como muestra pequena e interna, no un benchmark.

| Evaluacion interna | Qwen4 base | U2 Preview |
|---|---|---|
| Preferencia en test a ciegas (40 pares) | 12 | 28 (70%) |
| Tareas de codigo acertadas (sobre 28) | 27 | 26 |
| Respuestas con guion largo | 19 | 1 |
| Respuestas con negrita | 12 | 4 |
| Respuestas con ingles | 3 | 0 |
| Longitud media (caracteres) | 406 | 229 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repositorio ocupa 81,5 GB, por lo que la inferencia completa requiere del orden de 80 GB o mas de memoria, aunque al ser MoE con 3B activos el coste por token es menor que el de un denso equivalente.
- GPU recomendadas: H100 (80 GB) o A100 80 GB para cargar el modelo completo en una sola GPU; configuraciones multi-GPU para entornos con menos memoria por dispositivo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 16 GB en FP8 completo; seria necesario recurrir a cuantizaciones adicionales no publicadas en este repositorio.
- Opciones de despliegue: transformers con device_map="auto" (documentado en la model card); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este checkpoint FP8 con compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Uirapuru U2 Preview FP8 | 56,8B (safetensors) | ~3B | no disponible | no disponible | Agente de codigo en portugues |
| Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | no disponible | Modelo generalista MoE |
| Alternativas de codigo en portugues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con el modelo base es la unica disponible en la informacion proporcionada: el U2 Preview mejora en preferencia de estilo (70% en test ciego interno) pero no en correccion de codigo (26 frente a 27 aciertos). No se dispone de datos de otros modelos de codigo en portugues para establecer una comparativa externa.

## Limitaciones y advertencias

- Es un preview: el autor advierte de que es menos cuidadoso que el modelo base y de que debe revisarse su output antes de aceptarlo.
- Riesgo en operaciones destructivas: como agente puede borrar o sobrescribir ficheros; se recomienda trabajar sobre un repositorio con Git, hacer commit previo y usar sandbox o confirmacion para comandos y ediciones.
- No dar acceso a produccion ni a ficheros sin copia de seguridad.
- Precisión en codigo limitada: en la evaluacion interna acerto 26 de 28 tareas frente a 27 del base; el autor reconoce que puede ser impreciso en codigo como cualquier LLM.
- Sin evaluacion de sesgos ni de seguridad mas alla de lo descrito en la model card.
- Licencia no declarada: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idioma limitado al portugues segun la model card; no hay datos de rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada.
- Muestra de evaluacion muy pequena (40 pares) y de origen interno, sin benchmark publico reproducible.
- Adopcion muy baja (42 descargas, 0 likes) y creado en diciembre de 2026, por lo que la comunidad aun no ha validado el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynastriaNetworks/Uirapuru-U2-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
