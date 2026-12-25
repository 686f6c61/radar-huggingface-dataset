# rikai-translate/Rikai-Japanese-English-Translation-0.8B-MLX-4bit

## Resumen
Rikai-Japanese-English-Translation-0.8B-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo de traducción bidireccional japonés-inglés Rikai-Japanese-English-Translation-0.8B, desarrollado por el proyecto rikai-translate. Está diseñado para ejecutarse completamente en local (on-device) en hardware Apple Silicon, sin conexión a red, cubriendo el par de idiomas ja↔en.

El modelo se distribuye bajo licencia MIT, con arquitectura basada en Llama (según los tags de Hugging Face) y una ventana de contexto no especificada en la información disponible. Su interés radica en ofrecer traducción japonés-inglés de baja latencia y privacidad total para aplicaciones en dispositivos Apple, con un tamaño de repositorio de 0,4 GB que lo hace adecuado para entornos con recursos limitados.

La versión 4-bit reduce el peso en disco y memoria respecto al modelo base, a costa de una posible pérdida de calidad frente a la variante 8-bit, que es la utilizada para medir los benchmarks publicados en la model card principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, según tags) |
| Parámetros totales | 0,8B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer tipo Llama, según los tags del repositorio, orientada específicamente a traducción entre japonés e inglés. Se trata de una versión cuantizada a 4 bits del modelo base Rikai-Japanese-English-Translation-0.8B mediante la librería MLX de Apple, pensada para inferencia local en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La cuantización MLX-4bit es la única optimización documentada explícitamente.

## Capacidades
- Traducción bidireccional japonés → inglés e inglés → japonés.
- Ejecución completamente offline en dispositivos con Apple Silicon (on-device).
- Inferencia de baja huella de memoria gracias a la cuantización 4-bit.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión, audio ni otras modalidades.
- El soporte multilingüe se limita a los dos idiomas declarados (ja, en).

## Casos de uso
- Traducción local en aplicaciones macOS/iOS: integrar el modelo en una app nativa para traducir texto japonés-inglés sin enviar datos a servidores, aprovechando el formato MLX y el tamaño reducido (0,4 GB).
- Privacidad en documentos sensibles: traducir contratos, correos o notas médicas en japonés o inglés manteniendo los datos en el dispositivo.
- Subtitulado o traducción de chats en tiempo real: usar la baja latencia de la inferencia on-device para traducir mensajes en aplicaciones de mensajería.
- Asistencia a viajeros: traducción offline de carteles, menús o conversaciones en un iPhone o Mac sin conexión.
- Procesamiento por lotes de corpus japonés-inglés: traducir grandes volúmenes de texto en local en un Mac con Apple Silicon, sin costes de API.
- Prototipado de pipelines de traducción: servir como modelo ligero para pruebas de integración en flujos de NLP antes de escalar a modelos mayores.
- Filtrado o preprocesado multilingüe: normalizar texto japonés a inglés (o viceversa) como paso previo en pipelines de búsqueda o análisis.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que los benchmarks del modelo base se midieron con la variante MLX 8-bit y se encuentran en la tarjeta principal del modelo base, no en esta versión 4-bit.

## Requisitos de hardware
- VRAM/unified memory estimada: no disponible de forma oficial; el repositorio ocupa 0,4 GB, por lo que la inferencia 4-bit debería caber holgadamente en unos pocos GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX está optimizado para estas plataformas.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato MLX no está pensado para CUDA.
- Opciones de despliegue: librería MLX de Apple; carga mediante `snapshot_download` de `huggingface_hub` y el código de inferencia publicado en la model card del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rikai-Japanese-English-Translation-0.8B-MLX-4bit | 0,8B | no disponible | ja, en | MIT | MLX safetensors 4-bit |
| Rikai-Japanese-English-Translation-0.8B (base) | 0,8B | no disponible | ja, en | MIT | safetensors |
| Rikai-Japanese-English-Translation-0.8B-MLX-8bit | 0,8B | no disponible | ja, en | MIT | MLX safetensors 8-bit |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, salvo la indicación de que los benchmarks publicados corresponden a la versión 8-bit.

## Limitaciones y advertencias
- La cuantización 4-bit puede degradar la calidad de traducción respecto a la versión 8-bit o al modelo base en fp16/bf16; no se han publicado métricas específicas para esta variante.
- El modelo solo cubre japonés e inglés; no debe usarse con otros idiomas.
- No se documenta la longitud de contexto soportada, lo que limita la planificación para documentos largos.
- Riesgo de alucinación y errores de traducción en textos técnicos, nombres propios o terminología especializada no evaluada.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es directamente portable a CUDA sin conversión.
- Aunque la licencia MIT permite uso comercial, conviene verificar los términos del modelo base y de los datos de entrenamiento no documentados.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rikai-translate/Rikai-Japanese-English-Translation-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/rikai-translate/Rikai-Japanese-English-Translation-0.8B
