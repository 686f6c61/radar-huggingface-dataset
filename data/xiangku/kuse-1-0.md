# XiangKu/Kuse-1.0

## Resumen

Kuse 1.0 es un adaptador LoRA de ajuste supervisado (SFT) orientado a ciberseguridad, desarrollado por XiangKu sobre el modelo base RadixArk/DaisyRose-27B (segun el autor, basado en Qwen3.8-27B). No se distribuye como un modelo completo fusionado, sino como un adaptador PEFT configuración r32 y alpha 64, entrenado en la ronda formal de SFT con 17.485 muestras durante 2 epocas (4.372 pasos). Su objetivo es especializar el modelo base en tareas de seguridad: conocimiento de ciberseguridad, cadenas de razonamiento y trayectorias de uso de herramientas.

El adaptador se apoya en una cadena de carga de dos etapas: primero se fusiona un adaptador CPT (entrenamiento continuado) publicado en ModelScope y despues se aplica este adaptador SFT sobre el modelo resultante. El autor advierte explicitamente de que no deben apilarse ambos adaptadores por separado sobre el modelo base en BF16. El repositorio ocupa 1,0 GB y declara licencia Apache 2.0, con soporte para chino e ingles.

Su relevancia ahora es principalmente reproductiva: el autor publica el adaptador junto con una evaluacion de seguridad medida el 28 de diciembre de 2026 sobre una GPU NVIDIA A10 en cuantizacion 4 bits, alcanzando 605 de 642 aciertos (94,2 %) en una bateria de 642 preguntas de tipo opcion multiple. La model card reconoce una limitacion importante: el entrenamiento de identidad no surtio efecto en esta ronda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, r32, alpha 64) sobre RadixArk/DaisyRose-27B; arquitectura del modelo base no disponible en la informacion |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 27B segun el autor |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Evaluado en 4 bits NF4 (A10); no se detalla la lista completa de cuantizaciones soportadas |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Kuse 1.0 es un adaptador LoRA de bajo rango configurado con r32 y alpha 64, entrenado mediante ajuste supervisado sobre el modelo RadixArk/DaisyRose-27B, que el autor identifica como Qwen3.8-27B. El entrenamiento se denomina "ronda formal" y se ejecuto sobre 17.485 muestras durante 2 epocas, lo que corresponde a 4.372 pasos de entrenamiento. La carga prevista del adaptador es secuencial: modelo base, fusion del adaptador CPT de entrenamiento continuado (disponible en ModelScope), y aplicacion de este adaptador SFT encima.

La composicion de datos del entrenamiento es exclusivamente de seguridad y orientada a practica, con componente de escritura original y sin datos de competiciones CTF. La distribucion declarada es: conocimiento estilo CyberStrike 80 %, cadenas de razonamiento 9 %, expansiones originales 5 %, identidad 3 %, trayectorias de uso de herramientas 2 % y CVE 1 %. La evaluacion reportada se realizo con el adaptador SFT combinado con el CPT (suma de deltas, r48) sobre el modelo base en 4 bits NF4, con puntuacion por log-probabilidad de prefill en preguntas de opcion multiple.

## Capacidades

- Conocimiento especializado en ciberseguridad, entrenado con datos de seguridad orientados a la practica.
- Razonamiento en cadenas de pensamiento orientadas a seguridad (9 % de los datos de entrenamiento).
- Trayectorias de uso de herramientas (tool calling) en contexto de seguridad (2 % de los datos).
- Conocimiento de vulnerabilidades CVE (1 % de los datos).
- Redaccion tecnica y expansiones originales sobre temas de seguridad.
- Capacidad multilingue limitada a chino e ingles.
- Capacidad base heredada del modelo Qwen subyacente, no documentada de forma independiente en la informacion disponible.
- No se documentan capacidades de vision, audio, modo thinking ni agentes autonomos en la informacion proporcionada.

## Casos de uso

- Evaluacion de conocimientos de seguridad: el adaptador se puede usar para responder preguntas de tipo opcion multiple sobre SecQA, SecEval y CyberMetric, tarea en la que el autor reporta 605/642 aciertos (94,2 %) en cuantizacion 4 bits sobre A10.
- Formacion tecnica interna: generar explicaciones redactadas sobre conceptos de ciberseguridad, aprovechando el componente de conocimiento estilo CyberStrike y la parte de redaccion original del conjunto de datos.
- Asistencia en analisis de vulnerabilidades: el modelo incorpora datos de CVE (1 % del conjunto) y puede apoyar la primera pasada de clasificacion o resumen de avisos de seguridad.
- Triage guiado con cadenas de razonamiento: las cadenas de razonamiento del 9 % de los datos permiten apoyar el paso a paso en la resolucion de incidencias de seguridad, siempre con verificacion humana.
- Integracion en flujos con herramientas de seguridad: el 2 % de trayectorias de tool calling permite probar el empaquetado de acciones a traves de function calling en asistentes internos de operaciones de seguridad.
- Reproduccion de resultados de investigacion: al publicar el adaptador separado y la evaluacion medica con fecha y hardware, sirve para reproducir la puntuacion de seguridad declarada en un entorno propio con A10 o equivalente.
- Pruebas de investigacion sobre adaptadores apilados: el caso muestra una cadena CPT + SFT sobre un base de 27B en 4 bits, util para estudiar el efecto de la fusion secuencial de adaptadores.

