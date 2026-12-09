# RedHatAI/DeepSeek-V4-Flash-BF16

## Resumen

DeepSeek-V4-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI, presentado como la variante compacta de la familia DeepSeek-V4. Cuenta con 284.000 millones de parámetros totales y 13.000 millones activos por token, lo que lo sitúa en un equilibrio entre capacidad y coste de inferencia. Su rasgo más destacado es una ventana de contexto de un millón de tokens, soportada por una arquitectura de atención híbrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA).

El modelo que nos ocupa, RedHatAI/DeepSeek-V4-Flash-BF16, es una conversión a precisión BF16 del checkpoint original de DeepSeek (publicado en FP4 + FP8 mixto), distribuida por Red Hat AI. Esta versión permite ejecutar el modelo en hardware que no soporta nativamente los formatos de cuantización de bajo bit del original, a cambio de un peso en disco de aproximadamente 1,14 TB. Está pensada para despliegues en infraestructura propia con GPUs de gran memoria.

La relevancia del modelo radica en su combinación de contexto extremo, licencia MIT y un pipeline de post-entrenamiento que incluye SFT, RL con GRPO y destilación on-policy para consolidar expertos de dominio. Según la documentación del autor, la variante Flash-Max alcanza un rendimiento de razonamiento cercano a la versión Pro cuando se le concede un mayor presupuesto de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (CSA + HCA) y Manifold-Constrained Hyper-Connections (mHC) |
| Parametros totales | 287.723.390.930 (aproximadamente 284B según el autor) |
| Parametros activos | 13B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | BF16 (esta versión); el original usa FP4 + FP8 mixto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DeepSeek-V4-Flash emplea una arquitectura MoE con atención híbrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA). Esta combinación reduce drásticamente el coste del contexto largo: según el informe técnico, en la configuración de un millón de tokens el modelo Pro de la misma familia requiere solo el 27 % de los FLOPs de inferencia por token y el 10 % del KV cache en comparación con DeepSeek-V3.2. La familia incorpora además Manifold-Constrained Hyper-Connections (mHC) para reforzar las conexiones residuales y mejorar la estabilidad de propagación de señal entre capas, y utiliza el optimizador Muon para acelerar la convergencia durante el entrenamiento.

El preentrenamiento se realizó sobre más de 32 billones de tokens diversos y de alta calidad. El post-entrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos de dominio independientes mediante SFT y RL con GRPO, y después se consolidan en un único modelo mediante destilación on-policy. Esta versión BF16 de Red Hat AI conserva los pesos del checkpoint original convertidos a precisión completa de 16 bits.

## Capacidades

- Generación de texto y razonamiento general, con un modo de razonamiento extendido (Flash-Max) que incrementa el presupuesto de pensamiento.
- Razonamiento matemático y resolución de problemas de múltiples pasos.
- Generación y comprensión de código, con resultados destacados en benchmarks de programación según el autor.
- Procesamiento de contexto largo de hasta un millón de tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades agénticas y flujos de trabajo multi-paso, con rendimiento cercano a modelos cerrados líderes según la documentación.
- Soporte de tool calling y function calling (etiquetas think para el modo de razonamiento).
- Capacidades multilingües: no se detallan los idiomas concretos en la información disponible.
- No se mencionan capacidades de visión ni audio en la información proporcionada.

## Casos de uso

