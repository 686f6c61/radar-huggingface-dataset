# Xylolabs/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Sico-GUI-4B de Microsoft Research, un agente GUI para Android que observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo base deriva de Qwen3.5-4B y se ha afinado a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las interacciones del agente alimentan la siguiente iteracion de entrenamiento.

Esta publicacion, mantenida por Xylolabs, ofrece cuantizaciones OBS/GPTQ para llama.cpp en un rango que va de IQ2_M (1,58 GB) a Q8_0 (4,48 GB), junto con los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`. Con 4.205.751.296 parametros y una ventana de contexto de 262.144 tokens, el modelo esta pensado para ejecutar agentes GUI en hardware modesto, incluidas GPU de consumo, sin depender de APIs externas.

Su relevancia actual radica en que permite desplegar localmente un agente de automatizacion movil con licencia MIT, algo poco habitual en modelos de esta categoria, y en que el repositorio publica curvas de degradacion por cuantizacion (KL frente a BF16) que facilitan elegir el compromiso tamano/precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto) |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj-BF16 y mmproj-Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML. Parte de Qwen3.5-4B y fue entrenado entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias repartidos en siete rondas.

La innovacion principal es el esquema de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando nuevas tareas y datos de entrenamiento para la ronda siguiente. La cuantizacion de esta publicacion se realizo con OBS/GPTQ e incluye matrices de importancia (imatrix), con proyectores multimodales separados en BF16 y Q8_0 para llama.cpp.

## Capacidades

- Percepcion visual de interfaces Android a partir de capturas de pantalla.
- Generacion de acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de razonamiento explicito y resumen de paso antes de cada accion.
- Soporte de tool calling / function calling mediante el formato de accion JSON del agente.
- Ejecucion de agentes de extremo a extremo con memoria de pasos anteriores en el contexto.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente puede recorrer flujos de UI a partir de capturas y emitir acciones tap/type/scroll, sustituyendo scripts fragiles basados en coordenadas o selectores.
- Asistentes de accesibilidad movil: interpretar la pantalla actual y ejecutar tareas dictadas en lenguaje natural (abrir ajustes, enviar un mensaje, navegar por menus) para usuarios con dificultades motoras.
- RPA movil en empresa: automatizar tareas repetitivas en apps sin API publica, con el modelo desplegado en local para no enviar capturas de pantalla a servicios externos.
- Agentes autonomos en dispositivos edge: la cuantizacion Q4_K_M (2,73 GB) permite ejecutar el agente en un portatil o en un servidor pequeno con llama.cpp, manteniendo la privacidad de las capturas.
- Generacion de datos sinteticos de interaccion: usar el modelo para producir trayectorias etiquetadas que alimenten el entrenamiento de otros agentes GUI o el propio bucle de co-evolucion.
- Evaluacion de interfaces: analizar pantallas y detectar pasos necesarios para completar una tarea, como base para auditorias de usabilidad o de flujos de onboarding.
- Investigacion en agentes multimodales: el contexto de 262.144 tokens y el formato de accion estructurado facilitan experimentos de planificacion a largo plazo sobre tareas moviles.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad frente a BF16 en NVIDIA H200 con `llama.cpp` (`-ngl 99`) sobre WikiText-2, chat y texto held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 1,58 GB | 0,323347 | 72,92% | 0,326866 | 0,302638 | 75,40% | 5/7 |
| IQ3_XXS | 1,90 GB | 0,147295 | 81,84% | 0,162959 | 0,136951 | 83,37% | 7/7 |
| IQ3_XS | 1,97 GB | 0,132618 | 82,78% | 0,146472 | 0,121225 | 84,30% | 6/7 |
| Q3_K_M | 2,07 GB | 0,102208 | 84,76% | 0,114052 | 0,097359 | 85,22% | 6/7 |
| IQ3_M | 2,26 GB | 0,082597 | 86,00% | 0,097127 | 0,075497 | 86,96% | 6/7 |
| IQ4_XS | 2,43 GB | 0,036981 | 90,90% | 0,047838 | 0,034470 | 91,13% | 6/7 |
| IQ4_NL | 2,71 GB | 0,031695 | 91,78% | 0,036927 | 0,026775 | 92,22% | 6/7 |
| Q4_K_M | 2,73 GB | 0,027114 | 92,21% | 0,032966 | 0,023646 | 92,85% | 6/7 |
| Q5_K_M | 3,28 GB | 0,007478 | 95,94% | 0,014745 | 0,006645 | 96,08% | 6/7 |
| Q6_K | 3,68 GB | 0,003774 | 97,18% | 0,006540 | 0,002962 | 97,12% | 6/7 |
| Q8_0 | 4,48 GB | 0,001720 | 98,13% | 0,004830 | 0,001417 | 98,23% | 6/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB (IQ2_M, 1,58 GB de pesos) y 5-6 GB (Q8_0, 4,48 GB de pesos), mas el proyector mmproj (Q8_0 o BF16) y la cache KV; con contexto de 262.144 tokens la cache KV puede dominar el consumo.
- GPU recomendadas para produccion: NVIDIA H200 (usada en las mediciones oficiales), A100/H100 para lotes grandes; H20 fue la plataforma de entrenamiento.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o mas usando Q4_K_M o inferiores; IQ4_XS (2,43 GB) es un buen compromiso para 6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/Sico-GUI-4B-GGUF:Q4_K_M --mmproj mmproj-Q8_0.gguf --jinja`), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles; las mediciones publicadas solo cubren fidelidad (KL y top-1) en H200 con `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B-GGUF (esta ficha) | 4B | 262.144 | Agente GUI Android multimodal | MIT | GGUF en Hugging Face |
| Sico-GUI-2B | 2B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face (familia Sico) |
| Sico-GUI-9B | 9B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face (familia Sico) |
| Sico-GUI-0.8B | 0,8B | no disponible | Agente GUI Android multimodal | MIT | Hugging Face (familia Sico) |
| Qwen3.5-4B (base) | 4B | no disponible | LM multimodal generalista | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros agentes GUI (por ejemplo, de familias como OS-Atlas o UI-TARS) en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en GUI Android; su rendimiento fuera de ese dominio (texto general, escritorio, iOS) no esta documentado.
- Riesgo de alucinacion de acciones: al emitir acciones JSON sobre capturas, puede generar taps o textos incorrectos si la pantalla es ambigua o el texto es pequeno; conviene validar el esquema de accion antes de ejecutarla.
- Idiomas soportados no disponibles: no se especifica cobertura multilingue, por lo que en produccion con usuarios no angloparlantes hay que verificar el comportamiento.
- Contexto efectivo: aunque la ventana es de 262.144 tokens, el consumo de VRAM de la cache KV a esa longitud puede ser prohibitivo en GPU de consumo.
- Cuantizaciones agresivas: IQ2_M e IQ3_XXS degradan notablemente la fidelidad (KL 0,32 y 0,15 frente a 0,0017 en Q8_0); para tareas de agente se recomienda Q4_K_M o superior.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base Qwen3.5-4B puede tener condiciones propias que conviene revisar antes de redistribuir.
- Dependencia de llama.cpp: el despliegue con vision requiere pasar el `mmproj` correcto y la bandera `--jinja`; omitirlos rompe el formato de tool calling.
- Fechas de publicacion futuras en los metadatos (creado en diciembre de 2026): verificar la vigencia de los artefactos antes de fijar una version en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmarks completos: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF/blob/main/BENCHMARKS.md
