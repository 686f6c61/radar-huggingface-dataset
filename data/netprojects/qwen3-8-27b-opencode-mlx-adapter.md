# netprojects/Qwen3.8-27B-opencode-MLX-adapter

## Resumen

Qwen3.8-27B-opencode-MLX-adapter es un adaptador LoRA en formato mlx-lm publicado por NetProjects (Internet Projects Ltd) para el modelo Qwen3.8-27B de Alibaba Cloud. No es un modelo completo, sino la conversión al ecosistema MLX del LoRA que harness-hub entrenó por refuerzo (AsyncGRPO en TRL) para convertir a Qwen3.8-27B en el motor del agente de programación OpenCode. El adaptador tiene rango 32, escala 2.0 (alpha 64) y se aplica sobre las proyecciones q, k, v y o de las 16 capas de atención completa y sobre gate, up y down de las 64 capas del transformer.

El interés practico del artefacto es doble. Por un lado, permite ejecutar el comportamiento de agente de OpenCode sobre Apple Silicon sin necesidad de fusionar pesos: se carga un build MLX de Qwen3.8-27B y se activa o desactiva el adaptador según convenga. Por otro, el autor reporta mejoras sustanciales sobre el modelo base en tareas de ingeniería de software y terminal, medidas con el pensamiento desactivado, lo que reduce el coste en tokens de forma notable.

