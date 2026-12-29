# Xylolabs/Agent-Venus-35BA3B-EXL3-5.0bpw

## Resumen

Agent-Venus-35BA3B-EXL3-5.0bpw es una cuantizacion EXL3 de 5.0 bits por peso (bpw) del modelo inclusionAI/Agent-Venus-35BA3B, un agente multimodal de tipo mixture-of-experts (MoE) creado por el equipo Venus de Ant Group. El modelo original esta disenado para tareas agenticas: uso de herramientas, manejo de archivos, navegacion web y control de aplicaciones de escritorio. Esta version cuantizada, publicada por Xylolabs, conserva el vision tower y la cabeza MTP del modelo original y se distribuye en formato EXL3 para su uso con TabbyAPI.

La relevancia de esta ficha radica en que permite ejecutar un modelo agente MoE de ~35B parametros totales (con 3B activos, segun la nomenclatura A3B) en una GPU de 32 GB. Segun la model card del cuantizador, con 32.768 tokens de contexto consume 24,2 GiB de memoria GPU y genera 156 tokens por segundo en una NVIDIA H200 en un modelo comparable (EXL3 5.0 bpw). El repositorio ocupa 45,6 GB e incluye una tabla de n-gramas de 20,8 GB que se lee desde disco.

La licencia Apache-2.0, heredada del modelo base, permite uso comercial. El modelo esta etiquetado para ingles y chino, con soporte de imagen-texto a texto (pipeline image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (tag qwen4_moe), con vision tower y cabeza MTP |
| Parametros totales | 35B (arquitectura; metadatos del Hub: 12.367.027.840 parametros de pesos) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en TabbyAPI) |
| Tipos de cuantizacion | EXL3 5.0 bits por peso (exl3, 5-bit) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

Agent-Venus-35BA3B es un modelo de mezcla de expertos (MoE) multimodal disenado para tareas agenticas. El tag "qwen4_moe" indica que el modelo base de la familia Qwen4 se utiliza como punto de partida. La version cuantizada de esta ficha conserva el vision tower, lo que permite procesar entradas de imagen junto a texto, y la cabeza MTP (multi-token prediction) del modelo original. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El cuantizador Xylolabs publica una tabla comparativa de calidad entre cuantizaciones GGUF y EXL3 medidas como divergencia KL media respecto a BF16 sobre ocho textos. Para EXL3 5.0 bpw, el resultado es 0.0665 de KL media, 0.2891 en tool calls, 0.0341 en respuestas propias y 92.95% top-1, lo que la sitúa como la cuantizacion mas precisa de la tabla frente a Q6_K, Q5_K_M, Q4_K_M y otras. El modelo original se distribuye tambien en variante 125BA6B (125B totales, 6B activos).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento agente con tool calling y function calling.
- Uso de agentes multi-paso (multi-step reasoning).
- Computer use: control de aplicaciones de escritorio, navegacion web y manejo de archivos.
- Vision multimodal (image-text-to-text) mediante el vision tower conservado.
- Capacidad de desactivar el modo de pensamiento con `"chat_template_kwargs": {"enable_thinking": false}` (etiquetas think del modelo).
- Soporte en ingles y chino.
- Cabeza MTP para prediccion multi-token.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto y un modo de pensamiento desactivable para respuestas de baja latencia.
- Generacion y ejecucion de codigo mediante tool calling: puede integrarse en pipelines de CI/CD como agente que invoca funciones y consulta resultados.
- Automatizacion de tareas de escritorio: con la Computer Use Agent (CUA) Skill del proyecto, puede ejecutar clics y controles en macOS y otras plataformas.
- Navegacion web autonoma: extraccion y analisis de informacion en una ventana de contexto amplia para tareas de investigacion.
- Procesamiento de documentos e imagenes: el vision tower permite leer capturas o imagenes junto a texto para tareas de extraccion de datos.
- Agentes de desarrollo en local: desplegado en una GPU de 32 GB con TabbyAPI, permite ejecutar un agente MoE de 35B sin depender de APIs externas.
- Asistencia en idiomas en/zh: gestion de tareas bilingues sin modelos adicionales.

## Benchmarks y rendimiento

La model card del cuantizador publica una tabla de calidad de cuantizacion (divergencia KL media respecto a BF16, sobre ocho textos; menor es mejor):

