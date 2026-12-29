# Xylolabs/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus-35BA3B-GGUF es la distribucion cuantizada en formato GGUF del modelo Agent-Venus-35BA3B, desarrollado por inclusionAI (Venus Team, Ant Group) y empaquetada por Xylolabs para su uso con llama.cpp. El modelo original es un agente multimodal de arquitectura mixta de expertos (MoE) disenado para operar con herramientas, archivos, navegadores, aplicaciones de escritorio e imagenes; esta version permite ejecutarlo localmente en GPU de consumo con distintos niveles de compresion.

La ficha se centra en la version cuantizada publicada el 28 de diciembre de 2026, que incluye pesos en siete cuantizaciones (de Q6_K a IQ2_M) y una tabla de divergencia KL frente a los pesos BF16 originales para medir la perdida de calidad. El repositorio ocupa 253,8 GB en total y los pesos completos suman aproximadamente 56.400 millones de parametros en el Hub, aunque la denominacion 35BA3B sugiere unos 35.000 millones de parametros totales y 3.000 millones activos por token, dato no confirmado en la informacion disponible.

Es relevante por combinar un modelo agente multimodal de gran tamano con opciones de despliegue local en tarjetas de 24 GB (Q3_K_M con contexto de 32K) hasta 48 GB (Q6_K con 256K), bajo licencia Apache 2.0 y con integracion directa en llama-server mediante flags de Jinja y accesorios de proyector de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal (image-text-to-text); detalles de la arquitectura interna no disponibles |
| Parametros totales | 35BA3B (aprox. 35.000 millones segun nomenclatura); el Hub reporta 56.376.690.560 como parametros de pesos completos; dato contradictorio, no confirmado |
| Parametros activos | 3BA3B (aprox. 3.000 millones activos por token, segun nomenclatura); no confirmado en la informacion disponible |
| Longitud de contexto | Hasta 256K segun tabla de hardware (con Q6_K y 48 GB); 64K con Q5_K_M y 32K con Q3_K_M |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M (con imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh); el repositorio incluye etiqueta ar para arabe, no confirmado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en formato no disponible (probablemente safetensors del modelo base) |
| Tamano del repo | 253,8 GB |
| Modelo base | inclusionAI/Agent-Venus-35BA3B |
| Libreria | gguf |
| Tags | gguf, llama.cpp, quantized, qwen4, agent, tool-use, computer-use, image-text-to-text, conversational, imatrix |

## Arquitectura y entrenamiento

El modelo base Agent-Venus-35BA3B pertenece a una familia de agentes multimodales MoE desarrollada por el Venus Team de Ant Group, orientada a tareas con herramientas, archivos, navegadores y aplicaciones de escritorio. La model card upstream menciona el entrenamiento para completar tareas de forma eficiente respetando el alcance de la solicitud del usuario, dentro de un enfoque que titulan "Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence". No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La version publicada por Xylolabs es una cuantizacion con calibracion imatrix para llama.cpp. El autor incluye una tabla de divergencia KL frente a los pesos BF16 originales sobre ocho textos (WikiText-2, chat, held-out, llamadas a herramientas, respuestas propias, codigo, Python y documentos largos), con valores de calidad medidos y comparados contra cuantizaciones de terceros con el mismo nombre. La model card indica que la carga de llama-server con `--jinja` activa tambien el proyector de imagenes, y que el modo de razonamiento puede desactivarse mediante `"chat_template_kwargs": {"enable_thinking": false}`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Uso de herramientas y llamadas a funciones (tool calling).
- Operacion con archivos, navegadores y aplicaciones de escritorio (computer-use).
- Razonamiento de multiples pasos orientado a agentes.
- Modo de razonamiento activable o desactivable mediante etiquetas think en el template de chat.
- Integracion con agentes de programacion mediante instrucciones de inicio rapido.
- Compatible con endpoints y con llama.cpp (llama-server).

## Casos de uso

- Automatizacion de escritorio y computer-use: el modelo puede controlar aplicaciones de escritorio (el proyecto incluye una skill CUA con comprobaciones de herramientas y demo de clics en macOS) gracias a su entrenamiento especifico en computer-use y vision.
- Agente de navegador: permite tareas de navegacion y extraccion de informacion combinando tool calling y contexto de hasta 256K con Q6_K para mantener el historial de paginas y acciones.
- Asistente de codigo con acceso a herramientas: integrable en flujos de agentes de programacion que le pasan el prompt de inicio rapido del repositorio, con soporte de llamadas a funciones y archivos.
- Atencion al cliente multimodal: conversaciones multi-turno con imagenes adjuntas (capturas, documentos) y contexto de 32K a 256K segun la cuantizacion desplegada.
- Analisis de documentos largos: el contexto de 256K con Q6_K permite procesar documentacion extensa junto con imagenes y llamadas a herramientas para resumir o consultar.
- Despliegue local en estaciones de trabajo: con Q3_K_M cabe en una GPU de 24 GB con 32K de contexto, adecuado para prototipos y entornos sin acceso a la nube.
- Automatizacion de tareas administrativas: combinando tool calling con archivos y navegador para rellenar formularios, organizar ficheros o consultar sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente metricas de calidad de cuantizacion: divergencia KL media frente a BF16 sobre ocho textos y tasa de coincidencia top-1.

