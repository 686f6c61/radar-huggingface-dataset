# yugeshkarunamurthy/Larva

## Resumen

Larva es un modelo de decisión no autorregresivo de tipo «System-1» desarrollado por el usuario de Hugging Face yugeshkarunamurthy. No genera texto: recibe un estado (texto libre o JSON serializado), una pregunta y un conjunto explícito de respuestas candidatas, y evalúa directamente cada candidato sobre bytes UTF-8 sin tokenizador de subpalabras convencional (vocabulario de 288 entradas). Es un cross-encoder byte-level destilado de un profesor de 61,17 M de parámetros en FP16/FP32, con un tamaño nominal de la clase 64 M.

Su relevancia práctica está en la eficiencia: pesos empaquetados híbridos de 11,52 MB que combinan cuantización TurboQuant Q4, fases de Herglotz de 2 bits, pesos ternarios BitNet y componentes en FP16, con 13,56 MB de VRAM viva en MPS. Soporta tres tipos de decisión tipada: booleana (`noul`), categórica (`choice`, hasta 16 candidatos) y ordinal (`score`, 0 a 5). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un proyecto recién publicado y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder byte-level no autorregresivo de 12 capas, `d=640`, con mezcladores MHA pares/impares, FFN de Herglotz y mezcladores FFT-Herglotz bidireccionales (`K=8`) |
| Parametros totales | Clase nominal de 64 M (profesor de 61,17 M); recuento exacto del modelo empaquetado no disponible |
| Parametros activos | No aplica (no es MoE); no disponible |
| Longitud de contexto | 2.048 posiciones a nivel de byte |
| Tipos de cuantizacion | TurboQuant Q4 (`block_dim=128`), fase diagonal de Herglotz de 2 bits, ternario BitNet `{-1, 0, +1}` empaquetado en base 3, FP16 en embeddings/cabeza |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados propios (11,52 MB) cargados con PyTorch (`torch>=2.1.0`); kernels Metal personalizados en MPS; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

Larva es una pirámide de precisión sobre 12 capas. La capa `L0` actúa como ancla byte-a-característica (MHA + SwiGLU) en TurboQuant Q4. Las capas impares (`L1, 3, 5, 7, 9, 11`) son mezcladores MHA de cross-encoder con RoPE alineado a slot y cabeza NoPE, también en Q4; las capas impares `L1` y `L11` llevan FFN de Herglotz en frontera con fases diagonales de 2 bits (`{(±1±i)/√2}`). Las capas pares (`L2, 4, 6, 8, 10`) usan mezcladores FFT-Herglotz bidireccionales (`K=8`) en ternario BitNet real, mientras que las FFN centrales de Herglotz (`L2..10`, 9 capas, alternando 0° y 45°) usan ternario BitNet empaquetado en base 3. Embeddings, normas, Householder y calibración permanecen en FP16 (0,43 MB).

No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La destilación se realiza desde un profesor de 61,17 M de parámetros, y los resultados reportados provienen de 7.008 ítems de evaluación. En Apple Silicon se ejecutan kernels Metal empaquetados; en CPU y CUDA hay un fallback en PyTorch puro. No se documentan innovaciones como decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación y decisión tipada sobre conjuntos explícitos de candidatos: booleana (`noul`), categórica (`choice`, hasta 16 opciones) y ordinal (`score`, 0 a 5).
- Evaluación de estado y pregunta sobre bytes UTF-8 sin tokenizador de subpalabras.
- Puntuación con probabilidades calibradas (ECE agregado de 0,1309 según el autor).
- Inferencia local en Apple Silicon mediante kernels Metal en MPS, con fallback en PyTorch para CPU y CUDA.
- No realiza generación de texto autorregresiva.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y la pregunta «¿Qué departamento debe gestionarlo?» con candidatos como `billing`, `technical`, `sales`, `other`, devolviendo una distribución categórica (`choice`) con probabilidad calibrada para priorizar la cola.
- Procesamiento de facturas y detección de duplicados: con el JSON serializado de la factura como estado, una pregunta booleana (`noul`) permite marcar duplicados antes de pasar a revisión humana.
- Evaluación de incidentes de seguridad: con un JSON de alerta (por ejemplo, intentos fallidos de SSH, usuario y número de intentos), una pregunta booleana decide si cuarentena inmediata; encaja en pipelines de SIEM por su huella de 13,56 MB de VRAM.
- Puntuación de severidad de incidentes: el tipo `score` de 0 a 5 permite asignar urgencia ordinal a incidencias de pago o disponibilidad de servicio para enrutar alertas por nivel.
- Observabilidad de trazas de agentes: clasificar trazas serializadas según etiquetas categóricas (éxito, bucle, error de herramienta) en pipelines de evaluación offline, con coste de memoria despreciable.
- Enrutamiento y clasificación en el borde: en un portátil con Apple Silicon o una CPU sin GPU,el modelo cabe holgadamente en 13,56 MB de VRAM viva y permite clasificar en local sin salida a la nube.
- Clasificación documental por lotes: procesar miles de pares estado-pregunta con una ventana de 2.048 bytes por elemento, adecuada para registros estructurados o textos cortos.

