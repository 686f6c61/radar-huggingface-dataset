# superiilab/Sii-Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M

## Resumen

Sii-Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M es una "Sii Capsule" publicada por superiilab: un parche diferencial firmado de 21,23 MB que, aplicado sobre el GGUF base `Phi-3.5-mini-instruct.Q4_K_M.gguf` de QuantFactory (2,39 GB), reconstruye byte a byte el GGUF `Borea-Phi-3.5-mini-Instruct-Common.Q4_K_M.gguf` publicado por mradermacher. No es un modelo nuevo, sino un mecanismo de distribución verificable (SHA-256 y recibo firmado) para el fine-tune Borea Common sobre Phi-3.5-mini-instruct.

El modelo subyacente es Phi-3.5-mini-instruct (Microsoft), un transformer decoder-only de aproximadamente 3,8 mil millones de parámetros con 128 000 tokens de contexto, cuantizado en Q4_K_M para ejecutarse en Apple Silicon y otras plataformas compatibles con llama.cpp. La relevancia actual de esta publicación es de infraestructura: reduce la transferencia en un 99,11 % respecto al GGUF completo cuando el usuario ya dispone del base, con verificación criptográfica de integridad.

La ficha cubre tanto la cápsula como el modelo resultante. Se advierte de que esta publicación no añade capacidades nuevas: hereda íntegramente las del GGUF de Borea Common en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3.5-mini-instruct) |
| Parametros totales | ~3,8 mil millones (heredados del modelo base; no cuantificado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (modelo base Phi-3.5-mini-instruct) |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado en esta cápsula) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (restaurado mediante cápsula `.siic` de 21,23 MB sobre base Q4_K_M) |

Datos adicionales de la cápsula:

| Archivo | Tamano exacto (bytes) |
|---|---|
| Base requerido: `Phi-3.5-mini-instruct.Q4_K_M.gguf` | 2 393 232 384 |
| Cápsula: `Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M.siic` | 21 230 237 |
| Recibo firmado: `Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M.siit` | 1 684 |
| Salida restaurada: `Borea-Phi-3.5-mini-Instruct-Common.Q4_K_M.gguf` | 2 393 232 768 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Phi-3.5-mini-instruct: un transformer decoder-only con atención estándar, entrenado por Microsoft con un pipeline que incluye ajuste supervisado y optimización de preferencias (no se detalla el detalle técnico en la información disponible). El fine-tune "Borea Common" de mradermacher se aplica sobre ese modelo base y mantiene intactos los hiperparámetros de arquitectura; únicamente modifica los pesos, por lo que la cuantización Q4_K_M resultante es funcionalmente intercambiable con el base a efectos de carga en llama.cpp.

La innovación destacable de esta publicación no es algorítmica sino de distribución: la cápsula `.siic` es un diferencial firmado que contiene únicamente las diferencias necesarias para transformar el GGUF de QuantFactory en el GGUF de Borea Common. El proceso de restauración (`sii-unfold` / `sii-open`) verifica el SHA-256 del base, aplica el parche y valida la firma mediante el recibo `.siit`. El autor indica que la comparación byte a byte entre el archivo restaurado y el publicado por mradermacher coincide, y que en Apple Silicon tres respuestas cortas de texto del archivo restaurado coincidieron con las del original. Estas comprobaciones cubren restauración y chat de texto, no precisión en tareas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en el fine-tune Borea.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Razonamiento de propósito general y matemáticas básicas e intermedias (capacidades heredadas de Phi-3.5-mini-instruct).
- Generación y depuración de código en lenguajes habituales.
- Soporte de ventana de contexto larga (hasta 128 000 tokens según el modelo base) para RAG y resúmenes extensos.
- Capacidades multilingües según el modelo base; la información disponible no especifica la lista de idiomas.
- Ejecución local en Apple Silicon y otras plataformas compatibles con llama.cpp mediante GGUF Q4_K_M.
- Verificación criptográfica de integridad y procedencia (cápsula firmada, recibo `.siit`, hashes SHA-256).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue local en portátiles Apple Silicon: la cápsula permite descargar solo 21,23 MB cuando ya se dispone del base QuantFactory Q4_K_M, restaurando el modelo Borea Common en unos 4,53 segundos en un M1 Pro según el registro de release. Adecuado para entornos sin acceso a banda ancha.
- Distribución reproducible de modelos en equipos: el flujo base + cápsula + recibo firmado permite verificar la integridad de los pesos mediante SHA-256 antes de cargar el modelo en producción, algo útil en equipos de investigación que auditan artefactos.
- Chat local de asistencia y productividad: el modelo restaurado de ~3,8B en Q4_K_M funciona con llama.cpp para respuestas cortas y medianas de texto en portátiles y estaciones de escritorio.
- Generación de código en entornos aislados: el modelo subyacente puede generar y completar código; al ejecutarse 100 % en local, sirve para pipelines de asistencia de código sin enviar fragmentos a servicios externos.
- Procesamiento de documentos extensos: la ventana de 128 000 tokens del base permite resumir informes, contratos o manuales largos en Q4_K_M, siempre que el hardware admita el KV cache correspondiente.
- Prototipado en investigación sobre fine-tunes: la cápsula reduce la fricción para publicar y consumir variantes del mismo base (por ejemplo, Borea Common frente a QuantFactory), facilitando comparar ediciones sin duplicar descargas.
- Educación y demostraciones offline: útil en aulas o talleres sin conectividad donde se quiera mostrar un modelo instruccional de tamaño medio ejecutándose en hardware local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento documentada es el tiempo de restauración: 4,53 segundos en un M1 Pro con el base disponible localmente. Esta métrica mide la reconstrucción del archivo, no la calidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el GGUF Q4_K_M pesa 2 393 232 768 bytes (~2,23 GiB); para inferencia se necesita añadir el KV cache. Con contexto corto (2k–4k tokens) es habitable en ~3,5–4 GB de memoria unificada o VRAM; con el contexto largo (hasta 128 000 tokens) el KV cache hace impracticable el despliegue en hardware de gama consumer salvo configuraciones de memoria alta o cuantización del KV cache.
- GPU recomendadas: no se especifican en la información disponible. La cápsula cita explícitamente Apple Silicon (M1 Pro para restauración). Por tamaño, cualquier GPU con ≥6 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100, H100) puede cargar el modelo; las tarjetas de gama alta permiten contextos más largos y mayor batch.
- Cabe en GPU consumer: sí, en tarjetas con ≥6 GB de VRAM para contextos moderados.
- Opciones de despliegue: llama.cpp (mencionado explícitamente en la model card para ejecutar el GGUF restaurado). No se mencionan vLLM, Ollama ni TGI en la información proporcionada; el formato GGUF es compatible con los dos primeros el ecosistema habitual, pero este dato no aparece en los materiales.
- Almacenamiento durante la restauración: la model card indica unos 4,81 GB para base + cápsula + archivo restaurado, más espacio temporal.
- Latencia y throughput: no disponibles. Solo se documenta el tiempo de restauración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato distribuido | Licencia | Notas |
|---|---|---|---|---|---|
| Sii-Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M (esta publicacion) | ~3,8B (heredados) | 128 000 tokens | Cápsula `.siic` de 21,23 MB + base Q4_K_M | MIT | Requiere base QuantFactory para restaurar; no es ejecutable directamente |
| `mradermacher/Borea-Phi-3.5-mini-Instruct-Common-GGUF` | ~3,8B | 128 000 tokens | GGUF completo (2,39 GB en Q4_K_M) | MIT | Fuente original del GGUF restaurado; descarga completa |
| `QuantFactory/Phi-3.5-mini-instruct-GGUF` | ~3,8B | 128 000 tokens | GGUF completo | MIT (modelo base) | Base requerido por la cápsula; cuantización Q4_K_M de 2 393 232 384 bytes |
| Phi-3.5-mini-instruct (Microsoft, original) | ~3,8B | 128 000 tokens | safetensors | MIT | Sin fine-tune Borea Common |