## Benchmarks y rendimiento

Evaluacion declarada el 28 de diciembre de 2026 en NVIDIA A10, base en 4 bits NF4 con LoRA combinada CPT/SFT (suma de deltas, r48), puntuacion MCQ por log-probabilidad de prefill sobre 642 preguntas (SecQA 242 + SecEval 200 + CyberMetric 200, item filtrado por fuga conocida):

| Conjunto | Resultado |
|---|---|
| SecQA | 241/242 |
| SecEval | 186/200 |
| CyberMetric | 178/200 |
| Total | 605/642 (94,2 %) |

Referencias que el propio autor cita en calibrado BF16 de prefill (calibrados distintos, no comparables directamente): modelo base 594/642 y solo CPT 596/642. No se ha publicado la ejecucion de aceptacion en BF16 del adaptador SFT.

## Requisitos de hardware

- Inferencia del modelo base de 27B en 4 bits NF4 con adaptadores: medida por el autor en una NVIDIA A10, que es una GPU de 24 GB de VRAM.
- En BF16, un modelo de 27B mas adaptadores requiere aproximadamente 54 GB de VRAM solo para pesos, fuera del alcance de GPUs de consumo; en 4 bits, el peso se reduce al entorno de 13-14 GB, mas el overhead de contexto, lo que puede caber en GPUs consumer de 24 GB (RTX 4090, RTX 3090) con margen limitado.
- GPUs recomendadas segun el autor o deducidas de los datos: A10 (validada); para cuantizacion de 8 bits o BF16 serian necesarias GPUs de mayor memoria, como A100 o H100, aunque este dato no esta documentado en la informacion disponible.
- Despliegue: PEFT (libreria declarada en el repositorio); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible, la model card no reporta mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuse 1.0 | Adaptador LoRA SFT sobre base 27B (seguridad) | Adaptador r32; base 27B | No disponible | Apache 2.0 | Repo Hugging Face; descargas 0 |
| RadixArk/DaisyRose-27B | Modelo base (Qwen3.8-27B segun autor) | 27B (denominacion del autor) | No disponible | No disponible | Repositorio del modelo base |
| Kuse CPT adapter (XiangKu) | Adaptador CPT intermedio | No disponible | No disponible | No disponible | ModelScope |

No se dispone de otros modelos comparables de ciberseguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento de identidad no surtio efecto: en 11 sondas de identidad en chino e ingles con distintos system prompts, el modelo responde como Qwen/Alibaba y ninguna menciona Kuse (0/11). El autor indica que se corregira en una ronda posterior.
- No es un modelo completo: es un adaptador; requiere el modelo base y el adaptador CPT previo, con fusion secuencial obligatoria. No deben apilarse CPT y SFT por separado sobre el base en BF16.
- La puntuacion de 94,2 % se midio en 4 bits NF4 sobre A10 y prefill MCQ; no hay aceptacion en BF16 ni evaluacion de generacion abierta, por lo que puede no trasladarse a otros calibrados.
- Licencia Apache 2.0 del adaptador: el uso comercial depende tambien de la licencia del modelo base y del adaptador CPT, cuyas condiciones no constan en la informacion disponible.
- Solo chino e ingles; el contexto maximo no se documenta.
- Dataset unicamente de seguridad y practica, sin CTF; el rendimiento fuera de dominio de seguridad no se ha medido.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los resultados de seguridad deben tratarse con cautela, especialmente en decisiones operativas reales.
- Repositorio sin descargas ni likes al momento del alta; la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/XiangKu/Kuse-1.0
- Adaptador CPT en ModelScope: https://modelscope.cn/models/XiangKu/kuse-cpt-adapter
- Modelo base: RadixArk/DaisyRose-27B (sin URL explicita en la informacion disponible; accesible desde Hugging Face buscando el identificador del repositorio)
- Paper, blog, demo o repositorios adicionales: no disponibles en la informacion proporcionada.
