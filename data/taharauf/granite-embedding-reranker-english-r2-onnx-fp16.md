# TahaRauf/granite-embedding-reranker-english-r2-onnx-fp16

## Resumen

`granite-embedding-reranker-english-r2-onnx-fp16` es una exportación a ONNX Runtime del modelo de reranking de IBM `ibm-granite/granite-embedding-reranker-english-r2`, publicado por TahaRauf (Platoverse). Se trata de un cross-encoder ModernBERT de 149,6 millones de parámetros para el reordenamiento de pasajes en inglés que recibe un par (consulta, pasaje) y devuelve una puntuación escalar de relevancia, por defecto aplicando una sigmoide (rango 0-1) o devolviendo el logit en float32.

Su principal valor es práctico: permite ejecutar offline un reranker de segunda etapa sobre hardware modesto. El paquete usa dos grafos ONNX pequeños (uno para WebGPU/GPU de 82,9 KiB y otro para CPU de 78,8 KiB) que comparten un único archivo de pesos externos de 267,36 MiB, con lineales del transformer en FP16 y embeddings de tokens cuantizados en INT8 con bloques de 16. No requiere PyTorch, `transformers` ni código remoto.

Es relevante porque IBM entrenó el modelo base sin el dataset no comercial MS-MARCO y lo publicó bajo Apache-2.0, y porque esta exportación consigue paridad numérica verificable respecto al modelo de referencia (Spearman 1,000000 en la CPU, diferencia máxima de logit ≤ 2,15e-6) además de ofrecer una alternativa local a APIs de reranking de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención global alterna y ventana deslizante local de 128 tokens, poda de `[CLS]` en la capa 21), cabecera de clasificación de secuencia (cross-encoder) |
| Parametros totales | 149,6 M (modelo base); el export ONNX mantiene la estructura |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens combinados por par (consulta + pasaje) en este export ONNX; el modelo base en PyTorch soporta hasta 8.192 tokens |
| Tipos de cuantizacion | FP16 en las lineales del transformer; INT8 con bloques de 16 en los embeddings de tokens |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_adapter.onnx` para WebGPU, `model_processor.onnx` para CPU y `model.onnx_data` compartido como pesos externos, 267,36 MiB) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder ModernBERT (`ModernBertForSequenceClassification`) de 149,6 M de parámetros. La arquitectura alterna atención global cada tercera capa con atención local de ventana deslizante de 128 tokens y aplica poda de `[CLS]` en la capa 21 (verificada como sin pérdida con una diferencia máxima de logit de 3,58e-7). Dado que el cross-encoder procesa consulta y pasaje conjuntamente, los tokens de la consulta asisten directamente a los del pasaje, lo que permite distinguir matices entre candidatos muy próximos en relevancia.

La exportación ONNX no cambia el entrenamiento sino el formato de ejecución. Según la model card, IBM entrenó `granite-embedding-reranker-english-r2` sin MS-MARCO (de licencia no comercial), empleando datasets abiertos y corpus con permisos de IBM. No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF/DPO. El export añade tablas RoPE precalculadas `[1, 512, 32]` ajustadas para reranking y un paquete de verificación (`SHA256SUMS`, `verify_release.py`) con registros de paridad numérica.

## Capacidades

- Reranking de pasajes en inglés: puntuación escalar de relevancia por par (consulta, pasaje) mediante cross-encoder.
- Salida configurable: sigmoide en `(0, 1)` por defecto o logit crudo en `float32` mediante `activation="logits"`.
- Segunda etapa de pipelines de recuperación: ordena una lista corta de candidatos tras una búsqueda densa o léxica.
- Ejecución offline sin PyTorch, `transformers`, CUDA ni servidor de modelo.
- Inferencia multiplataforma vía ONNX Runtime 1.32.0 (CPU) y ONNX Runtime WebGPU 0.6.0 (GPU; Direct3D 12 verificado en Windows).
- Compatible con `text-embeddings-inference` y con pasarelas de despliegue de tipo `endpoints_compatible`.
- No soporta tool calling, agentes, multi-step reasoning, visión ni audio: es exclusivamente un reranker de texto.

## Casos de uso

- Reordenamiento de resultados de búsqueda en un RAG local: tras recuperar, por ejemplo, los 20 mejores candidatos con un encoder denso o búsqueda léxica, el cross-encoder puntúa cada par (consulta, pasaje) y reordena la lista corta antes de generar la respuesta con un LLM.
- Asistente documental para bibliotecas académicas offline: búsqueda y reranking sobre manuscritos no publicados o notas clínicas que deben permanecer en la máquina, sin cuentas de API ni coste por consulta.
- Ranking de documentación técnica en herramientas de desarrollador: indexar manuales y guías localmente y rerankear los fragmentos relevantes para una consulta concreta en el entorno del propio desarrollador.
- Reranking en portátiles con GPU limitada: con 6 GiB de VRAM (RTX 2060 mobile vía WebGPU) procesa 16 pares de 128 tokens en 268 ms, 671 ms a 256 tokens y 1,56 s a 511 tokens, adecuado para prototipos y uso interactivo.
- Filtrado y ordenación de FAQs o tickets: emparejar la pregunta del usuario con una base de respuestas y priorizar las más relevantes antes de derivar al modelo generador.
- Evaluación y estudios comparativos: harness de investigación que reproduce la paridad numérica frente al modelo PyTorch de referencia o que sirve como baseline reproducible con licencia permisiva.
- Re-consulta de un mismo pool de candidatos: como el coste es local, una pregunta reenfocada puede volver a puntuar los mismos veinte pasajes tantas veces como haga falta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del export no incluye tablas de MMLU, HumanEval o BEIR/MIRACL puntuadas directamente, solo referencias a las puntuaciones del modelo base en su model card original y a las mediciones de fidelidad numérica y latencia descritas en los requisitos de hardware.

## Requisitos de hardware

- VRAM estimada: aproximadamente 271 MiB de descarga en disco (267,5 MiB del núcleo de tres archivos); en inferencia cabe holgadamente en cualquier GPU con 1-2 GiB de VRAM disponibles.
- GPU recomendadas: no se prescribe ninguna alta gama; verificado en RTX 2060 (Direct3D 12 WebGPU) y Tesla T4 (CUDA para el harness de paridad).
- Caba en GPU de consumo: sí, en tarjetas de entrada muy básicas, incluida una RTX 2060 mobile de 6 GiB; también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime 1.32.0 en CPU (Python 3.11+, `arm64` obligatorio en macOS); ONNX Runtime WebGPU 0.6.0 (Windows Direct3D 12 verificado; Vulkan en Linux y Metal en macOS 14+ pendientes de verificación); compatible con `text-embeddings-inference` y endpoints compatibles; el harness de paridad también se ejecutó en un harness offline en Rust sobre CPU.
- Latencia y throughput medidos (RTX 2060 mobile mediante WebGPU): 16 pares de 128 tokens en 268 ms, 16 pares de 256 tokens en 671 ms y 16 pares de 511 tokens en 1,56 s.
- Fidelidad numérica: en 96 pares académicos de 27-512 tokens (ONNX Runtime 1.23.2, Linux) el stub de CPU coincide con la referencia PyTorch cuantizada con `max |Δlogit| ≤ 2,15e-6` y `Spearman = 1,000000`, y con FP32 sin cuantizar con `max |Δsigmoid| = 3,14e-4` y `Spearman` entre 0,999986 y 1,000000, sin NaN. Entre los dos stubs (WebGPU vs. CPU), `Spearman = 1,000000` en 24 pares cortos y `max |Δsigmoid| = 4,33e-4` en 9 pares largos de hasta 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| granite-embedding-reranker-english-r2 (ONNX FP16, este) | 149,6 M | 512 tokens (export); 8.192 en el base | Reranking cross-encoder en inglés | Apache-2.0 | ONNX FP16/INT8, ejecución sin PyTorch |
| granite-embedding-reranker-english-r2 (IBM, base) | 149,6 M | 8.192 tokens | Reranking cross-encoder en inglés | Apache-2.0 | PyTorch / `transformers` |
| bge-reranker-large | 560 M | no disponible en la información proporcionada | Reranking cross-encoder | no disponible en la información proporcionada | PyTorch / `transformers` |
| Platoverse/pplx-embed-v2-context-0.6b-onnx-int8 | 0,6 B (según el identificador) | no disponible en la información proporcionada | Encoder denso de primera etapa | no disponible en la información proporcionada | ONNX INT8 |

El export mantiene el tamaño del modelo de IBM pero reduce la ventana operativa a 512 tokens y ofrece ejecución portable sin PyTorch con un único archivo de pesos compartido. Frente a cross-encoders de 560 M como `bge-reranker-large`, el modelo de 149,6 M reduce el coste por par; la model card referencia también comparativas del modelo base frente a rerankers similares en cuatro configuraciones inglesas de BEIR y MIRACL, aunque los valores concretos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no es un modelo multilingüe.
- Ventana reducida a 512 tokens combinados por par en este export, frente a los 8.192 del modelo base en PyTorch; pasajes o consultas largas se truncan.
- Sesgos conocidos: no se documentan sesgos concretos en la información disponible; al ser un modelo entrenado con corpus abiertos en inglés, cabe esperar sesgos de dominio y de sesgo lingüístico propios de esos datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la puntuación de relevancia puede ser incorrecta en dominios fuera de su distribución de entrenamiento.
- Su uso es de segunda etapa: no reemplaza a un recuperador de primera línea; requiere una lista de candidatos previa.
- Licencia Apache-2.0: permisiva y apta para uso comercial; además, a diferencia de modelos entrenados con MS-MARCO, el base se entrenó sin ese dataset no comercial según la model card.
- Compatibilidad probada limitada: WebGPU verificado solo en Windows Direct3D 12; Vulkan en Linux y Metal en macOS 14+ quedan pendientes de verificación por hardware. En macOS se exige Python 3.11+ en `arm64`.
- Repositorio con muy poca tracción (35 descargas, 0 likes a fecha de actualización): conviene fijar revisión y verificar `SHA256SUMS` antes de desplegar.

## Enlaces

- https://huggingface.co/TahaRauf/granite-embedding-reranker-english-r2-onnx-fp16
- https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2
- https://arxiv.org/abs/2508.21085
- https://huggingface.co/Platoverse/pplx-embed-v2-context-0.6b-onnx-int8
