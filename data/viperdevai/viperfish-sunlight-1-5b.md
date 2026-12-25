# viperdevAI/Viperfish-Sunlight-1.5B

## Resumen

Viperfish Sunlight 1.5B es un ajuste fino (fine-tune) de Qwen2.5-Coder-1.5B-Instruct desarrollado por viperdevAI, orientado específicamente a la generación de código Swift y SwiftUI. Forma parte de la familia Viperfish de modelos de pesos abiertos, compuesta por Sunlight 1.5B, Twilight 3B, Midnight 7B y Hadal 14B, y se presenta como la variante mas pequena de la serie, disenada para ejecutarse en un Mac de 8 GB de RAM.

El modelo se distribuye en el repositorio como una build cuantizada a 4 bits en formato MLX (aproximadamente 840 MB), con el adaptador LoRA fusionado sobre el modelo base cuantizado. Su proposito es mejorar la generacion de vistas y logica SwiftUI respecto al modelo base original, sacrificando rendimiento en otras areas (especialmente Python) a cambio de mayor tasa de compilacion en Swift.

Es relevante ahora porque demuestra un caso de uso muy concreto de fine-tuning ligero con LoRA sobre modelos pequenos de codigo, y porque ofrece una alternativa ejecutable en Apple Silicon para desarrolladores que trabajan con Swift y SwiftUI y quieren un asistente local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (nominal, segun nombre del modelo y base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (build MLX); existe version GGUF separada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4-bit, ~840 MB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer de 1.5B parametros entrenado para generacion de codigo y conversacion. Sobre el modelo base se aplico un ajuste fino con LoRA de rango 8, escala 20, aplicado a 16 capas, durante 6.164 pasos con batch size 1, longitud de secuencia 1024 y learning rate 5e-5 con decaimiento coseno. El adaptador resultante se fusiono en la base cuantizada a 4 bits para producir la build MLX distribuida.

Los datos de entrenamiento consistieron en 6.164 ficheros de codigo fuente Swift y SwiftUI extraidos de The Stack v1 (deduplicado). El autor no redistribuye el dataset original; se aplican las licencias upstream. Este dataset se empleo como texto plano de codigo, no formateado como conversacion, lo que explica algunos comportamiento como el cierre incompleto de bloques de codigo en respuestas largas.

## Capacidades

- Generacion de texto y codigo en Swift y SwiftUI como foco principal.
- Generacion de codigo en otros lenguajes (en menor medida; el rendimiento en Python empeora respecto al base).
- Razonamiento y generacion conversacional basada en la plantilla de chat del modelo base.
- Soporte de plantilla de chat con `apply_chat_template` segun la documentacion del salvoconducto.
- Capacidad multilingua limitada al ingles como idioma declarado.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de vistas SwiftUI: el modelo puede producir structs de View con bucles, estados y bindings a partir de una descripcion; el fine-tune mejora la tasa de compilacion con `swiftc` frente al base. Adecuado porque fue entrenado con ficheros SwiftUI reales.
- Asistente local de desarrollo en Mac con 8 GB de RAM: al ser una build MLX de ~840 MB, puede cargarse en reposo en un Mac Apple Silicon y usarse con `mlx_lm.chat` para iterar rapidamente sobre snippets de UI. Adecuado porque no requiere GPU dedicada ni nube.
- Prototipado de componentes UI en entornos sin conexion: al ejecutarse localmente con mlx-lm, permite generar codigo SwiftUI en entornos con restricciones de red o privacidad de datos. Adecuado para equipos con requisitos de confidencialidad.
- Integracion en una app Swift con la libreria mlx via Python: el modelo puede invocarse desde scripts de automatizacion o pipelines de generacion de codigo para construir plantillas de vistas repetitivas. Adecuado por la compatibilidad con `mlx_lm.generate`.
- Generacion de ejemplos de prueba para refactorizaciones SwiftUI: el modelo puede sugerir variantes de vistas para cubrir casos de estado, animaciones y listas. Adecuado por estar ajustado con patrones SwiftUI actuales (con las salvedades de idiomaticidad).
- Uso como base para experimentos de fine-tuning adicional: al ser Apache-2.0 y con LoRA fusionado, sirve como punto de partida para otros ajustes sobre codigo Swift o para investigar el impacto de LoRA de rango bajo en modelos de 1.5B.
- Documentacion tecnica en Swift: generar comentarios y cadenas de documentacion a partir de un fragmento de codigo, aunque el autor advierte que puede generalizar peor fuera de Swift.

## Benchmarks y rendimiento

| Modelo | SwiftUI (60 prompts, compilan con swiftc) | Plain Swift (33 prompts) | HumanEval (164, Python) |
|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (4-bit) | 16 | 13 | 67.7% (111) |
| Viperfish Sunlight 1.5B | 31 | 14 | 56.1% (92) |

Los datos los publica el autor y proceden de sus propios conjuntos de prompts, de tamano reducido; deben interpretarse como indicativos. La mejora en SwiftUI es notable (de 16 a 31 respuestas que compilan), mientras que en Swift plano apenas cambia (13 a 14) y en Python retrocede (de 67.7% a 56.1%).

## Requisitos de hardware

- VRAM/RAM estimada: ~840 MB por los pesos MLX 4-bit; el repo ocupa 0.9 GB en total. El autor indica que funciona en un Mac de 8 GB de RAM.
- GPU recomendadas: Apple Silicon (MLX). La version GGUF puede ejecutarse en CPU o GPU con llama.cpp, pero no se especifica hardware objetivo.
- Cabe en una GPU de consumo: si, en Mac Apple Silicon de 8 GB o superiores. En cuanto a GPU NVIDIA/AMD de consumo, no hay datos especificos proporcionados; la build MLX no esta pensada para ese hardware.
- Opciones de despliegue: mlx-lm (chat y generacion en Python), y llama.cpp/Ollama mediante la version GGUF publicada en el repo `viperdevAI/Viperfish-Sunlight-1.5B-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperfish Sunlight 1.5B | 1.5B | no disponible | Swift/SwiftUI | Apache-2.0 | HF MLX 4-bit + GGUF |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | no disponible | Codigo general | Apache-2.0 | HF |
| Viperfish Twilight 3B | 3B (no confirmado en detalle) | no disponible | Codigo (familia Viperfish) | Apache-2.0 (no confirmado en detalle) | segun la familia |
| Viperfish Midnight 7B | 7B (no confirmado en detalle) | no disponible | Codigo (familia Viperfish) | Apache-2.0 (no confirmado en detalle) | segun la familia |

Los datos de contexto y benchmarks detallados de los modelos de la familia no estan disponibles en la informacion proporcionada. Frente al base Qwen2.5-Coder-1.5B-Instruct, Sunlight mejora SwiftUI a costa de Python.

## Limitaciones y advertencias

- Regresion en Python: HumanEval baja de 67.7% a 56.1%. Para uso general de programacion conviene usar el modelo base, no este fine-tune.
- Datos de entrenamiento en texto plano de codigo, no en formato conversacion: el modelo a menudo no cierra el bloque de codigo final y las respuestas largas pueden divagar.
- Modelo de 1.5B: errores frecuentes, APIs inventadas e idiomatismos SwiftUI desactualizados. Es necesario compilar y revisar el codigo generado.
- Solo entrenado con Swift/SwiftUI: puede no generalizar a otros lenguajes.
- Los benchmarks son conjuntos propios y pequenos del autor; no son cifras definitivas.
- Sin datos de contexto publicado en la informacion disponible: conviene no asumir ventanas largas.
- Idioma declarado solo en ingles.
- Licencia Apache-2.0, compatible con uso comercial, pero el dataset upstream de The Stack tiene sus propias licencias que no se redistribuyen.
- No se documentan capacidades de tool calling, agentes ni vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Version GGUF: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Dataset The Stack v1 (dedup): https://huggingface.co/datasets/bigcode/the-stack
- Web del autor por familia: https://viperfish.dev
- Documentacion de uv: https://docs.astral.sh/uv/
