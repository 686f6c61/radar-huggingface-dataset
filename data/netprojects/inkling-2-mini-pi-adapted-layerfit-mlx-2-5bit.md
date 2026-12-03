# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit

## Resumen
Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo Inkling 2 Mini de Thinking Machines, adaptado por Harness Hub mediante aprendizaje por refuerzo (AsyncGRPO de TRL) para operar como agente de programacion con el harness pi. El modelo resultante esta pensado para ejecutarse en Apple Silicon, con los pesos del adaptador ya fusionados y el codificador de vision y el borrador de decodificacion especulativa DSpark incluidos en el repositorio.

El modelo base Inkling 2 Mini es un transformer de tipo mezcla de expertos (MoE) de aproximadamente 26.400 millones de parametros totales, con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). El adaptador pi lo especializa para tareas de agente de codigo, con mejoras reportadas de hasta 12,7 puntos en Terminal-Bench 2.1 y una reduccion del 38-40% en tokens de salida frente al modelo base.

La relevancia de esta build concreta es que reduce el peso a 10,8 GB (mas 0,64 GB del borrador especulativo), lo que permite ejecutarla en Macs con 24 GB de memoria unificada manteniendo un 97,4% de coincidencia en el siguiente token respecto a la build de referencia de 4/8 bits, con una divergencia KL de 0,0200. Es una opcion practica para desarrolladores que quieran probar un agente de codigo local en hardware de consumo Apple sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador de vision; formato MLX |
| Parametros totales | 26.388.641.280 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit mixta a 2,5 bits (promedio); build de 2,5 bits con precision mixta por tensor |
| Idiomas soportados | no disponible (la evaluacion de cercania incluye textos en ingles, griego y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas borrador especulativo mtp.safetensors |
| Tamano del repositorio | 11,4 GB (10,8 GB pesos + 0,64 GB borrador) |
| Libreria | mlx (MLX-VLM) |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted (revision 14b5b5a) |

## Arquitectura y entrenamiento
El modelo subyacente Inkling 2 Mini es un transformer de mezcla de expertos con codificador de vision, disenado para tareas multimodales de imagen y texto. Sobre el se aplico un adaptador LoRA entrenado por Harness Hub con aprendizaje por refuerzo (AsyncGRPO de TRL) para conducir el agente de codigo pi con esfuerzo de razonamiento alto. El adaptador no fue entrenado para el modo sin razonamiento (none).

Esta build concreta fusiona el adaptador en los pesos y convierte el resultado a MLX. Cada tensor es identico byte a byte a la build LayerFit de 2,5 bits original, salvo las 96 proyecciones de atencion que el adaptador modifica, que se recuantizaron desde los pesos bf16 fusionados exactamente con los mismos bits que LayerFit eligio. LayerFit es una tecnica de cuantizacion que mide cada parte de cada capa por separado y busca la receta que minimiza la divergencia respecto al original a un tamano fijo. Se incluye ademas el borrador de decodificacion especulativa DSpark (mtp.safetensors) para acelerar la generacion.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), con esfuerzo de razonamiento alto por defecto.
- Procesamiento de imagen y texto (image-text-to-text): el codificador de vision esta incluido en los pesos.
- Agente de codigo: entrenado especificamente para el harness pi, con soporte de llamadas a herramientas (tool calling) y razonamiento multi-paso.
- Servidor compatible con la API OpenAI chat-completions, con devolucion separada del razonamiento y de las tool_calls.
- Decodificacion especulativa mediante el borrador DSpark incluido.
- Capacidades multilingues parciales (textos de evaluacion en ingles, griego y aleman), sin lista oficial de idiomas.
- Integracion con LM Studio y MLX-VLM.

