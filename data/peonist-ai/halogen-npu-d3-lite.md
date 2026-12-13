# peonist-ai/halogen-npu-d3-lite

## Resumen

halogen-npu-d3-lite es la conversión para la NPU XDNA2 de AMD Ryzen AI (plataforma Strix Halo) del modelo de decisión vllm-sr/d3-lite, un modelo de 0,8B parámetros que forma parte del sistema Decision 3.0 de vLLM Semantic Router. Lo publica peonist-ai y su función no es generar texto libre, sino resolver clasificaciones de tipo zero-shot: elegir entre opciones, responder sí/no y puntuar niveles ordenados sobre un estado dado. Es, por tanto, un componente de enrutamiento y decisión dentro de pipelines de inferencia, no un modelo conversacional.

La relevancia del artefacto es de infraestructura: demuestra la ejecución de un modelo de decisión sobre la NPU integrada de un SoC AMD, en paralelo a un modelo Flash que corre en la GPU y detrás del mismo puerto de servicio. Los pesos se distribuyen en un formato propietario (.hnpw) que solo carga el contenedor halogen-flash-server, de modo que el repositorio no es utilizable con transformers, llama.cpp ni vLLM.

El modelo base, vllm-sr/d3-lite, deriva de Qwen/Qwen3.5-0.8B y conserva la licencia Apache-2.0. El repositorio ocupa 3,1 GB e incluye el programa de NPU, los pesos convertidos, un tower de visión y el tokenizador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B, con tower de visión; compilado para NPU XDNA2 |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de prompt |
| Tipos de cuantizacion | no disponible (pesos convertidos a formato .hnpw para NPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .hnpw (2,27 GB) + programa de dispositivo (221 MB) + vision (153 MB) + tokenizer (13 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es vllm-sr/d3-lite, construido sobre Qwen/Qwen3.5-0.8B, un transformer denso de 0,8B parámetros. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; únicamente indica que se trata de un "decision model" de tipo System One dentro de Decision 3.0 de vLLM Semantic Router, especializado en clasificación zero-shot con un contrato de salida propio (choice, noul y score).

La innovación técnica del artefacto es la conversión a NPU: los pesos se transforman al formato .hnpw y se acompañan de un programa de dispositivo compilado para XDNA2, más un programa y pesos separados para el tower de visión. Según la model card, el modelo lee el prompt en ambas direcciones, tal como fue entrenado, y cada pregunta supone una pasada completa sobre el prompt. La conversión preserva el comportamiento del runtime CPU del modelo original: en el benchmark de decisión del autor, la NPU coincidió con la respuesta CPU en 509 de 512 preguntas, y las tres discrepancias fueron empates cercanos.

## Capacidades

- Clasificación zero-shot con tres tipos de pregunta: choice (entre 1 y 255 opciones), noul (sí/no) y score (lista ordenada de niveles).
- Procesamiento de un estado de entrada en texto, objeto o array JSON; un estado vacío se interpreta como "(empty)".
- Comprensión de imágenes: una imagen por petición (data URL o base64), visible para todas las preguntas de esa petición.
- Lectura bidireccional del prompt, conforme al entrenamiento del modelo.
- Enrutamiento y decisión dentro de pipelines de inferencia (función propia de vLLM Semantic Router).
- No soporta generación de texto libre, tool calling, agentes multi-step ni vídeo.

## Casos de uso

- Enrutamiento de peticiones en un servidor de inferencia: el modelo decide, a partir del prompt del usuario, qué modelo o ruta debe atender la petición, aprovechando su contrato de choice y su latencia de 75 ms en estados cortos.
- Clasificación de intención en atención al cliente: con preguntas de tipo choice sobre el mensaje del usuario, se etiqueta la consulta antes de derivarla a un agente o a un modelo mayor.
- Moderación y filtrado previo: preguntas noul (sí/no) sobre un estado permiten descartar o marcar contenido antes de invocar modelos más costosos.
- Puntuación de relevancia o calidad: el tipo score devuelve un nivel ordenado, útil para ranking ligero dentro de un pipeline de recuperación.
- Clasificación multimodal ligera: con el tower de visión, puede responder preguntas sobre una imagen (por ejemplo, categorizar una captura o un documento escaneado) en unos 0,2 s a 256 x 256.
- Decisión en el borde sobre hardware AMD: al ejecutarse en la NPU de un Strix Halo junto a un modelo Flash en la GPU, permite separar la carga de decisión de la de generación en un mismo equipo, sin GPU adicional.
- Evaluación automática de respuestas: preguntas de tipo score sobre pares estado-pregunta para asignar niveles de calidad en un banco de pruebas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Benchmark de decisión propio (512 preguntas) | 509 coincidencias con la respuesta CPU; 3 discrepancias, empates cercanos |
| CV-Bench (64 preguntas) | 63 coincidencias con la respuesta CPU; 1 discrepancia, empate cercano |
| Latencia, estado corto | ~75 ms por pregunta (incluye HTTP) |
| Latencia, 700 tokens | ~185 ms por pregunta |
| Latencia, 3.600 tokens | ~650 ms por pregunta |
| Latencia con imagen 256 x 256 | ~0,2 s (incluye vision tower) |
| Latencia con imagen 768 x 768 | ~0,47 s (incluye vision tower) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU XDNA2 de AMD Ryzen AI en plataforma Strix Halo; el modelo no se ejecuta en GPU ni CPU a través de este repositorio.
- Controlador de NPU y XRT con su plugin de NPU instalados en el host.
- Reloj de fabric de la GPU fijado mientras la NPU trabaja junto a la GPU.
- Contenedor halogen-flash-server 0.18.12 o superior (0.18.11 para revisiones anteriores), con HALOGEN_DOWNLOAD activo y HALOGEN_NPU_MODELS=d3-lite.
- Espacio en disco: 3,1 GB para el repositorio completo; los ficheros se descargan en /models/npu/d3-lite/ con verificación de tamaño y checksum.
- VRAM: no aplica; el consumo es de memoria del sistema y de la NPU, no se especifica en la información disponible.
- Opciones de despliegue: exclusivamente halogen-flash-server; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se publican latencias por pregunta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Ejecución |
|---|---|---|---|---|---|
| halogen-npu-d3-lite | 0,8B | 8.192 tokens | Clasificación zero-shot / decisión | Apache-2.0 | Solo NPU XDNA2 vía halogen-flash-server |
| vllm-sr/d3-lite (origen) | 0,8B | no disponible | Clasificación zero-shot / decisión | Apache-2.0 | Runtime CPU del proyecto |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Generación de texto general | Apache-2.0 | transformers, vLLM, llama.cpp, etc. |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros solo cargan dentro del contenedor halogen-flash-server sobre la NPU; no funcionan en transformers ni en ningún otro runtime, y el widget de Hugging Face está desactivado deliberadamente.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-step.
- No sirve vídeo; solo admite una imagen por petición, con presupuesto de píxeles entre 65.536 y 1.638.400 y un máximo de 768 x 768 (2.304 parches de 16 píxeles).
- El límite de prompt es de 8.192 tokens; los estados más largos no están cubiertos.
- Los idiomas soportados no se documentan, por lo que el comportamiento multilingüe es incierto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un clasificador, el riesgo se traslada a decisiones de enrutamiento incorrectas.
- Dependencia de hardware muy específica (Strix Halo, XDNA2, driver y XRT), lo que limita la portabilidad y complica la reproducción en otros entornos.
- Las discrepancias frente al runtime CPU (3 de 512 en decisión, 1 de 64 en CV-Bench) se describen como empates cercanos, pero implican una pequeña variación no determinista en la salida.
- La licencia Apache-2.0 permite uso comercial, pero el programa de NPU incluye avisos de terceros en devices/NOTICE.md que conviene revisar antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peonist-ai/halogen-npu-d3-lite
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Documentación de NPU: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/NPU.md
- Discord del proyecto: https://discord.gg/bcm6QknaV6
