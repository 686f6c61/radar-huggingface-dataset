# tanaysingh1/click-policy-v5

## Resumen

Click Policy v5 es una política de acción visomotora (vision-language-action) de 260 millones de parámetros diseñada para controlar el ratón en entornos de escritorio macOS. La desarrolla tanaysingh1 y se publica bajo licencia Apache 2.0 en Hugging Face. Su función no es interpretar instrucciones en lenguaje natural, sino ejecutar el movimiento físico del cursor hacia un objetivo previamente delimitado por una caja, a una frecuencia de 15 fotogramas por segundo, incluyendo objetivos en movimiento.

El modelo resuelve un problema concreto de los agentes de uso de ordenador: separar la comprensión semántica (lenta, ~1 segundo por paso) de la ejecución motora (rápida, ~36 ms por fotograma). Para ello se apoya en un modelo de grounding externo (UI-Venus-1.5-2B) que decide qué elemento pulsar, mientras esta política se encarga del cómo. Es una finura de la versión anterior, click-policy-v3, y está pensada para ejecutarse en Macs con Apple Silicon mediante MLX.

La relevancia actual reside en su enfoque de entrada visual: el cursor y la caja objetivo se dibujan directamente en la imagen de 640×384 que consume el modelo, en lugar de pasarse como coordenadas numéricas. Según el autor, este cambio elevó la tasa de éxito del ~25% al 98% en versiones previas. El repositorio ocupa 0,4 GB y el entrenamiento completo de la finura costó aproximadamente 1,50 dólares en una H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action con encoder SmolVLM2-500M, 8 capas de lenguaje y experto de acción flow-matching de 8 bloques y 34M parámetros |
| Parametros totales | ~260M ejecutados por fotograma (211M entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 60 tokens de imagen más una instrucción constante) |
| Tipos de cuantizacion | no disponible (el pipeline usa 6-bit MLX para el grounder, no para esta política) |
| Idiomas soportados | no disponible (la instrucción es una cadena constante; no procesa lenguaje natural variable) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 0,4 GB; no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

La red reutiliza el encoder visual de SmolVLM2-500M, que produce 60 tokens de imagen a partir de una captura letterboxed a 640×384. Esos tokens pasan por las primeras 8 capas de lenguaje del modelo base y alimentan un experto de acción de 8 bloques y 34M de parámetros que aplica flow matching y hace cross-attention capa a capa contra el modelo de lenguaje. La salida es un chunk de 20 pasos de `[dx, dy, button]` generado en 4 pasos de denoising; solo se ejecuta el primero y se vuelve a mirar. La entrada incluye además el estado `[button held, x, y]` y, dibujados en la imagen, el cursor y la caja magenta del objetivo.

El entrenamiento parte del paso 7.000 de click-policy-v3 y se realiza sobre 18.000 páginas sintéticas: 10.500 con entre 2 y 9 elementos mixtos (botones, enlaces, checkboxes, iconos, formas, anillos de color) y las 7.500 páginas de Submit/Delete de v3. Cada elemento de una página es un objetivo posible, lo que supone unas 10 veces más objetivos que páginas. La caja se dibuja con jitter y desplazamientos aleatorios para imitar a un grounder real (solapamiento medio de ~0,8 con el elemento verdadero). Se generaron 159.473 trayectorias sintéticas de cursor con timing de la ley de Fitts, curvas de Bézier y sobreoscilaciones, remuestreadas a 15 Hz y verificadas para que cada pulsación y liberación caigan dentro del elemento. La instrucción es una cadena constante ("click the target in the box") y el estado "done" no se entrena: es una regla (pulsación y liberación dentro de la caja). El ajuste se hizo en una H100 con 2.000 pasos, batch 128, unos 18 minutos, y ya había convergido en el paso 1.000.

## Capacidades

- Movimiento de ratón continuo a 15 Hz hacia un objetivo delimitado por una caja, con seguimiento de objetivos que se desplazan (~105 px/s en las pruebas).
- Generación de trayectorias humanoides con timing de la ley de Fitts, curvas de Bézier y sobreoscilaciones.
- Control del estado del botón (pulsar y liberar) integrado en la predicción.
- Seguimiento de un objetivo que se mueve entre fotogramas, gracias a la reevaluación por fotograma.
- No interpreta instrucciones en lenguaje natural: depende enteramente de la caja dibujada por el grounder externo.
- No soporta tool calling, function calling, agentes multi-step ni capacidades multilingües por sí misma.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto libre.

## Casos de uso

- Automatización de pruebas de interfaz en macOS: la política puede pulsar elementos identificados por un grounder en capturas reales de la app, a 15 Hz, lo que permite validar flujos de UI sin guiones de coordenadas fijas.
- Agentes de uso de ordenador sobre escritorio: integrada como capa motora dentro de un pipeline mayor (grounder + tracker + política), permite ejecutar acciones de clic sobre cualquier elemento nombrable en pantalla, como demuestra el caso del App Store real.
- Interacción con objetivos en movimiento: escenarios como paneles que se desplazan, animaciones o ventanas que cambian de posición, donde el seguimiento por fotograma evita fallos de clic.
- Demostraciones y vídeos de producto: la política genera movimientos de cursor realistas y suaves, útil para grabar demos de agentes sin postprocesado.
- Investigación en visión-acción: sirve como banco de pruebas para estudiar cómo la representación visual del cursor y del objetivo afecta al rendimiento frente a coordenadas numéricas.
- Formación y evaluación de grounders: al aceptar cajas con jitter y offsets, permite medir la robustez de un modelo de grounding ante imprecisiones de localización.
- Prototipado rápido de asistentes de accesibilidad: puede automatizar clics en elementos grandes o resaltados para usuarios con dificultades motoras, siempre con supervisión humana.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Simulador: elemento aleatorio encajado, inicio aleatorio, 900 episodios (paso 2.000) | 99,0% (páginas v3) · 98,7% (páginas multi-elemento) · 99,3% (combinaciones no vistas) |
| Clics en el elemento equivocado | ~0% |
| Peor caso: enlaces de texto pequeños | 92–97% |
| Grounder solo: 25 instrucciones en 8 webs reales a resolución completa | 25/25 (~17/25 a media resolución) |
| Grounder solo: 7 familias de instrucciones sintéticas | 20/21 |
| Extremo a extremo, example.com, "Click Learn more" | 3/3 (se siguió el enlace real) |
| Extremo a extremo, macOS App Store real (Arcade, Categories, Work, Microsoft Outlook) | 4/4 pasos |
| Extremo a extremo, objetivo verde entre 7 rojos en movimiento a ~105 px/s | 10/10 |

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el modelo ejecuta ~260M parámetros por fotograma y el repositorio pesa 0,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor lo ejecuta en Macs con Apple Silicon mediante MLX; en CUDA, una RTX 4090 o superior es más que suficiente para los ~260M de parámetros.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB de VRAM, aunque el pipeline completo requiere además el grounder UI-Venus-1.5-2B en 6-bit MLX.
- Opciones de despliegue: el autor publica el código en github.com/tanaysingh1/click-agent para Mac con Apple Silicon; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~36 ms por fotograma en un Mac de la serie M (15 Hz); el grounder añade ~0,9 s por paso y el tracker OpenCV ~3 ms por fotograma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Click Policy v5 | ~260M | no disponible | Política motora de clic a 15 Hz sobre caja dibujada | Apache 2.0 | Hugging Face |
| Click Policy v3 | no disponible | no disponible | Versión previa centrada en Submit/Delete | no disponible | Hugging Face |
| UI-Venus-1.5-2B | 2B | no disponible | Grounding de instrucciones a caja | no disponible | Hugging Face |
| SmolVLM2-500M | 500M | no disponible | Modelo visión-lenguaje general | no disponible | Hugging Face |

## Limitaciones y advertencias

- No interpreta lenguaje natural: sin un grounder externo que dibuje la caja, el modelo no tiene objetivo y no puede operar.
- Depende de la calidad del grounder: una caja mal localizada o un objetivo perdido por el tracker degrada el resultado, aunque el entrenamiento con jitter mitiga parcialmente el problema.
- Peor rendimiento en enlaces de texto pequeños (92–97%), según los propios resultados del autor.
- El estado "done" es una regla heurística (pulsación y liberación dentro de la caja), no una predicción aprendida, lo que puede fallar en elementos con áreas de clic ambiguas.
- Entrenado sobre páginas sintéticas y un conjunto limitado de webs reales; la generalización a interfaces muy distintas o a otros sistemas operativos no está documentada.
- No se han publicado datos sobre sesgos, alucinación o comportamiento multilingüe, y la model card no los aborda.
- Licencia Apache 2.0 permite uso comercial, pero el pipeline completo incorpora un grounder externo cuya licencia debe verificarse por separado.
- El código de despliegue publicado está orientado a Mac con Apple Silicon; el soporte en otras plataformas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanaysingh1/click-policy-v5
- Versión previa: https://huggingface.co/tanaysingh1/click-policy-v3
- Repositorio del agente: https://github.com/tanaysingh1/click-agent
- Grounder UI-Venus-1.5-2B: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Encoder SmolVLM2-500M: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Paper de referencia (arXiv:2512.24965): https://arxiv.org/abs/2512.24965
- Paper de referencia (arXiv:2506.01844): https://arxiv.org/abs/2506.01844
- Paper de referencia (arXiv:2410.24164): https://arxiv.org/abs/2410.24164
- Paper de referencia (arXiv:2502.19417): https://arxiv.org/abs/2502.19417
