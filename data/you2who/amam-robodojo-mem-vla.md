# you2who/AMAM-robodojo-mem-vla

## Resumen

AMAM-robodojo-mem-vla es un modelo de visión-lenguaje-acción (VLA) orientado a robótica, publicado por el usuario you2who bajo el paraguas del proyecto AMAM (AgentMem-Action-Model). Se trata de un export de pesos de inferencia, congelado en la versión `abs45000`, que permite ejecutar políticas de acción sobre observaciones del benchmark RoboDojo sin necesidad de código de entrenamiento EVA ni de descargar por separado la base Pi. El repositorio incluye pesos completos, configuración, tokenizer y metadatos de normalización específicos del benchmark.

El modelo deriva de componentes OpenPI/PaliGemma y contiene 3.353.433.872 parámetros en formato safetensors (6,7 GB de repositorio). Su pipeline declarado es `robotics`, lo que lo sitúa en la categoría de modelos que mapean instrucciones en lenguaje natural más imágenes de cámara a comandos motores de un robot. La licencia de las contribuciones propias es CC BY 4.0, aunque los pesos incorporan material upstream de Gemma cuyos términos deben conservarse.

Es relevante ahora porque la línea AMAM propone integrar memoria de agente en el bucle de acción del robot, y este export concreto está empaquetado para reproducir resultados del benchmark RoboDojo con un protocolo de observación y acción cerrado. Al ser un artefacto de inferencia y no un checkpoint de entrenamiento, está pensado para evaluación y despliegue controlado, no para reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en componentes OpenPI/PaliGemma (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 3.353.433.872 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 para contribuciones AMAM; componentes upstream (Gemma, OpenPI) bajo sus propios terminos |
| Formato de pesos | safetensors (con configuracion y tokenizer incluidos) |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de componentes OpenPI/PaliGemma, es decir, una pila de visión-lenguaje sobre la que se añade una cabeza o interfaz de acción para producir comandos de robot. No se detalla en la información disponible el tipo exacto de transformer, el número de capas, la dimensión oculta ni si emplea atención lineal u otras variantes. El nombre del proyecto (AgentMem-Action-Model) sugiere un componente de memoria de agente integrado en el bucle de acción, pero no se aportan especificaciones técnicas de ese mecanismo.

No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Lo que sí se documenta es que el artefacto es un export de inferencia congelado en la revisión `abs45000`, no un checkpoint de optimizador o de reanudación, y que incluye metadatos de normalización propios del benchmark RoboDojo. El autor advierte que las transformaciones de observación y acción no son intercambiables entre benchmarks, lo que implica que el protocolo de ejecución forma parte del propio artefacto.

## Capacidades

- Percepción visual y comprensión de instrucciones en lenguaje natural para generar acciones de robot (pipeline `robotics`).
- Ejecución de políticas de acción sobre el benchmark RoboDojo con el protocolo de normalización incluido.
- Integración de memoria de agente en el bucle de acción, según la línea de investigación AMAM (grado de implementación no detallado).
- Inferencia autocontenida: no requiere el código de entrenamiento EVA ni una descarga separada de la base Pi.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso fuera del bucle robótico: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think), visión general, audio: no disponible.

## Casos de uso

- Evaluación reproducible en RoboDojo: cargar el repositorio completo en `models/robodojo_mem/vla/abs45000` y ejecutar el protocolo de observación/acción incluido para replicar los resultados del benchmark con la versión congelada `abs45000`.
- Investigación en manipulación robótica: usar el modelo como política de referencia para comparar variantes con y sin memoria de agente dentro del mismo entorno simulado.
- Estudio de integración memoria-acción: analizar cómo el componente de memoria del proyecto AMAM afecta a la secuencia de acciones en tareas de horizonte largo, partiendo de este export fijo.
- Baseline en publicaciones: servir como punto de comparación congelado y citable (revisión `abs45000`) frente a nuevos métodos VLA.
- Prototipado de pipelines de inferencia robótica: validar la cadena de preprocesado de imágenes, tokenización de instrucciones y desnormalización de acciones antes de portar el modelo a un robot real.
- Docencia y divulgación: demostrar el funcionamiento de un VLA completo con pesos abiertos en un entorno de benchmark controlado, sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa: el repositorio ocupa 6,7 GB, por lo que se necesita al menos ese espacio más overhead de activaciones y del codificador visual; una estimación conservadora sitúa el mínimo en torno a 8-10 GB en fp16.
- GPU recomendadas: A100 o H100 para evaluación a gran escala y ejecución por lotes; RTX 4090 (24 GB) como opción de gama alta para consumidor.
- Cabe en GPU de consumidor: probablemente en RTX 4090 y GPUs con 16 GB o más; en tarjetas de 8-12 GB requeriría cuantización, que no está documentada para este artefacto.
- Opciones de despliegue: el autor no documenta vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es el código del repositorio AgentMem-Action-Model con los pesos copiados a la ruta indicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMAM-robodojo-mem-vla | 3.353 M | no disponible | VLA robotica (RoboDojo) | CC BY 4.0 (contribuciones) + terminos upstream | Hugging Face |
| OpenPI / Pi (base upstream) | no disponible | no disponible | VLA robotica general | terminos propios | referenciado como componente |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Es un export de inferencia congelado (`abs45000`): no sirve para reanudar entrenamiento ni para ajuste fino directo como checkpoint de optimizador.
- El protocolo de normalización y ejecución está atado al benchmark RoboDojo; usarlo con otras observaciones o acciones puede producir resultados inválidos.
- La licencia CC BY 4.0 cubre solo las contribuciones AMAM; los componentes upstream (Gemma, OpenPI, PaliGemma) mantienen sus propios términos y deben conservarse los ficheros de licencia incluidos.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución; en robótica, una acción errónea puede tener consecuencias físicas.
- No se documentan idiomas soportados ni capacidades de conversación general; no debe tratarse como un LLM de propósito general.
- Sin datos de benchmarks publicados, no es posible verificar el rendimiento real frente a alternativas.
- El número de descargas (54) y de likes (0) indica una adopción muy temprana; la validación por la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/you2who/AMAM-robodojo-mem-vla
- Modelo VLM relacionado: https://huggingface.co/you2who/AMAM-robodojo-mem-vlm
- Dataset de anotaciones: https://huggingface.co/datasets/you2who/AMAM-robodojo-mem-annotations
- Código: https://github.com/utomm/AgentMem-Action-Model
- Proyecto: https://agent-mem-action-model.github.io/
- Paper: https://arxiv.org/abs/2609.11308