## Benchmarks y rendimiento

Los datos que siguen proceden de la model card del autor (evaluación sobre 7.008 ítems):

| Metrica | Profesor | Larva |
|---|---:|---:|
| Precision en todos los splits | 75,34% | 70,63% |
| Precision en decisiones tipadas OOD | 60,50% | 56,30% |
| ECE en todos los splits (menor es mejor) | 0,1561 | 0,1309 |
| Tamano empaquetado frente a profesor FP16 | 116,68 MB | 11,52 MB |
| VRAM viva en MPS frente a profesor FP32 | 233,36 MB | 13,56 MB |

| Metrica de memoria | Disco (MB) | Compresion vs FP16 | VRAM viva en MPS (MB) | Compresion vs FP32 |
|---|---:|---:|---:|---:|
| Profesor FP16/FP32 | 116,68 | 1,00x | 233,36 | 1,00x |
| Larva (Q4 + Metal) | 11,52 | 10,13x | 13,56 | 17,21x |

Larva conserva aproximadamente el 93,7% de la precisión agregada del profesor (pérdida de 4,71 puntos porcentuales). El autor advierte que un ECE menor en estas evaluaciones no garantiza calibración en cargas de trabajo no vistas. En la model card se menciona una fila de validación de Stage-8 reportada por separado, pero los valores concretos no están completos en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,56 MB de VRAM viva en MPS según el autor; en CPU y CUDA el consumo no está medido en la información disponible, pero el modelo empaquetado ocupa 11,52 MB en disco.
- GPU recomendadas: Apple Silicon con Metal (MPS) es la ruta nativa y optimizada; en CUDA y CPU funciona mediante fallback en PyTorch puro, sin GPUs concretas recomendadas por el autor.
- Cabe en cualquier GPU consumer: con 11,52 MB de pesos empaquetados, es viable en iGPU y en GPUs de gama baja (por ejemplo, RTX 3060 o superiores no son necesarias), si bien el rendimiento en CUDA no está documentado.
- Opciones de despliegue: inferencia directa con PyTorch (`torch>=2.1.0`) mediante `larva.modeling_larva.load_larva`; kernels Metal personalizados (`metal_ops.py`) en macOS/Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. La categoría (cross-encoder byte-level no autorregresivo con pesos cuantizados en Q4, 2 bits y ternario) no cuenta con alternativas de referencia aportadas por el autor.

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Larva | Clase 64 M (profesor 61,17 M) | 2.048 bytes | 70,63% (agregado), 56,30% (OOD) | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenar solo en inglés, el rendimiento fuera de ese idioma no está evaluado.
- Riesgo de alucinación: el modelo no genera texto, pero las probabilidades de sus decisiones pueden estar mal calibradas fuera de las distribuciones de evaluación; el autor advierte explícitamente que el ECE menor no garantiza calibración en cargas no vistas.
- Límite de contexto: 2.048 posiciones a nivel de byte, que equivalen a un volumen reducido de texto (especialmente en UTF-8 con caracteres multibyte).
- Restricción de candidatos: `choice` admite como máximo 16 opciones y `score` está fijado a 0-5; no hay soporte para espacios de respuesta arbitrarios.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia, sin restricciones adicionales conocidas.
- Caveat para producción: el autor describe las aplicaciones como soporte a la decisión, no como garantía de fiabilidad en producción. El modelo tiene 0 descargas y 0 likes, sin validación externa publicada, y la inferencia en CUDA o CPU solo dispone de fallback sin optimizar.
- Soporte de idiomas limitado a inglés (`en`).
- El diseño exige un profesor de referencia para destilar y pesos empaquetados propios; no hay formatos estándar como safetensors o GGUF en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yugeshkarunamurthy/Larva
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
