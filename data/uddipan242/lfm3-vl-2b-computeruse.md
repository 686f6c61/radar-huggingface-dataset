# Uddipan242/LFM3-VL-2B-ComputerUse

## Resumen

LFM3-VL-2B-ComputerUse es un ajuste fino (fine-tuning) del modelo vision-language LiquidAI/LFM3-VL-2B, publicado por el usuario Uddipan242 en Hugging Face, orientado a control de escritorio 100 % local mediante agentes GUI (computer-use). El modelo recibe una captura de pantalla y una instrucción en lenguaje natural, y devuelve una llamada a herramienta (tool call) nativa de LFM3 con la acción a ejecutar sobre el escritorio: clic, doble clic, arrastre, escritura de texto, atajos de teclado, scroll, espera, finalización o petición de confirmación al usuario.

El modelo base es de 1,92B parámetros (según la model card), lo que lo sitúa en la categoría on-device: pensado para ejecutarse en portátiles y estaciones de trabajo sin GPU de datacenter, con exportaciones GGUF Q4_K_M y Q8_0 más un `mmproj` F16 para `llama.cpp`. La propuesta es relevante porque combina grounding visual de coordenadas normalizadas (0..1000, independiente de la resolución, entrenado hasta 1280 px) con tool calling nativo y comandos multilingües, todo bajo licencia LFM 1.0 y sin dependencia de la nube.

