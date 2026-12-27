# noahoksuz/tuk-cua-4B

## Resumen
tuk-cua-4B es un adaptador LoRA sobre el modelo base Hcompany/Holo-3.1-4B, desarrollado por el usuario noahoksuz, orientado a la automatización de interfaces gráficas (computer-use / GUI agent). El modelo recibe capturas de pantalla y una instrucción en lenguaje natural y emite llamadas a herramientas que controlan ratón y teclado sobre un escritorio Ubuntu: Chrome, LibreOffice, GIMP, VS Code, Thunderbird, etc. No utiliza terminal, árbol de accesibilidad ni APIs, sino únicamente píxeles como entrada y eventos de ratón y teclado como salida.

Con 4B parámetros totales y una ventana de contexto de 65.536 tokens declarada en la configuración de despliegue, el adaptador está pensado para ejecutarse en una máquina propia con vLLM. Su relevancia radica en que, según la model card, alcanza 57,1 de éxito en OSWorld-Verified en modo solo-GUI con 50 pasos, lo que supone 7,0 puntos por encima del modelo base (50,1) y se presenta como el mejor resultado conocido en esa categoría para modelos de 5B parámetros o menos. Además, el autor publica la receta completa de generación de tareas, entrenamiento y evaluación, y afirma que no se emplearon datos de OSWorld durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo multimodal transformer vision-language Hcompany/Holo-3.1-4B; el adaptador no es una arquitectura propia |
| Parametros totales | 4B (modelo base); tamano del adaptador: no disponible (repositorio de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado con `--max-model-len 65536` en el ejemplo de despliegue) |
| Tipos de cuantizacion | no disponible en la model card (depende del modelo base y del servidor de inferencia) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA: `adapter_model.safetensors`, `adapter_config.json`), con chat template y configuración de procesador |

## Arquitectura y entrenamiento
tuk-cua-4B no es un modelo entrenado desde cero, sino un adaptador LoRA de rango máximo 64 añadido sobre Hcompany/Holo-3.1-4B, un modelo multimodal de tipo vision-language con pipeline `image-text-to-text`. El adaptador se sirve con vLLM mediante `--enable-lora` y utiliza el mismo formato de tool calling de Holo que el modelo base, con parser `qwen3_coder` para llamadas a herramientas y `qwen3` para el modo de razonamiento. El bucle de agente espera una observación (captura de pantalla) por paso, conserva únicamente las últimas tres capturas en el historial y sustituye las anteriores por marcadores de texto; emplea `tool_choice="required"`, temperatura 0,8, top_p 0,95, top_k 20 y pensamiento habilitado.

Las herramientas GUI (`click_desktop`, `write_desktop`, `scroll_desktop`, `hotkey_desktop`, `drag_to_desktop`, `zoom_desktop`, `update_plan` y una herramienta `answer` que cierra el episodio) trabajan con coordenadas enteras en una rejilla [0, 1000] sobre la captura, convertidas a píxeles mediante `int(x / 1000 * width)`. Una respuesta que contiene la marca `[TASK=INFEASIBLE]` declara la tarea imposible. Según la model card, el entrenamiento no utilizó ninguna tarea, estado ni trayectoria de OSWorld, y el autor publica en el repositorio de código el generador de tareas, el pipeline de datos, el entrenamiento, el arnés de evaluación y el scorer. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Automatización de escritorio GUI: ejecuta clics, escritura, desplazamiento, arrastres y atajos de teclado sobre aplicaciones de Ubuntu (Chrome, LibreOffice, GIMP, VS Code, Thunderbird y otras).
- Entrada multimodal: recibe capturas de pantalla más una instrucción textual y genera llamadas a herramientas estructuradas.
- Llamada a funciones obligatoria (`tool_choice="required"`) con esquemas de herramientas Holo.
- Planificación multi-paso: mantiene un plan mediante la herramienta `update_plan` a lo largo de episodios de hasta 50 pasos en la configuración evaluada.
- Detección de tareas imposibles: puede rechazar explícitamente una tarea mediante la marca `[TASK=INFEASIBLE]`; según la model card, el 90 % de las tareas imposibles se rechazan correctamente (36 % en el modelo base).
- Robustez en formato de salida: la model card declara un 0,09 % de llamadas a herramientas malformadas frente al 3,44 % de pasos en el modelo base sobre tareas reservadas.
- Modo de razonamiento activable mediante `enable_thinking` en la plantilla de chat.
- Zoom sobre regiones de la pantalla mediante la herramienta `zoom_desktop`.
- Idiomas: únicamente inglés en las instrucciones y observaciones textuales.
- No dispone de acceso a terminal, árbol de accesibilidad ni APIs del sistema.

