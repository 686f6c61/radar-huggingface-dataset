# tech006/SDT-Bilge-9B-LoRA

## Resumen

SDT-Bilge-9B-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario independiente tech006 sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer de 9 mil millones de parametros creado por TUBITAK BILGEM (Turquia). El adaptador convierte el modelo base preentrenado en un asistente conversacional en turco capaz de invocar herramientas (tool calling) y de consultar una guia de ortografia TDK para resolver dudas de escritura. Se distribuye como un unico checkpoint LoRA de 188,7 millones de parametros (0,8 GB en safetensors) que se aplica sobre el modelo base cuantizado en Q4_K_M.

La relevancia del proyecto no reside en su tamano, sino en su metodologia de entrenamiento documentada: el autor compara tres rondas de ajuste y observa que los datos sinteticos generados de forma dirigida por Gemini superan en eficacia a los datasets abiertos de chat turco. La tercera ronda, la publicada, mejora la puntuacion de una evaluacion ciega de 60 preguntas de 5,70 a 6,78 sobre 10, con un salto especialmente marcado en ortografia turca (3,42 a 6,42). El modelo esta disenado para ejecutarse en una unica GPU de 8 GB.

La ficha se basa unicamente en la model card publicada; no hay resultados de benchmarks estandarizados (MMLU, HumanEval) ni documentacion adicional del autor. El adaptador es de uso personal y no cuenta con el respaldo oficial de BILGEM, como el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Bilge-9B-base |
| Parametros totales | 188.743.680 (adaptador LoRA); modelo base de 9B no incluido |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para el modelo base; adaptador en safetensors |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (base cuantizada) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de PEFT aplicado sobre Bilge-9B-base, un transformer decoder-only de 9B parametros. El autor no detalla la configuracion del adaptador (rango, alpha, modulos objetivo). El entrenamiento se organizo en tres rondas: la primera sirvio de referencia; la segunda anadio 17.000 ejemplos abiertos de chat turco y 496 ejemplos de Gemini, y fue descartada porque el modelo empeoro (5,45 a 5,13 en la evaluacion ciega y la ortografia cayo de 3,83 a 2,58); la tercera, publicada, combino 3.704 ejemplos dirigidos generados por Gemini (ortografia, rechazo de premisas falsas, seleccion correcta de herramientas, fechas, gramatica) con 9.406 ejemplos de datos linguisticos turcos de trabajos previos.

La innovacion metodologica destacable es el uso de datos sinteticos dirigidos a debilidades concretas en lugar de datasets genericos, y la evaluacion mediante comparacion ciega puntuada por Gemini (60 preguntas del uso real, respuestas desordenadas y anonimizadas). El autor reconoce el sesgo potencial de que el mismo modelo que genera los datos sea el juez. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en turco.
- Tool calling / function calling: invoca herramientas, incluida una funcion `yazim_kurali_ara` de consulta de reglas ortograficas TDK.
- Razonamiento de varios pasos limitado: seleccion de herramienta y aplicacion de su resultado, con fallos documentados al trasladar la forma correcta a la frase.
- Correccion ortografica y gramatical turca (puntuacion media de 6,42 sobre 10 en el conjunto de 12 preguntas de ortografia).
- Reconocimiento de premisas falsas y respuesta "no lo se" en preguntas sobre entidades inexistentes (8,50 sobre 10).
- Conocimiento general basico propio de un modelo de 9B, con errores en informacion regional o detallada.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidades matematicas y cientificas sin mejora respecto al modelo base (ARC-TR 65 %, GSM8K-TR 74 %).

## Casos de uso

- Asistente personal local en turco: el adaptador, junto con el base en Q4_K_M, cabe en una GPU de 8 GB y permite desplegar un chatbot conversacional privado sin conexion, adecuado para equipos de sobremesa con RTX 3060/4060.
- Correccion ortografica en herramientas de escritura: integrado en un editor o corrector, el modelo detecta y corrige errores de ortografia turca y puede consultar la guia TDK mediante tool calling; util para redaccion administrativa o periodistica.
- Atencion al cliente automatizada en turco: gestiona conversaciones multi-turno y puede invocar funciones de consulta de pedidos o estado de cuenta mediante function calling, aunque requiere validacion humana por el riesgo de alucinacion.
- Ensenanza de turco como lengua extranjera: explica reglas gramaticales y ortograficas y responde dudas con el apoyo de la herramienta de consulta, apropiado para un tutor de bajo coste en hardware de consumo.
- Filtrado de premisas falsas en formularios o FAQ: su capacidad para responder "no lo se" ante entidades inexistentes (8,50/10) lo hace util como primera capa de validacion en sistemas de preguntas frecuentes.
- Prototipado de agentes con tool calling en turco: sirve como banco de pruebas para pipelines de agentes que necesiten invocar APIs locales, dado que el adaptador ya esta entrenado para seleccionar herramientas y puede ejecutarse con llama.cpp.
- Investigacion sobre datos sinteticos: el proyecto documenta un protocolo replicable de generacion dirigida de datos con un LLM juez, util para estudiar el efecto de datos sinteticos frente a datasets abiertos en lenguas de recursos medios.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card. La evaluacion ciega de 60 preguntas (puntuacion de Gemini sobre 10) compara la ronda 1 y la ronda 3:

