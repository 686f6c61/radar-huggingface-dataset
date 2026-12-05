# RedHatAI/Qwen3.8-2.4T-A95B-NVFP4-REAP-50

## Resumen

Qwen3.8-2.4T-A95B-NVFP4-REAP-50 es una versión optimizada del modelo Qwen/Qwen3.8-2.4T-A95B, publicada por RedHatAI. Se trata de un transformer de tipo Mixture-of-Experts (MoE) que combina cuantización NVFP4 en las capas lineales de los expertos con una poda REAP del 50% de los expertos. El resultado es una reducción drástica del espacio en disco y de los requisitos de memoria GPU en las capas MoE, manteniendo la precisión original en atención y en el resto de capas no cuantizadas.

El modelo base declara 2,4 billones de parámetros totales con 95.000 millones activos por token, aunque el checkpoint cuantizado y podado almacena 1,26 billones de parámetros efectivos. Está pensado para servir con vLLM mediante tensor parallelism y expert parallelism, y su licencia MIT facilita el uso comercial sin restricciones adicionales.

Su relevancia actual radica en que permite desplegar un modelo de escala frontera en infraestructura mucho más modesta que la requerida por el modelo sin optimizar, a costa de una pérdida de rendimiento moderada: recupera el 97,95% en GPQA Diamond y el 89,05% en DeepSWE v1.1 respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForCausalLM (transformer MoE) |
| Parametros totales | 1.260.578.813.824 (checkpoint podado y cuantizado); el modelo base declara 2,4 T |
| Parametros activos | 95 B (según el nombre del modelo base; no confirmado para el checkpoint podado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 en pesos y activaciones de las capas lineales de los expertos); atención y capas no MoE en precisión original; formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del Qwen3.8-2.4T-A95B, un transformer MoE de gran escala. La optimización aplicada por RedHatAI consta de dos componentes: por un lado, cuantización de precisión mixta con el esquema NVFP4 sobre los pesos y activaciones de las capas lineales de los expertos, lo que reduce de 16 a 4 bits por parámetro en esas capas; por otro, una poda REAP del 50% de los expertos, que elimina la mitad de las rutas de expertos del MoE. Solo se cuantizan los operadores lineales de los expertos; la atención y el resto de capas conservan su precisión original.

La herramienta empleada es LLM Compressor, del proyecto vLLM, con exportación en formato compressed-tensors. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base recibió RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento complejo, evidenciado por su rendimiento en GPQA Diamond (90,7 tras la optimización).
- Generación y resolución de tareas de código, con resultados en DeepSWE v1.1 (50,4).
- Soporte de modo de razonamiento explícito: el despliegue con vLLM incluye `--reasoning-parser qwen3`, lo que indica compatibilidad con las etiquetas think del modelo Qwen3.
- Compatibilidad con endpoints OpenAI a través de vLLM (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Visión y audio: no disponibles; el modelo es solo de texto (entrada y salida de texto).

## Casos de uso

- Razonamiento científico y técnico de alta exigencia: el modelo mantiene el 97,95% del rendimiento del original en GPQA Diamond, por lo que sirve para responder preguntas de nivel doctorado en física, química y biología con un coste de infraestructura muy inferior al del modelo sin optimizar.
- Asistencia en ingeniería de software: con un 89,05% de recuperación en DeepSWE v1.1, es adecuado para revisión de código, generación de parches y resolución de incidencias en repositorios grandes, integrándose en pipelines mediante la API compatible con OpenAI de vLLM.
- Despliegue en clústeres de 8 GPU: la configuración recomendada (`--tensor-parallel-size 8 --enable-expert-parallel`) permite servir el modelo en un nodo de 8 aceleradores, lo que lo hace viable para equipos con infraestructura de datacenter media.
- Investigación sobre cuantización y poda: al ser un checkpoint abierto con licencia MIT, sirve como referencia para estudiar el impacto de NVFP4 y REAP en modelos MoE de escala frontera, comparando recuperación de precisión por tarea.
- Generación de documentación técnica y análisis de textos largos: aunque la longitud de contexto no está documentada, el modelo base de la familia Qwen3 suele ofrecer ventanas amplias; conviene verificar el valor exacto antes de usarlo en producción con documentos extensos.
- Prototipado de agentes conversacionales con razonamiento multi-paso: el parser de razonamiento de Qwen3 permite separar la cadena de pensamiento de la respuesta final, útil en asistentes que deben justificar sus decisiones.
- Evaluación comparativa de modelos frontera: su licencia permisiva y su tamaño reducido en disco (810,6 GB) facilitan su inclusión en estudios de benchmarking reproducibles frente a alternativas propietarias.

## Benchmarks y rendimiento

| Categoria | Benchmark | Qwen/Qwen3.8-2.4T-A95B | RedHatAI/Qwen3.8-2.4T-A95B-NVFP4-REAP-50 | Recuperacion |
|---|---|---|---|---|
| Razonamiento | GPQA Diamond | 92,6 | 90,7 | 97,95% |
| Codigo | DeepSWE (v1.1) | 56,6 | 50,4 | 89,05% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 810,6 GB en disco; en inferencia con NVFP4 se requiere un volumen de memoria GPU del mismo orden, distribuido entre varias GPU. No se dispone de una cifra oficial de VRAM mínima.
- GPU recomendadas: la configuración de referencia usa tensor parallelism de 8, lo que apunta a 8 GPU de datacenter (H100, H200, B200 o similares con soporte NVFP4). Las GPU Blackwell son las que aprovechan nativamente el formato FP4.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el tamaño del checkpoint lo impide.
- Opciones de despliegue: vLLM es el backend documentado y recomendado, con `--tensor-parallel-size 8 --enable-expert-parallel --reasoning-parser qwen3`. La compatibilidad con llama.cpp, Ollama o TGI no está confirmada y es poco probable dado el formato NVFP4 y el tamaño.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RedHatAI/Qwen3.8-2.4T-A95B-NVFP4-REAP-50 | 1,26 T en checkpoint (95 B activos) | no disponible | MIT | Hugging Face | Cuantizado NVFP4 y podado REAP 50% |
| Qwen/Qwen3.8-2.4T-A95B | 2,4 T (95 B activos) | no disponible | no disponible en la información | Hugging Face | Modelo base sin optimizar; mayor precisión y mayores requisitos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La poda REAP del 50% y la cuantización NVFP4 degradan el rendimiento: la caída más acusada se observa en código (DeepSWE v1.1 pasa de 56,6 a 50,4, una recuperación del 89,05%), por lo que no se recomienda para tareas de código donde se exija la máxima precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; la cuantización puede amplificarlo en dominios poco representados.
- No se documentan sesgos conocidos, composición del dataset ni idiomas soportados, lo que dificulta evaluar su comportamiento en contextos culturales o lingüísticos específicos.
- La longitud de contexto no está disponible; no debe asumirse un valor concreto sin verificarlo en la configuración del modelo base.
- El formato NVFP4 requiere hardware compatible (GPU Blackwell) y vLLM con soporte de compressed-tensors; otros backends pueden no funcionar.
- El despliegue exige múltiples GPU de datacenter; no es viable en entornos de una sola GPU.
- Licencia MIT: permite uso comercial y modificación sin restricciones adicionales, pero conviene revisar las condiciones del modelo base Qwen por si impusieran requisitos adicionales.
- El modelo es solo de texto; no procesa imágenes ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3.8-2.4T-A95B-NVFP4-REAP-50
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B
- LLM Compressor: https://github.com/vllm-project/llm-compressor