## Casos de uso
- Pruebas de regresión de interfaces web: el agente puede abrir Chrome, navegar por flujos definidos y comprobar resultados visuales paso a paso, usando la rejilla de coordenadas normalizada para adaptarse a resoluciones de 1920x1080 sin recalibrar las herramientas.
- Automatización de ofimática: tareas como abrir un documento en LibreOffice, aplicar formato al título o exportar a PDF se resuelven con las herramientas `click_desktop`, `write_desktop` y `hotkey_desktop` dentro del bucle Holo.
- Asistencia en edición de imagen con GIMP: el modelo puede encadenar selecciones, zoom sobre regiones y acciones de menú; la herramienta `zoom_desktop` permite inspeccionar detalles antes de un clic.
- Gestión de correo en Thunderbird: lectura de bandejas, búsqueda y redacción de respuestas mediante secuencias de teclado y clic, con la ventana de 65.536 tokens para mantener el contexto de la tarea.
- Evaluación reproducible de agentes GUI: el repositorio incluye el arnés `eval/osworld/install.sh` y `eval/run_protocol_p.sh`, de modo que un investigador puede reproducir el protocolo P (360 tareas, solo GUI, 50 pasos) sobre su propia infraestructura.
- Orquestación de tareas con detección de imposibilidad: en entornos donde algunas solicitudes no son ejecutables, la capacidad de emitir `[TASK=INFEASIBLE]` evita bucles de clics hasta agotar el límite de pasos.
- Despliegue en máquina local para desarrollo: al ser un adaptador LoRA de 0,2 GB sobre un modelo de 4B, puede servirse en vLLM con una API compatible con OpenAI y conectarse a un bucle de agente propio usando `model="tuk-cua-4B"`.

## Benchmarks y rendimiento

| Benchmark | tuk-cua-4B | Holo-3.1-4B (base) | GUI-Owl-1.5-4B | Notas |
|---|---|---|---|---|
| OSWorld-Verified (protocolo P, solo GUI, 50 pasos) | 57,1 | 50,1 | 48,2 | Media de 3 ejecuciones completas; no verificado todavía por los mantenedores |
| Rechazo correcto de tareas imposibles | 90 % | 36 % | no disponible | Según la model card |
| Llamadas a herramientas malformadas | 0,09 % de pasos | 3,44 % de pasos | no disponible | Sobre tareas reservadas del autor |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K. Las cifras de comparadores proceden de sus propios autores y no se reejecutaron en el arnés del autor del adaptador.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 4B, el requisito dominante es el del modelo base Holo-3.1-4B más el adaptador (0,2 GB) y el coste de las imágenes en contexto.
- GPU recomendadas: no disponible en la model card. El ejemplo de despliegue usa vLLM, lo que en la práctica requiere una GPU con capacidad suficiente para el modelo base en el tipo de precisión elegido.
- GPU de consumo: no se indica compatibilidad ni modelo concreto; el autor afirma que es «lo bastante pequeño para ejecutarlo uno mismo», sin especificar hardware.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64`, `--max-model-len 65536`, `--enable-prefix-caching`, `--chat-template-content-format openai`, `--enable-auto-tool-choice`, parser de herramientas `qwen3_coder` y parser de razonamiento `qwen3`, con límite multimodal `{"image": {"count": 5, "width": 1920, "height": 1080}, "video": 0}`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OSWorld-Verified (solo GUI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuk-cua-4B | 4B (LoRA sobre Holo-3.1-4B) | 65.536 tokens | 57,1 (protocolo P, 3 ejecuciones) | Apache 2.0 | Hugging Face (adaptador) |
| Holo-3.1-4B | 4B | no disponible | 50,1 | Apache 2.0 (según el adaptador) | Hugging Face, modelo base |
| GUI-Owl-1.5-4B | 4B | no disponible | 48,2 (reportado por sus autores) | no disponible | no disponible |
| tuk-cua-9B | 9B (variante hermana) | no disponible | no disponible | no disponible | Hugging Face (enlace en la model card) |

## Limitaciones y advertencias
- Sesgo de sobrecautela: la model card advierte explícitamente de que el modelo es en ocasiones demasiado prudente al declarar tareas imposibles; más de la mitad de su ganancia frente al base proviene de esa capacidad de rechazo.
- Riesgo de acciones destructivas: un agente de computer-use actúa sobre un escritorio real; el autor recomienda ejecutarlo en una máquina virtual aislada y no concederle acceso a nada que no se pueda perder.
- Alucinación de coordenadas y acciones: no se aportan métricas específicas de errores de localización más allá del 0,09 % de llamadas malformadas.
- Idioma: solo inglés; las instrucciones y textos en otros idiomas no están cubiertos.
- Dependencia del modelo base: el adaptador no es autónomo; requiere Holo-3.1-4B y su formato de tool calling y bucle de agente concretos.
- Resultados no verificados: las cifras de OSWorld-Verified no han sido verificadas por los mantenedores del benchmark y las de los comparadores no se reejecutaron en el mismo arnés.
- Licencia: Apache 2.0 en el adaptador; no se detallan en la información disponible restricciones adicionales del modelo base.
- Uso en producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 27 de diciembre de 2026; se trata de un artefacto reciente sin validación comunitaria.
- La evaluación se realizó con un límite de 50 pasos y solo las tres últimas capturas en el historial; comportamientos fuera de ese protocolo no están documentados.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/noahoksuz/tuk-cua-4B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Variante de 9B: https://huggingface.co/noahoksuz/tuk-cua-9B
- Repositorio de código: https://github.com/NoahOksuz/tuk-cua
- Arnés de evaluación Holo: https://github.com/NoahOksuz/tuk-cua/tree/main/eval/osworld/holo
- Scripts de evaluación OSWorld: `eval/osworld/install.sh` y `eval/run_protocol_p.sh` en el repositorio anterior