| Cuantizacion | En GPU | Tamano | KL media | Tool calls | Respuestas propias | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K | 29,44 GB | 52,68 GB | 0,0749 | 0,3477 | 0,0320 | 92,74% |
| Xylolabs Q5_K_M | 26,63 GB | 43,13 GB | 0,0803 | 0,3526 | 0,0390 | 92,25% |
| **Xylolabs EXL3 5.0 bpw** | **24,75 GB** | **45,55 GB** | **0,0665** | **0,2891** | **0,0341** | **92,95%** |
| Xylolabs Q4_K_M | 23,29 GB | 35,76 GB | 0,1066 | 0,4239 | 0,0529 | 90,94% |
| Xylolabs EXL3 4.0 bpw | 20,55 GB | 41,35 GB | 0,0937 | 0,3593 | 0,0519 | 91,32% |
| Xylolabs IQ4_XS | 20,07 GB | 32,54 GB | 0,1313 | 0,4867 | 0,0678 | 89,65% |
| Xylolabs Q3_K_M | 19,03 GB | 31,44 GB | 0,1582 | 0,5690 | 0,0873 | 88,55% |
| Xylolabs IQ3_XXS | 16,80 GB | 29,20 GB | 0,1968 | 0,6462 | 0,1192 | 87,02% |
| Xylolabs IQ2_M | 14,76 GB | 27,17 GB | 0,2692 | 0,7664 | 0,1740 | 84,59% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para este modelo cuantizado; la model card del modelo base menciona 20 benchmarks de capacidad y 8 destacados en una figura, pero sin cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: 24,2 GiB de memoria GPU con 32.768 tokens de contexto (configuracion medida en TabbyAPI); los pesos en GPU de esta cuantizacion ocupan unos 24,75 GB.
- GPU recomendada: NVIDIA con 32 GB o mas de VRAM; la model card cita una NVIDIA H200 como referencia (156 tokens por segundo).
- Cabe en GPU consumer de 32 GB (por ejemplo, RTX 5090 o similar con 32 GB); no cabe en GPUs de 24 GB sin reducir contexto o usar una cuantizacion menor (EXL3 4.0 bpw ocupa 20,55 GB en GPU).
- La tabla de n-gramas de 20,8 GB se lee desde disco y no consume memoria GPU; se recomienda SSD.
- Opciones de despliegue: TabbyAPI (libreria exllamav3), con flags `--max-seq-len 32768 --cache-size 32768 --vision true`.
- Requisitos de entorno: Python 3.10 a 3.14, git y NVIDIA GPU de 32 GB.
- Throughput: 156 tokens por segundo en una NVIDIA H200 con 32.768 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-EXL3-5.0bpw | 35B totales / 3B activos | 32.768 | Apache-2.0 | EXL3, TabbyAPI | Cuantizacion de 5 bits del modelo base |
| inclusionAI/Agent-Venus-35BA3B (BF16) | 35B totales / 3B activos | No disponible | Apache-2.0 | safetensors | Modelo original, mayor huella de VRAM |
| inclusionAI/Agent-Venus-125BA6B | 125B totales / 6B activos | No disponible | Apache-2.0 | safetensors | Version mas grande de la familia |
| Xylolabs Agent-Venus-35BA3B-GGUF | 35B totales / 3B activos | 32.768 | Apache-2.0 | GGUF, llama.cpp | Cuantizaciones alternativas en llama.cpp |

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y chino; no hay indicacion de soporte para castellano.
- La tabla de n-gramas de 20,8 GB requiere almacenamiento en disco y un SSD para un rendimiento aceptable.
- La cuantizacion EXL3 es especifica de exllamav3/TabbyAPI; no es directamente compatible con llama.cpp, vLLM u Ollama.
- Licencia Apache-2.0 con NOTICE adicional: revisar el archivo NOTICE del repositorio para obligaciones de atribucion.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad adicionales en la informacion proporcionada; el modelo se posiciona en una frontera "Capability-Safety" pero no hay cifras detalladas.
- El modo de pensamiento (etiquetas think) esta activado por defecto y debe desactivarse explicitamente para reducir latencia.
- Requiere un commit concreto de TabbyAPI (`263a74089a418e02405573278d215287511dbe5d`) en el ejemplo de inicio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un cuantizacion reciente (creada el 2026-12-29).

## Enlaces

- [Hugging Face: Xylolabs/Agent-Venus-35BA3B-EXL3-5.0bpw](https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-EXL3-5.0bpw)
- [Modelo base: inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- [Modelo base 125BA6B](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B)
- [Version GGUF de Xylolabs](https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF)
- [Pagina del proyecto Agent-Venus](https://www.inclusion-ai.org/Agent-Venus/)
- [Repositorio GitHub Agent-Venus](https://github.com/inclusionAI/Agent-Venus/)
- [Informe tecnico (PDF)](https://arxiv.org/pdf/2612.39625)
- [Resultados completos](https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md)
- [Codebook](https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md)
- [Skill CUA de Agent-Venus](https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md)
- [Demo de clic macOS](https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo)
- [TabbyAPI](https://github.com/theroyallab/tabbyAPI)
- [Licencia Apache 2.0](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE)
