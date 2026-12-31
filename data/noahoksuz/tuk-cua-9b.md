# noahoksuz/tuk-cua-9B

## Resumen

tuk-cua-9B es un adaptador LoRA de tipo computer-use agent (agente que controla un escritorio mediante ratón y teclado) desarrollado por noahoksuz sobre el modelo base Hcompany/Holo-3.1-9B. Su proposito es resolver tareas de automatizacion de interfaz grafica en un escritorio Ubuntu (Chrome, LibreOffice, GIMP, VS Code, Thunderbird, entre otras aplicaciones) recibiendo unicamente capturas de pantalla y emitiendo acciones de raton y teclado, sin terminal, sin arbol de accesibilidad y sin APIs.

El modelo se evalua en OSWorld-Verified (360 tareas, GUI-only, 50 pasos), donde obtiene 59,91 ± 1,00 puntos de media en tres ejecuciones, con un 57,2 % en tareas factibles y un 94,9 % de rechazo correcto en tareas infactibles. Es relevante porque demuestra que un adaptador de 9B, entrenado con QLoRA (NF4) sobre un modelo base de vision-lenguaje, puede alcanzar rendimiento competitivo en automatizacion de escritorio sin usar datos de OSWorld durante el entrenamiento.

El adaptador se distribuye como LoRA sobre el base en BF16 y se sirve con vLLM; el repositorio ocupa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Hcompany/Holo-3.1-9B; el base es un modelo vision-lenguaje (image-text-to-text) |
| Parametros totales | 9B (modelo base); el adaptador LoRA no se detalla en parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de servicio con `--max-model-len 65536`) |
| Tipos de cuantizacion | QLoRA NF4 durante el entrenamiento; inferencia sobre base BF16; no se enumeran cuantizaciones de despliegue |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Hcompany/Holo-3.1-9B |
| Libreria | peft |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r = 64, alfa = 128) aplicado sobre el modelo base Hcompany/Holo-3.1-9B, que es un modelo de vision-lenguaje. Los modulos adaptados del modelo de lenguaje son `q/k/v/o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj` y `gate/up/down_proj`; la torre de vision permanece congelada. El entrenamiento se realizo con QLoRA en NF4 (el base se cargo en 4 bits), mientras que en inferencia el adaptador se aplica sobre el base BF16 estandar.

Los hiperparametros reportados son: tasa de aprendizaje 5e-5 con decaimiento coseno, 1,5 epocas, y un peso de 0,4 para los tokens de razonamiento. El conjunto de datos es una mezcla de 13.000 muestras compuesta por pasos del profesor Holo4-27B, pasos verificados del estudiante, replay de grounding y tareas infactibles o gemelas. No se utilizo ningun dato de OSWorld (ni tareas, ni estados, ni trayectorias) durante el entrenamiento. La receta es identica a la de tuk-cua-4B (mismos datos, mismos hiperparametros); el unico cambio es la carga del base en 4 bits forzada por memoria.

## Capacidades

- Control de escritorio GUI-only: recibe capturas de pantalla y emite acciones de raton y teclado (clic, escritura, desplazamiento, arrastre) sobre un escritorio Ubuntu.
- Automatizacion de aplicaciones: Chrome, LibreOffice, GIMP, VS Code, Thunderbird y el resto del escritorio Ubuntu.
- Razonamiento multi-paso: bucle de agente con las ultimas 3 capturas de pantalla, coordenadas enteras en una rejilla [0, 1000] y herramienta `answer` para finalizar.
- Deteccion de tareas infactibles: 94,9 % de rechazo correcto en 26 tareas infactibles de OSWorld-Verified.
- Soporte de function calling / tool calling: integrado en el bucle de agente de Holo (parser `qwen3_coder` y parser de razonamiento `qwen3` en vLLM).
- Capacidad de vision: entrada de imagen (hasta 5 imagenes por prompt, 1920x1080) mediante el pipeline image-text-to-text.
- Capacidades multilingues: limitado a ingles (idioma declarado: en).
- Modo de razonamiento: el entrenamiento pondera los tokens de razonamiento (peso 0,4) y el despliegue usa el parser de razonamiento `qwen3`.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio: el agente puede ejecutar flujos como rellenar formularios, renombrar archivos o mover ventanas en un escritorio Ubuntu usando solo capturas de pantalla, lo que permite automatizar aplicaciones sin API ni acceso al arbol de accesibilidad.
- Pruebas de regresion de interfaz grafica: al operar sobre pixeles, el modelo puede actuar como un usuario sintetico en pipelines de QA que verifican que una aplicacion de escritorio sigue siendo usable tras un cambio, sin necesidad de escribir scripts especificos por aplicacion.
- Asistencia en ofimatica dentro de LibreOffice: con su contexto de 65.536 tokens y la capacidad de encadenar acciones, puede abrir documentos, editar celdas o aplicar formato en hojas de calculo y procesadores de texto siguiendo instrucciones en lenguaje natural.
- Automatizacion de correo en Thunderbird: el modelo puede leer la bandeja, redactar respuestas y organizar mensajes mediante clics y teclado, adecuado para tareas de triaje repetitivas en entornos controlados.
- Edicion de imagenes en GIMP: puede ejecutar secuencias de menus y atajos para operaciones basicas de edicion (recortar, exportar, aplicar filtros) cuando no existe una API programatica disponible.
- Navegacion web automatizada en Chrome: al no depender de selectores DOM, puede completar flujos en sitios con interfaces cambiantes o con componentes renderizados en canvas, siempre dentro de una maquina virtual aislada.
- Agente de investigacion con rechazo de tareas imposibles: su 94,9 % de recall en tareas infactibles lo hace util en pipelines donde es preferible que el agente declare que no puede completar una tarea antes que ejecutar acciones erroneas sobre el escritorio.

