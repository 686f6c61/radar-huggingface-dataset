# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.500.1160

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.500.1160 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno interactivo ScienceWorld, un banco de pruebas de tareas cientificas en el que un agente debe ejecutar acciones textuales para resolver objetivos de fisica, quimica y biologia. El objetivo del ajuste es mejorar la capacidad del modelo para actuar como agente dentro de ese entorno, no para conversacion general.

El entrenamiento combina trayectorias expertas liberadas del conjunto osunlp/early-experience (2.038 trayectorias, con cada turno del asistente como objetivo) junto con 35.065 filas de reflexion del conjunto scienceworld/reflection_sft.jsonl. La nomenclatura del repositorio codifica el proceso: "SR" indica self-reflection con experiencia temprana, "bs32" un tamano de lote efectivo de 32 filas por actualizacion del optimizador y "500.1160" que los pesos publicados son una instantanea en el paso 500 de una planificacion de 1.160 pasos (aproximadamente 0,43 epocas sobre 37.103 filas).

Se trata de un artefacto de investigacion con 43 descargas y ningun "like", sin pipeline declarado ni idiomas especificados, y con una model card minima que se limita a documentar el proceso de entrenamiento y un unico resultado de evaluacion. Su relevancia es acotada: interesa a quien investigue agentes LLM en entornos simulados y quiera reproducir o comparar estrategias de ajuste con reflexion sobre un modelo base pequeno de la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el contexto nativo del modelo base no se documenta en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento publicado | 500 de 1.160 (instantanea intermedia) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct original: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU. No se introduce ninguna modificacion estructural; el ajuste es completo sobre todos los pesos, no un adaptador LoRA. El entrenamiento se realizo con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, planificador coseno con un 3 % de calentamiento por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

Los datos de la etapa documentada son 2.038 trayectorias expertas del conjunto osunlp/early-experience (scienceworld/expert_sft.jsonl), tratadas integramente y con cada turno del asistente como objetivo de entrenamiento, mas 35.065 filas de reflexion (scienceworld/reflection_sft.jsonl). En total, 37.103 filas con un lote efectivo de 32, lo que arroja 1.160 pasos por epoca; los pesos publicados corresponden al paso 500, es decir, a unos 0,43 epochs. No se documenta ninguna fase de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal. El nombre del repositorio sugiere que podrian existir etapas posteriores con otras etiquetas, pero la model card solo describe la etapa ILSRallturns.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados del modelo base Llama 3.2 3B Instruct.
- Actuacion como agente en el entorno ScienceWorld: seleccion de acciones textuales validas para resolver tareas cientificas simuladas.
- Razonamiento multi-paso con reflexion: el entrenamiento incluye filas de reflexion, orientadas a que el modelo revise y corrija su propio plan de accion.
- Seguimiento de instrucciones conversacionales multi-turno, dado que cada turno del asistente se usa como objetivo.
- Capacidades de codigo y matematicas basicas heredadas del modelo base, aunque no se han evaluado en este ajuste.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada (no se documenta ni se evalua).
- Capacidades multilingues: no disponibles (no declaradas).
- Modo de razonamiento explicito, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes LLM sobre entornos simulados: el modelo sirve como referencia para estudiar como el ajuste fino con trayectorias expertas y reflexion afecta la tasa de exito en ScienceWorld, con un resultado medido de 69,5 sobre 200 partidas de prueba.
- Reproduccion de experimentos de ajuste con LlamaFactory: la model card documenta hiperparametros completos (lr 1e-5, bf16, paged AdamW 8-bit, semilla 0), lo que permite replicar el entrenamiento sobre el mismo conjunto de datos.
- Comparacion de estrategias de datos: al existir variantes con etiquetas de etapa distintas, el modelo permite aislar el efecto de incluir filas de reflexion frente a solo trayectorias expertas.
- Generacion de trayectorias sinteticas para aumento de datos: el modelo puede producir secuencias de acciones plausibles en ScienceWorld que luego se filtren por exito y se reutilicen en posteriores ajustes.
- Evaluacion de robustez de agentes en tareas no vistas: la model card reporta resultados sobre las 139 partidas no vistas, lo que lo hace util para medir generalizacion a objetivos nuevos.
- Prototipado de asistentes cientificos educativos: con 3,6 mil millones de parametros cabe en una GPU de consumo, lo que facilita desplegar demos de tutoria paso a paso sobre tareas de laboratorio simuladas.
- Analisis de alineacion de formato de accion: el modelo puede emplearse para estudiar la tasa de acciones invalidas o mal formadas en entornos con gramatica de acciones estricta.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de prueba y 139 no vistas) | Tasa de exito, 30 rondas, temperatura 0,4 | 69,5 |
| Resto de benchmarks (MMLU, HumanEval, GSM8K, etc.) | no disponible | no disponible |

