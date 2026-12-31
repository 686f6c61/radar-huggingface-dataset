# saidcatalbas/myfoam-qwen3-8b-gguf

## Resumen

myFoam-Qwen3-8B es un ajuste fino de Qwen3-8B (8.190.735.360 parámetros, licencia Apache-2.0) desarrollado por saidcatalbas y publicado en formato GGUF cuantizado en Q4_K_M (4,68 GiB). El modelo está especializado en convertir descripciones en lenguaje natural de dinámica de fluidos computacional (CFD) y transferencia de calor conjugada (CHT), en inglés y turco, en planes de simulación JSON estrictos con el esquema `myfoam.plan.v1` para myFoam, un banco de trabajo de escritorio sobre OpenFOAM v2606.

La propuesta técnica es evitar que el modelo alucine diccionarios OpenFOAM en bruto: en su lugar genera una especificación JSON tipada y compacta que después se valida de forma determinista mediante `server/aispec.py`, con normalización de unidades SI, comprobación de límites geométricos, ordenación de capas CHT multicapa y supuestos editables explícitos cuando faltan parámetros en el prompt. El modelo se entrenó en dos etapas: SFT con LoRA (r=32, 2 épocas) sobre 5.636 ejemplos verificados en turco e inglés, seguido de 160 pasos de GRPO con recompensas verificables deterministas.

Es relevante porque muestra un patrón reproducible de especialización de un modelo open source de 8B para un dominio de ingeniería con verificación programática, y porque los scripts de entrenamiento, el generador de dataset, el verificador de recompensas GRPO y los benchmarks están publicados en abierto en el repositorio myFoam. Además, funciona como capa de salida en una cadena de voz a simulación (audio → Whisper large-v3-turbo → myFoam-Qwen3-8B → CAD 3D/2D).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No procede (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor menciona ejecucion a 4K de contexto para la estimacion de VRAM) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | Ingles y turco |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 5,0 GB; archivo `myfoam-qwen3-8b-q4_k_m.gguf` de 4,68 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros bajo licencia Apache-2.0, y se entrena con `enable_thinking=False` para producir directamente JSON sin modo de razonamiento extendido, lo que reduce la latencia de generacion. La etapa 1 es un ajuste SFT con LoRA de rango 32 durante 2 epocas sobre 5.636 ejemplos verificados en turco e ingles: 4.800 generados programaticamente, 836 parafrasis naturales o habladas con proteccion numerica, y pares de dos turnos orientados a reparar validaciones fallidas. La perdida de validacion final reportada es 0,00052. La etapa 2 aplica GRPO durante 160 pasos con recompensas deterministas y verificables derivadas de `server/aispec.py:validate_plan()`, sumando fidelidad en geometria, capas CHT, condiciones de contorno y supuestos.

La innovacion principal no esta en la arquitectura del transformer, que se mantiene de serie, sino en el diseno de la salida y del entrenamiento: se sustituye la generacion libre de diccionarios OpenFOAM por un contrato JSON tipado validado de forma determinista, y se alinea el modelo con GRPO contra un verificador programatico. Tras el entrenamiento, el modelo se fusiono a 16 bits y se cuantizo a Q4_K_M con llama.cpp. Se conserva el comportamiento conversacional del Qwen3 base, que utiliza etiquetas think, aunque el ajuste se realiza con el modo de pensamiento desactivado.

## Capacidades

- Generacion de texto tecnico en ingles y turco orientada a ingenieria CFD y transferencia de calor.
- Conversion de descripciones en lenguaje natural en planes JSON `myfoam.plan.v1` validos frente a `aispec.validate_plan`.
- Seleccion de geometria entre 13 tipos de myFoam: `bend`, `pipe`, `coil`, `heatsink`, `venturi`, `naca`, `channel`, `cylinder`, `box`, `sphere`, `tee`, `manifold` y `transition`.
- Normalizacion de unidades SI: conversion de `mm/cm/m`, `°C/K`, `L/min` y `m³/h`, entre otras.
- Configuracion de CHT multicapa: orden y espesor de 1 a 3 capas solidas concentricas.
- Seleccion de fisica y solver, y definicion de condiciones de contorno.
- Generacion explicita de supuestos editables (`assumptions`) cuando el prompt omite parametros.
- Integracion como capa de extraccion en pipelines de voz, alimentada por transcripciones de Whisper `large-v3-turbo`.
- Generacion conversacional de texto general heredada de Qwen3-8B.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio nativo en la informacion disponible.

## Casos de uso

- Preparacion asistida de simulaciones CFD: un ingeniero describe en turco o ingles un codo con aislamiento y el modelo devuelve un plan JSON validado que myFoam convierte en geometria y caso OpenFOAM, evitando errores de sintaxis en diccionarios.
- Dictado por voz en escritorio: el flujo audio → Whisper `large-v3-turbo` → myFoam-Qwen3-8B → CAD permite dictar especificaciones mediante el atajo `Ctrl+K` de myFoam v1.15.0 o superior y obtener geometria estanca 2D/3D.
- Prototipado rapido de disipadores: un prompt del tipo "disipador de 85 W" se traduce en un plan de `heatsink` con condiciones de contorno y supuestos explicitos, acelerando iteraciones de diseno termico.
- Configuracion de enfriamiento de placas y componentes electronicos: el modelo ordena correctamente las capas CHT (por ejemplo, SS316, cobre y aislamiento) con espesores coherentes en unidades SI.
- Estandarizacion de solicitudes en equipos de ingenieria: los planes JSON validados sirven como entrada reproducible para revisiones y control de cambios, con los supuestos marcados para edicion humana.
- Integracion en herramientas de escritorio y endpoints compatibles OpenAI: el tag `endpoints_compatible` y el empaquetado GGUF permiten conectar el modelo a Ollama, LM Studio, llama-server o un backend compatible OpenAI dentro de myFoam.
- Generacion de casos de prueba para validar herramientas CFD: al producir planes tipados y deterministas, el modelo puede usarse para crear baterias de pruebas reproducibles en CI de utilidades de ingenieria.

