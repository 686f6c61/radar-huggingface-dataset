# OneScience-Group/Medgemma

## Resumen

MedGemma es un modelo de lenguaje multimodal de gran tamano orientado al ambito medico, publicado en Hugging Face por OneScience-Group y descrito en su model card como un desarrollo basado en la arquitectura Gemma 3 de Google. El modelo se distribuye en dos variantes: MedGemma 4B, que admite entrada conjunta de texto e imagen medica, y MedGemma 27B, centrado exclusivamente en comprension de texto medico y respuesta a preguntas. La variante multimodal incorpora un codificador de imagenes y ha sido preentrenada con datos medicos desidentificados que incluyen radiografias de torax, imagenes de dermatologia, oftalmologia y cortes de histopatologia.

El objetivo del modelo es servir como base para el desarrollo de aplicaciones de IA sanitaria: respuesta a preguntas medicas, analisis de imagenes clinicas, ajuste fino por dominio y evaluacion sobre conjuntos como MedQA o NCT-CRC-HE-100K. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en prototipos comerciales, aunque la propia model card insiste en que las salidas no deben emplearse para diagnostico clinico directo ni decisiones de manejo del paciente sin verificacion independiente.

Es relevante ahora porque cubre el hueco de modelos medicos multimodales abiertos con una base arquitectonica moderna (Gemma 3) y porque el repositorio de OneScience anade herramientas de inferencia interactiva y por lotes (`MedicalInferenceRunner`), scripts de evaluacion y utilidades de ajuste fino con LoRA. No obstante, en la informacion disponible no constan los pesos ni los datasets publicados: la model card indica que se subiran a Hugging Face mas adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 3; variante 4B con codificador de imagenes (multimodal) y variante 27B solo texto |
| Parametros totales | 4B (variante multimodal) y 27B (variante solo texto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos aun no estan publicados segun la model card) |

## Arquitectura y entrenamiento

MedGemma se construye sobre la arquitectura Gemma 3. La variante de 4B es multimodal: combina un codificador de imagenes con el componente de lenguaje, de modo que acepta entradas conjuntas de texto e imagen medica. La variante de 27B es solo texto y esta orientada a comprension y respuesta a preguntas sobre conocimiento medico. El preentrenamiento de la parte multimodal emplea datos medicos desidentificados de varias modalidades: radiografias de torax (CXR), imagenes de dermatologia, oftalmologia e histopatologia, ademas de texto medico.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El repositorio de OneScience si documenta el flujo de trabajo alrededor del modelo: comprobacion de integracion de modulos, evaluacion sobre MedQA, localizacion anatomica en radiografias de torax, comparacion longitudinal de imagenes de distintos momentos y ajuste fino con LoRA sobre histopatologia de colon (NCT-CRC-HE-100K / CRC-VAL-HE-7K).

## Capacidades

- Generacion de texto y respuesta a preguntas sobre conocimiento medico (evaluacion prevista sobre MedQA).
- Comprension de imagenes medicas en la variante 4B: radiografias de torax, dermatologia, oftalmologia e histopatologia.
- Localizacion anatomica en radiografias de torax.
- Comparacion longitudinal de imagenes medicas de distintos momentos temporales.
- Ajuste fino por dominio con LoRA sobre datasets de histopatologia.
- Inferencia interactiva y por lotes mediante `MedicalInferenceRunner`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Respuesta a preguntas medicas: el modelo puede evaluarse y desplegarse sobre conjuntos tipo MedQA para asistir en la recuperacion de conocimiento clinico basico, aprovechando su entrenamiento en texto medico.
- Analisis de radiografias de torax: la variante 4B permite localizar estructuras anatomicas y apoyar la revision de estudios de imagen, con validacion posterior por personal clinico.
- Comparacion longitudinal de imagenes: util para seguir la evolucion de un paciente comparando dos radiografias de momentos distintos, tarea documentada en los scripts de OneScience.
- Apoyo a dermatologia y oftalmologia: el preentrenamiento con imagenes de estas especialidades permite construir asistentes de triaje o preanalisis que deriven casos a revision especializada.
- Analisis de histopatologia: con ajuste fino LoRA sobre NCT-CRC-HE-100K, el modelo puede clasificar o describir cortes de tejido de colon en flujos de investigacion.
- Prototipado de aplicaciones sanitarias: la licencia Apache 2.0 y las herramientas de inferencia incluidas facilitan la creacion de demos y pipelines de evaluacion antes de un despliegue validado.
- Investigacion en IA medica: sirve como base para experimentos de adaptacion por dominio y para comparar tecnicas de ajuste fino en tareas clinicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la evaluacion sobre MedQA y describe el script `run_evaluate_on_medqa.sh`, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 4B en precision de 16 bits requeriria aproximadamente 8-10 GB de VRAM, y uno de 27B en 16 bits alrededor de 54-60 GB, sin contar el codificador de imagenes ni el espacio para el contexto.
- GPU recomendadas: la model card recomienda GPU o DCU (aceleradores Hygon) para ejecucion; la CPU solo se aconseja para comprobaciones de conectividad por su lentitud.
- GPU de consumo: la variante 4B podria caber en tarjetas consumer de gama alta con suficiente VRAM, aunque no se confirma oficialmente; la variante 27B queda fuera del rango tipico de GPU consumer.
- Opciones de despliegue: el repositorio usa `transformers` (version 5.12.1 o superior) y el paquete `onescience[bio]`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma (OneScience) | 4B / 27B | no disponible | Texto e imagen (4B), solo texto (27B) | Apache 2.0 | Pesos no publicados aun segun la model card |
| Gemma 3 (Google) | Variantes de 1B a 27B | no disponible en esta ficha | Texto e imagen en algunas variantes | Gemma Terms | Publico en Hugging Face |
| Modelos medicos abiertos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Las salidas no estan destinadas a informar directamente diagnostico clinico, manejo del paciente, recomendaciones de tratamiento ni ninguna practica clinica directa.
- Toda salida debe considerarse preliminar y requiere verificacion independiente y correlacion clinica.
- El modelo esta pensado como base para desarrollo posterior; los desarrolladores deben validar y adaptar el modelo a su caso de uso concreto.
- Idiomas: solo ingles segun la model card, lo que limita su uso en castellano sin adaptacion.
- Pesos y datasets no publicados en el momento de la informacion: no es posible su uso real hasta que se suban a Hugging Face.
- No se documentan sesgos conocidos ni tasas de alucinacion; en dominio medico el riesgo de alucinacion es especialmente critico y debe mitigarse con validacion humana.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datos medicos de origen y las obligaciones regulatorias aplicables a software sanitario.
- No se especifican limitaciones de longitud de contexto por falta de datos.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Medgemma
- Documentacion de Gemma 3: https://ai.google.dev/gemma/docs/core
- Entorno OneCode AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