| Cuantizacion | Tamano fichero | En GPU | KL medio (aprox.) | Top-1 |
|---|---:|---:|---:|---:|
| Q6_K | 52,678 GB | 29,440 GB | 0,073 (media de 8 textos) | 92,74% |
| Q5_K_M | 43,133 GB | 26,631 GB | 0,080 | 92,25% |
| Q4_K_M | 35,763 GB | 23,293 GB | 0,106 | 90,94% |
| IQ4_XS | 32,544 GB | 20,073 GB | 0,131 | 89,65% |
| Q3_K_M | 31,441 GB | 19,034 GB | 0,149 | 88,55% |
| IQ3_XXS | 29,205 GB | 16,798 GB | 0,184 | 87,02% |
| IQ2_M | 27,169 GB | 14,762 GB | 0,272 | 84,59% |

Nota: los valores medios de KL son calculados a partir de los ocho textos publicados en la model card. El autor compara ademas contra cuantizaciones de terceros con el mismo nombre: su Q6_K tiene mayor KL con un 5% menos de memoria de GPU; en Q5_K_M el de terceros tiene menor media (0,0790 frente a 0,0803) con 5% menos de memoria; IQ4_XS queda practicamente empatado (0,1302 frente a 0,1313); y en Q4_K_M, Q3_K_M, IQ3_XXS e IQ2_M los de Xylolabs tienen menor KL con un 9-14% mas de memoria de GPU.

## Requisitos de hardware

- VRAM estimada para inferencia segun tabla del autor: 24 GB con Q3_K_M y contexto de 32K; 32 GB con Q5_K_M y 64K; 48 GB con Q6_K y 256K.
- En GPU de 24 GB (p. ej. RTX 4090 o RTX 3090) cabe Q3_K_M con 32K de contexto; IQ2_M (14,762 GB en GPU) e IQ3_XXS (16,798 GB) tambien caben con margen para el contexto y la tabla de n-gramas en memoria host.
- En GPU de 48 GB (A6000, L40S) o 80 GB (A100, H100) se puede usar Q6_K con contexto completo de 256K; con 32 GB (A40, RTX 5090) Q5_K_M a 64K.
- Opciones de despliegue: llama.cpp `b13681` o posterior mediante `llama-server -hf Xylolabs/Agent-Venus-35BA3B-GGUF:Q4_K_M --jinja -ngl 99 --temp 1.0 --top-p 0.95 --top-k 20`. No se mencionan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota: llama.cpp mantiene la tabla de n-gramas en memoria host; la columna "en GPU" indica solo el peso en tarjeta grafica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-GGUF (Xylolabs) | 35BA3B (MoE, ~56,4B pesos reportados por Hub) | Hasta 256K (Q6_K) | Apache 2.0 | Hugging Face, llama.cpp | Cuantizaciones con imatrix y metricas KL publicadas |
| Agent-Venus-35BA3B (original inclusionAI) | 35BA3B | No disponible | Apache 2.0 | Hugging Face (BF16) | Modelo base multimodal MoE de Ant Group |
| Agent-Venus-125BA6B (inclusionAI) | 125BA6B | No disponible | Apache 2.0 | Hugging Face | Version mayor de la misma familia; no cuantizada en este repo |
| Cuantizaciones de terceros con el mismo nombre | Igual al base | Igual al base | Apache 2.0 | No especificado | El autor las compara en KL y memoria en su model card |

No se dispone de datos de benchmarks comparativos con modelos de la competencia en la informacion disponible.

## Limitaciones y advertencias

- La discrepancia entre la nomenclatura 35BA3B y los 56.376.690.560 parametros de pesos reportados por el Hub sugiere que la cifra de parametros totales puede no corresponder a los pesos completos o que la nomenclatura es aproximada; conviene verificar con el modelo base antes de planificar recursos.
- Idiomas oficialmente soportados: ingles y chino. El repo incluye etiqueta `ar` (arabe) no confirmada en la model card; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado; no se publican benchmarks de fiabilidad en tareas de agente o computer-use.
- Las cuantizaciones bajas (IQ2_M, IQ3_XXS) presentan divergencia KL considerablemente mayor (0,272 y 0,184) y tasas top-1 de 84,59% y 87,02%; pueden degradar especialmente llamadas a herramientas (KL 0,7664 en IQ2_M en ese dominio).
- La cuantizacion Q5_K_M de Xylolabs tiene mayor KL medio que la de terceros (0,0803 frente a 0,0790), y Q6_K tambien es peor en calidad que la de terceros con 5% menos de memoria; no es la opcion optima en esas dos cuantizaciones.
- Requiere llama.cpp b13681 o superior y `--jinja` para cargar el proyector de imagenes; versiones anteriores pueden no soportar el modelo.
- El modo de razonamiento (etiquetas think) esta activado por defecto; debe desactivarse explicitamente si se busca menor latencia.
- Licencia Apache 2.0 con cambios del cuantizador listados en NOTICE; revisar dicho fichero antes de redistribuir.
- No se reportan tasas de alucinacion, sesgos ni evaluaciones de seguridad especificas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Version 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clics en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Benchmark detallado del cuantizador: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF/blob/main/accuracy-by-size.csv
- Model card del modelo base fijada: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README.md
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