## Benchmarks y rendimiento

Evaluacion del autor en 60 prompts de ingenieria retenidos (30 turcos y 30 ingleses), en modo single-shot y sin reintentos, cubriendo las 13 geometrias, 1-3 capas CHT, conversiones de unidades y supuestos por parametros omitidos.

| Metrica | Qwen3-8B base | myFoam-Qwen3-8B (SFT + GRPO) | Ganancia |
|---|---:|---:|---:|
| Esquema JSON valido (`aispec.validate_plan`) | 86,7 % | 100,0 % (60/60) | +13,3 pp |
| Precision fisica estricta (60) | 21,7 % | 95,0 % (57/60) | +73,3 pp |
| Precision estricta en turco (30) | 16,7 % | 100,0 % (30/30) | +83,3 pp |
| Precision estricta en ingles (30) | 26,7 % | 90,0 % (27/30) | +63,3 pp |
| Orden y espesor de capas CHT | 86,7 % | 100,0 % | +13,3 pp |
| Seleccion de fisica y solver | 81,5 % | 100,0 % | +18,5 pp |
| Puntuacion de condiciones de contorno | 50,7 % | 99,6 % | +48,9 pp |
| Supuestos por parametros omitidos | 47,8 % | 98,3 % | +50,5 pp |
| Recompensa media GRPO (-1,0 a +1,0) | 0,7031 | 0,9943 | +0,2912 |

Prueba end-to-end de voz (audio MP3 → Whisper `large-v3-turbo` → myFoam-Qwen3-8B → CAD 3D/2D): 9 de 10 prompts hablados en turco e ingles se convirtieron limpiamente en CAD estanco; 5/5 en turco (incluido un codo de 4 regiones con SS316, cobre y aislamiento, una bobina helicoidal y un disipador de 85 W) y 4/5 en ingles. En el unico fallo en ingles, Whisper transcribio "NACA 2412" como "24112" y el validador determinista `aispec` lo detecto.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 5,8-6,2 GB a 4K de contexto, segun el autor.
- El archivo GGUF Q4_K_M ocupa 4,68 GiB; el repositorio completo mide 5,0 GB.
- GPU recomendadas: el autor indica que funciona en GPUs de 8 GB o mas; no se detallan modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/saidcatalbas/myfoam-qwen3-8b-gguf:Q4_K_M`), `llama-server` de llama.cpp con `-ngl 99`, y conexion desde myFoam v1.15.0 o superior mediante Ollama, LM Studio, Bionic/Custom OpenAI o `llama-server / GGUF`.
- Latencia y throughput estimados: no disponibles. El entrenamiento con `enable_thinking=False` busca reducir la latencia de salida directa a JSON, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myFoam-Qwen3-8B (Q4_K_M) | 8.190.735.360 | No disponible | Especializado en planes JSON CFD/CHT (myFoam) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B | 8.190.735.360 (base) | No disponible en la informacion proporcionada | Modelo generalista de texto y razonamiento | Apache-2.0 | Pesos completos y cuantizaciones en Hugging Face |
| Alternativas de 8B generalistas | No disponible | No disponible | Texto general, codigo y razonamiento | No disponible | No disponible |

La comparativa directa con otras alternativas de 8B especializadas en CFD no esta disponible en la informacion proporcionada. Frente a su modelo base Qwen3-8B, myFoam-Qwen3-8B mejora la validez del esquema JSON del 86,7 % al 100,0 % y la precision fisica estricta del 21,7 % al 95,0 % en la evaluacion propia del autor, a costa de especializarse en el dominio myFoam.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta ajustado para emitir planes `myfoam.plan.v1` y no para producir diccionarios OpenFOAM en bruto ni para otros dominios de ingenieria.
- Dependencia del validador: la precision reportada se mide contra `server/aispec.py`; fuera de ese esquema o de myFoam, el rendimiento en tareas generales no esta caracterizado y puede degradar respecto al Qwen3-8B original.
- Idiomas cubiertos solo en ingles y turco; el comportamiento en castellano u otros idiomas no esta documentado.
- Dos casos de 60 no pasaron la precision fisica estricta y uno de cada dos prompts en ingles fallo la prueba de voz por un error de transcripcion de Whisper, lo que muestra sensibilidad a errores en la cadena previa.
- Riesgo de alucinacion: aunque se mitigа mediante validacion determinista y supuestos explicitos, los parametros omitidos se cubren con valores supuestos que deben revisarse antes de lanzar una simulacion.
- Los supuestos (`assumptions`) son editables por diseno, por lo que cualquier uso productivo debe someter el plan a revision humana o a la validacion de `aispec`.
- El contexto efectivo soportado por esta cuantizacion no esta documentado; la estimacion de VRAM se da para 4K de contexto.
- El modelo base conserva etiquetas think de Qwen3; la integracion debe desactivar el modo de pensamiento para mantener la salida JSON directa.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda las condiciones de Qwen3-8B y no se ofrecen garantias de idoneidad para simulaciones criticas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de una publicacion reciente sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/saidcatalbas/myfoam-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio myFoam: https://github.com/saidcatalbas/myFoam
- Scripts de entrenamiento, generador de dataset, verificador GRPO y benchmarks: https://github.com/saidcatalbas/myFoam/tree/main/tools/ai_train
- Paper, blog, demo u otros enlaces: no disponibles en la informacion proporcionada.
