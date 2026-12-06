# zjwan461/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es una conversión del checkpoint oficial Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) al contenedor de artefactos propietario `.ninfer` del motor de inferencia NInfer. El autor de esta conversión es zjwan461, que mantiene un fork específico para Windows y arquitecturas `sm_89` (RTX 4080/4090) del motor original NInfer de Neroued. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son los del checkpoint original recuantizados por el conversor de NInfer, sin destilación ni ajuste adicional.

El modelo base es un transformer híbrido de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (top-8 sobre 256 expertos enrutados más un experto compartido). Combina 30 capas de atención lineal gated-delta-net con 10 capas de atención completa (una cada cuatro), atención por selección de consultas (QSA), hyper-connections de 4 flujos, una capa de embeddings de n-gramas hasheados (PLE) y un cabezal MTP para decodificación especulativa. Declara una capacidad posicional de 1.048.576 tokens y soporta entrada image-text-to-text mediante una torre de visión de 27 capas.

La relevancia de esta ficha es doble: por un lado documenta las capacidades del modelo base Qwen4-35B-A3B; por otro, describe un artefacto de despliegue alternativo que permite ejecutar un MoE multimodal de 35B en una única GPU de 24 GB, a costa de quedar atado a un motor propietario en C++/CUDA sin soporte en transformers, vLLM, llama.cpp ni sglang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal GDN + atención completa, QSA, hyper-connections y PLE |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B por token (top-8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.048.576 tokens declarados por el checkpoint; contexto de ejecución configurable con `--max-context` |
| Tipos de cuantizacion | Mezcla q8_g32_fp16, q4_g64_fp16, q5_g64_fp16, q6_g64_fp16 y bf16 en el contenedor `.ninfer` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer, dividido en dos segmentos de 32 GB y 12,4 GB) |

## Arquitectura y entrenamiento

El backbone consta de 40 capas: 30 capas de gated-delta-net (atención lineal) y 10 capas de atención completa intercaladas una de cada cuatro. Las capas de atención completa incorporan QSA (query-selection attention): un indexador de 640 filas puntúa K agrupada cada 4 tokens y, por encima de 2048 tokens, selecciona los 512 grupos mejor puntuados sobre los que atiende; por debajo de ese umbral el comportamiento es atención causal densa exacta. El residual se implementa con hyper-connections de 4 flujos con proyección de bajo rango de dimensión 256 y RMSNorm agrupado por flujo, en lugar de un único stream residual.

