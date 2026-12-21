# yrpark/pi05-robocasa365-pan-transfer

## Resumen

`yrpark/pi05-robocasa365-pan-transfer` es un modelo de politica visomotora (vision-language-action) derivado de pi0.5 de openpi, ajustado mediante LoRA para una unica tarea del benchmark RoboCasa365: `PanTransfer`. Lo publica el usuario yrpark en Hugging Face y se inicializa desde el checkpoint `pi05_base`, con un backbone Gemma 2B y un experto de acciones de 300M de parametros.

El modelo resuelve el problema de control robotico de una tarea concreta (transferencia de sarten) a partir de tres vistas de camara, un vector de estado de 16 dimensiones y un prompt textual de descripcion de tarea, emitiendo acciones de 12 dimensiones (rellenadas a 32) con un horizonte de 50 pasos. Su relevancia es acotada: no es un modelo generalista, sino un artefacto de investigacion reproducible para evaluar pi0.5 en RoboCasa365 con el robot PandaOmron.

El repositorio ocupa 6,3 GB y contiene los parametros del paso 19.999 junto con las estadisticas de normalizacion. No se declara licencia ni idiomas, y no hay resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5: backbone Gemma 2B con LoRA + experto de acciones de 300M |
| Parametros totales | No disponible (repo de 6,3 GB; base Gemma 2B mas experto de 300M y adaptadores LoRA) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt es una descripcion textual de tarea) |
| Licencia | No disponible |
| Formato de pesos | Parametros de openpi en `19999/params` y estadisticas en `19999/assets` (formato nativo de openpi, no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo de lenguaje Gemma 2B adaptado con LoRA que actua como backbone de vision-lenguaje, acoplado a un experto de acciones de 300M de parametros que genera las acciones roboticas. Las entradas son tres vistas de camara (`agentview-left` como vista base, `eye-in-hand` de muneca y `agentview-right`), un vector de estado de 16 dimensiones y un prompt con la descripcion de la tarea. Las salidas son acciones de 12 dimensiones del entorno RoboCasa, rellenadas a 32, con un horizonte de ejecucion de 50 pasos.

El entrenamiento se realizo sobre las demostraciones de la tarea objetivo/compuesta `PanTransfer` de RoboCasa365 (robot PandaOmron, 510 episodios en formato LeRobot v2.1). Se ejecutaron 20.000 pasos con batch de 64, tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de calentamiento, optimizador AdamW con recorte de gradiente de 1.0. La configuracion asociada es `pi05_robocasa_PanTransfer` dentro de `tactile_base` (`src/openpi/training/config.py`). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones roboticas para la tarea `PanTransfer` en RoboCasa365 con el robot PandaOmron.
- Fusion multimodal de tres camaras (vista base, muneca y vista derecha) mas estado propioceptivo de 16 dimensiones.
- Condicionamiento por prompt textual con la descripcion de la tarea.
- Ejecucion de politicas con horizonte de 50 pasos y acciones de 12 dimensiones (padding a 32).
- Ajuste fino eficiente mediante LoRA sobre el backbone Gemma 2B.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en manipulacion robotica: reproducir el experimento `PanTransfer` de RoboCasa365 con la configuracion `pi05_robocasa_PanTransfer` para comparar curvas de exito frente a otras politicas.
- Evaluacion de ajuste fino con LoRA en VLA: usar este checkpoint como referencia de cuanto rendimiento se obtiene al adaptar `pi05_base` a una tarea unica con 510 episodios y 20.000 pasos.
- Simulacion en RoboCasa: desplegar la politica en el simulador con el robot PandaOmron para generar rollouts de transferencia de sarten y analizar modos de fallo.
- Transferencia a robot real como punto de partida: servir de inicializacion para experimentos de sim-to-real en tareas de pick-and-place de utensilios, siempre que se repliquen las tres camaras y el espacio de acciones.
- Generacion de datos sinteticos: ejecutar la politica en simulacion para producir trayectorias adicionales que amplien el dataset de demostraciones de la tarea.
- Estudio de robustez multimodal: evaluar el impacto de ocluir cada una de las tres vistas (base, muneca, derecha) en el exito de la tarea, dado que el modelo consume las tres de forma explicita.
- Docencia y formacion: ejemplo practico de pipeline openpi completo, desde datos LeRobot v2.1 hasta checkpoint con estadisticas de normalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 6,3 GB, lo que sugiere que el checkpoint en precision de entrenamiento ronda ese tamano y que la inferencia en fp16/bf16 requerira del orden de 6-8 GB de VRAM, sin contar el coste de procesar tres flujos de imagen.
- GPU recomendadas: no disponible en la documentacion; por tamano del backbone (Gemma 2B mas experto de 300M) cabria en GPU de gama alta de consumo, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; el peso del repositorio (6,3 GB) es compatible con GPUs de 12-16 GB o superiores, pero no se especifica.
- Opciones de despliegue: openpi (formato nativo de parametros y assets); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto generativo estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yrpark/pi05-robocasa365-pan-transfer | Gemma 2B + 300M experto (LoRA) | No disponible | PanTransfer en RoboCasa365 | No disponible | Hugging Face |
| pi05_base (openpi) | Gemma 2B + 300M experto | No disponible | Politica VLA generalista | No disponible en la informacion | openpi |
| Otros checkpoints RoboCasa365 de pi0.5 | No disponible | No disponible | Tareas especificas de RoboCasa365 | No disponible | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de tarea unica: solo entrenado para `PanTransfer`; no se espera generalizacion a otras tareas de RoboCasa sin reentrenamiento.
- Dependencia fuerte del entorno: requiere las tres camaras concretas (`agentview-left`, `eye-in-hand`, `agentview-right`), el estado de 16 dimensiones y el robot PandaOmron; cambiar la configuracion de sensores invalida el checkpoint.
- Licencia no declarada: no se especifican terminos de uso comercial; debe consultarse con el autor antes de cualquier uso en produccion.
- Riesgo de sobreajuste a las 510 demostraciones y al simulador; el exito en robot real no esta documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de exito en la informacion disponible.
- Idiomas y contexto no documentados; el prompt textual se usa como condicionamiento, no como interfaz conversacional.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El formato de pesos es el nativo de openpi, no safetensors ni GGUF; la conversion a otros runtimes no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-pan-transfer
- openpi (repositorio base del modelo): no disponible en la informacion proporcionada
- RoboCasa365 (benchmark): no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
