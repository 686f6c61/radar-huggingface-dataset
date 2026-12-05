# Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix

## Resumen

Sico-GUI-2B-Tenstorrent-Tensix es una distribucion de pesos pre-calibrados para hardware Tenstorrent del modelo multimodal microsoft/Sico-GUI-2B, un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo base observa capturas de pantalla del telefono y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma, y deriva de Qwen3.5-2B tras siete rondas de co-evolucion datos-modelo.

Este repositorio concreto no contiene un modelo nuevo, sino los mismos pesos del modelo base re-cuantizados y ajustados sobre la rejilla block floating-point (BFP) nativa de los aceleradores Tensix de Tenstorrent, en dos variantes: bfp8 (mantisa de 7 bits) y bfp4 (mantisa de 3 bits). El objetivo es que la carga con `ttnn.bfloat8_b` o `ttnn.bfloat4_b` no introduzca deriva de re-redondeo y que la precision supere a la cuantizacion round-to-nearest (RTN) convencional.

La relevancia es doble: por un lado demuestra el flujo de despliegue de un VLM de 2B con arquitectura hibrida (vision encoder mas Hybrid Gated DeltaNet/Attention) en aceleradores Tenstorrent; por otro, la calibracion cubre 248 matrices lineales 2D con mejoras medibles en PCC y L2 relativo frente a RTN, lo que resulta util para quien necesite ejecutar agentes GUI en silicio no-NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM decoder-only multimodal (image + text -> text); vision encoder Qwen3.5 + LM hibrido Gated DeltaNet / Attention |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfp8 (bfloat8_b, mantisa 7 bits) y bfp4 (bfloat4_b, mantisa 3 bits); capas de control, embeddings, normas, biases, convoluciones y cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 pre-snap a rejilla BFP de 16 elementos con exponente compartido); directorios `bfp8/` y `bfp4/`; incluye `quant_report.json` y `MANIFEST` con SHA-256 |
| Target de hardware | Tenstorrent Tensix (`ttnn.bfloat8_b`, `ttnn.bfloat4_b`) |
| Matrices cuantizadas | 248 lineales 2D (150 en language_model, 98 en vision_encoder) |
| Tamano del repo | 8,9 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un decoder-only multimodal que combina un vision encoder de la familia Qwen3.5 con un language model hibrido que mezcla capas Gated DeltaNet y atencion. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento, un resumen del paso y un bloque de tool-call con una accion JSON etiquetada en XML. Se entreno mediante siete rondas de co-evolucion datos-modelo entre octubre y diciembre de 2026, con 8 GPU NVIDIA H20 durante 3,2 dias en total, partiendo de Qwen3.5-2B.

La contribucion tecnica de este repositorio es la calibracion de cuantizacion para Tensix. Cada proyeccion lineal 2D se optimiza directamente sobre la rejilla BFP exacta de bloque 16 con exponente compartido mediante dos pasos: una busqueda del exponente compartido (desplazamiento en {-2, -1, 0, 1}) por bloque para equilibrar el recorte de outliers frente a la resolucion de mantisa, y un descenso por coordenadas espectral-Gram (4 barridos) que preserva el subespacio singular derecho dominante de cada proyeccion con una guarda de aceptacion monotona por fila frente a RTN. El resultado es que los pesos ya estan "pre-snap" a la rejilla, de modo que la carga no re-redondea.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension de la jerarquia de UI.
- Generacion de acciones estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON en bloques etiquetados XML.
- Razonamiento multi-paso con bloque de pensamiento explicito y resumen de cada paso previo.
- Tool calling / function calling mediante el esquema de accion JSON del propio modelo.
- Ejecucion de agentes end-to-end: observa, razona y actua de forma iterativa hasta completar la tarea.
- Procesamiento de contexto largo (hasta 262.144 tokens) para mantener el historial de interacciones y pasos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: si, mediante bloque de razonamiento previo a la accion.

## Casos de uso

