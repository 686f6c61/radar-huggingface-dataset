# webmp3/Sakura-Kvark-Sparkle-2.1-35B-A3B-GGUF

## Resumen

Sakura-Kvark-Sparkle-2.1-35B-A3B-GGUF es una cuantización comunitaria en formato GGUF del modelo Egzakta/Kvark-Sparkle-2.1-35B-A3B, publicada por el usuario webmp3. No se trata de un lanzamiento oficial del autor original, sino de una re-cuantización realizada a partir del GGUF en BF16 del repositorio upstream. El modelo emplea la arquitectura denominada `qwen4exp` y se distribuye bajo licencia Apache 2.0.

El paquete incluye una única cuantización Q2_K de 25,0 GB (un 78 % más pequeña que el BF16 original de 112,8 GB) y un proyector de visión F16 de 0,9 GB copiado sin modificar del repositorio original, lo que habilita entrada de imágenes cuando se usa junto con el modelo. El modelo base declara 56.376.690.560 parámetros reales según safetensors, aunque la nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño en hardware de consumo mediante cuantización agresiva, si bien con las limitaciones de calidad inherentes a Q2_K y con la advertencia de que el autor de la cuantización no aporta métricas de calidad, perplejidad ni benchmarks medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer, presumiblemente MoE según nomenclatura A3B) |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (según nomenclatura "A3B"; no confirmado en la información) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa -c 8192, pero no se declara contexto nativo) |
| Tipos de cuantizacion | Q2_K (única disponible en este repo) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q2_K y proyector de visión F16) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen4exp`, un identificador que sugiere una variante experimental de la familia Qwen 4. La nomenclatura "35B-A3B" apunta a un modelo de mezcla de expertos (MoE) con unos 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, aunque la información proporcionada no detalla la configuración de expertos, el número de capas ni la dimensionalidad. El dato de safetensors del modelo base (56,4 mil millones de parámetros) no coincide con la etiqueta "35B", lo que puede deberse a parámetros adicionales del proyector u otros componentes; no se dispone de aclaración al respecto.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. La model card de esta cuantización no documenta innovaciones técnicas del modelo base. La cuantización se realizó por re-cuantización del GGUF BF16 existente, sin calibración con matriz de importancia, y con mezcla de tipos de tensor: el archivo Q2_K contiene 377 tensores Q2_K, 134 Q3_K, 41 Q4_K, 335 F32, 22 BF16 y algunos F16, Q4_0 y Q6_K, lo que refleja que llama.cpp mantiene ciertos tensores en mayor precisión.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y orientado a diálogo multi-turno.
- Entrada de imágenes: el proyector de visión F16 permite entrada multimodal cuando se usa con `llama-mtmd-cli` o `llama-server`, aunque el autor advierte que la entrada de imágenes no ha sido probada en esta versión.
- Multilingüismo limitado: soporta inglés (en) y chino (zh) según los metadatos; no se declara soporte de castellano.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante API compatible con OpenAI a través de llama-server.
- No se documentan capacidades específicas de tool calling, function calling, razonamiento multi-paso, modo thinking ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Despliegue local en hardware de consumo: con 25 GB en Q2_K, el modelo puede cargarse en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) o en configuraciones con offloading a CPU, permitiendo probar un modelo de gran tamaño sin infraestructura de datacenter.
- Chat conversacional autoalojado: mediante `llama-server` se expone una interfaz web y una API compatible con OpenAI en el puerto 8080, adecuada para prototipos de asistentes en inglés o chino.
- Experimentación con modelos MoE cuantizados: investigadores pueden estudiar el comportamiento de un MoE de ~35B con 3B activos bajo cuantización agresiva Q2_K, evaluando la degradación de calidad frente al BF16.
- Pruebas de multimodalidad ligera: con el proyector de visión F16 se pueden realizar experimentos de descripción de imágenes usando `llama-mtmd-cli`, siempre con la cautela de que el autor no ha validado esta ruta.
- Integración en LM Studio u Ollama: el modelo está pensado para descargarse y ejecutarse en estas herramientas, lo que facilita su uso en flujos de trabajo de escritorio sin configuración manual de llama.cpp.
- Evaluación comparativa de cuantizaciones: al existir el BF16 original de 112,8 GB, este Q2_K sirve como referencia para medir la pérdida de calidad y el ahorro de memoria en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantización indica explícitamente que no reclama ninguna puntuación de calidad, perplejidad o benchmark de código, y que la única verificación realizada es que cada archivo se cargó en llama.cpp y generó texto una vez.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25 GB para el archivo Q2_K, más ~0,9 GB adicionales si se carga el proyector de visión.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) pueden alojar el modelo con cierta presión de memoria; A100 40 GB, H100 o GPUs con 32 GB o más ofrecen margen holgado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con 24 GB, aunque con riesgo de offloading parcial; también en configuraciones con CPU y RAM suficiente (se recomienda al menos 32 GB de RAM del sistema).
- Opciones de despliegue: llama.cpp (compilación b13111-218c576c8 o superior que soporte `qwen4exp`), llama-server, LM Studio y Ollama, siempre con versiones cuyo llama.cpp integrado soporte la arquitectura `qwen4exp`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables, y la arquitectura `qwen4exp` no permite establecer comparaciones fiables sin benchmarks publicados.

## Limitaciones y advertencias

- Cuantización Q2_K extremadamente agresiva: la pérdida de calidad frente al BF16 original es previsiblemente significativa, y el autor no aporta métricas que la cuantifiquen.
- Sin calibración por matriz de importancia: la re-cuantización se realizó sin calibración, lo que puede afectar a la fidelidad de los pesos.
- Entrada de imágenes no probada: el proyector de visión se copia sin modificar, pero el autor advierte que no ha validado la entrada multimodal en esta versión.
- Idiomas limitados: solo inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Contexto no declarado: no se especifica la longitud de contexto nativa; el ejemplo de servidor usa 8192 tokens, pero no es un dato confirmado del modelo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, pero el autor de la cuantización no es el autor original y no ofrece garantías.
- Compatibilidad de herramientas: requiere versiones de llama.cpp, LM Studio u Ollama que soporten la arquitectura `qwen4exp`; versiones antiguas fallarán al cargar el modelo.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/webmp3/Sakura-Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Repositorio GGUF original: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Model card del commit original: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF/blob/306a27333500b073e61e6a057afaf05f07017118/README.md
