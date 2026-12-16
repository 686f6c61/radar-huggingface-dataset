# thurstonpowers/xll-spo-conditions-nemotron-4b

## Resumen

XLL SPO Conditions es un ajuste fino (fine-tuning) del modelo NVIDIA Nemotron-3 Nano 4B BF16 orientado a la extraccion de condiciones legales a partir de aserciones sujeto-predicado-objeto (SPO). Desarrollado por el usuario thurstonpowers, el modelo recibe el texto completo de una seccion de estatuto o regulacion de Connecticut junto con una unica asercion SPO, y devuelve un JSON estructurado que describe el efecto legal, la aplicabilidad, las excepciones acotadas y las dependencias no resueltas de esa asercion. No realiza la extraccion inicial del SPO: esa tarea corresponde a otro componente del pipeline (Laya verifier).

El modelo cuenta con aproximadamente 3.970 millones de parametros (3.973.556.832 segun metadatos del Hub) y se distribuye en formato safetensors con licencia NVIDIA Nemotron Open Model License. Su relevancia radica en que demuestra que un modelo de 4B parametros ajustado con datos especificos puede superar a modelos frontera en tareas de extraccion estructurada con esquema estricto, alcanzando un 99% de validez de esquema frente al 95,5% de GPT-6.3 Astra en la evaluacion de 200 ejemplos publicada por el autor.

