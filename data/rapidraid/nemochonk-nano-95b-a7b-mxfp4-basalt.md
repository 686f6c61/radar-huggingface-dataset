# rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-MXFP4-Basalt es una conversión no oficial al formato Basalt, en cuantización MXFP4, del modelo Mistral NemoChonk Nano 95B A7B Preview, desarrollado conjuntamente por Mistral y NVIDIA. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, orientado a generación de texto y razonamiento con niveles de esfuerzo configurables. La conversión la firma el usuario rapidraid y el motor de inferencia asociado (getraid/basalt-nemochonk-nano) es un fork experimental de Basalt con kernels CUDA propios.

El interés de esta ficha radica en que muestra un caso de cuantización agresiva a 4 bits (MXFP4) de un MoE de gran tamaño para ejecutarlo en una única GPU de consumo con memoria del sistema como respaldo. El paquete pesa 53,97 GiB en un solo archivo `.basalt` y requiere un loader nativo incompatible con GGUF y con Transformers. El modelo base anuncia un contexto de 1.048.576 tokens, aunque la conversión solo ha sido verificada con prompts de hasta 6.500 tokens. Es un artefacto claramente experimental, con licencia Mistral 5 Ecosystem Open-Weight License y restricciones comerciales específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con proyecciones densas en BF16 y expertos enrutados en MXFP4 |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones) |
| Longitud de contexto | 1.048.576 tokens anunciados por el modelo base; verificado en esta conversión hasta 6.500 tokens |
| Tipos de cuantizacion | MXFP4 (E2M1 con escalas E8M0) en expertos enrutados; BF16 en proyecciones; FP32 en sesgos del router |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | `.basalt` (archivo único de 53,97 GiB); incompatible con GGUF y Transformers |
| Vocabulario | Tekken v15 (vocabulario y merges incluidos en el paquete) |
| Librería | basalt |
| Inferencia | Limitada al fork nativo getraid/basalt-nemochonk-nano |
| Tamaño del repositorio | 58,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts con 95B parámetros totales y 7B activos por token, derivada del modelo base Mistral NemoChonk Nano 95B A7B Preview. La conversión conserva los expertos enrutados ya cuantizados a MXFP4 en el modelo original, manteniendo los valores empaquetados E2M1 y las escalas E8M0 sin una nueva ronda de cuantización. Las proyecciones densas se mantienen en BF16 y los sesgos del router en FP32. Incluye selección dispersa de expertos que se activa a partir de la posición 2.048 y cuyo coste crece con el contexto.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo base incorpora niveles de esfuerzo de razonamiento (`low`, `high`, `max`), y el fork añade `none` mediante el prellenado de un bloque de razonamiento vacío. Los valores de muestreo recomendados por Mistral son temperatura 1,0, top-p 1,0 y min-p 0,005. La conversión omite el codificador de visión y los pesos MTP (multi-token prediction), por lo que la decodificación especulativa no está disponible en este paquete.

## Capacidades

- Generación de texto en alemán e inglés con modo de razonamiento configurable (esfuerzo `low`, `high`, `max` o `none`).
- Razonamiento de múltiples pasos mediante bloques de razonamiento interno (etiquetas think) controlados por el parámetro `reasoning_effort`.
- Recuperación de información en contexto largo: en pruebas sintéticas con instrucciones en alemán y código fuente, devolvió correctamente tres códigos insertados en orden.
- Uso de herramientas (tool calling): probado superficialmente en OpenCode; los flujos de agentes complejos y los esquemas de herramientas requieren más validación.
- API compatible con OpenAI (`/v1/chat/completions`) a través del servidor Basalt.
- Caché de prompts y de conversación gestionada por el motor (parámetros `--prompt-cache` y `--conversation-cache-mib`).
- Gestión dinámica de expertos: el motor mantiene un subconjunto en VRAM y lee el resto desde RAM mapeada, moviendo expertos frecuentes a la GPU durante la sesión.
- Sin capacidades de visión, audio ni decodificación especulativa en esta conversión.

## Casos de uso

- Inferencia local en una GPU de consumo: con 25 GiB de VRAM y 29 GiB de RAM para pesos en un contexto de 32.768 tokens, el modelo puede ejecutarse en una RTX 5090 (32 GB) con 128 GB de RAM del sistema, lo que permite experimentar con un MoE de 95B en hardware de escritorio.
- Procesamiento de documentos largos en alemán o inglés: el modelo base anuncia 1.048.576 tokens de contexto; aunque solo se ha verificado hasta 6.500, es adecuado para resúmenes y extracción sobre documentos extensos una vez validada la precisión en contextos mayores.
- Asistentes de código con recuperación en contexto: las pruebas sintéticas muestran que recupera códigos insertados en prompts que mezclan instrucciones en alemán y código fuente, útil para tareas de búsqueda y extracción sobre repositorios.
- Razonamiento con esfuerzo ajustable: el parámetro `reasoning_effort` permite reducir latencia en tareas simples (`none` o `low`) y aumentar profundidad en tareas complejas (`high` o `max`), lo que facilita equilibrar coste y calidad.
- Integración en pipelines con API OpenAI-compatible: el servidor Basalt expone `/v1/chat/completions`, de modo que clientes existentes pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de protocolo.
- Investigación sobre cuantización MXFP4 y enrutamiento MoE: el paquete conserva los valores E2M1 y las escalas E8M0 originales, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en modelos MoE grandes.
- Evaluación de motores de inferencia alternativos: el fork Basalt con kernels CUDA propios sirve para comparar rendimiento y fidelidad numérica frente a implementaciones de referencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas mediciones son pruebas funcionales del motor en una RTX 5090 a 575 W con dos prompts sintéticos de recuperación:

