# tetu-AI/Tetu-Code-3

## Resumen

Tetu-Code-3 es un modelo de lenguaje decoder-only de 1.154.480.427 parámetros totales (475 millones de computo activo por token) desarrollado por tetu-AI como proyecto independiente. Es la tercera iteracion de la familia Tetu Code y esta entrenado desde cero, sin pesos de ningun modelo preentrenado externo, sobre una arquitectura propia denominada Engram combinada con atencion deslizante y global. Su objetivo es actuar como un agente de codificacion ligero, capaz de razonar antes de invocar herramientas de escritura y edicion de ficheros.

El modelo se centra en Python como lenguaje principal (con soporte de HTML, CSS y JavaScript) y acepta instrucciones en frances e ingles. Incorpora un contexto de 65.536 tokens y un vocabulario de 32.768 tokens. La version 3 anade una interfaz web local autoalojada, una memoria externa de APIs Python por clave exacta y un arbitro opcional en Python que verifica candidatos generados.

Su relevancia actual reside en que demuestra que un modelo de poco mas de mil millones de parametros, entrenado desde cero y con tecnicas de edicion de pesos sin gradientes, puede alcanzar un 19,5 % en HumanEval+ y un 33,3 % en MBPP+ en decodificacion greedy, cifras modestas pero notables para su escala, y llegar al 26,2 % y 45,0 % respectivamente cuando se activa el arbitro Python. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only, arquitectura propia (Engram + atencion deslizante/global) |
| Parametros totales | 1.154.480.427 |
| Parametros activos | 475M de computo activo por token (no es MoE; el autor lo denomina "active compute") |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor menciona ejecucion en CPU sin detallar cuantizaciones) |
| Idiomas soportados | Ingles, frances y codigo (Python prioritario, mas HTML, CSS, JavaScript) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16; cabeza de duda en fp32) y fichero auxiliar `cles-exact2.pt` de 38 MB |

## Arquitectura y entrenamiento

Tetu-Code-3 emplea una arquitectura decoder-only propia que el autor denomina Engram, combinando mecanismos de atencion deslizante y global. No se trata de un transformer estandar ni de un modelo MoE: el dato de "475M de computo activo por token" refleja el coste computacional efectivo de la arquitectura, no un enrutamiento de expertos. El vocabulario es de 32.768 tokens y los pesos se publican en bfloat16, con la cabeza de duda en fp32.

El entrenamiento se realizo desde cero sobre ejercicios verificados de programacion en Python y conversaciones de agente. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset. Destacan tres innovaciones tecnicas: (1) una edicion de pesos sin gradientes sobre `blocks.27.mlp.w2` (73.728 pesos) que eleva la tasa de razonamiento previo a las llamadas a herramientas `write`/`edit` del 33 % al 96 %, usando etiquetas think; (2) una memoria externa de APIs (`cles-exact2.pt`, 38 MB) inyectada tras la capa 9 que mapea 5.096 nombres de API Python (scipy, sympy, torch, etc.) a deltas, sin modificar los pesos base; y (3) un arbitro Python opcional que genera cuatro candidatos en un solo lote y conserva el verificado por ejecucion.

## Capacidades

- Generacion de codigo en Python como lenguaje principal, con soporte de HTML, CSS y JavaScript.
- Razonamiento previo a la accion: emite etiquetas think antes de las llamadas a herramientas `write`/`edit` en el 96 % de los casos.
- Uso de herramientas (tool use) orientado a agentes de codificacion, con integracion documentada para OpenCode mediante servidor compatible con la API de OpenAI.
- Memoria externa de APIs Python por clave exacta: 79 % de importaciones correctas en prompts de forma libre, sin regresion en EvalPlus.
- Arbitro Python opcional: muestreo multiple con verificacion por ejecucion, que eleva HumanEval+ a 26,2 % y MBPP+ a 45,0 %.
- Interfaz web local autoalojada con editor, runtime Python/JS en navegador (Pyodide/Web Worker) y vista previa HTML en vivo.
- Capacidades multilingues limitadas a instrucciones en frances e ingles; el codigo se genera principalmente en Python.
- No se documentan capacidades de vision, audio ni modo thinking general fuera del contexto de llamadas a herramientas.

## Casos de uso

