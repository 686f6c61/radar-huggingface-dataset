# ZedHez/Nemotron-3.5-Lightning-30B-A3B-Basalt

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Basalt es un paquete de pesos cuantizados en NVFP4 derivado del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 de NVIDIA, publicado por el usuario ZedHez. Se trata de una variante orientada a ejecución sobre GPU Blackwell (arquitectura `sm_120`/`sm_121`, como la RTX 5090) mediante el motor Basalt, rama del motor `nemotronh`. El modelo es de tipo texto (generación de texto) y está pensado para despliegue local en hardware consumer de gama alta con soporte nativo de FP4.

El modelo base es un MoE de NVIDIA con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos, según la nomenclatura `30B-A3B`. El paquete Basalt hereda esa arquitectura y la cuantiza a NVFP4, un formato de 4 bits con escalado de bloque pensado para las unidades tensor de las GPU Blackwell. Esta cuantización reduce drásticamente la huella de memoria y permite ejecutar un MoE de 30B en una única GPU de consumo.

La relevancia de esta publicación radica en que facilita la inferencia local de un modelo de escala 30B en hardware consumer, algo inviable en precisión completa. No obstante, el propio autor advierte de que los pesos se están subiendo activamente y de que no deben descargarse hasta que se publique la model card final y el fichero `SHA256SUMS`, por lo que debe considerarse un artefacto en estado preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (motor Basalt, rama `nemotronh`) |
| Parametros totales | 30B (según nomenclatura `30B-A3B`) |
| Parametros activos | 3B (según nomenclatura `30B-A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `other`) |
| Formato de pesos | Pesos para motor Basalt (no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de NVIDIA con 30B de parámetros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. La variante Basalt aplica cuantización NVFP4, un formato de 4 bits con escalado de bloque diseñado para las unidades tensor de las GPU Blackwell, lo que permite almacenar y multiplicar pesos en FP4 con menor consumo de memoria y mayor throughput en dichas arquitecturas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco se detallan innovaciones técnicas específicas más allá de la cuantización NVFP4 y el uso del motor Basalt. El autor menciona que los benchmarks completos, gráficas, model card y parches reproducibles del motor se publicarán próximamente.

## Capacidades

- Generación de texto en modo texto (los paquetes Bolt y Super VL son text-only; la torre de visión RADIO no está incluida).
- Razonamiento y generación de código: capacidades inferidas de la familia Nemotron, no documentadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; se confirma que no incluye visión.

## Casos de uso

- Inferencia local de un MoE de 30B en una RTX 5090: la cuantización NVFP4 reduce la huella de memoria lo suficiente para ejecutar el modelo en una única GPU consumer Blackwell, útil para desarrolladores que quieren experimentar con modelos de escala 30B sin acceso a clústeres.
- Evaluación de cuantización NVFP4: el paquete sirve para medir la degradación de calidad frente al modelo base en FP16/BF16, comparando perplejidad y benchmarks en tareas de generación.
- Prototipado de aplicaciones de texto en local: generación de texto, resúmenes y redacción en entornos sin conexión a la nube, aprovechando la eficiencia del MoE (3B activos) para latencias bajas.
- Investigación sobre motores de inferencia: el paquete incluye parches reproducibles del motor Basalt, útil para estudiar el soporte de FP4 en Blackwell.
- Pruebas de estrés de hardware: el autor publica benchmarks de estrés sobre hardware, por lo que el paquete puede usarse para validar el rendimiento sostenido de una GPU Blackwell bajo carga.
- Integración en pipelines de generación de texto: mediante la librería `basalt` y el pipeline `text-generation`, puede integrarse en servicios locales de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los benchmarks de estrés completos y las gráficas se publicarán próximamente.

## Requisitos de hardware

- GPU Blackwell obligatoria: `sm_120` o `sm_121` (por ejemplo, RTX 5090) como GPU principal.
- Motor Basalt (rama `nemotronh`) requerido para la ejecución.
- VRAM estimada: no disponible de forma explícita; con 30B de parámetros en NVFP4 (4 bits) el peso teórico ronda los 15 GB, más overhead de activaciones y KV cache, pero no se ha confirmado en la información proporcionada.
- No cabe en GPU consumer no Blackwell (Ampere, Ada) por falta de soporte NVFP4.
- Opciones de despliegue: motor Basalt; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-Basalt | 30B totales / 3B activos | no disponible | openmdw-1.1 | Hugging Face (preliminar) |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | 30B totales / 3B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de 30B MoE en 4 bits | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de otras familias; la única referencia directa es el modelo base de NVIDIA del que deriva.

## Limitaciones y advertencias

- Artefacto preliminar: el autor advierte explícitamente de que los pesos se están subiendo y de que no deben descargarse hasta que se publique la model card final y `SHA256SUMS`.
- Solo texto: los paquetes Bolt y Super VL no incluyen la torre de visión RADIO, por lo que no hay capacidades multimodales.
- Requiere hardware Blackwell (`sm_120`/`sm_121`) y el motor Basalt; no es portable a GPU anteriores ni a motores estándar sin adaptación.
- Licencia openmdw-1.1: es necesario revisar sus términos para uso comercial, ya que la etiqueta es `other`.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse antes de uso en producción.
- Idiomas y contexto: no disponibles, lo que impide planificar despliegues multilingües o de contexto largo.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ZedHez/Nemotron-3.5-Lightning-30B-A3B-Basalt
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