## Benchmarks y rendimiento

OSWorld-Verified bajo protocolo P (360 tareas, GUI-only, 50 pasos), media ± desviacion estandar sobre 3 ejecuciones:

| Modelo | Puntuacion | Ejecuciones | Factibles | Infactibles |
|---|---|---|---|---|
| Holo-3.1-4B (base del 4B) | 50,10 ± 1,18 | 49,97 / 51,34 / 49,00 | 51,2 | 35,9 |
| tuk-cua-4B (merged, mix 6,5k) | 59,05 ± 1,25 | 59,39 / 60,09 / 57,67 | 57,2 | 83,3 |
| tuk-cua-9B | 59,91 ± 1,00 | 58,75 / 60,49 / 60,48 | 57,2 | 94,9 |
| Holo4-27B (profesor, 1 ejecucion) | 73,58 | no disponible | 71,8 | 96,2 |

La comparacion pareada por tarea frente a tuk-cua-4B da +0,85 puntos con IC del 95 % [-2,00, +3,65] y test de signos p = 0,93, por lo que la diferencia no es estadisticamente significativa. Frente a la version 4B M1 con datos completos (57,14), la diferencia es +2,76 puntos con IC [-0,40, +5,91] y p = 0,08. Las ejecuciones no han sido verificadas por los mantenedores de OSWorld.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base es de 9B parametros y se sirve en BF16 con el adaptador LoRA, por lo que se requiere memoria suficiente para el base en BF16 mas el adaptador (0,3 GB).
- GPU recomendadas: no se enumeran modelos concretos. La model card menciona problemas de compatibilidad con drivers NVIDIA R580-R590 y GPUs Blackwell/Hopper al usar vLLM >= 0.35 (error `cudaErrorUnsupportedPtxVersion` en FlashAttention-2).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules tuk-cua-9B=<ruta>`, `--max-model-len 65536`, `--enable-prefix-caching`, `--chat-template-content-format openai`, `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3` y limite multimodal de 5 imagenes a 1920x1080. Alternativas sugeridas ante el error de PTX: `--mm-encoder-attn-backend TORCH_SDPA --attention-backend FLASHINFER` (o `TRITON_ATTN`), fijar `vllm==0.34.0` (cu130) o actualizar el driver a >= 595.45.04.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OSWorld-Verified (GUI-only) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuk-cua-9B | 9B (base) + LoRA | 65.536 | 59,91 ± 1,00 | Apache 2.0 | Adaptador LoRA en Hugging Face |
| tuk-cua-4B | 4B (base) | no disponible | 59,05 ± 1,25 | Apache 2.0 | BF16 fusionado + `adapter/` en Hugging Face |
| Holo-3.1-4B | 4B | no disponible | 50,10 ± 1,18 | no disponible | Modelo base en Hugging Face |
| Holo4-27B (profesor) | 27B | no disponible | 73,58 (1 ejecucion) | no disponible | no disponible |

## Limitaciones y advertencias

- La mejora de tuk-cua-9B sobre tuk-cua-4B no es estadisticamente significativa (+0,85 pp, p = 0,93); en tareas factibles ambos empatan en 57,2 %.
- El modelo base sin ajustar casi nunca declaraba tareas infactibles (3 % de recall en evaluaciones internas) y generaba llamadas a herramientas mal formadas en el 3 % de los pasos; el adaptador corrige parte de esto, pero el riesgo de acciones erroneas persiste.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la seleccion de coordenadas; las acciones se ejecutan sobre un escritorio real.
- Debe ejecutarse en una maquina virtual aislada (sandbox), ya que un agente computer-use actua sobre un escritorio real y podria afectar a datos o sistemas.
- Soporte de idioma limitado al ingles.
- Las puntuaciones no han sido verificadas por los mantenedores de OSWorld y los comparadores del grafico no se reejecutaron en el mismo harness.
- El adaptador requiere cargar el modelo base Hcompany/Holo-3.1-9B en BF16; no se distribuye un checkpoint fusionado para el 9B.
- No se han publicado datos de sesgos, latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noahoksuz/tuk-cua-9B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-9B
- Hermano 4B: https://huggingface.co/noahoksuz/tuk-cua-4B
- Codigo: https://github.com/NoahOksuz/tuk-cua
- Configuracion de entrenamiento 9B: https://github.com/NoahOksuz/tuk-cua/blob/main/configs/m1_9b.sh
- Bucle de agente y prompts: https://github.com/NoahOksuz/tuk-cua/tree/main/eval/osworld/holo
- Paper: *Totally Useable Komputer (tuk-cua)*, arXiv ID pendiente (no disponible)
