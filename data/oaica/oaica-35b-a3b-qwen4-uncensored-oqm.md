# oaica/oaica-35b-a3b-qwen4-uncensored-oqm

## Resumen

OAICA 35B-A3B Qwen4 Uncensored es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario oaica en Hugging Face, derivado de la arquitectura Qwen4-35B-A3B. Cuenta con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, lo que lo situa en la categoría de modelos MoE de gran escala pero con coste de inferencia reducido. Se distribuye como un ajuste "uncensored" (sin las restricciones de alineamiento habituales) y con capacidad de visión mediante una torre separada (sidecar) incluida en el propio repositorio.

El detalle más relevante es su formato de distribución: los pesos no se publican en claro, sino empaquetados en un contenedor propietario `.oqm` cifrado (key id 8, con licencia gated) y troceado en ocho partes de 4 GiB. La ventana de contexto nativa declarada es de 1.048.576 tokens (1M), sin necesidad de YaRN, y el modelo incorpora un tokenizador TOK1 embebido. La torre de visión se entrega como un safetensors separado de unos 893 MB.

Por su tamaño y su contexto extremo, el modelo apunta a casos de uso de agentes, análisis de documentos muy largos y flujos multimodales, pero su naturaleza cifrada, la necesidad de una clave de licencia para arrancarlo y la ausencia de documentación pública sobre el entrenamiento limitan seriamente su evaluabilidad y su adopción en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.048.576 tokens (1M, nativo, sin YaRN) |
| Tipos de cuantizacion | Contenedor k4p propietario; escalera KV FP4 / F16 / I8 configurable en servidor |
| Idiomas soportados | no disponible |
| Licencia | other (BizTransit Sdn Bhd, 891234-X; requiere clave de licencia) |
| Formato de pesos | Contenedor propietario `.oqm` cifrado (33.377.284.736 B, 8 partes de 4 GiB) + torre de visión en safetensors (893.175.192 B) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35B de parámetros totales y 3B activos por token, lo que permite mantener una capacidad de representación propia de un modelo de 35B con un coste de cómputo por token cercano al de un modelo de 3B. La ventana de contexto nativa es de 1.048.576 tokens, declarada mediante `max_position_embeddings = 1048576` sin extensión YaRN. El tokenizador TOK1 va embebido en el contenedor.

La capacidad de visión proviene de una torre sidecar independiente distribuida en el mismo repositorio como safetensors cifrado. Según la model card, el modelo transcribe literalmente el texto de una imagen PNG de prueba ("OAICA VISION 42"), lo que confirma que el pipeline multimodal funciona. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento; el ajuste se describe únicamente como "uncensored". Tampoco se detallan innovaciones técnicas concretas más allá del formato de contenedor cifrado y la escalera de cuantización de KV cache.

## Capacidades

- Generación de texto y razonamiento sobre contextos de hasta 1M de tokens.
- Capacidad de visión mediante torre sidecar (transcripción de texto en imágenes verificada).
- Ajuste "uncensored": sin filtros de alineamiento estándar, orientado a respuestas sin rechazo.
- Tokenizador TOK1 embebido en el contenedor.
- Cuantización de KV cache configurable (FP4, F16, I8) para gestionar memoria en contextos largos.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información.

## Casos de uso

- Análisis de documentos extensos: con 1M de tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de código sin troceado, lo que reduce la pérdida de contexto en tareas de resumen y extracción.
- Agentes sobre repositorios de código: la ventana de 1M permite cargar múltiples ficheros y mantener el estado de una tarea de refactorización o auditoría a lo largo de muchos pasos.
- Procesamiento multimodal de documentos: la torre de visión permite transcribir y razonar sobre capturas, formularios o diagramas junto con texto, útil en digitalización de archivos.
- Generación de contenido sin restricciones de alineamiento: el ajuste uncensored encaja en entornos de investigación sobre seguridad, red-teaming y evaluación de sesgos donde se necesita un modelo sin negativas.
- Inferencia con coste reducido: al activar solo 3B parámetros por token, el modelo es adecuado para despliegues donde la capacidad de un 35B no justifica el coste de cómputo completo.
- Evaluación de cuantización de KV cache: la escalera FP4/F16/I8 y el soporte de contextos de 1M lo convierten en un banco de pruebas para estudiar el compromiso entre memoria y calidad en ventanas largas.
- Despliegue en tarjetas de 24 GB: con `--max-seq 32768` el modelo cabe en GPUs consumer de gama alta, lo que facilita prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el contenedor ocupa 33.377.284.736 B (≈31,1 GiB) más 893 MB de la torre de visión.
- Con contexto de 1M, la KV cache con la escalera FP4/I8 consume aproximadamente 5,9 GiB por slot, lo que según la model card requiere una tarjeta de 80 GB.
- En tarjetas de 24 GB se recomienda limitar el contexto a 32.768 tokens (`--max-seq 32768`).
- GPU recomendadas: A100 80 GB o H100 para contexto completo de 1M; RTX 4090 (24 GB) para contextos reducidos.
- Opciones de despliegue: servidor propietario `oaica_server` con variables de entorno `OAICA_VISION_TOWER`, `OAICA_OQM`, `OAICA_OQM_STANDALONE`, `OAICA_KV_FP4`, `OAICA_KV_F16`, `OAICA_KV_I8` y `OAICA_LICENSE_KEY`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| OAICA 35B-A3B Qwen4 Uncensored | 35B totales / 3B activos | 1.048.576 | other (gated, clave de licencia) | Cifrado en `.oqm`, no en claro |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible en la información |
| Alternativas MoE de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas; la información proporcionada no incluye benchmarks ni referencias a modelos comparables.

## Limitaciones y advertencias

- Pesos cifrados: el modelo no se puede inspeccionar ni convertir a formatos estándar (safetensors, GGUF) sin el servidor propietario y la clave de licencia.
- Arranque condicionado a licencia: `OAICA_LICENSE_KEY` es obligatoria; sin ella el modelo no funciona, lo que impide su uso en entornos sin acuerdo con BizTransit Sdn Bhd.
- Ajuste "uncensored": ausencia de filtros de alineamiento, con el consiguiente riesgo de generar contenido dañino, sesgado o inapropiado; no es apto para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en contextos de 1M el riesgo de degradación de la atención es relevante.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe fiable.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad frente a modelos comparables.
- Formato de distribución fragmentado en 8 partes de 4 GiB con procedimiento manual de reensamblado (`cat`), lo que añade fricción operativa.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.
- Licencia "other" sin texto visible en la información proporcionada: las condiciones exactas de uso comercial no están documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-qwen4-uncensored-oqm
