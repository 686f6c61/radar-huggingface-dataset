# tencent/Hy-Embodied-Apexio-1.0-nano-umt5

## Resumen

Hy-Embodied-Apexio-1.0-nano-umt5 es el núcleo PerAction preentrenado de la familia Hy-Embodied-Apexio-1.0 (Hy-Apexio), desarrollada por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. No es un modelo de lenguaje generativo al uso: es un modelo de robótica encarnada (embodied AI) que actúa como política de acción sobre un espacio de estado-acción de cuerpo completo de 100 dimensiones denominado pose100, compartido por todos los cuerpos de preentrenamiento. Su función es servir de punto de partida para el postentrenamiento en un robot concreto.

La variante nano combina un núcleo PerAction de 0,47B parámetros con un codificador de cognición congelado (Cognition-Sys1) basado en UMT5-small con un vocabulario recortado a 32k tokens (35M). El conjunto de pesos publicados suma 394.746.333 parámetros en safetensors, en un repositorio de 1,0 GB. La arquitectura PerAction es un Mixture-of-Transformers de anchura 768 y profundidad 16 (12 cabezas) con tres expertos: Perception, Action y Prediction.

Resulta relevante porque expone un modelo base de robótica con licencia Apache-2.0 y un flujo de trabajo reproducible de recorte al cuerpo del robot objetivo y postentrenamiento sobre demostraciones LeRobot v3. Frente a las variantes con codificador entrenado (hy05, rynn1.1), esta versión mantiene UMT5 congelado, lo que reduce coste de cómputo en el postentrenamiento a cambio de una menor adaptación semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) con codificador UMT5-small recortado (Cognition-Sys1) |
| Parametros totales | 394.746.333 (safetensors); 0,47B en el núcleo PerAction |
| Parametros activos | no disponible (no se documenta un patrón de activación por token) |
| Longitud de contexto | no disponible (vocabulario UMT5 recortado a 32k tokens; la instrucción se lee con un pool Perceiver de profundidad 2) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4); configuración YAML; tokenizer y vocab_map.npy en umt5-small-trim32k/ |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de anchura 768 y profundidad 16 con 12 cabezas de atención, organizado en tres expertos con multiplicadores FFN distintos: Perception (4), Action (6) y Prediction (2). Se entrena desde cero sobre el espacio de estado-acción de cuerpo completo pose100 de 100 dimensiones, compartido por todos los cuerpos de preentrenamiento, lo que permite transferir el conocimiento a robots concretos mediante un recorte de las proyecciones de 100 dimensiones al cuerpo objetivo.

El módulo de cognición Cognition-Sys1 es un codificador UMT5-small con vocabulario recortado a 32k tokens (35M de parámetros), leído mediante un pool Perceiver de profundidad 2 sobre la instrucción en bruto. En esta variante nano-umt5 el codificador está congelado y sus tokens de objetivo se cachean fuera del bucle de control, de modo que no añaden latencia a la inferencia. El modelo se distribuye como checkpoint preentrenado con las cabezas de lectura inicializadas de cero, tal como las arranca el postentrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de acciones motoras de cuerpo completo en el espacio pose100 (100 dimensiones), orientada al control de robots.
- Percepción visual: el pipeline de referencia emplea el codificador DINOv3 (repositorio con acceso restringido en Hugging Face).
- Predicción: experto dedicado a la anticipación dentro del Mixture-of-Transformers.
- Interpretación de instrucciones en lenguaje natural mediante el codificador UMT5-small congelado y el pool Perceiver.
- Adaptación a un robot concreto mediante recorte de proyecciones (`apexio-peraction checkpoint init --embodiment`).
- Postentrenamiento sobre demostraciones en formato LeRobot v3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en lenguaje: no disponible (no es un modelo conversacional).
- Capacidades multilingües: no disponibles.
- Capacidad especial: bucle de control con latencia de acción declarada de 7,8 ms para la variante nano.

## Casos de uso

- Postentrenamiento en un robot humanoide o brazo articulado propio: se recorta el checkpoint al cuerpo objetivo con `apexio-peraction checkpoint init` y se ajusta sobre demostraciones LeRobot v3 del robot, aprovechando que el modelo parte de un espacio pose100 común a varios cuerpos.
- Manipulación bimanual en laboratorio: el experto Perception procesa la observación visual y el experto Action emite comandos de cuerpo completo, adecuado para tareas de alcance y agarre con instrucciones en lenguaje natural.
- Investigación en aprendizaje por imitación: el checkpoint sirve como inicialización reproducible para comparar recetas de postentrenamiento (por ejemplo, la receta RoboTwin 2.0 incluida en el repositorio).
- Prototipado rápido en robótica de bajo coste: la variante nano, con 0,47B parámetros en el núcleo y latencia de acción de 7,8 ms, permite iterar en una sola GPU sin el coste de las variantes s y m.
- Predicción de estados futuros para planificación: el experto Prediction puede emplearse para anticipar la evolución del estado pose100 antes de ejecutar una acción.
- Despliegue en entornos con cómputo limitado: el codificador de cognición congelado y el cacheo de tokens de objetivo fuera del bucle de control reducen la carga por paso de inferencia.
- Evaluación comparativa de codificadores de cognición: al compartir núcleo PerAction con las variantes hy05 y rynn1.1, permite aislar el efecto del codificador congelado frente al entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 394,7M parámetros en bf16 el peso ronda los 0,8 GB, más el codificador DINOv3 y los buffers de activación.
- GPU recomendadas: no disponibles; el ejemplo de carga usa `device="cuda"` con `dtype=torch.bfloat16`, por lo que se requiere una GPU con soporte bf16.
- GPU de consumo: previsiblemente cabe en tarjetas consumer con bf16 (por ejemplo, RTX 4090), aunque el requisito real depende del codificador visual y del pipeline; no confirmado en la documentación.
- Opciones de despliegue: paquete `apexio-peraction` del repositorio Hy-Embodied-Apexio-1.0 (`pip install -e "packages/apexio-peraction[train]"`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Entrenamiento: el ejemplo de postentrenamiento usa `torchrun --nproc_per_node 8`, es decir, 8 GPU.
- Latencia: 7,8 ms por acción en la variante nano (dato declarado por el autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-umt5 (este) | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | no disponible |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | no disponible |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | no disponible |

No se dispone de comparación con modelos de robótica de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo listo para producción: las cabezas de lectura arrancan de cero y requiere postentrenamiento en el robot objetivo.
- El codificador de cognición está congelado en esta variante, lo que limita la adaptación semántica a instrucciones específicas del dominio frente a las variantes con codificador entrenado.
- El codificador visual DINOv3 es un repositorio con acceso restringido: es necesario disponer de una cuenta autorizada por Meta y ejecutar `hf auth login`.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; en robótica, los fallos de política pueden tener consecuencias físicas.
- Idiomas soportados no disponibles; no debe asumirse cobertura multilingüe de las instrucciones.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los componentes externos (DINOv3 y datos de entrenamiento) antes de desplegar.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- No se publican resultados de benchmarks, lo que impide comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Colección de modelos Hy-Embodied-Apexio-1.0: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Guía de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Variante nano-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Variante s-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Variante m-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Variante s-rynn1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Variante s-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Variante m-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Variante m-hy05-RoboTwin (postentrenada): https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Sitio corporativo de Tencent: https://www.tencent.com/
