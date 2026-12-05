# RaameshB/qwen35-0.8b-gdn2-bf16-gguf

## Resumen

Qwen3.5-0.8B GDN-2 BF16 GGUF es una conversión a GGUF sin cuantizar del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario RaameshB. No se trata de un modelo nuevo entrenado desde cero, sino de una modificación estructural del checkpoint original: sustituye las compuertas (gates) de las 18 capas de atención lineal por proyecciones separadas de decaimiento, borrado y escritura por canal (channel-wise decay, erase y write), inicializadas expandiendo los pesos escalares originales. El checkpoint no ha recibido post-entrenamiento adicional.

El modelo base pertenece a la familia Qwen3.5 de Alibaba, con aproximadamente 986 millones de parámetros totales (según los safetensors del repositorio) y una arquitectura híbrida que combina atención lineal con atención estándar. Esta variante concreta incorpora la formulación GDN-2 (Gated DeltaNet de segunda generación) en sus capas de atención lineal, lo que la aleja del modelo original en comportamiento numérico aunque comparta pesos de partida.

Su relevancia es fundamentalmente experimental: sirve para probar la implementación GDN-2 sobre un modelo pequeño en BF16, con un loader específico y un overlay de NVIDIA para vLLM 0.34.0. No es compatible con llama.cpp estándar ni con el cargador GGUF convencional de vLLM, por lo que su uso en producción requiere el entorno exacto documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 18 capas de atención lineal GDN-2 (gated delta net con decaimiento, borrado y escritura por canal) |
| Parametros totales | 986.095.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (GGUF de 1,84 GiB); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16), con 36 tensores fuente en FP32 conservados en FP32; embedding atado (tied embedding) original |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y modifica sus 18 capas de atención lineal: en lugar de una compuerta escalar, cada capa usa proyecciones separadas por canal para el decaimiento, el borrado y la escritura, inicializadas expandiendo los pesos escalares originales. La exportación verificó cada tensor y las 54 compuertas expandidas, y conserva el layout de embedding atado del modelo base. Las capas de atención lineal tienen 16 cabezas Q/K y 16 cabezas de valor.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni procesos de RLHF o DPO, porque este checkpoint no fue post-entrenado: es una conversión estructural del modelo base. La innovación técnica destacable es la propia formulación GDN-2 y el parche de prefill nativo adaptado de FLA (flash-linear-attention) bajo licencia MIT, que permite seleccionar entre backend FLA nativo parcheado y backend NVIDIA en A100. No se documenta decodificación especulativa; el runner usa inferencia eager, una secuencia en una GPU y sin caché de prefijos.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento y matemáticas básicas propias de un modelo de menos de 1.000 millones de parámetros.
- Generación de código y tareas de instrucción general, según las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Servicio de API compatible con OpenAI mediante el modo `GDN2_MODE=serve` del runner incluido.

## Casos de uso

- Validación de la implementación GDN-2: el modelo permite comprobar que el kernel de atención lineal con compuertas por canal funciona correctamente sobre un checkpoint BF16, comparando la generación con el modelo base.
- Investigación en arquitecturas de atención lineal: sirve como banco de pruebas de bajo coste (menos de 1.000 millones de parámetros) para estudiar el efecto de sustituir compuertas escalares por proyecciones por canal.
- Desarrollo de kernels y loaders personalizados: el repositorio incluye un loader propio y un overlay para vLLM 0.34.0, útil para ingenieros que trabajen en soporte de GGUF no estándar.
- Pruebas de integración con vLLM: el modo serve expone una API compatible con OpenAI, adecuada para validar pipelines de inferencia contra un endpoint local en una sola GPU.
- Experimentos de prefill en A100: permite comparar el backend FLA nativo parcheado con el backend NVIDIA usando el mismo kernel recurrente para decodificación con caché.
- Docencia y demostraciones de arquitecturas híbridas: un modelo pequeño en BF16 que cabe en memoria de una GPU de gama alta facilita explicar atención lineal y compuertas en entornos académicos.
- Reproducción de la exportación: el manifiesto `gguf-export.json` y el job de exportación en CPU permiten auditar el proceso de conversión y verificar la integridad de los tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el smoke test en A100 generó 56 tokens con la ruta de decodificación con caché sin cambios, y que se trata de una prueba de generación, no de paridad de logits ni de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 1,84 GiB en BF16; se necesita margen adicional para el contexto y las activaciones, por lo que una GPU con 8 GB o más es suficiente en la práctica.
- GPU recomendadas: A100 (flavor `a100-large` usado en los jobs del autor), H100, y GPUs consumer de gama alta como RTX 4090 o RTX 3090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 8 GB de VRAM en BF16.
- Opciones de despliegue: exclusivamente vLLM 0.34.0 con el loader incluido y el overlay de NVIDIA; no es compatible con llama.cpp estándar ni con el cargador GGUF convencional de vLLM. El modo serve expone una API compatible con OpenAI en el puerto 8000.
- Latencia y throughput estimados: no disponibles; el runner usa inferencia eager, una secuencia por GPU, sin caché de prefijos y sin decodificación especulativa, y el autor no reclama ninguna mejora de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RaameshB/qwen35-0.8b-gdn2-bf16-gguf | 986 M | no disponible | apache-2.0 | GGUF BF16, solo vLLM 0.34.0 con loader propio | Variante experimental GDN-2, sin post-entrenamiento |
| Qwen/Qwen3.5-0.8B | ~986 M | no disponible | apache-2.0 | Pesos originales en Hugging Face | Modelo base sin modificar; soporte estándar en frameworks |
| Otros modelos de menos de 1.000 M (p. ej. familias Llama o Gemma de tamano similar) | ~1.000 M | variable | variable | safetensors, GGUF, múltiples runtimes | Comparación genérica; no se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- No ha recibido post-entrenamiento: no cabe esperar alineación, formato de instrucciones ni calidad conversacional pulida.
- El autor no publica benchmarks ni pruebas de paridad de logits frente al modelo base; el único smoke test generó 56 tokens.
- Compatibilidad muy restringida: requiere vLLM 0.34.0, el loader incluido y el overlay de NVIDIA; no funciona con llama.cpp estándar.
- El backend de prefill nativo no aporta mejora de velocidad según el propio autor, porque las capas tienen 16 cabezas Q/K y 16 de valor y no hay expansión desigual que eliminar.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de menos de 1.000 millones de parámetros sin alineación.
- Idiomas soportados y longitud de contexto: no disponibles; conviene verificar el modelo base antes de usarlo en producción multilingüe o con contextos largos.
- Licencia apache-2.0: permite uso comercial, pero el parche de prefill deriva de FLA bajo licencia MIT, cuyos términos deben respetarse en la redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaameshB/qwen35-0.8b-gdn2-bf16-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Manifiesto de exportación: https://huggingface.co/RaameshB/qwen35-0.8b-gdn2-bf16-gguf/blob/main/gguf-export.json
- Job de exportación en CPU: https://huggingface.co/jobs/RaameshB/6b136049dccc34da94502493
- Job de smoke test en A100: https://huggingface.co/jobs/RaameshB/6b1361455f905d9800580b8f
- Parche de prefill nativo: https://huggingface.co/RaameshB/qwen35-0.8b-gdn2-bf16-gguf/tree/main/native-prefill-v1
- Repositorio FLA (flash-linear-attention): https://github.com/fla-org/flash-linear-attention/tree/cb596f052927829cc835413f7a825c7e742b9692
- Script de ejecución en Hugging Face Jobs: https://huggingface.co/RaameshB/qwen35-0.8b-gdn2-bf16-gguf/resolve/main/hf_jobs_vllm.py