| Tema | Preguntas | Ronda 1 | Ronda 3 |
|---|---|---|---|
| Conversacion | 12 | 5,25 | 5,75 |
| Uso de herramientas | 16 | 6,31 | 6,62 |
| Ortografia turca | 12 | 3,42 | 6,42 |
| Conocimiento | 10 | 5,50 | 7,00 |
| "No lo se" / premisa falsa | 10 | 8,20 | 8,50 |
| **Total** | **60** | **5,70** | **6,78** |

Resultados en conjuntos estandar traducidos (100 preguntas, semilla 42, temperatura 0, 0-shot, fuerza LoRA 1,0, base Q4_K_M):

| Conjunto | Ronda 1 | Ronda 3 |
|---|---|---|
| ARC-TR (respuesta por letra) | 67 % | 65 % |
| GSM8K-TR (ultimo numero) | 72 % | 74 % |

En pruebas de opcion multiple de la ronda 1 (no repetidas en la ronda 3): gramatica 667 preguntas 33,7 % (base 23,5 %) y refranes/modismos 300 preguntas 61,3 % (base 50,3 %). El autor advierte que estos resultados no son comparables con las tablas del modelo base por diferencias de metodo y conjunto.

## Requisitos de hardware

- VRAM estimada: el autor indica que el sistema completo (base Q4_K_M mas adaptador) funciona en una GPU de 8 GB; el adaptador solo ocupa 0,8 GB.
- GPU recomendadas: RTX 3060/4060 de 8 GB o superiores para cuantizacion Q4_K_M; A100 o H100 solo si se usa el base en precision completa o FP16 (fuera del objetivo del proyecto).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con la cuantizacion indicada.
- Despliegue: llama.cpp (etiqueta del repositorio) y ecosistema PEFT para cargar el adaptador; no se documenta soporte explicito de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDT-Bilge-9B-LoRA | 188,7 M (adaptador) + 9B base | no disponible | Chat turco + tool calling | bilge-community-1.0 | Hugging Face |
| Bilge-9B-base | 9B | no disponible | Base preentrenado turco | bilge-community-1.0 | Hugging Face |
| Modelos de chat turco de 7-9B (p. ej. variantes de Llama/Mistral ajustadas) | 7-9B | variable | Chat general multilingue | variable | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad. Cualquier comparacion de rendimiento con alternativas requeriria evaluaciones homogeneas que no se han publicado.

## Limitaciones y advertencias

- Ortografia con justificacion incorrecta: acierta la correccion pero puede inventar o contradecir la regla que cita.
- Excepciones del apostrofo turco: falla en casos como "Turkcenin", "Izmirlilerin" o "TBMM'ye".
- No aplica siempre la forma correcta devuelta por la herramienta `yazim_kurali_ara` a la frase.
- Parte de los datos de ortografia (820 ejemplos) son sinteticos y no pasaron una verificacion de exactitud independiente; sus errores pueden haberse transferido al modelo.
- Alucinacion: acepta premisas falsas en algunas preguntas y fabrica justificaciones, aunque la ronda 3 redujo esta tendencia respecto a la ronda 2.
- Matematicas y ciencia sin mejora: no es un modelo adecuado para tareas cuantitativas o cientificas.
- Incumplimiento de formatos estrictos: no siempre respeta instrucciones como "escribe el resultado en este formato"; en GSM8K-TR solo cumplio el formato `#### NUMERO` en torno al 20 % de los casos.
- Errores de conocimiento propios de un modelo de 9B, especialmente en informacion regional o detallada.
- Licencia bilge-community-1.0: es necesario revisar el texto de la licencia antes de cualquier uso comercial; el autor no la describe en detalle.
- Proyecto personal no oficial: no esta respaldado ni aprobado por TUBITAK BILGEM.
- Solo turco: no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegues con conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tech006/SDT-Bilge-9B-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