Frente al modelo base sin ajustar, la model card reporta mejoras notables en ScreenSpot_v2: del 54,00 % al 90,0 % de precisión global y del 68,00 % al 99,67 % de tasa de parseo de tool calls. El repositorio ocupa 8,0 GB e incluye pesos safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia LFM3-VL de LiquidAI; detalles internos no disponibles) |
| Parametros totales | 1,92B (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de `llama-server` usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0, mmproj F16; safetensors sin cuantizar |
| Idiomas soportados | Inglés, hindi, español, francés, alemán, portugués, japonés, coreano, chino, árabe, ruso, indonesio y otros idiomas nativos de LFM3 (según la model card) |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors y GGUF |
| Modelo base | LiquidAI/LFM3-VL-2B |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 8,0 GB |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del vision-language LFM3-VL-2B de LiquidAI. La model card no detalla la arquitectura interna (número de capas, tipo de atención, mecanismo de fusión visión-lenguaje), por lo que esos datos quedan como no disponibles. Sí se documenta que el ajuste introduce un esquema de tool calling nativo con doce herramientas: `click`, `double_click`, `right_click`, `move`, `drag`, `type_text`, `click_and_type`, `hotkey`, `scroll`, `wait`, `done` y `ask_user`.

El entrenamiento se orienta a grounding de interfaz gráfica con coordenadas normalizadas en el rango 0..1000, independientes de la resolución, y con soporte de imágenes de hasta 1280 px. La model card menciona dos modos de grounding: visión pura (clic a partir de la captura) e híbrido visión más árbol de accesibilidad (Accessibility UI tree). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. Tampoco se documenta ninguna innovación de decodificación especulativa o atención lineal.

Los datos de evaluación incluidos en la model card proceden de dos rondas ("round1a" y "round2") sobre ScreenSpot_v2 y de un conjunto `val_actions` de 400 ejemplos para selección multi-herramienta, con desgloses por sistema operativo de origen y por tipo de objetivo (texto o icono).

## Capacidades

- Generación de acciones de control de escritorio mediante tool calling nativo de LFM3 con doce herramientas (`click`, `double_click`, `right_click`, `move`, `drag`, `type_text`, `click_and_type`, `hotkey`, `scroll`, `wait`, `done`, `ask_user`).
- Grounding visual de coordenadas normalizadas 0..1000, independiente de la resolución y entrenado hasta 1280 px.
- Grounding híbrido: visión pura o visión combinada con árbol de accesibilidad de la interfaz.
- Comprensión de comandos de escritorio multilingües en los idiomas nativos de LFM3 (inglés, hindi, español, francés, alemán, portugués, japonés, coreano, chino, árabe, ruso, indonesio y otros).
- Mecanismo de seguridad `ask_user` para confirmar acciones irreversibles, pagos o credenciales antes de ejecutarlas.
- Soporte de razonamiento multi-paso y selección de herramienta en cadenas de acciones (evaluado en `val_actions` con 400 ejemplos).
- Ejecución offline mediante `llama.cpp` con los GGUF incluidos.
- No se documentan capacidades de audio, ni modo "thinking" explícito, ni generación de código general fuera del ámbito de computer-use.

## Casos de uso

- Automatización de tareas repetitivas de escritorio: el modelo recibe capturas de pantalla y emite tool calls con coordenadas normalizadas, de modo que un orquestador puede rellenar formularios, navegar por menús o pulsar botones en Linux, Windows o macOS sin depender de selectores DOM ni de APIs del sistema operativo.
- Agentes GUI para pruebas de regresión de aplicaciones de escritorio: un pipeline de CI puede lanzar la aplicación en una máquina virtual, capturar la pantalla y dejar que el modelo ejecute secuencias de clics y escritura para validar flujos de usuario, aprovechando el 99,5 % de precisión en selección de herramienta sobre `val_actions`.
- Asistencia a usuarios con movilidad reducida: el modelo traduce instrucciones en lenguaje natural (incluido español) en acciones concretas de ratón y teclado, con la puerta `ask_user` para confirmar operaciones sensibles como pagos o introducción de credenciales.
- Soporte remoto y diagnóstico local: un técnico describe el síntoma y el modelo propone y ejecuta pasos sobre la interfaz del equipo del usuario, con la ventaja de que todo el procesamiento ocurre on-device y no se envían capturas a la nube.
- Automatización de aplicaciones heredadas sin API: sistemas de gestión antiguos que solo ofrecen interfaz gráfica pueden operarse mediante el modelo, que localiza campos de texto e iconos con un 95,51 % de precisión en grounding de texto y un 84,03 % en iconos sobre ScreenSpot_v2 (300 ejemplos estratificados).
- Asistentes de escritorio multilingües: al soportar comandos en español, francés, alemán, japonés, coreano, chino, árabe o hindi, el mismo modelo puede desplegarse en flotas internacionales sin ajustes por idioma.
- Automatización de tareas de accesibilidad en aplicaciones 4K: aunque ScreenSpot-Pro (120 aplicaciones de escritorio 4K) solo alcanza el 16,67 %, la model card lo presenta como competitivo con líneas base de 7B y frontier en un modelo de 1,92B, lo que lo hace útil para prototipado en pantallas de alta densidad.

## Benchmarks y rendimiento

Datos reportados en la model card sobre ScreenSpot_v2 y `val_actions`:

| Benchmark | LFM3-VL-2B zero-shot | LFM3-VL-2B-ComputerUse | Ganancia |
|---|---:|---:|---:|
| ScreenSpot_v2 Overall (150 estratificado) | 54,00 % | 90,0 % | +36,00 pp |
| ScreenSpot_v2 Tool-Call Parse Rate | 68,00 % | 99,67 % | +31,67 pp |
| ScreenSpot_v2 Overall (300 estratificado) | 54,00 % | 90,0 % | +36,00 pp |
| ScreenSpot_v2 Windows Desktop | 50,00 % | 92,5 % | +42,50 pp |
| ScreenSpot_v2 macOS Desktop | 57,89 % | 94,59 % | +36,70 pp |
| ScreenSpot_v2 Text Grounding | 61,84 % | 95,51 % | +33,67 pp |
| ScreenSpot_v2 Icon Grounding | 45,95 % | 84,03 % | +38,08 pp |
| Multi-Tool Selection (`val_actions`, 400) | no disponible | 99,5 % (fn_acc) / 79,25 % (exact) | — |
| ScreenSpot-Pro (120 apps 4K) | no disponible | 16,67 % | — |

Desglose de ScreenSpot_v2 (300 estratificado, ronda 2) por origen y tipo:

| Subconjunto | Total | Parse | Precisión |
|---|---:|---:|---:|
| Android | 53 | 100 % | 92,45 % |
| Forum | 20 | 100 % | 90,0 % |
| GitLab | 18 | 100 % | 94,44 % |
| iOS | 59 | 100 % | 91,53 % |
| macOS | 37 | 97,3 % | 94,59 % |
| Shop | 43 | 100 % | 81,4 % |
| Tool | 30 | 100 % | 83,33 % |
| Windows | 40 | 100 % | 92,5 % |
| Iconos | 144 | 99,31 % | 84,03 % |
| Texto | 156 | 100 % | 95,51 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card. Con 1,92B parámetros, las cuantizaciones GGUF Q4_K_M y Q8_0 incluidas en el repositorio están pensadas para ejecución on-device; el repositorio completo ocupa 8,0 GB.
- GPU recomendadas: no especificadas. El ejemplo de `llama-server` usa `-ngl 99` (descarga de todas las capas a GPU) y `-fa on` (flash attention), lo que sugiere ejecución en GPU consumer con suficiente VRAM para el GGUF elegido.
- Ejecución en GPU consumer: la model card describe el modelo como "on-device" para Linux, Windows y macOS, por lo que se espera que quepa en GPU consumer; no se detalla qué modelos concretos.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con `--mmproj` F16, `-c 8192`, `--jinja`, `--parallel 1`, `--cache-reuse 256`, `-fa on` y `-ngl 99`. No se documentan despliegues con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-ComputerUse | 1,92B | no disponible | Computer-use / GUI agent | LFM 1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-VL-2B (base) | 1,92B | no disponible | Vision-language general | LFM 1.0 | Hugging Face |
| Modelos GUI de 7B o frontier | no disponible | no disponible | Computer-use | variable | referenciados en la model card como líneas base de ScreenSpot-Pro |

La model card solo menciona de forma genérica "líneas base de 7B y frontier" para ScreenSpot-Pro, sin nombrarlas ni dar sus cifras. No se dispone de comparativas detalladas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en aplicaciones de escritorio 4K (ScreenSpot-Pro) es bajo: 16,67 % de precisión en 120 aplicaciones, muy por debajo del 84-95 % en ScreenSpot_v2 estándar.
- El grounding de iconos (84,03 %) es claramente inferior al de texto (95,51 %), lo que puede degradar tareas basadas en iconografía.
- La precisión exacta en selección multi-herramienta es del 79,25 % (frente al 99,5 % de `fn_acc`), lo que implica un margen de error relevante en cadenas de acciones largas.
- Riesgo de alucinación de coordenadas o de acciones no presentes en la pantalla; el mecanismo `ask_user` mitiga acciones irreversibles, pero no elimina errores de grounding.
- La licencia LFM 1.0 es `other` con nombre propio; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que conviene revisar el texto completo antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual (Uddipan242), no LiquidAI; no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- No se especifican la longitud de contexto real ni los requisitos de VRAM, lo que dificulta dimensionar despliegues en producción.
- El modelo está ajustado específicamente para computer-use; no se documentan capacidades generales de razonamiento, código o matemáticas, y no debe asumirse un rendimiento comparable al del modelo base en esas tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Uddipan242/LFM3-VL-2B-ComputerUse
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