## Casos de uso
- Agente de codigo local en Mac: ejecutar el servidor MLX-VLM y apuntar el harness pi al endpoint OpenAI chat-completions, aprovechando el entrenamiento especifico del adaptador para resolver tareas de terminal y repositorio con menos tokens y menos llamadas a herramientas.
- Automatizacion de tareas de terminal: usar el modelo como agente que interpreta sesiones de shell y ejecuta comandos multi-paso, adecuado por su entrenamiento en Terminal-Bench y su soporte de tool calling.
- Resolucion de issues en repositorios: integrar el modelo en un flujo que lea codigo, proponga parches y ejecute pruebas, gracias a su capacidad de razonamiento multi-paso y contexto de codigo.
- Prototipado offline en Apple Silicon: desplegar en Macs de 24 GB con MLX-VLM para experimentar con un agente de codigo sin conexion ni costes de API, gracias al tamano de 10,8 GB.
- Asistente multimodal de desarrollo: combinar capturas de pantalla o diagramas con texto para tareas de explicacion de codigo o depuracion, aprovechando el codificador de vision incluido.
- Evaluacion de cuantizaciones: usar esta build como referencia practica para comparar fidelidad (97,4% de coincidencia de siguiente token) frente a las builds de 4, 3 y 2 bits del mismo adaptador en un mismo Mac.
- Servicio local compatible con OpenAI: exponer el modelo via mlx_vlm.server para que herramientas que hablan la API chat-completions lo consuman sin cambios de codigo.

## Benchmarks y rendimiento
Resultados reportados por Harness Hub para el adaptador pi sobre el modelo base bf16 servido con vLLM (pi 1.7.0, razonamiento alto, comparacion emparejada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de la cuantizacion (medida sobre 12 textos de codigo, sesiones de shell, tool calls y prosa en ingles, griego y aleman, 256 tokens cada uno, teacher-forced, KL sobre los 64 tokens mas probables de la referencia):

| Comparacion | Mismo siguiente token | KL |
|---|---|---|
| Esta build vs build pi-adapted 4/8 bits | 97,4% | 0,0200 |
| Build LayerFit 2,5 bits vs build stock 4/8 bits | 97,2% | 0,0211 |

## Requisitos de hardware
- Memoria unificada estimada: 10,8 GB de pesos mas 0,64 GB de borrador (unos 11,4 GB en total); requiere un Mac con 24 GB o mas para margen de contexto y cache.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs de consumo con 24 GB de memoria unificada; las builds de 4 y 3 bits requieren 32 GB, y la de 4/8 bits, 64 GB.
- Despliegue: MLX-VLM (desde main), servidor compatible con OpenAI via mlx_vlm.server, integracion con LM Studio y con el parser de tool calls de inkling2-mlx.
- Decodificacion especulativa: se activa con el borrador DSpark mediante la opcion --draft-model.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
Comparativa entre las builds del mismo adaptador pi-adapted (unica familia con datos disponibles):

| Build | Tamano | Mac recomendado | Mismo siguiente token | KL vs 4/8 bits |
|---|---|---|---|---|
| MLX-4-8bit | 19,5 GB + 0,64 GB | 64 GB y mas | referencia (fusion exacta) | – |
| LayerFit-MLX-4bit | 16,5 GB + 0,64 GB | 32 GB y mas | 99,2% | 0,0013 |
| LayerFit-MLX-3bit | 14,1 GB + 0,64 GB | 32 GB | 98,5% | 0,0055 |
| LayerFit-MLX-2.5bit (esta build) | 10,8 GB + 0,64 GB | 24 GB | 97,4% | 0,0200 |
| LayerFit-MLX-2bit | 9,5 GB + 0,64 GB | 24 GB | 97,0% | 0,0298 |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador fue entrenado y evaluado con esfuerzo de razonamiento alto; no fue entrenado para el modo none, por lo que usarlo sin razonamiento puede degradar el comportamiento.
- El adaptador se entreno con la API openai-completions, no con la Responses API; usar la API incorrecta puede romper el formato de tool calls.
- La cuantizacion a 2,5 bits introduce divergencia respecto a la referencia (97,4% de coincidencia de siguiente token, KL 0,0200); para maxima fidelidad conviene la build de 4/8 bits.
- Los intervalos de confianza de los benchmarks son amplios segun el propio autor; las ganancias de eficiencia son la parte mas consistente, no necesariamente las de acierto.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no hay lista oficial; la evaluacion solo cubre ingles, griego y aleman.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Thinking Machines.
- Depende de MLX y Apple Silicon; no es portable a CUDA sin reconversion.
- El repositorio tiene pocas descargas (94) y ningun like, por lo que la validacion comunitaria es escasa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Adaptador base: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit 2,5 bits sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build pi-adapted 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build pi-adapted LayerFit 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build pi-adapted LayerFit 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build pi-adapted LayerFit 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Repositorio del harness pi: https://github.com/earendil-works/pi
- Parser de tool calls inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
