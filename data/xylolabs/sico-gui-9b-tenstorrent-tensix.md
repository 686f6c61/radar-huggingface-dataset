# Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix

## Resumen

Sico-GUI-9B-Tenstorrent-Tensix es una distribucion de pesos precalibrados para hardware Tenstorrent del modelo multimodal microsoft/Sico-GUI-9B, un agente de interfaz grafica para Android desarrollado por Microsoft Research. El modelo original observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante, publicada por Xylolabs, no altera la arquitectura ni el comportamiento del modelo base: reempaqueta sus 358 matrices lineales 2D en formatos de coma flotante en bloque (BFP) propios de la unidad Tensix de Tenstorrent.

El modelo base se construye sobre Qwen3.5-9B y combina un codificador de vision con un decodificador de lenguaje hibrido que alterna capas Gated DeltaNet y atencion clasica. Soporta una ventana de contexto de 262.144 tokens, lo que permite mantener el historial completo de pasos de una tarea de agente sin truncar. La licencia es MIT tanto para el modelo original como para esta redistribucion.

La relevancia de esta ficha radica en que resuelve un problema concreto de despliegue: ejecutar un VLM de 9B en aceleradores Tenstorrent sin perder precision por redondeo. Los pesos se han ajustado directamente sobre la rejilla BFP exacta de Tensix (bloques de 16 elementos con exponente compartido), de modo que al cargarlos con `ttnn.bfloat8_b` o `ttnn.bfloat4_b` no se produce deriva adicional por re-redondeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto a texto); vision encoder + LM hibrido Gated DeltaNet / Attention |
| Parametros totales | 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfloat8_b (bfp8, mantisa de 7 bits) y bfloat4_b (bfp4, mantisa de 3 bits); embeddings, normas, biases, convoluciones y cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp8/` y `bfp4/`), mas `quant_report.json` y `MANIFEST` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal fine-tuneado desde Qwen3.5-9B. El codificador de vision procesa capturas de pantalla y el modelo de lenguaje combina capas de atencion clasica con capas Gated DeltaNet, una variante de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas. La salida del modelo se estructura como un bloque de razonamiento y resumen de paso seguido de un unico bloque de tool call con una accion JSON etiquetada en XML.

El entrenamiento del modelo original se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias repartidos en 7 rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas capaz explora mas trayectorias, enriquece el grafo de maquina de estados (SMG) de cada aplicacion y genera nuevas tareas y datos de entrenamiento para la ronda siguiente. No se especifica en la informacion disponible el volumen total de tokens ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta distribucion concreta es el metodo de calibracion. Cada proyeccion lineal 2D se optimiza directamente sobre la rejilla BFP de bloque 16 con exponente compartido mediante una busqueda de exponente compartido (desplazamientos en {-2, -1, 0, 1}) por bloque, seguida de un descenso por coordenadas espectral-Gram de 4 barridos que preserva el subespacio singular derecho dominante de cada proyeccion, con una guarda de aceptacion monotonica por fila frente al redondeo RTN. El resultado: en bfp8, el PCC medio de salida pasa de 0,999970 a 0,999970 y el L2 relativo medio de 0,00774 a 0,00771; en bfp4, el PCC medio sube de 0,992928 a 0,993298 y el L2 relativo medio baja de 0,11891 a 0,11544. Las 358 matrices mejoran o igualan a RTN en ambas variantes.

## Capacidades

- Control de interfaz grafica Android: emite acciones estructuradas (tap, type, scroll, navigate, answer) a partir de capturas de pantalla.
- Razonamiento multimodal: procesa imagen y texto de forma conjunta para interpretar el estado de la pantalla y planificar el siguiente paso.
- Tool calling: genera un bloque de tool call con accion JSON etiquetada en XML, disenado para ser parseado por un harness de ejecucion.
- Razonamiento multi-paso: produce un bloque de razonamiento y resumen de paso antes de cada accion, manteniendo contexto entre pasos.
- Contexto largo: 262.144 tokens permiten conservar el historial completo de una tarea de agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el modelo genera un bloque de razonamiento explicito antes de la accion (sin etiquetas think literales en la salida estructurada descrita).

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura actual y el resumen de pasos previos y emite la siguiente accion, permitiendo encadenar tareas como rellenar formularios, navegar menus o configurar ajustes sin intervencion humana.
- Testing de aplicaciones moviles: integrado en un harness de ejecucion, puede recorrer flujos de UI de forma autonoma y generar trayectorias reproducibles para pruebas de regresion.
- Asistencia a usuarios con accesibilidad: dado que interpreta la pantalla y emite acciones, puede servir como capa de control por voz o texto para usuarios con dificultades motoras.
- Despliegue en aceleradores Tenstorrent: los pesos bfp8 y bfp4 permiten ejecutar el modelo en hardware Tensix con precision controlada, util para entornos con requisitos de eficiencia energetica.
- Investigacion en co-evolucion datos-modelo: el modelo y sus trayectorias sirven como base para experimentos de generacion de datos de interaccion y refinamiento iterativo.
- Extraccion de datos de pantallas: el bloque de razonamiento y resumen de paso puede aprovecharse para describir el estado de una app y generar trazas estructuradas de uso.
- Prototipado de agentes GUI en contexto largo: la ventana de 262.144 tokens permite mantener tareas de muchas decenas de pasos sin perder el hilo, adecuado para flujos administrativos o de compras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de calibracion de cuantizacion, que se reproducen a continuacion:

| Variante | Subsistema | Matrices | PCC minimo de salida (RTN -> calibrado) | L2 relativo medio (RTN -> calibrado) | Reduccion de perdida ponderada |
|---|---|---:|---:|---:|---:|
| bfp8 | language_model | 248 | 0,999958 -> 0,999958 | 0,00775 -> 0,00772 | +1,3% |
| bfp8 | vision_encoder | 110 | 0,999952 -> 0,999952 | 0,00773 -> 0,00770 | +1,6% |
| bfp4 | language_model | 248 | 0,990114 -> 0,990114 | 0,11893 -> 0,11506 | +6,1% |
| bfp4 | vision_encoder | 110 | 0,989169 -> 0,989354 | 0,11888 -> 0,11631 | +13,5% |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,7 GB, lo que corresponde a las dos variantes (bfp8 y bfp4) empaquetadas. Para inferencia solo se carga una variante, por lo que el requisito real es aproximadamente la mitad de ese tamano mas overhead.
- GPU recomendadas: el modelo esta disenado para aceleradores Tenstorrent (unidad Tensix), no para GPU NVIDIA. Para ejecutar el modelo base en GPU se necesitarian al menos 24 GB de VRAM en BF16, o menos con cuantizacion adicional.
- GPU de consumo: la variante bfp4 podria caber en GPUs de consumo con 16-24 GB si se convierte a formatos compatibles, pero no es el proposito de esta distribucion.
- Opciones de despliegue: carga mediante `ttnn.bfloat8_b` o `ttnn.bfloat4_b` en el stack de Tenstorrent; el modelo base puede desplegarse con vLLM, llama.cpp, Ollama o TGI si se usan los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-9B-Tenstorrent-Tensix | 9B | 262.144 | MIT | Hugging Face (Xylolabs) | Pesos calibrados para Tensix bfp8/bfp4 |
| microsoft/Sico-GUI-9B | 9B | 262.144 | MIT | Hugging Face (Microsoft) | Modelo base en BF16, sin calibracion Tensix |
| microsoft/Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face (Microsoft) | Variante menor de la misma familia |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | Hugging Face (Microsoft) | Variante menor de la misma familia |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo esta especializado en control de interfaz Android; su rendimiento fuera de ese dominio no esta documentado.
- No se han publicado evaluaciones de sesgo, toxicidad o robustez frente a entradas adversarias.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones JSON mal formadas, especialmente en pantallas poco comunes.
- La cuantizacion bfp4 introduce un error L2 relativo medio de aproximadamente 0,115, notablemente superior al de bfp8 (aproximadamente 0,0077); para produccion se recomienda bfp8 salvo que la eficiencia sea critica.
- Los pesos estan precalibrados para la rejilla exacta de Tensix; cargarlos con otras herramientas o re-cuantizarlos puede invalidar las garantias de precision reportadas.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-9B y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- No se especifican los idiomas soportados, lo que limita la planificacion de despliegues multilingues.
- El repositorio incluye dos variantes completas, por lo que el espacio en disco requerido es el doble del necesario para una sola.

## Enlaces

- Hugging Face (esta distribucion): https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