No se dispone de datos de rendimiento comparativo entre el fine-tune Borea Common y el Phi-3.5-mini-instruct original en la información proporcionada.

## Limitaciones y advertencias

- La cápsula por sí sola no ejecuta nada: requiere el base `Phi-3.5-mini-instruct.Q4_K_M.gguf` exacto (SHA-256 `3ef53267…03bca`) y la herramienta `sii-unfold`/`sii-open`, que según la model card se instala vía script de Super ii y requiere inicio de sesión o registro en el servicio.
- Dependencia de la infraestructura del editor: la restauración puede implicar descarga del base desde Hugging Face si no está disponible localmente, y la instalación del cliente Sii Unfold. Esto introduce dependencia de terceros ajena al modelo.
- La cuantización Q4_K_M puede degradar la precisión respecto al modelo en bf16/fp16; no se documentan evaluaciones cuantitativas del impacto.
- Riesgo de alucinación y sesgos heredados de Phi-3.5-mini-instruct y del fine-tune Borea Common: no se han publicado análisis específicos en la información disponible.
- Limitaciones idiomáticas: la model card no especifica los idiomas cubiertos; la lista de idiomas figura como "no disponibles" en los metadatos de Hugging Face.
- La licencia MIT aplica según los metadatos del repositorio; no se documentan restricciones adicionales específicas del fine-tune Borea Common ni de la cápsula en los materiales disponibles.
- El autor indica explícitamente que las comprobaciones de restauración y de coincidencia de respuestas "no miden precisión en tareas"; las afirmaciones de equivalencia se limitan a tres respuestas cortas de texto en Apple Silicon.
- El repositorio figura con 0 descargas y 0 likes y un tamaño declarado de 0,0 GB; los archivos reales (`.siic`, `.siit`) aparecen en la model card pero no se detalla el contenido completo del árbol en los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/superiilab/Sii-Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M
- Descarga de la cápsula: https://huggingface.co/superiilab/Sii-Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M/resolve/main/Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M.siic?download=true
- Recibo firmado: https://huggingface.co/superiilab/Sii-Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M/blob/main/Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M.siit
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Phi-3.5-Mini-Instruct-Borea-Common-Q4_K_M
- Registro de release: https://superii.site/capsules/Phi-3.5-Mini-Instruct-Q4_K_M/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Base QuantFactory (GGUF Q4_K_M): https://huggingface.co/QuantFactory/Phi-3.5-mini-instruct-GGUF
- Base QuantFactory (archivo concreto): https://huggingface.co/QuantFactory/Phi-3.5-mini-instruct-GGUF/resolve/cb88a6c948766fc240bc811bf4d7f2f4ba94afaf/Phi-3.5-mini-instruct.Q4_K_M.gguf
- Fuente original del GGUF restaurado (mradermacher): https://huggingface.co/mradermacher/Borea-Phi-3.5-mini-Instruct-Common-GGUF
- Archivo original Q4_K_M: https://huggingface.co/mradermacher/Borea-Phi-3.5-mini-Instruct-Common-GGUF/resolve/e10e7662f94306fa0daaf1c4b3a2cfedb514f925/Borea-Phi-3.5-mini-Instruct-Common.Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