- Automatizacion de tareas en Android: el agente recibe la captura de pantalla y ejecuta secuencias de taps y escritura para completar flujos como reservar un vuelo o rellenar un formulario, apoyandose en el contexto largo para recordar pasos anteriores.
- Testing de aplicaciones moviles: generar trayectorias de interaccion reproducibles sobre builds de una app para validacion de regresion de UI, usando la salida JSON como guion de acciones.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a acciones concretas sobre la pantalla para usuarios con dificultades motoras.
- RPA movil en empresa: sustituir scripts fragiles por un agente que interpreta la pantalla y se adapta a cambios de layout, con el modelo corriendo en aceleradores Tenstorrent para reducir dependencia de GPU NVIDIA.
- Investigacion en agentes GUI: servir como punto de partida para experimentos de co-evolucion datos-modelo y para estudiar el efecto de la cuantizacion BFP en la precision de las acciones.
- Despliegue en edge con Tenstorrent: ejecutar el VLM en hardware Tensix con pesos bfp8 (precision practicamente identica al BF16, PCC 0.999970) o bfp4 (PCC 0.993251) segun el presupuesto de memoria y latencia.
- Generacion de datos sinteticos de interaccion: usar el agente para producir trayectorias etiquetadas que alimenten el siguiente ciclo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (tipo AndroidControl, ScreenSpot o similares) en la informacion disponible. Los unicos datos numericos son las metricas de calibracion de cuantizacion:

| Variante | Subsistema | Matrices | PCC minimo (RTN -> calibrado) | L2 relativo medio (RTN -> calibrado) | Mejora de perdida ponderada |
|---|---|---:|---:|---:|---:|
| bfp8 | language_model | 150 | 0.999955 -> 0.999955 | 0.00774 -> 0.00770 | +1,2% |
| bfp8 | vision_encoder | 98 | 0.999953 -> 0.999953 | 0.00775 -> 0.00772 | +1,9% |
| bfp4 | language_model | 150 | 0.989669 -> 0.989710 | 0.11869 -> 0.11553 | +9,2% |
| bfp4 | vision_encoder | 98 | 0.989235 -> 0.989348 | 0.11894 -> 0.11645 | +14,1% |
| bfp8 | global | 248 | 0.999970 -> 0.999970 | 0.00774 -> 0.00771 | 248/248 mejoran o igualan RTN |
| bfp4 | global | 248 | 0.992946 -> 0.993251 | 0.11879 -> 0.11589 | 248/248 mejoran o igualan RTN |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con nucleos Tensix (soporte `ttnn.bfloat8_b` y `ttnn.bfloat4_b`). No esta pensado para GPU NVIDIA ni para llama.cpp/Ollama estandar.
- VRAM/memoria: no disponible de forma explicita; el repo ocupa 8,9 GB e incluye ambas variantes (bfp8 y bfp4). bfp4 reduce aproximadamente a la mitad el peso de las 248 matrices cuantizadas respecto a bfp8.
- GPU consumer: no aplica; el formato esta ligado a Tensix. Para GPU convencional habria que usar el modelo base microsoft/Sico-GUI-2B en BF16 o cuantizaciones GGUF/AWQ, no disponible en este repo.
- Opciones de despliegue: stack `ttnn` de Tenstorrent cargando los directorios `bfp8/` o `bfp4/`; verificar checksums con `MANIFEST`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B-Tenstorrent-Tensix (este) | 2B | 262.144 | Tenstorrent Tensix (bfp8/bfp4) | MIT | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | 262.144 | GPU convencional (BF16) | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | GPU convencional | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | no disponible | GPU convencional | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9B | no disponible | GPU convencional | MIT | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con otros agentes GUI de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Es una re-cuantizacion, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base Sico-GUI-2B.
- La variante bfp4 introduce una perdida apreciable de fidelidad (L2 relativo medio ~0,116 frente a ~0,0077 en bfp8); puede degradar la precision de las acciones en tareas GUI sensibles.
- Riesgo de alucinacion de acciones o de elementos de UI inexistentes, comun en agentes que operan sobre capturas de pantalla.
- Dependencia estricta de hardware Tenstorrent: los pesos pre-snap no son directamente utiles en GPU convencional sin reconversion.
- Idiomas soportados no declarados; el rendimiento fuera del dominio Android y de los idiomas de entrenamiento no esta caracterizado.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B del que deriva.
- No hay benchmarks de tareas publicados en este repositorio; la validacion se limita a metricas de reconstruccion de pesos.
- El modelo esta especializado en GUI Android; su uso como VLM generico de imagen-texto no esta validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