El unico dato publicado es la tasa de exito en ScienceWorld con los pesos del paso 500 de 1.160. No se aportan resultados de modelos comparables en la misma evaluacion, por lo que no es posible contextualizar la cifra.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para los pesos, mas la memoria de activaciones y cache KV; en la practica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2-2,5 GB. Estas cuantizaciones no se publican en el repositorio y habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 o H100 para evaluacion por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 de una sola instancia.
- GPU de consumo: cabe en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI para servidores con los safetensors; llama.cpp u Ollama requieren convertir previamente los pesos a GGUF, algo que el autor no proporciona.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este modelo) | 3,6 B | 4.096 en entrenamiento | Agente en ScienceWorld con reflexion | llama3.2 | Hugging Face, 43 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | no disponible en la informacion | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de la familia Early Experience (osunlp) | no disponible | no disponible | Agentes con experiencia temprana | no disponible | Hugging Face |

La comparacion con alternativas especializadas en ScienceWorld no puede completarse porque no se dispone de sus resultados en la misma evaluacion ni de sus especificaciones en la informacion proporcionada. Frente al modelo base, la diferencia principal es el ajuste fino completo sobre datos de agente y el resultado medido de 69,5 en ScienceWorld, a costa de un posible deterioro en capacidades generales no evaluado por el autor.

## Limitaciones y advertencias

- Es una instantanea intermedia: los pesos corresponden al paso 500 de 1.160, por lo que el modelo no ha completado la planificacion de entrenamiento y su rendimiento final podria diferir.
- El unico resultado publicado es una tasa de exito en ScienceWorld; no hay evaluacion de capacidades generales, por lo que se desconoce el grado de olvido catastrofico respecto al modelo base.
- Riesgo de alucinacion en la generacion de acciones: en entornos con gramatica de acciones estricta, una accion invalida puede hacer fracasar la partida.
- Sesgos: no documentados por el autor; el modelo hereda los sesgos del corpus de Llama 3.2 y de los datos de ScienceWorld.
- Idiomas: no declarados; el entrenamiento se realiza sobre datos en ingles, por lo que el uso en castellano no esta validado.
- Contexto limitado a 4.096 tokens en entrenamiento, suficiente para ScienceWorld pero restrictivo para conversaciones o documentos largos.
- Licencia Llama 3.2: el uso comercial esta sujeto a los terminos de la Llama 3.2 Community License, incluida la clausula de denominacion y las restricciones de uso aceptable; conviene revisarla antes de cualquier despliegue en produccion.
- Modelo de investigacion con muy poca adopcion (43 descargas, 0 likes) y sin pipeline declarado; no hay garantias de mantenimiento ni de soporte.
- No se publican cuantizaciones, por lo que el despliegue en entornos con poca VRAM exige trabajo adicional de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.500.1160
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos de experiencia temprana (referenciado en la model card): osunlp/early-experience
- Conjunto de datos de reflexion (referenciado en la model card): scienceworld/reflection_sft.jsonl
- Entorno ScienceWorld: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