| Tokens de entrada | Tokens de entrada en caché | Tiempo de prompt | Tiempo hasta el primer token | Tokens generados |
|---:|---:|---:|---:|---:|
| 2.049 | 0 | 8,0 s | 8,1 s | 14 |
| 6.500 | 0 | 23,9 s | 23,9 s | 15 |

Una repetición reutilizó 6.499 de 6.500 tokens de la caché. Son ejecuciones individuales con respuestas cortas y no predicen el rendimiento con otros prompts o máquinas.

Además, una comprobación de seis tokens comparó las 72 subcapas contra una implementación de referencia en CPU de Mistral: la mayor desviación absoluta dividida por el pico de actualización de referencia fue del 0,0006841 %, y la cabeza de salida coincidió en el token superior para las seis entradas. Esta prueba aísla cada capa y no mide la deriva acumulada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25 GiB de VRAM y 29 GiB de RAM del sistema solo para pesos en una prueba con contexto de 32.768 tokens; hay que reservar espacio adicional para el motor, las cachés y el sistema operativo.
- GPU recomendadas: el autor solo ha probado una RTX 5090 (32 GB) en Windows con Ryzen 9 9900X y 128 GB de RAM. Se menciona explícitamente "una GPU Blackwell"; no hay datos para A100, H100 ni otras GPUs.
- GPU de consumo: sí cabe en una RTX 5090 de 32 GB, pero requiere RAM del sistema como respaldo porque los pesos no caben íntegros en VRAM.
- Opciones de despliegue: exclusivamente el servidor nativo del fork getraid/basalt-nemochonk-nano (`basalt.exe serve`), con compilación mediante CMake, Ninja, compilador C++ compatible y CUDA. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: en la RTX 5090, 8,1 s hasta el primer token con 2.049 tokens de entrada y 23,9 s con 6.500 tokens; una solicitud activa por GPU. El rendimiento sostenido a contexto completo no está verificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MXFP4-Basalt (esta conversión) | 95B totales, 7B activos | 1.048.576 anunciados; 6.500 verificados | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato `.basalt` | Solo texto; requiere fork Basalt; experimental |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales, 7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Incluye visión y MTP; configuración de servicio optimizada con MXFP8 y FP8 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- Conversión no oficial y en desarrollo ("work in progress"): no procede de Mistral ni de NVIDIA.
- Solo texto: se omiten el codificador de visión y los pesos MTP, por lo que no hay entrada de imagen ni decodificación especulativa.
- Una sola solicitud activa en una única GPU Blackwell; probado únicamente en Windows con RTX 5090, Ryzen 9 9900X y 128 GB de RAM.
- El contexto real verificado es de 6.500 tokens frente a los 1.048.576 anunciados; la precisión en contexto largo, el uso de memoria al límite y el throughput sostenido no están verificados. La selección dispersa de expertos se activa tras la posición 2.048 y su coste crece con el contexto.
- Diferencias numéricas respecto al servicio optimizado de Mistral: esta conversión usa BF16 con entradas e intermedios FP32 y cachés de atención e índices en BF16, mientras que Mistral emplea MXFP8 y FP8 en partes de la red; el redondeo, las posiciones seleccionadas y el texto generado pueden diferir.
- Uso de herramientas poco validado: solo una prueba superficial en OpenCode; los flujos de agentes complejos, los esquemas de herramientas y la fiabilidad multi-turno necesitan más pruebas. Los límites de salida muy pequeños pueden agotarse durante el razonamiento.
- Sin benchmarks completos de perplejidad, calidad o multilingüismo para esta conversión; las comprobaciones publicadas solo establecen funcionalidad básica.
- Riesgo de alucinación no cuantificado en esta conversión; no hay evaluación de sesgos.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License incluye disposiciones comerciales separadas en la Sección 2 que deben leerse antes de usar o redistribuir los pesos.
- Incompatibilidad total con GGUF y Transformers: requiere el loader nativo del fork Basalt, lo que limita la portabilidad y las herramientas disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revisión concreta del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Fork de Basalt (kernels CUDA, conversor y servidor): https://github.com/getraid/basalt-nemochonk-nano/tree/nemochonk-nano
- Revisión probada para builds reproducibles: https://github.com/getraid/basalt-nemochonk-nano/commit/88224e1d2f69890157ecccc89dacdd3fc63d75f6
- Guía de compilación de Basalt: https://github.com/getraid/basalt-nemochonk-nano/blob/nemochonk-nano/docs/building.md
- Guía del decodificador y pruebas de paridad: https://github.com/getraid/basalt-nemochonk-nano/blob/nemochonk-nano/docs/models/nemochonk.md
- Referencia de Mistral 5 NemoChonk Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview/tree/16916ca8d880553d3fa46e40715654c1b6d2f2c3
- Licencia: https://huggingface.co/rapidraid/NemoChonk-Nano-95B-A7B-MXFP4-Basalt/blob/main/LICENSE.md
