# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.3500.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.3500.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra online simulada donde el modelo debe navegar un catalogo, buscar productos y completar pedidos mediante acciones textuales. Lo desarrolla el usuario patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que estudia como los agentes pueden aprender de experiencias tempranas antes de disponer de recompensas fiables.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parametros y se entrena con supervisión sobre 15.678 filas expertas del dataset osunlp/early-experience, correspondientes a demostraciones humanas del entorno WebShop. El checkpoint publicado corresponde a la actualizacion 3.500 de un calendario de 5.248, es decir, 0,89 epocas, y alcanza una tasa de exito del 23,0% en el conjunto de prueba definido por el autor.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion para reproducir y comparar metodos de aprendizaje de agentes en entornos de comercio electronico simulado. La licencia llama3.2 y el hecho de que solo se publiquen pesos (sin estado del optimizador) condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso heredado de Llama 3.2 3B Instruct, sin modificaciones estructurales. El ajuste fino es completo (todos los parametros), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. Se usa el optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y un batch efectivo de 4 filas por actualizacion (una por GPU), con longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que cada respuesta es objetivo de entrenamiento.

Los datos son las filas expertas del split `webshop/` del dataset osunlp/early-experience, derivadas de demostraciones humanas sobre el catalogo completo de WebShop: 15.678 filas. El checkpoint publicado corresponde a la actualizacion 3.500 de 5.248, equivalente a 0,89 epocas. No se incluye estado del optimizador. La evaluacion se realiza sobre 256 episodios generados con semillas 1000+, sobre un WebShop de 1.000 productos con objetivos sinteticos, maximo de 15 pasos, temperatura 0,4 y top-p 1,0, siguiendo el protocolo de validacion de verl-agent. Cabe destacar que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Generacion de texto y razonamiento basico heredados de Llama 3.2 3B Instruct.
- Actuacion como agente en el entorno WebShop: emision de acciones de busqueda, navegacion y compra en formato textual.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Aprendizaje por imitacion de demostraciones humanas expertas.
- Soporte de tool calling / function calling: no disponible de forma especifica en la informacion proporcionada (el modelo base Llama 3.2 Instruct lo soporta, pero este ajuste no lo documenta).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de "early experience" comparando este checkpoint con otras actualizaciones del mismo schedule para estudiar la curva de aprendizaje en WebShop.
- Evaluacion de metodos de imitacion: usar el modelo como baseline de imitation learning frente a metodos con refuerzo o con recompensas aprendidas en el mismo entorno.
- Generacion de trayectorias sinteticas: emplear el agente para producir episodios de navegacion y compra que sirvan como datos de entrenamiento o para analisis de comportamiento.
- Analisis de errores en entornos de comercio electronico: inspeccionar las trayectorias fallidas para identificar modos de fallo (busquedas mal formuladas, seleccion de producto incorrecta) gracias a la tasa de exito medida del 23,0%.
- Prototipado de asistentes de compra en entornos simulados: integrar el modelo en un sandbox tipo WebShop para validar pipelines de agentes antes de pasar a entornos reales.
- Estudio de robustez ante objetivos sinteticos: evaluar como responde el agente a metas generadas automaticamente sobre un catalogo reducido de 1.000 productos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, 1.000 productos, max. 15 pasos, temp. 0,4, top-p 1,0) | Tasa de exito | 23,0% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en bf16 (tamano del repo); en cuantizacion de 8 bits alrededor de 3,6 GB y en 4 bits alrededor de 1,8 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40GB o H100 para el ajuste fino original (4 x A100 40GB); para inferencia basta una GPU con al menos 8 GB en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; el formato publicado es safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4_IL.3500.5248 | 3.606.752.256 | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Pesos en HF, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | no disponible en la informacion | Proposito general | llama3.2 | Publico en HF |
| Otros checkpoints del mismo schedule (actualizaciones 500, 1000, ...) | 3.606.752.256 | 4.096 | Agente WebShop | llama3.2 | No disponibles en la informacion |

No se dispone de resultados comparativos de otros agentes WebShop en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de exito del 23,0%: el agente falla en aproximadamente 3 de cada 4 episodios, por lo que no es apto para uso en produccion real.
- Puntuacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo conjunto de prueba usado para reportar el resultado.
- Checkpoint intermedio: corresponde a la actualizacion 3.500 de 5.248 (0,89 epocas), no al modelo final del schedule.
- Solo se publican pesos; no se incluye estado del optimizador, lo que impide reanudar el entrenamiento desde este punto.
- Dominio muy restringido: entrenado exclusivamente sobre filas expertas de WebShop, sin garantias de generalizacion a otros entornos o tareas.
- Idiomas soportados no documentados; el entrenamiento se realiza sobre un entorno en ingles presumiblemente, aunque no se confirma.
- Riesgo de alucinacion en la generacion de acciones y en la seleccion de productos, inherente a un modelo de 3B ajustado por imitacion.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- Sin pipeline declarado ni idiomas declarados en la model card, lo que dificulta su integracion automatica en herramientas de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.3500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia (Agent Learning via Early Experience): arXiv 2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Entorno WebShop (osunlp/WebShop): https://github.com/princeton-nlp/WebShop
- verl-agent: https://github.com/langfengQ/verl-agent
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