El repositorio pesa 638 MB y contiene únicamente los pesos del LoRA en float32 transpuestos al layout de mlx-lm, junto con la plantilla de chat. Requiere mlx-lm 0.32.2 o superior y un build MLX del modelo base, como mlx-community/Qwen3.8-27B-4bit. La licencia es Apache-2.0, heredada de Qwen3.8-27B y del adaptador original de harness-hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B; formato mlx-lm |
| Parametros totales | No disponible (el adaptador pesa 638 MB en float32; el modelo base Qwen3.8-27B tiene 27B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | El adaptador se distribuye en float32; los builds fusionados del autor ofrecen 3, 4, 6 y 8 bits más bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en layout mlx-lm (adaptador); los builds fusionados están en formato MLX |
| Rango del LoRA | 32 |
| Escala / alpha | 2.0 / 64 |
| Modulos adaptados | q, k, v, o de las 16 capas de atención completa; gate, up, down de las 64 capas |
| Tamano del repositorio | 0.7 GB |
| Libreria | mlx (mlx-lm >= 0.32.2) |
| Modelo base | harness-hub/Qwen3.8-27B-opencode-adapted (revision b4171c0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con escala 2.0 aplicado sobre un transformer Qwen3.8-27B. Los módulos objetivo son las proyecciones de atención q, k, v y o de las 16 capas con atención completa, y las proyecciones gate, up y down de las 64 capas del modelo. En total se generan 256 módulos LoRA. NetProjects verificó que, al cargarlo en mlx-lm, la actualización de cada módulo equivale exactamente a 2.0 · B @ A del fichero original de harness-hub, es decir, es una conversión fiel de layout y no un reentrenamiento.

El entrenamiento del LoRA original corrió a cargo de harness-hub mediante aprendizaje por refuerzo con AsyncGRPO en TRL, con el objetivo de especializar el modelo como motor del agente OpenCode en tareas de ingeniería de software y de terminal. No se detallan en la información disponible el volumen de tokens, la composición del dataset ni si hubo fases adicionales de SFT o DPO; la model card remite a la ficha del adaptador original para el método y los datos completos. La innovación destacable no está en la arquitectura, sino en el efecto del entrenamiento: con el pensamiento desactivado, el modelo adaptado iguala al base con pensamiento a máximo esfuerzo generando aproximadamente una sexta parte de los tokens.

## Capacidades

- Generación de texto conversacional multi-turno sobre el modelo base Qwen3.8-27B.
- Especialización en tareas de agente de programación: edición de código, resolución de issues y operaciones en terminal.
- Soporte de tool calling y function calling; el autor verificó que el modelo con el adaptador produce tool calls bien formadas con el pensamiento desactivado.
- Razonamiento multi-paso orientado a agentes, con modo de pensamiento configurable mediante la plantilla de chat (enable_thinking).
- Procesamiento de imagen y texto según el pipeline declarado image-text-to-text, heredado del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con el agente OpenCode mediante mlx_lm.server.
- Conmutación del adaptador sin cambiar de modelo base, lo que permite alternar entre comportamiento general y comportamiento de agente.

## Casos de uso

- Agente de programación en local sobre macOS: cargando el adaptador sobre mlx-community/Qwen3.8-27B-4bit y sirviéndolo con mlx_lm.server, se obtiene un agente compatible con OpenCode que resuelve tareas de edición y terminal sin salir del portátil.
- Resolución automática de issues en repositorios: el adaptador está entrenado específicamente para SWE-bench Pro, de modo que encaja en flujos que reciben un issue y un árbol de código y deben producir un parche.
- Automatización de operaciones en terminal: para tareas de Terminal-Bench, el modelo adaptado genera comandos y secuencias de shell con mayor tasa de éxito que el base, útil en scripts de mantenimiento y diagnóstico.
- Asistente de CI/CD con tool calling: integrado en un servidor mlx_lm, puede invocar herramientas de build, test y despliegue dentro de un pipeline, con la ventaja de que el modo sin pensamiento reduce el coste por invocación.
- Prototipado de agentes en Apple Silicon: investigadores que quieran evaluar políticas de agente sin GPU dedicada pueden alternar el adaptador on/off sobre el mismo base para comparar comportamientos.
- Atención al cliente técnica: con contexto multi-turno y capacidad de invocar herramientas de consulta, puede gestionar conversaciones de soporte que requieran leer documentación o ejecutar comprobaciones.
- Evaluación comparativa de LoRA: al ser una conversión verificada del adaptador de harness-hub, sirve como referencia para medir el efecto del RL sobre un mismo modelo base en formato MLX.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador original, medidos bajo OpenCode con el pensamiento desactivado:

| Benchmark | Modelo base | Con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 35.3% | 51.0% |
| Terminal-Bench 2.1 | 46.4% | 52.4% |

Calidad de los builds fusionados publicados por NetProjects, comparados con bf16:

| Build | Tamano | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX-6bit (recomendado) | 23.1 GB | 98.7% | 0.0014 |
| MLX-8bit | 30.0 GB | 99.2% | 0.0004 |
| MLX-4bit | 16.3 GB | 96.7% | 0.0203 |
| MLX-3bit | 13.8 GB | 93.4% | 0.0812 |
| MLX-bf16 | 55.6 GB | referencia | referencia |

Verificación funcional del adaptador: cargado sobre mlx-community/Qwen3.8-27B-4bit en un MacBook Pro M5 Max (128 GB) con mlx 0.32.4 y mlx-lm 0.32.2, produjo una tool call bien formada y superó 3 de 3 tareas cortas de programación.

## Requisitos de hardware

- El adaptador por sí solo ocupa 638 MB, pero requiere cargar un build MLX completo de Qwen3.8-27B.
- VRAM o memoria unificada estimada según el build del base: unos 16.3 GB en 4 bits, 23.1 GB en 6 bits, 30.0 GB en 8 bits y 55.6 GB en bf16, más el espacio del adaptador y del contexto.
- En Apple Silicon, encaja en equipos con memoria unificada de 24 GB o más en 4 bits; 32 GB o más para 6 bits; 48 GB o más para 8 bits. El autor lo validó en un M5 Max de 128 GB.
- GPU dedicadas: no se documentan requisitos para CUDA, ya que el formato es MLX y está pensado para Apple Silicon. Para NVIDIA habría que recurrir al adaptador original de harness-hub en formato PEFT.
- Despliegue: mlx-lm (generate, API de Python o mlx_lm.server). No aplica llama.cpp, Ollama, vLLM ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que los builds fusionados son ligeramente más rápidos que la combinación base más adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-MLX-adapter (este) | LoRA sobre 27B | No disponible | Agente de código y terminal | Apache-2.0 | MLX |
| harness-hub/Qwen3.8-27B-opencode-adapted | LoRA sobre 27B | No disponible | Agente de código y terminal | Apache-2.0 | PEFT |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | 27B fusionado | No disponible | Agente de código y terminal | Apache-2.0 | MLX |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Propósito general | Apache-2.0 | Safetensors |

La diferencia principal frente al adaptador original de harness-hub es el formato: este está transpuesto al layout de mlx-lm y verificado módulo a módulo. Frente a los builds fusionados del mismo autor, la ventaja es la flexibilidad de activar y desactivar el LoRA sobre un único base; la desventaja es un ligero coste de rendimiento y la necesidad de gestionar dos artefactos.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un build MLX de Qwen3.8-27B no se puede ejecutar.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA sin reconvertir al formato PEFT original.
- El adaptador está especializado en tareas de agente de programación; su uso como modelo conversacional general puede degradar el comportamiento respecto al base.
- Los benchmarks reportados provienen del autor del adaptador original (harness-hub) y se midieron bajo OpenCode con el pensamiento desactivado; no hay evaluación independiente en la información disponible.
- El modo de pensamiento debe permanecer desactivado para reproducir los resultados publicados; activarlo cambia el perfil de latencia y tokens.
- Riesgo de alucinación inherente al modelo base, especialmente en la generación de parches de código y comandos de terminal que deben validarse antes de ejecutarse en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: no disponibles; la ficha del adaptador no documenta cobertura lingüística.
- La licencia Apache-2.0 permite uso comercial, pero el aviso NOTICE obliga a mantener la atribución a harness-hub y al equipo de Qwen (Alibaba Cloud).
- NetProjects declara no estar afiliado a Hugging Face, harness-hub ni Alibaba; el soporte del artefacto depende del publicador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-adapter
- Adaptador original de harness-hub: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Build fusionado 6 bits (recomendado): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build fusionado 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build fusionado 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build fusionado 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build fusionado bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Agente OpenCode: https://opencode.ai
- Perfil del publicador en Hugging Face: https://huggingface.co/netprojects
- Sitio web del publicador: https://netprojects.com
