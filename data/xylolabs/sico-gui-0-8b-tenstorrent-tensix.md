# Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix

## Resumen

Sico-GUI-0.8B-Tenstorrent-Tensix es una distribucion de pesos cuantizados del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs y precalibrada para su ejecucion sobre aceleradores Tenstorrent con unidades Tensix. El modelo subyacente es un agente GUI para Android desarrollado por Microsoft Sico que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante no introduce cambios de arquitectura: su aportacion es el preajuste de los pesos a las rejillas de coma flotante en bloque (BFP) nativas de Tensix, de modo que la carga con `ttnn.bfloat8_b` o `ttnn.bfloat4_b` no provoca redondeo adicional.

El repositorio contiene dos variantes de calibracion, `bfp8/` (mantisa de 7 bits) y `bfp4/` (mantisa de 3 bits), aplicadas sobre 200 matrices lineales 2D repartidas entre el codificador de vision y el modelo de lenguaje. El resto de tensores (embeddings, normalizaciones, sesgos, convoluciones de parches, `conv1d` depthwise y cabeza de salida) se conservan en BF16. El modelo base deriva de Qwen3.5-0.8B y emplea una arquitectura hibrida de Gated DeltaNet y atencion, con una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de despliegue de un VLM de 0,8B en hardware no GPU (Tenstorrent); por otro, muestra una metodologia de calibracion post-entrenamiento orientada a rejillas BFP especificas de hardware, con metricas de deriva reportadas por subsistema. El modelo se publica bajo licencia MIT y esta pensado para automatizacion de interacciones en dispositivos Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto → texto); vision encoder Qwen3.5 + LM hibrido Gated DeltaNet / Attention |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, mantisa de 7 bits) y BFP4 (`bfloat4_b`, mantisa de 3 bits), bloque de 16 elementos con exponente compartido; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 preajustado a rejillas Tensix); carpetas `bfp8/` y `bfp4/`, mas `quant_report.json` y `MANIFEST` |
| Tamano del repo | 3,4 GB |
| Modelo base | microsoft/Sico-GUI-0.8B (revision 38c4a817a311) |
| Matrices cuantizadas | 200 lineales 2D (150 en language_model, 50 en vision_encoder) |
| Tensores en BF16 | embeddings, norms, biases, convoluciones de parches, conv1d depthwise y cabeza de salida |
| Hardware objetivo | Tenstorrent Tensix (carga via `ttnn`) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-0.8B es un decoder-only multimodal que combina un codificador de vision Qwen3.5 con un modelo de lenguaje hibrido que alterna capas Gated DeltaNet (atencion lineal con estado recurrente) y capas de atencion. La entrada es la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos; la salida es un bloque de razonamiento y resumen de paso seguido de un bloque de tool-call con una accion JSON etiquetada en XML. El entrenamiento se realizo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo: cada ronda genera trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion y producen nuevas tareas y datos para la siguiente iteracion.

Esta distribucion concreta no reentrena el modelo, sino que calibra los pesos para Tensix. La calibracion opera sobre cada proyeccion lineal 2D mediante una busqueda de exponente compartido por bloque de 16 elementos (desplazamientos en {-2, -1, 0, 1}) para equilibrar el recorte de valores atipicos frente a la resolucion de mantisa, seguida de un descenso por coordenadas espectral-Gram de 4 barridos que preserva el subespacio singular derecho dominante de cada proyeccion, con una guarda de aceptacion monotona por fila frente al redondeo a vecino mas cercano (RTN). Los resultados reportados: en `bfp8`, la PCC media de salida pasa de 0,999970 (RTN) a 0,999971 y el L2 relativo medio de 0,00768 a 0,00765; en `bfp4`, la PCC media sube de 0,993065 a 0,993322 y el L2 relativo baja de 0,11785 a 0,11534. En ambos casos, 200 de 200 matrices mejoran o igualan a RTN.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Comprension de imagenes (image-text-to-text) mediante el codificador de vision Qwen3.5.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer, en formato JSON etiquetado en XML.
- Tool calling / function calling integrado en el formato de salida del modelo.
- Razonamiento multi-paso con resumen de pasos previos como contexto de la tarea.
- Operacion como agente autonomo de extremo a extremo en dispositivos Android.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible.
- Modo thinking explicito mediante bloque de razonamiento previo a la accion (etiquetas think en la model card del modelo base).

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y emite la siguiente accion (tap, type, scroll), lo que permite encadenar flujos completos como rellenar formularios o navegar menus sin intervencion humana.
- Testing de aplicaciones moviles: integrado en pipelines de QA para recorrer la app de forma autonoma, generar trayectorias reproducibles y detectar pantallas rotas o flujos bloqueados.
- Asistencia al usuario en accesibilidad: dado que interpreta capturas y emite acciones, puede actuar como capa de automatizacion para usuarios con dificultades motoras, ejecutando ordenes en lenguaje natural sobre la interfaz.
- Despliegue en hardware Tenstorrent: la variante `bfp8/` permite servir el modelo en aceleradores Tensix sin GPU, util en entornos con requisitos de eficiencia energetica o sin acceso a CUDA.
- Prototipado de agentes GUI en el borde: con 0,8B de parametros y contexto de 262.144 tokens, cabe en despliegues de baja huella para experimentar con politicas de accion antes de escalar a las variantes de 2B, 4B o 9B.
- Investigacion en co-evolucion datos-modelo: el modelo y su harness permiten reproducir el bucle de generacion de trayectorias y refinamiento descrito en el paper de Sico-GUI.
- Extraccion de informacion de pantallas: la combinacion de vision y salida estructurada permite responder preguntas sobre el contenido visible (accion answer) en flujos de soporte o auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la calibracion respecto al modelo en BF16/RTN:

| Variante | Subsistema | Matrices | PCC minima de salida (RTN → calibrado) | L2 relativo medio (RTN → calibrado) | Reduccion de perdida ponderada |
|---|---|---:|---:|---:|---:|
| `bfp8` | language_model | 150 | 0,999961 → 0,999961 | 0,00767 → 0,00765 | +1,5% |
| `bfp8` | vision_encoder | 50 | 0,999961 → 0,999961 | 0,00769 → 0,00767 | +2,3% |
| `bfp4` | language_model | 150 | 0,991071 → 0,991182 | 0,11768 → 0,11516 | +12,0% |
| `bfp4` | vision_encoder | 50 | 0,990553 → 0,990767 | 0,11834 → 0,11586 | +13,4% |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con unidades Tensix; la carga se realiza con `ttnn.bfloat8_b` o `ttnn.bfloat4_b` segun la carpeta elegida.
- VRAM estimada: no disponible para GPU; el repo ocupa 3,4 GB e incluye ambas variantes. El modelo base de 0,8B en BF16 requiere aproximadamente 1,6 GB de pesos, y en BFP4 la huella de las matrices cuantizadas se reduce a la mitad respecto a BFP8.
- GPU recomendadas: no aplica para esta distribucion; para el modelo base en GPU, una RTX 4090 o superior es suficiente por tamano, aunque no se documentan requisitos oficiales.
- Cabe en GPU de consumo: si, para el modelo base (0,8B); esta variante esta pensada para Tensix, no para CUDA.
- Opciones de despliegue: `ttnn` sobre Tenstorrent para esta variante; para el modelo base, vLLM, llama.cpp, Ollama o TGI, aunque no se confirma compatibilidad explicita en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B-Tenstorrent-Tensix | 0,8B | 262.144 | Agente GUI Android, pesos BFP para Tensix | MIT | Hugging Face (Xylolabs) |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | Agente GUI Android, pesos BF16 | MIT | Hugging Face (Microsoft) |
| microsoft/Sico-GUI-2B | 2B | no disponible | Agente GUI Android, misma familia | MIT | Hugging Face (Microsoft) |
| microsoft/Sico-GUI-4B | 4B | no disponible | Agente GUI Android, misma familia | MIT | Hugging Face (Microsoft) |
| microsoft/Sico-GUI-9B | 9B | no disponible | Agente GUI Android, misma familia | MIT | Hugging Face (Microsoft) |

## Limitaciones y advertencias

- La calibracion BFP4 introduce una deriva apreciable: el L2 relativo medio se situa en 0,11534 y la PCC minima baja a 0,990767, por lo que puede degradar la precision de las acciones en tareas sensibles.
- La variante esta atada a hardware Tensix; no es directamente utilizable en GPU o CPU sin reconvertir los pesos al modelo base.
- El modelo es especifico de Android y de interaccion GUI; no esta disenado para tareas generales de texto, codigo o matematicas.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz: una accion mal dirigida puede modificar estado real del dispositivo.
- No se documentan sesgos conocidos ni cobertura idiomatica; el campo de idiomas figura como no disponible.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Sico-GUI-0.8B y de Qwen3.5-0.8B antes de desplegar en produccion.
- El repositorio no incluye resultados de benchmarks de tareas GUI, por lo que el rendimiento real en tareas de agente no esta validado en la informacion disponible.
- Requiere supervision en produccion: las acciones emitidas deben validarse antes de ejecutarse sobre dispositivos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