- Agente de codificacion local en estacion de trabajo: el modelo se ejecuta con `python run_web.py` y ofrece un IDE en el navegador en `http://127.0.0.1:8090`, adecuado para prototipado rapido sin dependencia de la nube gracias a sus 6 GB de VRAM recomendados y su contexto de 65.536 tokens.
- Generacion de funciones Python con verificacion por ejecucion: activando `--arbitre 4`, el modelo muestrea cuatro candidatos y conserva el que pasa los ejemplos de entrada/salida incluidos en el prompt, lo que resulta util en pipelines de generacion de tests o utilidades con especificacion concreta.
- Integracion en OpenCode como backend compatible con la API de OpenAI: el comando `python -m tetu_code.serve --model . --port 8070 --memo cles-exact2.pt --arbitre 4` permite usar el modelo como asistente dentro de un flujo de agente existente.
- Ensenanza y experimentacion con arquitecturas propias: al estar entrenado desde cero y publicar pesos en safetensors, sirve para estudiar tecnicas de edicion de pesos sin gradientes y memorias externas inyectadas por capa.
- Generacion de importaciones y esqueletos de API Python: la memoria `cles-exact2.pt` cubre 5.096 nombres de scipy, sympy, torch y otros, lo que facilita tareas de autocompletado de imports en prompts libres con un 79 % de acierto.
- Desarrollo frontend ligero: el soporte de HTML, CSS y JavaScript junto con la vista previa en vivo del Web UI permite iterar sobre fragmentos de interfaz sin salir del entorno local.
- Automatizacion de tareas de refactorizacion acotadas: las llamadas a herramientas `write`/`edit` con razonamiento previo (96 %) encajan en flujos de agente que editan ficheros de un proyecto pequeno.

## Benchmarks y rendimiento

Resultados declarados por el autor (EvalPlus 0.3.1, prompt de chat, decodificacion greedy salvo indicacion):

| Modelo | Computo activo | HumanEval+ | MBPP+ | Total (/542) |
|---|---|---|---|---|
| Tetu Code 1 | 193M | 18,3 % | 27,5 % | no disponible |
| Tetu Code 2 | 475M | 15,9 % | 30,7 % | 140 |
| Tetu Code 3 (greedy, sin arbitro) | 475M | 19,5 % (32/164) | 33,3 % (126/378) | 158 |
| Tetu Code 3 (con arbitro Python) | 475M | 26,2 % (43/164) | 45,0 % (170/378) | 213 |

Metricas adicionales declaradas por el autor:

| Metrica | Valor |
|---|---|
| Razonamiento previo a `write`/`edit` | 96 % |
| Importaciones de API Python en forma libre (con `cles-exact2.pt`) | 79 % |
| Benchmark de seguimiento multi-turno de agente | 10/40 |
| Velocidad en RTX 5070 (CUDA graphs) | ~132-145 tokens/s greedy |

Los resultados del model-index (HumanEval+ 19,5 %, MBPP+ 33,3 %) figuran como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada: 6 GB o mas recomendados por el autor para ejecucion en GPU; el modelo pesa 2,3 GB en safetensors bfloat16, por lo que la VRAM adicional cubre el contexto y el runtime.
- GPU recomendadas: el autor cita una RTX 5070 con CUDA graphs alcanzando ~132-145 tokens/s en greedy; cualquier GPU consumer con 6 GB o mas de VRAM deberia ser suficiente.
- Cabe en GPU consumer: si, segun el requisito de 6 GB de VRAM indicado en la model card.
- Fallback en CPU: soportado mediante `--cpu` en `run_web.py`.
- Opciones de despliegue: servidor propio `tetu_code.serve` compatible con la API de OpenAI (pensado para OpenCode), `run_web.py` para la interfaz web local y `chat.py` para chat en terminal. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~132-145 tokens/s en decodificacion greedy sobre RTX 5070; el arbitro anade latencia proporcional al tamano del lote (cuatro candidatos en un solo lote).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetu-Code-3 | 1,15B totales (475M computo activo) | 65.536 | 19,5 % greedy / 26,2 % con arbitro | Apache 2.0 | Hugging Face |
| Tetu-Code-2 | 1,15B totales (475M computo activo) | 65.536 | 15,9 % | Apache 2.0 | Hugging Face |
| Tetu-Code-1 | 193M computo activo | no disponible | 18,3 % | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos externos de tamano comparable (por ejemplo, variantes pequenas de familias conocidas) que permitan una comparacion directa y verificable; por tanto, la comparativa se limita a la propia familia Tetu Code.

## Limitaciones y advertencias

- Modelo pequeno: el propio autor reconoce dificultades con seguimientos multi-turno complejos y razonamiento arquitectonico novedoso (10/40 en su benchmark de seguimiento).
- Riesgo de alucinacion: con un 19,5 % en HumanEval+ en greedy, la mayoria de las generaciones de codigo no pasan los tests; no debe usarse sin verificacion en produccion.
- El arbitro Python solo se activa cuando el prompt incluye ejemplos concretos de entrada/salida y anade latencia proporcional al tamano del lote.
- Idiomas: instrucciones limitadas a frances e ingles; no se declara soporte de castellano ni de otros idiomas.
- Sin garantias de sandboxing para herramientas externas: la interfaz web ejecuta Python/JS en workers del navegador (Pyodide/Web Worker) y se enlaza solo a 127.0.0.1 por defecto, pero no se ofrece aislamiento reforzado.
- Resultados de benchmarks marcados como no verificados por el autor (`verified: false`).
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los componentes auxiliares (`cles-exact2.pt`, runtime web) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetu-AI/Tetu-Code-3
- Tetu-Code-2: https://huggingface.co/tetu-AI/Tetu-Code-2
- OpenCode: https://opencode.ai
- EvalPlus (framework de evaluacion citado): https://github.com/evalplus/evalplus
