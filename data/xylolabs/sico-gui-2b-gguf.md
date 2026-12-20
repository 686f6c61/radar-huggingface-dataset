# Xylolabs/Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Sico-GUI-2B, desarrollado por Microsoft dentro del proyecto Sico y distribuida por Xylolabs para su uso con llama.cpp. Se trata de un agente GUI para Android que observa la pantalla del telefono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo parte de Qwen3.5-2B y ha sido ajustado durante siete rondas de un proceso de co-evolucion datos-modelo.

La relevancia de esta publicacion radica en que pone a disposicion de la comunidad una version ejecutable localmente de un agente GUI multimodal de 2B parametros con una ventana de contexto de 262.144 tokens, cuantizada con OBS/GPTQ e `imatrix` en multiples niveles (desde Q2_K de 0,81 GB hasta Q8_0 de 2,01 GB), junto con los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`. Esto permite desplegar el modelo en hardware de consumo mediante llama.cpp y `llama-server`, algo poco habitual en la categoria de agentes GUI.

La ficha describe la version GGUF; los datos de arquitectura, entrenamiento y capacidades provienen de la model card del modelo base `microsoft/Sico-GUI-2B` incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), afinado desde Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo de lenguaje multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Esta afinado a partir de Qwen3.5-2B y se entrena mediante un bucle de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora trayectorias, que enriquecen el State Machine Graph (SMG) de cada aplicacion y generan nuevas tareas y datos de entrenamiento para la ronda siguiente.

El entrenamiento se realizo entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias en total repartidos en 7 rondas, con fecha de publicacion el 4 de diciembre de 2026. La version GGUF ha sido convertida y cuantizada por Xylolabs con OBS/GPTQ e `imatrix`, e incluye los ficheros `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` necesarios para el procesamiento de imagen en llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla y texto.
- Agente GUI para Android: emite acciones estructuradas tap, type, scroll, navigate y answer en un bloque de llamada a herramienta con JSON etiquetado en XML.
- Razonamiento multi-paso: produce un bloque de razonamiento y resumen del paso antes de cada accion, usando resumenes de pasos anteriores como contexto.
- Soporte de tool calling / function calling mediante el formato de accion JSON con etiquetas XML.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidad de vision integrada a traves de los proyectores multimodales `mmproj`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de interfaz emitiendo taps, scrolls y entradas de texto a partir de capturas, lo que permite generar trayectorias de prueba reproducibles y detectar regresiones de UI sin escribir scripts manuales.
- Agentes de asistencia en dispositivo: integrado en un asistente movil, el modelo interpreta la pantalla actual y ejecuta tareas del usuario de extremo a extremo (navegar, rellenar formularios, responder), con el bloque de razonamiento como traza auditable de cada paso.
- Generacion de datos de entrenamiento para agentes GUI: al ejecutarse localmente con llama.cpp, puede desplegarse en granjas de dispositivos o emuladores para recolectar trayectorias que alimenten el siguiente ciclo de co-evolucion datos-modelo.
- Investigacion en agentes multimodales: su tamano de 2B y su contexto de 262.144 tokens permiten experimentar con razonamiento multi-paso y planificacion de acciones en hardware modesto, comparando variantes de cuantizacion con las metricas KL publicadas.
- Automatizacion de tareas repetitivas en movil: el modelo puede encargarse de flujos como navegar por menus, leer notificaciones o completar formularios, ejecutandose en local con `llama-server` y el proyector `mmproj-Q8_0.gguf`.
- Evaluacion de robustez de interfaces: al observar capturas reales y emitir acciones, puede usarse para auditar la accesibilidad y la claridad de los flujos de una aplicacion, registrando donde el agente duda o falla.

## Benchmarks y rendimiento

La model card de la version GGUF publica metricas de fidelidad de cuantizacion frente a BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,81 GB | 0,357883 | 70,90% | 0,508826 | 0,342310 | 72,34% | 5/7 |
| IQ3_M | 1,04 GB | 0,084936 | 84,62% | 0,114182 | 0,086560 | 84,42% | 6/7 |
| IQ4_XS | 1,11 GB | 0,044363 | 88,95% | 0,067400 | 0,047889 | 88,94% | 6/7 |
| IQ4_NL | 1,23 GB | 0,030678 | 90,86% | 0,046868 | 0,031341 | 90,56% | 6/7 |
| Q4_K_M | 1,23 GB | 0,026833 | 91,22% | 0,042757 | 0,027232 | 91,23% | 6/7 |
| Q5_K_M | 1,49 GB | 0,008156 | 95,02% | 0,012730 | 0,007880 | 95,38% | 6/7 |
| Q6_K | 1,64 GB | 0,003654 | 96,33% | 0,005114 | 0,003739 | 96,55% | 6/7 |
| Q8_0 | 2,01 GB | 0,001676 | 97,54% | 0,002638 | 0,001901 | 97,36% | 6/7 |

No se han publicado resultados de benchmarks de tareas (tipo MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,81 GB (Q2_K) y 2,01 GB (Q8_0) para los pesos del modelo, mas el proyector multimodal (`mmproj-Q8_0.gguf` o `mmproj-BF16.gguf`). El repositorio completo ocupa 11,6 GB.
- GPU recomendadas: el modelo cabe en cualquier GPU de consumo con al menos 4 GB de VRAM; para Q8_0 se recomienda una GPU con 6 GB o mas. Las metricas de fidelidad se midieron en NVIDIA H200, pero no son necesarias para la inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando de ejemplo en la model card: `llama-server -hf Xylolabs/Sico-GUI-2B-GGUF:Q4_K_M --mmproj mmproj-Q8_0.gguf --jinja`), y otras herramientas compatibles con GGUF como Ollama o LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-2B-GGUF (este) | ~2B | 262.144 | MIT | GGUF en Hugging Face | Agente GUI Android, version cuantizada |
| Sico-GUI-0.8B | 0,8B | no disponible | MIT | Hugging Face | Misma familia, menor tamano |
| Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face | Misma familia, mayor tamano |
| Sico-GUI-9B | 9B | no disponible | MIT | Hugging Face | Misma familia, mayor tamano |

No se dispone de informacion sobre modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un agente que actua sobre interfaces, una accion incorrecta puede tener efectos reales en el dispositivo, por lo que conviene validar las acciones antes de ejecutarlas en produccion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el modelo esta especializado en GUI de Android, por lo que su comportamiento fuera de ese dominio no esta garantizado.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; los pesos derivan de `microsoft/Sico-GUI-2B` y de Qwen3.5-2B, por lo que conviene revisar tambien las condiciones de los modelos base.
- Caveats para produccion: las cuantizaciones bajas (Q2_K, IQ3_M) pierden fidelidad de forma notable (top-1 de 70,90% y 84,62% frente a 97,54% en Q8_0); para uso en produccion se recomienda Q4_K_M o superior. El modelo requiere el proyector `mmproj` para procesar imagenes y el flag `--jinja` en `llama-server` para el formato de llamada a herramienta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF/blob/main/BENCHMARKS.md