La capa MoE usa 256 expertos enrutados con top-8, intermedio de experto de 512 y experto compartido de 512, con router sigmoide. La capa 1 incorpora PLE (hashed n-gram embedding): 8 cabezales sobre n-gramas de orden 2 y 3, 16 tablas de ~10M filas × 128 dimensiones, que suman 21,76 GB en q8 y se consultan en host por ronda, concatenándose con una convolución causal dilatada. El cabezal MTP es una capa decodificadora completa de Qwen4 que comparte el LM head del modelo objetivo y actúa como draft head para decodificación especulativa. La torre de visión tiene 27 capas, anchura 1152, patch 16 y fusión espacial 2.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada. Esta conversión no añade entrenamiento: es una recuantización del checkpoint original.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de hasta 1.048.576 tokens declarados.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text) mediante torre de visión de 27 capas integrada en el mismo artefacto.
- Decodificación especulativa mediante cabezal MTP, que acelera la generación al proponer tokens candidatos.
- Capacidad de contexto largo efectivo gracias a QSA, que reduce el coste de atención por encima de 2048 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 4090: el contenedor deja los pesos residentes en unos 20 GiB en dispositivo y mantiene la tabla PLE de 21,76 GB en RAM host, de modo que una GPU de 24 GB puede ejecutar el modelo con espacio para la caché KV. Adecuado para desarrolladores que quieren probar un modelo grande sin acceso a clúster.
- Procesamiento de documentos largos con imágenes: la ventana declarada de 1M tokens y la torre de visión permiten pasar contratos, informes o expedientes completos con sus figuras en una sola petición, configurando `--max-context` según la memoria disponible.
- Análisis de imágenes en local: la torre de visión va incluida en el mismo artefacto y se activa con `--vision` y un fichero de mensajes, útil para clasificación, descripción o extracción de información de capturas y fotografías sin enviar datos a la nube.
- Evaluación de decodificación especulativa: el cabezal MTP integrado permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en un mismo hardware, útil para investigación sobre técnicas de aceleración.
- Prototipado de asistentes con contexto muy largo: gracias a QSA y a la ventana declarada, se pueden construir asistentes que mantengan historiales de conversación extensos o recuperación aumentada sobre corpus grandes, siempre que el motor acepte el contexto configurado.
- Benchmarking de motores de inferencia: al ser un artefacto atado a NInfer, sirve para comparar el rendimiento del motor C++/CUDA frente a otras implementaciones del mismo modelo base en tareas de texto y visión.
- Despliegue en Windows con CUDA: el fork `ninfer-windows` está pensado para toolchains MSVC 2022 y CUDA 13.x sobre `sm_89`, lo que facilita entornos de desarrollo en estaciones de trabajo Windows con RTX 4080/4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos residentes en dispositivo: aproximadamente 20 GiB (expertos Q4/Q5/Q6 + densos Q8 + normas BF16).
- Tabla PLE: 21,76 GB en RAM host, decodificada fila a fila; requiere memoria de sistema suficiente además de la VRAM.
- VRAM estimada: una GPU de 24 GB (RTX 4090, RTX 4080) encaja los pesos y deja margen para la caché KV; el tamaño del contexto configurado con `--max-context` determina el consumo adicional.
- GPUs recomendadas: RTX 4090 y RTX 4080 (`sm_89`, builds del fork); el NInfer original apunta a `sm_120a` y RTX 5090.
- Cabe en GPU de consumo: sí, en RTX 4090/4080 de 24 GB y 16 GB respectivamente según el contexto y la caché KV configurados; no se especifica el comportamiento en 16 GB.
- Opciones de despliegue: exclusivamente `ninfer.exe` y `ninfer-serve.exe` del fork `zjwan461/ninfer-windows`. No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni sglang.
- Lote: batch fijo de uno a ocho peticiones, fijado en el arranque.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | 1.048.576 | Apache-2.0 | Ecosistema estándar (transformers, vLLM, sglang, llama.cpp según disponibilidad) | Checkpoint de referencia sin recuantizar |
| Qwen4-35B-A3B-NInfer | 35B totales, ~3B activos | 1.048.576 declarados, configurable | Apache-2.0 | Solo NInfer (C++/CUDA) | Recuantización mixta q4/q5/q6/q8; ~20 GiB en dispositivo |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El contenedor `.ninfer` es propietario: ningún runtime estándar (transformers, safetensors, sglang, llama.cpp, vLLM) puede leerlo. La portabilidad del artefacto es nula fuera de NInfer.
- Requiere compilar el fork `zjwan461/ninfer-windows` con MSVC 2022 y CUDA 13.x; el soporte de la ruta Qwen4 depende de la rama o release utilizada.
- Los dos segmentos (`qwen4_35b_a3b.ninfer` y `qwen4_35b_a3b.ninfer.part-0001`) deben residir en el mismo directorio con nombres exactos; el motor los lee como un único artefacto.
- La cuantización mixta q4/q5/q6/q8 introduce pérdida de precisión respecto al checkpoint bf16 original; no se han publicado evaluaciones de la degradación resultante.
- La tabla PLE de 21,76 GB en host impone un requisito de RAM significativo además de la VRAM; en equipos con poca memoria de sistema el modelo no arrancará.
- El contexto de ejecución debe fijarse manualmente con `--max-context`; la capacidad declarada de 1.048.576 tokens no implica que sea alcanzable en hardware de consumo.
- El lote está limitado a entre uno y ocho peticiones fijadas en el arranque, lo que restringe escenarios de alto throughput multiusuario.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe del modelo base a partir de la información proporcionada.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del motor propietario condiciona la viabilidad de producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del motor para Windows: https://github.com/zjwan461/ninfer-windows
- Motor NInfer original: https://github.com/Neroued/ninfer
