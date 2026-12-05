# oggata/mesa-world-model-sharp-v01

## Resumen

MESA World Model es un modelo de mundo condicionado por acciones desarrollado por el usuario oggata, que aprende a predecir lo que ve un residente de la simulacion urbana MESA (Multi Entity Simulation Architecture) cuando se mueve por una ciudad generada de forma procedural. Dado un historial de fotogramas en primera persona y una accion discreta (avanzar, girar a la izquierda, girar a la derecha, retroceder), el modelo predice el siguiente estado visual en el espacio de caracteristicas de un codificador DINOv2 congelado, siguiendo la receta DINO-WM. Un decodificador separado convierte esas caracteristicas predichas de vuelta a imagenes para visualizar la "imaginacion" del modelo.

El modelo es deliberadamente pequeno: unos 11 millones de parametros entrenables en el modelo de mundo (Transformer de 6 capas, anchura 384, 8 cabezas), sobre un codificador DINOv2 ViT-S/14 congelado de 21 millones de parametros. Trabaja con una ventana de contexto de 3 fotogramas (768 tokens) y una resolucion de imagen de 224x224 que se tokeniza en 16x16 parches de 384 dimensiones. El repositorio ocupa 0,3 GB y la licencia es Apache 2.0.

Su relevancia radica en que demuestra que un modelo de mundo aprendido puede sustituir a un renderizador en tareas de planificacion: generaliza a ciudades no vistas durante el entrenamiento (entrenado en 64 ciudades, evaluado en 16 nuevas), incorpora una cabeza de dinamica inversa que recupera la accion a partir de dos fotogramas, y permite planificar en la imaginacion con CEM y MPC a partir de una imagen objetivo. Todo el pipeline se entrena desde cero en un cuaderno de Colab en unos 40-60 minutos sobre una A100 y se ejecuta en un Space gratuito de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo con Transformer encoder pre-norm (forward dynamics) sobre caracteristicas de DINOv2 ViT-S/14 congelado; cabeza de dinamica inversa y decodificador de imagen |
| Parametros totales | 11,0 M entrenables en el modelo de mundo; 21 M en el codificador DINOv2 congelado (no almacenado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3 fotogramas (768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y japones (etiquetas de la model card; el modelo no procesa texto, opera sobre imagenes y acciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema DINO-WM. Un codificador DINOv2 ViT-S/14 congelado transforma cada imagen en primera persona de 224x224 en 16x16 tokens de parche de 384 dimensiones. El modelo de mundo es un Transformer encoder pre-norm de 6 capas, anchura 384 y 8 cabezas que recibe una secuencia de 3 fotogramas (768 tokens); la incrustacion de la accion se suma a cada token y una mascara causal a nivel de fotograma permite que el fotograma i atienda solo a los fotogramas 0..i. El modelo predice un residuo sobre las caracteristicas del fotograma actual para obtener z_{t+1}. Una cabeza de dinamica inversa aprende a recuperar la accion a partir del par (z_t, z_{t+1}), y un decodificador convierte z en imagenes de 128x128, usado solo para visualizar la imaginacion y nunca para planificar.

El entrenamiento se realiza desde cero sobre datos generados por el mismo generador de mapas y el renderizador mesa-clouds-renderer que alimentan la retransmision en directo de MESA en YouTube. Se usan 64 ciudades generadas proceduralmente para entrenamiento y 16 ciudades no vistas para evaluacion, de modo que el modelo aprende como se mueve la vista al caminar o girar en lugar de memorizar un mapa concreto. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables al tratarse de un modelo de mundo). La innovacion principal es el uso de un simulador aprendido como sustituto del renderizador, con planificacion en la imaginacion mediante CEM y MPC.

## Capacidades

- Prediccion de video en primera persona condicionada por acciones discretas (avanzar, girar a la izquierda, girar a la derecha, retroceder).
- Modelado de dinamica directa (forward dynamics) en el espacio de caracteristicas de DINOv2.
- Dinamica inversa: recuperacion de la accion tomada entre dos fotogramas (video a accion).
- Planificacion en la imaginacion a partir de una imagen objetivo, con busqueda de secuencias de acciones mediante CEM y MPC y ejecucion posterior en el entorno real.
- Generalizacion a ciudades no vistas durante el entrenamiento.
- Decodificacion de caracteristicas predichas a imagenes de 128x128 para visualizar la imaginacion del modelo.
- Simulacion de trayectorias encadenando predicciones (caminar por la ciudad dentro de la imaginacion del modelo).
- No soporta tool calling, function calling, agentes basados en texto ni capacidades multilingues de procesamiento de lenguaje; las etiquetas de idioma de la model card no implican procesamiento de texto.

## Casos de uso

- Investigacion en modelos de mundo: servir como banco de pruebas reproducible y de bajo coste para estudiar dinamica aprendida, ya que todo el pipeline se entrena en 40-60 minutos en una A100 y corre en CPU.
- Planificacion basada en modelo: usar la cabeza de dinamica directa junto con CEM y MPC para que un agente busque secuencias de acciones que le lleven a una imagen objetivo dentro de la imaginacion del modelo antes de ejecutarlas en el entorno real.
- Navegacion en entornos simulados: entrenar o evaluar politicas de navegacion en primera persona sobre las predicciones del modelo, aprovechando su generalizacion a 16 ciudades no vistas.
- Aprendizaje por imitacion y etiquetado automatico de acciones: emplear la cabeza de dinamica inversa para inferir la accion entre pares de fotogramas y generar etiquetas en datos de video sin anotacion manual.
- Prototipado de simuladores aprendidos: sustituir temporalmente el renderizador por el modelo de mundo para experimentar con arquitecturas de simulacion antes de invertir en un motor grafico completo.
- Demostraciones interactivas y divulgacion: el Space de Hugging Face permite comparar en el navegador el renderizado real con la imaginacion del modelo pulsando botones de accion, util para articulos, clases y videos.
- Estudio de acumulacion de error: desactivar la reimaginacion desde lo realmente visible permite observar como se degradan las predicciones encadenadas, un caso de uso relevante para investigar estabilidad a largo plazo en modelos de mundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion sobre 16 ciudades no vistas y tiempos de entrenamiento (40-60 minutos en una A100), pero no incluye metricas numericas como MMLU, HumanEval o GSM8K, que ademas no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 11 M de parametros entrenables y un codificador DINOv2 ViT-S/14 de 21 M, el modelo completo cabe holgadamente en menos de 1 GB en precision FP32, aunque el consumo real depende del decodificador y del pipeline de inferencia.
- GPU recomendadas: el autor indica que el entrenamiento completo cabe en una A100 en 40-60 minutos; para inferencia basta una GPU consumer modesta o incluso CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna; el Space de demostracion funciona en CPU gratuita.
- Opciones de despliegue: PyTorch con safetensors, carga del codificador DINOv2 mediante torch.hub, y despliegue como Space de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MESA World Model (este) | 11 M entrenables + 21 M congelados | 3 fotogramas | Modelo de mundo condicionado por acciones en espacio DINOv2 | Apache 2.0 | Hugging Face, Space y GitHub |
| DINO-WM | No disponible en la informacion proporcionada | No disponible | Modelo de mundo sobre caracteristicas DINOv2 (receta de referencia) | No disponible | Paper arXiv:2411.04983 |
| DINOv2 ViT-S/14 | 21 M | No aplica (codificador de vision) | Extraccion de caracteristicas visuales | No disponible en la informacion proporcionada | torch.hub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo opera exclusivamente sobre imagenes y cuatro acciones discretas; no procesa texto ni mantiene conversaciones, pese a las etiquetas de idioma de la model card.
- La ventana de contexto es muy corta (3 fotogramas), lo que limita la coherencia temporal en secuencias largas.
- Al encadenar predicciones sin reimaginar desde lo realmente visible, el error se acumula rapidamente, como advierte el propio autor en la demostracion.
- La generalizacion se ha evaluado solo a 16 ciudades generadas por el mismo generador de mapas; no hay evidencia de transferencia a entornos visualmente distintos.
- El decodificador produce imagenes de 128x128 y se usa solo para visualizar la imaginacion, no para planificar; la calidad visual de la imaginacion es limitada.
- No se documentan sesgos especificos, pero al entrenarse sobre un unico dominio sintetico puede heredar las caracteristicas visuales y de diseno de ese generador.
- Riesgo de alucinacion entendido como predicciones visuales plausibles pero incorrectas al alejarse de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el codificador DINOv2 se carga desde torch.hub y su licencia debe verificarse por separado.
- No se especifican requisitos de cuantizacion ni soporte para formatos distintos de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oggata/mesa-world-model-sharp-v01
- Perfil del autor en Hugging Face: https://huggingface.co/oggata
- Repositorio GitHub del renderizador: https://github.com/oggata/mesa-clouds-renderer
- Demo interactiva (Space): https://huggingface.co/spaces/oggata/mesa-world-model-sim
- Blog del autor: https://zenn.dev/oggata/books/fccaa80b4c38bb
- Video de demostracion: https://www.youtube.com/watch?v=jidF7Oky-XU
- Retransmision en directo 24/7 de MESA: https://www.youtube.com/live/MXz9-ZCeH6w
- Paper DINO-WM: https://arxiv.org/abs/2411.04983
- Paper DINOv2: https://arxiv.org/abs/2304.07193
