# Xylolabs/Sico-GUI-0.8B-MLX-8bit

## Resumen

Sico-GUI-0.8B es un agente multimodal de interfaz grafica para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de principio a fin. Se trata de un fine-tuning de Qwen3.5-0.8B sobre siete rondas de co-evolucion datos-modelo, una metodologia de bucle cerrado en la que las interacciones del modelo alimentan la siguiente generacion de datos de entrenamiento.

La ficha que nos ocupa, Xylolabs/Sico-GUI-0.8B-MLX-8bit, es una conversion a formato MLX con cuantizacion de 8 bits del modelo original de Microsoft. Mantiene el codificador visual en BF16 y aplica una refactorizacion OBS de dos pasadas con Gauss-Seidel sobre los pesos del transformer. El resultado ocupa 1,0 GB en disco y conserva un 97,57 % de coincidencia top-1 respecto a la referencia BF16 en WikiText-2, con una divergencia KL de 0,001632.

La relevancia de esta version radica en que permite ejecutar un agente GUI multimodal en hardware Apple Silicon sin GPU dedicada, algo poco habitual en modelos de este tipo. El modelo base tiene 852.985.920 parametros, una ventana de contexto de 262.144 tokens y licencia MIT, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 1,0 GB (8 bits) |
| Codificador visual | BF16 |
| Metodo de cuantizacion | 2-pass full-H OBS con refit Gauss-Seidel |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. La salida se compone de un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo.

La innovacion central del proyecto Sico es el bucle cerrado entre datos y modelo: cada ronda ejecuta tareas, recoge trayectorias, extrae ejemplos de entrenamiento y ajusta el modelo sobre los datos acumulados; en paralelo, actualiza el State Machine Graph (SMG) de cada aplicacion a partir de las trayectorias, genera tareas de correccion y cobertura y sintetiza datos de capacidad para la siguiente ronda. Esta version MLX anade una capa de cuantizacion con refactorizacion OBS de dos pasadas, que segun el autor mantiene alta fidelidad respecto a BF16 incluso en 3 bits.

## Capacidades

- Percepcion visual de capturas de pantalla de Android para identificar elementos de interfaz.
- Generacion de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de pensamiento y resumen por paso antes de cada accion.
- Ejecucion de tareas GUI de extremo a extremo sin intervencion humana.
- Formato de salida con etiquetas XML y JSON para tool calling estructurado.
- Capacidad de respuesta directa al usuario (accion answer) cuando la tarea no requiere interaccion con la UI.
- Soporte de contexto largo (262.144 tokens) para mantener historial de pasos y resumenes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de UI de forma autonoma y verificar estados, sustituyendo scripts de Espresso o UiAutomator en escenarios exploratorios.
- Asistente de accesibilidad en movil: interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras o visuales, con la accion answer para confirmar resultados.
- RPA movil en empresas: automatizacion de tareas repetitivas como rellenar formularios, navegar menus o extraer datos de apps internas, desplegado en flotas de dispositivos.
- Agente de soporte en tienda de aplicaciones: reproduce pasos de un usuario para diagnosticar fallos y generar informes de reproduccion automaticos.
- Investigacion en agentes GUI: banco de pruebas ligero (1 GB) para experimentar con tecnicas de co-evolucion datos-modelo o evaluar variantes de cuantizacion en Apple Silicon.
- Prototipado rapido en portatiles Mac: desarrollo y depuracion de politicas de agente sin necesidad de GPU NVIDIA, gracias al runtime MLX.
- Generacion de datos sinteticos de interaccion: el modelo puede explorar apps y producir trayectorias etiquetadas que sirvan para entrenar modelos mayores.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), media de tres ejecuciones:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Fidelidad de la cuantizacion MLX respecto a BF16 en GPU completa (control self-KL 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |
| 4 bits | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| 6 bits | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| 8 bits | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |

No se han publicado resultados de benchmarks de la version MLX 8 bits sobre AndroidWorld en la informacion disponible; las cifras de AndroidWorld corresponden al modelo original de Microsoft.

## Requisitos de hardware

- VRAM estimada: 1,0 GB de pesos en 8 bits; con overhead de runtime MLX, el consumo en memoria unificada ronda 1,5-2 GB.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior) con al menos 8 GB de memoria unificada; el modelo original en BF16 requiere GPU NVIDIA con suficiente memoria para 0,8B.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; tambien en GPUs NVIDIA consumer si se usa el modelo base BF16 o una conversion GGUF equivalente.
- Opciones de despliegue: runtime MLX (libreria mlx); el modelo original se evaluo con vLLM 0.24.0 sobre GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-0.8B (MLX 8 bits) | 0,85B | 262.144 | 29,0 % (BF16) | MIT | Hugging Face, MLX |
| Sico-GUI-2B | 2B | no disponible | 41,1 % | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5 % | MIT | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en Android; no se ha validado en iOS, escritorio ni web.
- La tasa de exito en AndroidWorld es del 29,0 %, lo que implica que aproximadamente 7 de cada 10 tareas fallan en el checkpoint final.
- La cuantizacion a 8 bits introduce una divergencia KL de 0,001632 y una perdida de 2,43 puntos de coincidencia top-1 respecto a BF16; en 3 y 4 bits la degradacion es sustancialmente mayor.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento en dominios fuera de GUI.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la generacion de acciones sobre apps no vistas durante el entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria.
- El modelo requiere un runtime que soporte la arquitectura Qwen3.5; la compatibilidad con versiones antiguas de MLX no esta garantizada.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