La ficha se basa exclusivamente en la informacion disponible en el Hub y la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (Nemotron Hybrid, clase `NemotronHForCausalLM`) |
| Parametros totales | 3.973.556.832 (~3,97B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (limite operativo indicado en la model card) |
| Tipos de cuantizacion | no disponible (solo BF16 documentado) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NemotronH de NVIDIA, una arquitectura hibrida de la familia Nemotron-3 Nano. La model card no detalla la composicion interna de capas (atencion, SSM/Mamba u otras), por lo que ese detalle figura como no disponible. El modelo base es `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` y el ajuste se realizo sobre el dataset `thurstonpowers/xll-spo-conditions-dataset`, compuesto por secciones de estatutos y regulaciones del estado de Connecticut anotadas con aserciones SPO y sus condiciones legales asociadas.

El entrenamiento se orienta a una tarea de generacion estructurada con esquema JSON fijo: dado un `input_json` con los campos `section`, `text`, `spo` y `quote`, el modelo produce un objeto JSON con efecto legal, relacion de condicion, estructura logica, excepciones y dependencias. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT puro; estos datos figuran como no disponibles. La evaluacion publicada compara el ajuste con el modelo base y con GPT-6.3 Astra sobre 200 ejemplos de desarrollo que cubren 137 familias de validacion y 187 secciones (136 aristas de regulacion y 64 de estatuto).

## Capacidades

- Generacion de texto con salida JSON estructurada conforme a un esquema predefinido (`conditions.schema.json`).
- Extraccion de efectos legales y relaciones de condicion a partir de texto normativo en ingles.
- Razonamiento sobre estructura logica: operadores, ramas, anidamiento, umbrales y excepciones.
- Localizacion de citas de evidencia dentro del texto fuente mediante offsets de caracteres (Unicode, base cero, fin exclusivo).
- Soporte de modo conversacional con plantilla de chat y opcion de desactivar el modo thinking (`enable_thinking=False`).
- Capacidad de procesar entradas largas (hasta 8.192 tokens en total, con hasta 1.536 tokens generados).
- No dispone de capacidades de vision, audio ni tool calling documentadas.
- Multilingue: no; solo ingles.

## Casos de uso

- Revision de contratos y regulaciones: el modelo puede recibir una seccion normativa y una asercion SPO concreta para devolver en JSON el efecto legal, las excepciones aplicables y las dependencias no resueltas, lo que facilita la construccion de grafos de conocimiento legal.
- Construccion de pipelines de extraccion de conocimiento legal: integrado detras del Laya verifier, que enruta aristas SPO hacia este modelo para enriquecer cada arista con sus condiciones de aplicabilidad.
- Auditoria de cumplimiento normativo: dado un texto regulatorio y una obligacion identificada, el modelo devuelve las condiciones bajo las cuales esa obligacion aplica, util para generar checklists de cumplimiento automatizados.
- Sistemas de preguntas y respuestas sobre legislacion: al devolver JSON con citas y offsets, permite construir respuestas verificables que enlazan cada afirmacion con el fragmento exacto del texto fuente.
- Generacion de documentacion juridica estructurada: el modelo puede transformar secciones de estatutos en representaciones JSON normalizadas aptas para consumo por otros sistemas (bases de datos, motores de reglas, etc.).
- Investigacion en procesamiento de lenguaje legal: sirve como modelo de referencia para experimentos de extraccion estructurada con esquema estricto en dominios de baja resource, donde un modelo de 4B ajustado compite con modelos frontera.
- Validacion de calidad de anotaciones: al comparar las salidas del modelo con anotaciones humanas o de modelos mayores, puede usarse como detector de discrepancias en conjuntos de datos legales.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a una evaluacion sobre 200 ejemplos de desarrollo (137 familias de validacion, 187 secciones; 136 aristas de regulacion y 64 de estatuto). Las referencias fueron estructuradas por GPT-6.3 Astra, por lo que los resultados miden concordancia con esas referencias y no precision legal adjudicada de forma independiente.

| Metrica | Base Nemotron 4B | XLL fine-tuned 4B | GPT-6.3 Astra |
|---|---:|---:|---:|
| Esquema valido | 0 (0%) | 198 (99%) | 191 (95,5%) |
| Efecto legal | 76 (38%) | 191 (95,5%) | 197 (98,5%) |
| Relacion de condicion | 12 (6%) | 181 (90,5%) | 149 (74,5%) |
| Efecto y relacion ambos | 6 (3%) | 174 (87%) | 147 (73,5%) |
| Estructura logica coincidente | 0 (0%) | 99 (49,5%) | 81 (40,5%) |
| JSON exacto | 0 (0%) | 36 (18%) | 30 (15%) |
| F1 de cita de evidencia exacta | 0,000 | 0,387 | 0,285 |

La ventaja de XLL sobre Astra fue de 13,5 puntos porcentuales en "efecto y relacion ambos" (intervalo del 95%: +6,1 a +20,6) y de 9,0 puntos en "estructura logica coincidente" (+1,5 a +16,1); la diferencia en JSON exacto (+3,0 puntos) fue menos concluyente (-0,5 a +6,4). Los intervalos se calcularon con 20.000 remuestreos bootstrap pareados por familia legal (semilla 20261216). Ambos modelos Nemotron usaron BF16, decodificacion greedy, thinking desactivado, lotes de cinco, sin truncamiento de entrada y un maximo de 1.536 tokens generados dentro de 8.192 tokens totales.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (3,97B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para entradas largas de hasta 8.192 tokens.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto completo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion, aunque la model card solo documenta BF16.
- Opciones de despliegue: Transformers 5.15.1 o superior con soporte nativo para `NemotronHForCausalLM` (requiere `trust_remote_code=False`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que la evaluacion uso lotes de cinco y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (efecto y relacion, 200 ejemplos) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| XLL SPO Conditions Nemotron 4B | ~3,97B | 8.192 | 174/200 (87%) | NVIDIA Nemotron Open Model License | Hugging Face |
| Base Nemotron-3 Nano 4B BF16 | ~3,97B | 8.192 | 6/200 (3%) | NVIDIA Nemotron Open Model License | Hugging Face |
| GPT-6.3 Astra | no disponible | no disponible | 147/200 (73,5%) | propietaria | API de OpenAI |

El modelo base Nemotron-3 Nano 4B es el punto de partida del ajuste y muestra un rendimiento muy inferior en la tarea especifica (3% frente a 87%). GPT-6.3 Astra, un modelo frontera propietario, obtiene mejor efecto legal aislado (98,5% frente a 95,5%) y mejor localizacion de citas exactas (336 de 389 frente a 58 de 628), pero peor relacion de condicion (74,5% frente a 90,5%) y peor estructura logica (40,5% frente a 49,5%). La comparativa con otros modelos de 4B ajustados a tareas legales no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el entrenamiento se limita a normativa de Connecticut, por lo que el comportamiento fuera de esa jurisdiccion no esta validado.
- Riesgo de alucinacion: el modelo puede generar citas de evidencia con offsets incorrectos; de 628 spans de evidencia en salidas con esquema valido, solo 58 tenian offsets exactos, 530 tenian un offset incorrecto pero una unica aparicion exacta en la fuente, 36 eran ambiguos y 4 estaban ausentes. Se recomienda verificar `text[start:end] == quote` antes de usar cualquier cita.
- La conformidad con el esquema no garantiza correccion legal: solo 3 de los 36 JSON exactos contenian evidencia; los otros 33 no tenian evidencia recuperable.
- El modelo etiqueto las tres referencias `only_if` como `if`; no hubo relaciones de referencia `unresolved`. La muestra no permite establecer rendimiento fiable en operadores raros, condiciones necesarias, dependencias no resueltas ni otras jurisdicciones.
- Limitacion de idioma: solo ingles.
- Restricciones de licencia: NVIDIA Nemotron Open Model License; es necesario revisar los terminos completos para uso comercial y redistribucion, ya que la licencia es "other" y no una licencia permisiva estandar.
- Caveat de produccion: el modelo no extrae el SPO inicial; requiere un componente previo (Laya verifier) que enrute las aristas. Ademas, el limite de 8.192 tokens totales con hasta 1.536 tokens generados puede truncar entradas largas; dos salidas del ajuste alcanzaron el tope y se contaron como fallos.
- Los resultados de la comparativa se miden contra referencias generadas por GPT-6.3 Astra, no contra anotaciones humanas adjudicadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-spo-conditions-nemotron-4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-spo-conditions-dataset
- Verificador Laya: https://huggingface.co/thurstonpowers/xll-spo-conditions-verifier
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- System prompt: https://huggingface.co/thurstonpowers/xll-spo-conditions-nemotron-4b/blob/main/system-prompt.txt
- Esquema de salida: https://huggingface.co/thurstonpowers/xll-spo-conditions-nemotron-4b/blob/main/conditions.schema.json
- Resultados agregados de la evaluacion de 200 ejemplos: https://huggingface.co/thurstonpowers/xll-spo-conditions-nemotron-4b/blob/main/comparison.json
