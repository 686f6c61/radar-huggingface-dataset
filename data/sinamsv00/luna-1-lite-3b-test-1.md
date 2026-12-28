# sinamsv00/Luna-1-lite-3b-test-1

## Resumen

Luna 1 Lite (experimental) es un adaptador LoRA publicado por el usuario sinamsv00 sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. Se trata de un experimento de ajuste fino orientado al uso de herramientas (tool calling) en tareas de codigo, entrenado sobre un subconjunto de 2.000 trayectorias del dataset CoderForge-Preview de Together AI. El repositorio ocupa 0,1 GB, lo que confirma que contiene unicamente los pesos del adaptador y no el modelo completo.

El modelo emplea etiquetas `<tools>` para las llamadas a herramientas y sigue el conjunto de herramientas de OpenHands. Su relevancia es limitada y experimental: no hay pipeline declarado, no se listan idiomas soportados y el autor lo etiqueta explicitamente como prueba. La licencia es qwen-research, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (other, uso no comercial) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante la libreria PEFT sobre Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros especializado en codigo. No se dispone de informacion sobre el rango del LoRA, el numero de capas adaptadas ni los hiperparametros de entrenamiento.

El entrenamiento se realizo sobre una porcion de 2.000 trayectorias de CoderForge-Preview (Together AI, Ariyak et al., 2026). No se especifica si hubo RLHF, DPO u otras fases de alineamiento. La innovacion destacable es el formato de llamada a herramientas mediante etiquetas `<tools>` y el conjunto de herramientas de OpenHands, orientado a agentes de codigo.

## Capacidades

- Generacion de texto y codigo heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Soporte de tool calling mediante etiquetas `<tools>` y el conjunto de herramientas de OpenHands.
- Orientado a agentes de codigo de un solo turno y multi-turno (segun el formato de trayectorias de entrenamiento).
- Razonamiento y matematicas: no disponible de forma especifica; depende del modelo base.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo think): no disponibles.

## Casos de uso

- Agentes de codigo con OpenHands: el adaptador esta entrenado con el conjunto de herramientas de OpenHands, por lo que puede integrarse en flujos de edicion y ejecucion de codigo en ese entorno.
- Generacion de llamadas a herramientas en pipelines de codigo: el formato `<tools>` permite invocar funciones de forma estructurada en tareas de automatizacion.
- Prototipado de agentes multi-paso: las trayectorias de CoderForge-Preview incluyen secuencias de acciones, utiles para experimentar con razonamiento multi-paso.
- Evaluacion comparativa de LoRA: sirve como referencia para medir el impacto del ajuste fino frente al modelo base en tool calling.
- Asistentes de desarrollo en entornos controlados: el modelo base Qwen2.5-Coder-3B-Instruct es adecuado para autocompletado y explicacion de codigo en entornos no comerciales.
- Investigacion academica sobre tool calling: el modelo permite reproducir y ampliar experimentos de llamada a herramientas con un coste de computo reducido.

## Benchmarks y rendimiento

El autor publica una comprobacion de primer turno de tool calling en tareas reservadas (held-out), con n=40:

| Metrica | Base (Qwen2.5-Coder-3B-Instruct) | Tuned (Luna 1 Lite) |
|---|---|---|
| n | 40 | 40 |
| called | 29 | 34 |
| parsed | 24 | 34 |
| tool_match | 10 | 17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base de 3B en FP16 requiere aproximadamente 6-8 GB, y en cuantizacion de 4 bits alrededor de 2-3 GB.
- GPU recomendadas: no disponible; por tamano, una RTX 3090, RTX 4090 o A100 son suficientes para el modelo base.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en FP16 o 4-6 GB en cuantizacion.
- Opciones de despliegue: no disponible; el adaptador PEFT debe cargarse junto con el modelo base mediante transformers/PEFT, y las opciones de cuantizacion dependen del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna 1 Lite | Adaptador sobre 3B | No disponible | Si (`<tools>`, OpenHands) | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | No disponible | Si (formato Qwen) | Qwen (no comercial) | Hugging Face |
| CoderForge-Preview (dataset) | No aplica | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental etiquetado como test; no hay garantia de estabilidad ni de calidad en produccion.
- Licencia qwen-research: uso no comercial unicamente.
- Entrenado sobre una muestra pequena (2.000 trayectorias); puede sobreajustar al formato de OpenHands y fallar con otros esquemas de herramientas.
- No se listan idiomas soportados ni longitud de contexto; el comportamiento multilingue depende del modelo base.
- Riesgo de alucinacion en llamadas a herramientas no verificadas; las metricas held-out muestran tool_match de 17/40.
- No hay pipeline declarado ni datos de cuantizacion; requiere cargar el modelo base por separado.
- Sesgos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/sinamsv00/Luna-1-lite-3b-test-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset CoderForge-Preview: https://huggingface.co/datasets/togethercomputer/CoderForge-Preview
