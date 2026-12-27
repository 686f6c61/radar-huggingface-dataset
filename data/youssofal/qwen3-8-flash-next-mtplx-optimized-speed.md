# Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed

## Resumen

Qwen3.8-Flash-Next-MTPLX-Optimized-Speed es una conversión cuantizada del modelo Qwen3.8-Flash-Next de Qwen (Alibaba) realizada por el usuario Youssofal, empaquetada específicamente para su ejecución en Macs con Apple Silicon mediante la librería MTPLX. El modelo original es un Mixture-of-Experts de 125.000 millones de parámetros totales con 6.000 millones activos por token, diseñado para tareas de programación, uso de agentes y comprensión de imágenes.

El paquete ocupa 115,06 GB e incluye la torre de visión completa. Su interés radica en que permite ejecutar localmente, en hardware de consumo de Apple (M3, M4 y M5), un modelo de 125B con ventana de contexto de 262.144 tokens y decodificación especulativa nativa, algo que en el ecosistema CUDA requiere GPUs de centro de datos. La cuantización combina 4 bits en los expertos y la atención con 8 bits en routers, tabla n-gram y capas compartidas, manteniendo en BF16 la torre de visión.

El modelo base incorpora innovaciones propias de la generación Qwen 4, como una tabla n-gram de 51.000 millones de parámetros para secuencias de palabras y un cabezal de borrador (draft head) para predicción multi-token, lo que acelera la generación sin alterar la distribución probabilística del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer con atención lineal, atención dispersa y tabla n-gram; construido al estilo de Qwen 4 |
| Parametros totales | 125.000 millones (según el modelo base; incluye tabla n-gram de 51.000 millones) |
| Parametros activos | 6.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (expertos y atención, grupos de 32), 8 bits (expertos compartidos, routers, tabla n-gram, salida, atención lineal e índice de atención dispersa), BF16 (normas, hiperconexiones, convoluciones y torre de visión); sin Hadamard ni GPTQ |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (otra) |
| Formato de pesos | safetensors (formato de la librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos con 125.000 millones de parámetros totales, de los cuales 6.000 millones se activan por token. Según la documentación del paquete, el diseño sigue los patrones de Qwen 4 e incorpora tres elementos diferenciales: una tabla n-gram de 51.000 millones de parámetros que modela secuencias de palabras, un cabezal de borrador independiente para predicción multi-token y una ventana de contexto de 262.144 tokens. El modelo combina atención lineal y atención dispersa, cuyos índices se conservan en 8 bits en esta cuantización.

La conversión de Youssofal aplica cuantización selectiva por componente: los expertos y la atención se cuantizan a 4 bits con grupos de 32 (el doble de finos que la variante Bare Speed), mientras que los elementos que dirigen el comportamiento del modelo (normas, hiperconexiones, convoluciones de atención lineal) permanecen en 16 bits, y la torre de visión conserva el BF16 original. La tabla n-gram se cuantiza a 4 bits y ocupa 32 GB del paquete; en máquinas con hasta 128 GB de memoria permanece en el SSD. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO, ni sobre la divergencia KL entre este paquete y el modelo original.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Programación y generación de código orientada a agentes.
- Comprensión de imágenes y tareas image-text-to-text con la torre de visión completa incluida.
- Tool calling y function calling para integración en agentes.
- Flujos agénticos multi-paso: el paquete se ha probado con Claude Code, Codex, OpenCode, Pi y Hermes.
- Decodificación especulativa con predicción multi-token mediante el cabezal de borrador, con verificación exacta de cada borrador por el modelo completo.
- Servidor local con APIs compatibles con OpenAI y Anthropic en `127.0.0.1:8000` mediante `mtplx serve`.
- Modo S-Mode opcional para priorizar velocidad sobre exactitud (desactivado por defecto).

## Casos de uso

- Asistente de programación en local: integración con Claude Code, Codex, OpenCode, Pi o Hermes mediante `mtplx start claude-code --model ...`, ejecutando un modelo de 125B sin conexión a la nube y sin coste por token.
- Refactorización y análisis de repositorios extensos: la ventana de 262.144 tokens permite cargar varios miles de líneas de código en una sola petición; con 200.000 tokens de contexto el paquete sostiene 50,3 tokens por segundo en un M5 Max.
- Agentes autónomos multi-paso: el soporte de tool calling y function calling permite construir agentes que consultan herramientas externas y ejecutan flujos encadenados en un servidor local compatible con la API de AWS Bedrock sobre `127.0.0.1:8000`.
- Atención al cliente automatizada: conversaciones multi-turno largas con historial extenso gracias al contexto de 262K, ejecutadas íntegramente en el propio Mac, lo que preserva la confidencialidad de los datos de los clientes.
- Procesamiento de documentos con imágenes: OCR, extracción de datos de capturas o diagramas y resumen de documentos con figuras, dado que la torre de visión está incluida y el pipeline es image-text-to-text.
- Analítica de código a gran escala: revisión de cambios, generación de tests y explicación de módulos mediante un servidor OpenAI-compatible al que apuntar IDE o herramientas de CI/CD locales.
- Investigación local sin cloud: evaluación de un modelo de nivel frontera en máquinas Apple Silicon, útil cuando la política de cumplimiento prohíbe el envío de datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación del paquete sí incluye mediciones de velocidad en un MacBook Pro con M5 Max y 128 GB de memoria (septiembre de 2026) con el muestreo por defecto de Qwen (temperatura 1.0, top-p 0.95, top-k 20):

| Escritura | Tokens por segundo | Version MTPLX |
|---|---:|---|
| Petición de OpenCode con prompt casi íntegramente en memoria | 125,8 | 2.11.3 |
| 1.500 tokens tras un prompt de código de 9.000 | 79,3 | 2.11.3 |
| Tras un prompt de 65.502 tokens | 63,5 | 2.12.0 |
| OpenCode con 109.000 tokens | 61,8 | 2.11.3 |
| OpenCode con 200.000 tokens | 50,3 | 2.11.3 |

| Lectura (MTPLX 2.12.0) | Tokens por segundo | Primera palabra tras |
|---|---:|---:|
| 4.061 tokens | 1.453 | 2,88 s |
| 65.502 tokens | 1.094 | 60,1 s |

## Requisitos de hardware

- Macromemoria mínima: 128 GB para un ajuste justo, 192 GB para tener holgura; el consumo máximo durante inferencia es de 87 GiB.
- 96 GB y 64 GB son inviables con este paquete: la variante Bare Speed (106,34 GB de descarga, 78 GiB de memoria) es la alternativa indicada para 96 GB (ajuste justo) y para 64 GB (parcialmente desde SSD, al 40 % de velocidad con MTPLX 3.2 o posterior).
- Chips compatibles: Apple M3, M4 y M5 (incluye M5 Max y M5 Ultra). No hay paquete para M1 ni M2.
- Compatibilidad con GPU CUDA (A100, H100, RTX 4090): no aplicable; el paquete es específico de Apple Silicon y la librería mtplx.
- No cabe en una GPU de consumo convencional; requiere un Mac con al menos 128 GB de memoria unificada.
- Despliegue: MTPLX 2.12 o superior sobre macOS 14 o superior, por interfaz gráfica, con `brew install youssofal/mtplx/mtplx` y `mtplx start`, o mediante `pip install mtplx`; servidor OpenAI/Anthropic con `mtplx serve`.
- Throughput medido en M5 Max de 128 GB: entre 50,3 y 125,8 tokens por segundo en escritura según longitud de contexto, y hasta 1.453 tokens por segundo en lectura de prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria | Licencia | Estado |
|---|---|---|---|---|---|---|
| Este paquete (Optimized Speed) | 125B totales, 6B activos | 262.144 | 4/8 bits mixto | 115,06 GB descarga, 87 GiB | qwen-community-1.0 | Publicado |
| Qwen3.8-Flash-Next MTPLX Bare Speed | 125B totales, 6B activos | 262.144 | 4 bits, grupos de 64 | 106,34 GB descarga, 78 GiB | qwen-community-1.0 | Publicado |
| Qwen3.8-Flash-Next MTPLX Optimized Quality | 125B totales, 6B activos | 262.144 | 8 bits completos | 169,96 GB descarga, 136 GiB | qwen-community-1.0 | Publicado |
| Qwen/Qwen3.8-Flash-Next (original) | 125B totales, 6B activos | 262.144 | BF16 | no disponible | qwen-community-1.0 | Modelo base |

Comparativa de rendimiento entre variantes: no se han publicado resultados de benchmarks en la información disponible. El precio de esta variante frente a Bare Speed es de 8,72 GB adicionales de descarga y 9 GiB más de memoria a cambio de grupos de cuantización de 32 en lugar de 64; frente a Optimized Quality supone 54,9 GB menos de descarga y 49 GiB menos de memoria a costa de cuantizar a 4 bits expertos y atención.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la información del paquete no documenta evaluaciones de sesgo.
- Riesgo de alucinación: no se han publicado métricas de calidad ni de divergencia KL frente al modelo original, por lo que la fidelidad de la versión cuantizada no está medida.
- La cuantización aplicada no usa rotación Hadamard ni GPTQ; el impacto exacto de este esquema sobre la calidad queda sin cuantificar.
- Idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: la licencia qwen-community-1.0 es una licencia "other" (no open source estándar); conviene revisar sus términos antes de cualquier uso comercial.
- Requisitos de memoria elevados: 128 GB es el mínimo para un ajuste justo y el paquete completo consume hasta 87 GiB; en máquinas de 64 GB la tabla n-gram de 32 GB debe leerse desde SSD a velocidad reducida.
- Exclusivo de Apple Silicon con MTPLX; no es portable a CUDA, Linux ni GPUs discretas.
- La decodificación especulativa se mantiene fiel a la distribución del modelo (verificación exacta del borrador), pero el modo S-Mode, que sacrifica exactitud por velocidad, debe activarse explícitamente y puede degradar la calidad.
- Las mediciones de velocidad corresponden a un M5 Max con 128 GB y MTPLX 2.11.3/2.12.0; el paquete no se ha vuelto a medir con versiones más recientes.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Bare Speed: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed
- Variante Optimized Quality: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality
- MTPLX: https://mtplx.com
- Guía de mediciones de MTPLX para Qwen3.8-Flash-Next: https://mtplx.com/models/qwen3.8-flash-next/
- Licencia: LICENSE (en el repositorio del paquete)
