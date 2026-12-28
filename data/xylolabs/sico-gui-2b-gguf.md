# Xylolabs/Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B-GGUF es la version cuantizada en formato GGUF de Sico-GUI-2B, un modelo multimodal de tipo image-text-to-text desarrollado por Microsoft Sico y convertido por Xylolabs para su uso con llama.cpp. El modelo original es un agente GUI para Android de 2.000 millones de parametros, afinado a partir de Qwen3.5-2B, que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

La relevancia de esta publicacion reside en que traduce un modelo de agente GUI de 2B a cuantizaciones GGUF con calibracion OBS/GPTQ e imatrix, permitiendo ejecutarlo en GPU de consumo y entornos locales. Incluye proyecciones multimodales `mmproj` en BF16 y Q8_0, y el repositorio ocupa 11,6 GB en total entre todas las variantes.

El modelo hereda la licencia MIT del original y mantiene una ventana de contexto declarada de 262.144 tokens en la ficha del modelo base, lo que habilita historiales largos de interaccion con la interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (image + text -> text); base Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (metadatos del Hub); ficha del base: 2B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun ficha del modelo base) |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo de lenguaje decoder-only multimodal que acepta como entrada una tarea de usuario en texto, una captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento con resumen del paso seguido de un bloque de tool call con una accion JSON etiquetada en XML. Esta afinado a partir de Qwen3.5-2B mediante siete rondas de co-evolucion datos-modelo, el enfoque de Microsoft Sico en el que las trayectorias generadas por el modelo alimentan la siguiente ronda de datos de entrenamiento. El entrenamiento se realizo entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20, con 3,2 dias de computo total repartidos en las siete rondas. La fecha de publicacion del modelo base es el 4 de diciembre de 2026.

La version GGUF ha sido convertida y cuantizada por Xylolabs usando OBS/GPTQ con imatrix, y se evaluo contra BF16 en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado, midiendo divergencia KL y acuerdo top-1. La familia Sico-GUI incluye variantes de 0.8B, 2B, 4B y 9B.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla.
- Agente GUI para Android: emite acciones estructuradas tap, type, scroll, navigate y answer.
- Tool calling y function calling con salida JSON etiquetada en XML.
- Razonamiento multi-paso con resumenes de pasos previos entre iteraciones.
- Modo conversacional (tag `conversational` en el Hub) compatible con endpoints.
- Razonamiento explicito en bloque de pensamiento antes de la accion.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo recibe la captura de pantalla actual y el objetivo de la prueba, y emite la accion siguiente; su ventana de 262.144 tokens permite mantener el historial completo de pasos de una prueba larga.
- Asistentes de accesibilidad movil: traduce instrucciones en lenguaje natural a secuencias de acciones sobre la pantalla, con resumen de cada paso para auditabilidad.
- Agentes de automatizacion de tareas cotidianas en el telefono (navegacion, formularios, ajustes): pensado para ejecutarse en local gracias a las cuantizaciones Q4_K_M y Q8_0, con Q8_0 cabiendo en una GPU de 8 GB con contexto de 32K.
- Investigacion en co-evolucion datos-modelo: el modelo sirve como referencia reproducible de la metodologia Sico en el dominio GUI y permite generar trayectorias para nuevas rondas.
- Evaluacion de cuantizaciones: las tablas de divergencia KL y acuerdo top-1 por cuantizacion permiten elegir el equilibrio precision/memoria en produccion; Q5_K_M alcanza un 95,02% de acuerdo top-1 en WikiText-2 frente a BF16.
- Despliegue via llama-server: integrable como endpoint compatible con OpenAI mediante `llama-server -hf Xylolabs/Sico-GUI-2B-GGUF:Q4_K_M --jinja`.

## Benchmarks y rendimiento

Datos publicados por Xylolabs en la model card, medidos en NVIDIA H200 con llama.cpp (`-ngl 99`) frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 WT2 | Chat KL | Held-out KL | Top-1 held-out |
|---|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,81 GB | 0,357883 | 70,90% | 0,508826 | 0,342310 | 72,34% |
| IQ3_M | 1,04 GB | 0,084936 | 84,62% | 0,114182 | 0,086560 | 84,42% |
| IQ4_XS | 1,11 GB | 0,044363 | 88,95% | 0,067400 | 0,047889 | 88,94% |
| IQ4_NL | 1,23 GB | 0,030678 | 90,86% | 0,046868 | 0,031341 | 90,56% |
| Q4_K_M | 1,23 GB | 0,026833 | 91,22% | 0,042757 | 0,027232 | 91,23% |
| Q5_K_M | 1,49 GB | 0,008156 | 95,02% | 0,012730 | 0,007880 | 95,38% |
| Q6_K | 1,64 GB | 0,003654 | 96,33% | 0,005114 | 0,003739 | 96,55% |
| Q8_0 | 2,01 GB | 0,001676 | 97,54% | 0,002638 | 0,001901 | 97,36% |

No se han publicado resultados de benchmarks de tarea (por ejemplo, tasas de exito en tareas GUI) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q2_K ~0,8 GB, Q4_K_M ~1,2 GB, Q8_0 ~2,0 GB de pesos, mas el proyector multimodal (mmproj BF16 o Q8_0) y la cache KV.
- La model card indica que Q8_0 cabe en una GPU de 8 GB con contexto de 32K.
- Cabe en GPU de consumo: tarjetas de 8 GB o superiores para cuantizaciones Q4 y Q8 con contexto moderado.
- Opciones de despliegue: llama.cpp y llama-server (`llama-server -hf Xylolabs/Sico-GUI-2B-GGUF:Q4_K_M --jinja`), con endpoints compatibles. Otras herramientas GGUF (Ollama, vLLM) no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sico-GUI-2B-GGUF (este) | ~2B (1.881.825.088 en Hub) | 262.144 tokens | MIT | GGUF | Cuantizado por Xylolabs con OBS/GPTQ |
| microsoft/Sico-GUI-2B | 2B | 262.144 tokens | MIT | Pesos originales | Modelo base, mismo agente Android |
| microsoft/Sico-GUI-0.8B | 0,8B | No disponible | MIT | No disponible | Variante menor de la misma familia |
| microsoft/Sico-GUI-4B | 4B | No disponible | MIT | No disponible | Variante mayor de la misma familia |

No se dispone de datos de rendimiento de tareas GUI comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Resgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; como agente que emite acciones sobre una interfaz real, una accion erronea puede tener efectos observables en el dispositivo.
- Contexto e idioma: la ficha declara 262.144 tokens para el modelo base, pero no se documentan los idiomas soportados ni el comportamiento fuera del dominio Android.
- Licencia MIT: permite uso comercial y modificaciones, siempre que se mantenga el aviso de copyright y la atribucion correspondiente.
- Cuantizaciones bajas: Q2_K cae a un 70,90% de acuerdo top-1 en WikiText-2 y un 72,34% en held-out frente a BF16; para produccion conviene Q4_K_M o superior.
- El proyecto se apoya en la integracion `mmproj` de llama.cpp; la compatibilidad con otros runtimes GGUF no esta documentada.
- La fecha de creacion del repositorio (diciembre de 2026) y el uso de una base Qwen3.5-2B implican un ecosistema muy reciente; verificar versiones de llama.cpp antes del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion de la familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico (codigo/harness): https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variantes de la familia: https://huggingface.co/microsoft/Sico-GUI-0.8B · https://huggingface.co/microsoft/Sico-GUI-4B · https://huggingface.co/microsoft/Sico-GUI-9B
