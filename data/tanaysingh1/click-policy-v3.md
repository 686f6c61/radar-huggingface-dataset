# tanaysingh1/click-policy-v3

## Resumen

Click Policy v3 es un modelo vision-language-action (VLA) de 500 millones de parámetros desarrollado por tanaysingh1 que mueve un cursor de ratón y hace clic sobre elementos de una interfaz gráfica a partir de una captura de pantalla y una instrucción de texto. Está construido sobre SmolVLM2-500M-Video-Instruct, al que se le añade una cabeza de acción basada en flow matching, siguiendo el estilo de ShowUI-π y SmolVLA.

El modelo resuelve un problema muy concreto: hacer clic en los botones Submit o Delete de páginas web, operando a unos 30 Hz (entre 35 y 60 ms por fotograma en la GPU de un portátil Apple M-series). La tesis del proyecto es separar la habilidad motora universal de apuntar y hacer clic del entendimiento específico de la tarea, aprendiendo la primera de forma barata sobre datos sintéticos.

Es relevante porque demuestra que una habilidad motora estrecha aprendida en páginas sintéticas transfiere a escenarios no vistos (iconos nuevos, tableros de diana, botones en movimiento), aunque el modelo sigue siendo un primer paso de investigación y no un agente terminado. El checkpoint v3 es el que alcanza el 98% de éxito en páginas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: encoder de visión SmolVLM2 + 8 primeras capas de lenguaje SmolVLM2 + experto de acción de 8 bloques con cross-attention, cabeza de flow matching |
| Parametros totales | 500M (aproximado, heredado de SmolVLM2-500M) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables | 211M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento son en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura encadena el encoder de visión de SmolVLM2 (entrenado durante el ajuste) que produce 60 tokens de imagen a partir de la captura reescalada con letterbox a 640×384, más los tokens de la instrucción. Estos pasan por las 8 primeras capas de lenguaje de SmolVLM2 (también entrenadas) y luego por un experto de acción de 8 bloques inicializado desde cero que hace cross-attention capa a capa contra el modelo de lenguaje. La cabeza genera un chunk de 20 pasos de acción `[dx, dy, button, done]` mediante flow matching con 4 pasos de denoising, y solo se ejecuta el primer paso antes de volver a mirar la pantalla.

El entrenamiento usó 7.500 páginas web generadas aleatoriamente (fondos, fuentes, colores y layouts aleatorios, entre 3 y 14 elementos distractores, con botones Submit y Delete dibujados como texto o icono) y trayectorias de cursor sintéticas pero humanas (temporización según la ley de Fitts, curvas de Bézier, velocidad de jerk mínimo, sobrepaso y correcciones), con 5 trayectorias por página y botón, sumando unos 2 millones de fotogramas. El objetivo fue flow matching sobre chunks de 20 pasos de deltas de cursor (multiplicados por 25), flag de botón y flag de done. Se entrenó en una H100 durante aproximadamente 1 hora (parado en el paso 7.000 de 10.000, batch 128).

La innovación clave de la v3 frente a versiones anteriores es dibujar el cursor dentro de la imagen y entrenar el encoder de visión: la v0 (visión congelada, sin cursor) lograba un 25% en páginas no vistas, mientras que la v3 alcanza el 98%. La evaluación se hace en un simulador de bucle cerrado: éxito significa pulsar y soltar dentro del botón correcto y decir done en menos de 4 segundos desde una posición inicial aleatoria.

## Capacidades

- Movimiento de cursor y clic sobre elementos de una GUI a partir de captura de pantalla e instrucción de texto, a unos 30 Hz.
- Generación de chunks de acción de 20 pasos con flow matching (4 pasos de denoising), ejecutando solo el primero en cada fotograma.
- Percepción del propio cursor: el modelo ve la flecha dibujada en la imagen en su posición actual.
- Generalización motora a iconos no vistos en pareja (flecha frente a papelera): 90% de éxito.
- Generalización a tableros de diana en página en blanco con la instrucción "click the target", nunca vista: 12 de 12.
- Persecución de un botón Delete que se mueve y rebota: 10 de 20 capturas con el checkpoint del paso 5.000.
- Señal de finalización (done) cuando el éxito se parece al estilo de éxito visto en entrenamiento.
- No soporta instrucciones nuevas que impliquen atributos como el color ("click the red target"): acierta al azar (4 de 12), siempre elige una diana pero ignora la palabra de color.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües declaradas.

## Casos de uso

- Automatización de pruebas de interfaz web: el modelo puede localizar y pulsar botones Submit o Delete en páginas generadas o cambiantes, integrándose en pipelines de QA para verificar que los controles responden.
- Rellenado de formularios simples: dado un botón de envío, el agente mueve el cursor y hace clic, útil como primitiva de bajo nivel dentro de un agente mayor que gestione el resto del flujo.
- Prototipado de agentes de computer-use: sirve como componente motor reutilizable que otros sistemas pueden invocar para ejecutar la acción física de clic una vez decidido el objetivo.
- Investigación en VLA y flow matching: el checkpoint y los experimentos documentados (v0 a v4) permiten reproducir y extender el estudio sobre transferencia de habilidades motoras.
- Tareas de aim-trainer o dianas sintéticas: el modelo generaliza a tableros de diana no vistos, lo que lo hace adecuado para experimentos de control motor en entornos simulados.
- Interacción con elementos en movimiento: con el checkpoint del paso 5.000 puede perseguir botones que se desplazan, útil para estudiar seguimiento visual en tiempo real.
- Educación y demos: al ejecutarse a 35-60 ms por fotograma en un portátil Apple M-series, permite demostraciones interactivas de agentes GUI sin infraestructura pesada.

## Benchmarks y rendimiento

| Prueba | Entrenamiento visto | Resultado |
|---|---|---|
| Páginas Submit/Delete no vistas | Sí (esta tarea) | 98% de éxito |
| Emparejamiento de iconos no vistos (flecha vs papelera) | No | 90% |
| Tablero de diana en página en blanco ("click the target") | No | 12/12 |
| Botón Delete que se mueve y rebota | No | 10/20 capturas (checkpoint paso 5.000) |
| "Click the red target" entre otras dianas | No | ~azar (4/12), ignora el color |
| Decir done cuando el éxito difiere del de entrenamiento | No | nunca se detiene |

Evolución por versiones en páginas no vistas: v0 25%, v1 21%, v2 8%, v3 98%, v4 22% (parado en 2.000 pasos con 7 tipos de instrucción nuevos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 500M parámetros totales y 211M entrenables, el modelo cabe holgadamente en GPUs de consumo, aunque el repo no publica cifras de VRAM.
- GPU recomendadas: entrenado en una H100; inferencia probada en la GPU de un portátil Apple M-series a 35-60 ms por fotograma.
- Cabe en GPU de consumo: sí, por tamaño (500M), aunque no se especifican modelos concretos ni cuantizaciones.
- Opciones de despliegue: no disponible (el repo usa PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia: 35-60 ms por fotograma en Apple M-series, equivalente a unos 30 Hz de decisiones.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Click Policy v3 | 500M (211M entrenables) | no disponible | VLA de point-and-click con flow matching sobre SmolVLM2 | apache-2.0 | Hugging Face |
| SmolVLA | no disponible | no disponible | VLA pequeño con flow matching (referencia del proyecto) | no disponible | no disponible |
| ShowUI-π | no disponible | no disponible | VLA de GUI en el estilo citado por el autor | no disponible | no disponible |
| SmolVLM2-500M-Video-Instruct | 500M | no disponible | VLM base sobre el que se construye | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un primer paso de investigación, no un agente terminado: solo hace bien una tarea estrecha (clic en Submit o Delete).
- No aprende instrucciones nuevas con facilidad: la v4, afinada con 7 tipos de instrucción nuevos, solo alcanzó un 22% en páginas no vistas parada en 2.000 pasos.
- Ignora atributos como el color en las instrucciones: siempre elige una diana pero no distingue la correcta.
- La señal de done está ligada a los estilos de éxito vistos en entrenamiento; si el éxito se manifiesta de otra forma (por ejemplo, la diana desaparece), nunca se detiene.
- El seguimiento de objetos en movimiento es limitado: 10 de 20 capturas en el mejor checkpoint.
- Sesgos conocidos: no documentados; el entrenamiento usa páginas sintéticas, por lo que puede no generalizar a interfaces reales complejas.
- Riesgo de alucinación: no evaluado; el modelo genera acciones, no texto libre.
- Idiomas: no declarados; las instrucciones de entrenamiento son en inglés.
- Licencia apache-2.0, que permite uso comercial, pero el autor no garantiza idoneidad para producción.
- Existe una versión posterior, click-policy-v5, que el autor recomienda; la model card de v3 está truncada en ese punto.

## Enlaces

- Hugging Face: https://huggingface.co/tanaysingh1/click-policy-v3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Paper ShowUI-π: https://arxiv.org/abs/2512.24965
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Paper adicional citado (arxiv:2410.24164): https://arxiv.org/abs/2410.24164
- Versión posterior click-policy-v5: https://huggingface.co/tanaysingh1/click-policy-v5 (referenciada en la model card)
