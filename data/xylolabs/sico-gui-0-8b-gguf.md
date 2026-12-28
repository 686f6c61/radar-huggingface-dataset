# Xylolabs/Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Sico-GUI-0.8B de Microsoft, un agente GUI para Android que observa la pantalla del telefono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La ficha corresponde a la conversion y cuantizacion publicada por Xylolabs para su uso en llama.cpp, con 752.393.024 parametros en los metadatos del Hub y una longitud de contexto de 262.144 tokens en el modelo original.

El modelo parte de Qwen3.5-0.8B y se afina mediante siete rondas de co-evolucion datos-modelo dentro del proyecto Sico de Microsoft Research, un bucle cerrado en el que las interacciones del modelo generan nuevos datos de entrenamiento que refinan la siguiente iteracion. La relevancia practica de esta version GGUF radica en que permite ejecutar un agente GUI multimodal de 0,8B en GPU de consumo: el autor indica que la cuantizacion Q8_0 cabe en una GPU de 8 GB con 32K de contexto, y las cuantizaciones Q2_K a Q4_K_M ocupan entre 0,34 GB y 0,51 GB.

La publicacion incluye proyecciones multimodales (`mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`), cuantizacion con OBS/GPTQ e imatrix, y metricas de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado. La licencia es MIT, tanto en el modelo base como en la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto); base Qwen3.5-0.8B |
| Parametros totales | 752.393.024 (metadatos del Hub; la model card indica 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (modelo original); Q8_0 cabe en 8 GB con 32K |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyecciones mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repo de 4,6 GB con multiples ficheros |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un modelo de lenguaje multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. Produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Esta entrenado sobre Qwen3.5-0.8B y se ha afinado durante siete rondas de co-evolucion datos-modelo, un esquema en el que un modelo mas fuerte explora trayectorias adicionales que alimentan la siguiente ronda de datos y refinamiento del modelo. El entrenamiento se llevo a cabo entre septiembre y noviembre de 2026 con 8 x NVIDIA H20 durante 1,5 dias en total repartidos entre las siete rondas.

La version GGUF ha sido convertida y cuantizada por Xylolabs con OBS/GPTQ e imatrix a partir del checkpoint `38c4a817a311` de microsoft/Sico-GUI-0.8B, e incluye los ficheros de proyeccion multimodal necesarios para el pipeline `image-text-to-text` en llama.cpp. No se especifica en la informacion disponible si hubo RLHF o DPO, ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension de la tarea en texto.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer, en un bloque de llamada a herramienta con JSON etiquetado en XML.
- Razonamiento de varios pasos con bloque de razonamiento y resumen de paso antes de cada accion.
- Soporte de tool calling / function calling mediante el formato de accion JSON.
- Comportamiento de agente multi-paso: la entrada incluye resumenes de pasos previos para mantener el estado de la tarea.
- Contexto largo de hasta 262.144 tokens en el modelo original.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo interpreta la captura actual y emite acciones tap/type/scroll para recorrer flujos de la aplicacion, integrándose en un arnes de pruebas que ejecuta las acciones y realimenta nuevas capturas.
- Asistentes de accesibilidad en dispositivo: con cuantizaciones Q4_K_M (0,51 GB) o Q8_0 (0,81 GB) puede ejecutarse en un telefono o en un equipo de gama media para traducir instrucciones en lenguaje natural a secuencias de toques guiadas.
- Automatizacion de tareas repetitivas en movil (formularios, ajustes, navegacion entre menus): el modelo mantiene el estado mediante los resumenes de pasos previos y el contexto largo de hasta 262.144 tokens.
- Agentes GUI en entornos con recursos limitados: al caber Q8_0 en una GPU de 8 GB con 32K de contexto, permite desplegar agentes de pantalla en estaciones de trabajo modestas mediante `llama-server`.
- Investigacion en co-evolucion datos-modelo: el modelo sirve como punto de partida para experimentos de generacion de trayectorias y refinamiento iterativo en el dominio GUI.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas por cuantizacion permiten seleccionar el compromiso tamano-fidelidad adecuado para un pipeline concreto (por ejemplo, IQ3_M con 0,42 GB y 79,42% de top-1 frente a Q6_K con 0,66 GB y 95,48%).
- Ejecucion local mediante `llama-server -hf Xylolabs/Sico-GUI-0.8B-GGUF:Q4_K_M --jinja` para prototipado rapido de agentes GUI sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q2_K | 0,34 GB | 0,536734 | 64,08% | 0,706117 | 0,575063 | 63,85% |
| Xylolabs IQ3_M | 0,42 GB | 0,135497 | 79,42% | 0,163428 | 0,148101 | 80,64% |
| Xylolabs IQ4_XS | 0,46 GB | 0,068383 | 86,08% | 0,082904 | 0,083923 | 85,23% |
| Xylolabs IQ4_NL | 0,50 GB | 0,046938 | 88,28% | 0,056565 | 0,051812 | 87,55% |
| Xylolabs Q4_K_M | 0,51 GB | 0,043878 | 88,33% | 0,053341 | 0,047594 | 87,90% |
| Xylolabs Q5_K_M | 0,61 GB | 0,011791 | 93,52% | 0,014697 | 0,013062 | 93,79% |
| Xylolabs Q6_K | 0,66 GB | 0,005004 | 95,48% | 0,005927 | 0,005884 | 95,80% |
| Xylolabs Q8_0 | 0,81 GB | 0,002164 | 97,23% | 0,002476 | 0,002741 | 96,92% |

## Requisitos de hardware

- VRAM estimada para inferencia: el peso cuantizado va de 0,34 GB (Q2_K) a 0,81 GB (Q8_0), a lo que hay que sumar la proyeccion multimodal (`mmproj-BF16.gguf` o `mmproj-Q8_0.gguf`) y la cache KV para el contexto deseado.
- El autor indica que Q8_0 cabe en una GPU de 8 GB con 32K de contexto.
- El resto de cuantizaciones (Q2_K a Q6_K) son compatibles con GPU de consumo de 4-6 GB si se reduce el contexto.
- GPU recomendadas: NVIDIA H200 (entorno de medida del autor), H20 (entrenamiento); para inferencia basta cualquier GPU consumer con soporte de llama.cpp (`-ngl 99`), como RTX 3060 de 8 GB o superiores.
- Opciones de despliegue: llama.cpp via `llama-server`, con soporte `--jinja`; el autor enlaza una guia de Model Zoo. Tambien es compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-0.8B-GGUF (Xylolabs) | 752.393.024 | 262.144 (modelo original) | GGUF cuantizado con mmproj | MIT | Version cuantizada de microsoft/Sico-GUI-0.8B |
| Sico-GUI-0.8B (Microsoft) | 0,8B | 262.144 | Pesos originales (no GGUF) | MIT | Checkpoint base multimodal para Android |
| Sico-GUI-2B (Microsoft) | 2B | no disponible | Pesos originales | MIT | Mismo proyecto y familia, mayor tamano |
| Sico-GUI-4B / 9B (Microsoft) | 4B y 9B | no disponible | Pesos originales | MIT | Variantes de mayor tamano de la familia Sico-GUI |

No se dispone de datos de rendimiento comparativo frente a otros agentes GUI en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan en la model card.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un agente que emite acciones JSON sobre capturas, una accion mal formulada puede ejecutar toques no deseados, por lo que se recomienda validacion y limites en el arnes.
- Dominio acotado: el modelo esta entrenado para GUI de Android, no para escritorio ni web ni para tareas generales de vision.
- Idiomas: no disponible; la model card no detalla cobertura linguistica.
- Restricciones de licencia: MIT, permite uso comercial con atribucion de aviso de licencia; los pesos derivan de microsoft/Sico-GUI-0.8B y de Qwen/Qwen3.5-0.8B, por lo que conviene revisar la licencia de la base.
- Las cuantizaciones Q2_K e IQ3_M degradan notablemente la fidelidad (top-1 de 64,08% y 79,42% en WikiText-2); para produccion se recomienda Q5_K_M o superior.
- El contexto indicado (262.144 tokens) corresponde al modelo original; el contexto efectivo en GGUF depende de la VRAM disponible.
- La proyeccion multimodal requiere cargar el fichero `mmproj` correspondiente; sin el, el modelo no procesa imagenes.
- No se ha publicado informacion sobre latencia, throughput ni comportamiento en dispositivos fisicos Android.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-GGUF
- Hugging Face (modelo base): https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base de la familia Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Codigo del arnes Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Publicacion Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