- Análisis de repositorios de código completos: con un millón de tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas sobre arquitectura, dependencias o posibles bugs sin necesidad de fragmentación.
- Asistentes de investigación documental: procesamiento de tesis, informes regulatorios o expedientes legales de cientos de páginas en una sola pasada, manteniendo coherencia entre secciones.
- Generación de código en producción: integración en pipelines de CI/CD mediante tool calling para revisión automática de parches, generación de tests y corrección de errores.
- Agentes autónomos multi-paso: orquestación de tareas que requieren planificación, uso de herramientas y razonamiento encadenado, aprovechando el modo de pensamiento extendido.
- Atención al cliente avanzada: conversaciones multi-turno con historial largo y acceso a documentación interna extensa, gracias a la ventana de contexto y al soporte de function calling.
- Análisis de datos y matemáticas aplicadas: resolución de problemas cuantitativos con razonamiento explícito, útil en entornos financieros o científicos.
- Despliegue on-premise con requisitos de soberanía de datos: la licencia MIT y la disponibilidad de pesos en BF16 permiten ejecución en infraestructura propia sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados de los modelos base según el informe técnico del autor:

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Parametros activos | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1.6T |
| AGIEval (EM) | 0-shot | 80.1 | 82.6 | 83.1 |
| MMLU (EM) | 5-shot | 87.8 | 88.7 | 90.1 |
| MMLU-Redux (EM) | 5-shot | 87.5 | 89.4 | 90.8 |
| MMLU-Pro (EM) | 5-shot | 65.5 | 68.3 | 73.5 |
| MMMLU (EM) | 5-shot | 87.9 | 88.8 | no disponible |

No se han publicado en la información disponible resultados de benchmarks para la versión post-entrenada (chat) ni para esta conversión BF16 concreta de Red Hat AI.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 575 GB solo para pesos (287.700 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache. En la práctica requiere múltiples GPUs de 80 GB o nodos de gran memoria.
- GPU recomendadas: clústeres de H100 80GB (8 o más unidades), H200, A100 80GB en configuraciones multi-nodo. No cabe en GPUs de consumo.
- GPU de consumo: no es viable en RTX 4090 ni similares, ni siquiera con cuantización agresiva, dado el tamaño total de parámetros.
- Opciones de despliegue: vLLM, TGI y SGLang para serving multi-GPU; llama.cpp y Ollama no son prácticos por el tamaño. El repo incluye la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la arquitectura reduce FLOPs de inferencia al 27 % y KV cache al 10 % frente a V3.2 en contexto de 1M tokens, lo que mejora sustancialmente el coste en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Precision original |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash (esta version BF16) | 284B | 13B | 1M | MIT | BF16 |
| DeepSeek-V4-Pro | 1.6T | 49B | 1M | MIT | FP4 + FP8 mixto |
| DeepSeek-V3.2 | 671B | 37B | no disponible | MIT | no disponible |

Frente a V3.2, el modelo Flash reduce parámetros activos de 37B a 13B y mejora en MMLU (88,7 frente a 87,8) y MMLU-Pro (68,3 frente a 65,5) según los datos del autor. Frente al Pro de la misma generación, queda por detrás en conocimiento puro pero se acerca en razonamiento con mayor presupuesto de pensamiento.

## Limitaciones y advertencias

- El tamaño de 284B parámetros hace inviable el despliegue en hardware de consumo; requiere infraestructura multi-GPU de gama alta.
- La versión BF16 ocupa aproximadamente 1,14 TB en disco, lo que complica el almacenamiento y la transferencia.
- No se detallan los idiomas soportados; el rendimiento fuera de inglés y chino no está documentado en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de conocimiento factual sin verificación externa.
- Los benchmarks publicados corresponden a los modelos base; no hay datos de la versión chat ni de esta conversión BF16.
- Aunque la licencia es MIT (permisiva para uso comercial), conviene verificar las condiciones del modelo base original de DeepSeek y las políticas de uso aceptable del autor.
- El contexto de un millón de tokens requiere gestión cuidadosa del KV cache en producción; sin la arquitectura CSA/HCA del original, el coste de memoria en contextos largos puede ser elevado.
- No se dispone de información sobre sesgos específicos ni sobre evaluación de seguridad en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/DeepSeek-V4-Flash-BF16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Informe técnico: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/DeepSeek_V4.pdf
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
- ModelScope (DeepSeek-V4-Flash): https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash
