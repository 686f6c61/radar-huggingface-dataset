# shimonkolodny/lashon-hara-detect

## Resumen

Lashon Hara Detect es una familia de seis modelos de clasificación de texto desarrollada por el autor shimonkolodny (usuario de Hugging Face) cuyo objetivo es detectar *lashon hara* (habla peyorativa o difamatoria según la ley judía) en texto mostrado en pantalla. El repositorio agrupa seis variantes organizadas por nivel de recursos: desde `mobile-lite`, pensada para hardware antiguo y de baja potencia sin GPU, hasta `server`, el modelo más grande orientado a procesamiento por lotes y pipelines de alto volumen.

Todos los modelos devuelven una clasificación binaria (`lashon_hara` o `not_lashon_hara`) en inglés y hebreo, y están diseñados para distinguir lashon hara real de casos permitidos como crítica constructiva directa, advertencias protectoras (*to'eles*), referencias honestas o discusión sobre las propias leyes. Se trata de una herramienta de cribado, no de un dictamen halájico.

El modelo es relevante por su enfoque especializado en una tarea de moderación de contenido culturalmente específica, con despliegue multi-formato (ONNX, safetensors y GGUF) y una clara segmentación por recursos de hardware. El tamaño del repositorio es de 49,6 GB, aunque el recuento de parámetros no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en ONNX, safetensors y GGUF) |
| Idiomas soportados | ingles, hebreo |
| Licencia | per-folder: `pc`, `mobile-legacy` y `server` bajo Apache 2.0; `server-small`, `mobile-flash` y `mobile-lite` bajo LFM Open License v1.0 |
| Formato de pesos | ONNX, safetensors, GGUF |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna (tipo de transformer, número de capas, dimensiones ocultas ni mecanismo de atención). El modelo se presenta como un clasificador de texto con salida binaria y se distribuye en tres formatos de pesos (ONNX, safetensors y GGUF), lo que sugiere compatibilidad con motores de inferencia tanto de servidor como de escritorio y móvil.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card menciona que los modelos están entrenados para distinguir lashon hara de casos permitidos (crítica constructiva, advertencias protectoras, referencias honestas y discusión legal), lo que implica un dataset anotado con esas categorías, pero no se especifican detalles.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: `lashon_hara` y `not_lashon_hara`.
- Procesamiento de mensajes que van desde chats cortos hasta correos electrónicos largos.
- Soporte multilingüe limitado a inglés y hebreo.
- Distinción entre lashon hara real y casos permitidos: crítica constructiva directa, advertencias protectoras (*to'eles*), referencias honestas y discusión sobre las leyes.
- Seis variantes con distintos compromisos entre velocidad, tamaño y precisión, desde `mobile-lite` (sin GPU, casi en tiempo real) hasta `server` (máxima precisión para lotes).
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Moderación de contenido en aplicaciones de mensajería: el modelo puede clasificar mensajes entrantes en tiempo real usando la variante `mobile-flash` o `mobile-lite` para señalar posibles casos de lashon hara antes de que el usuario los envíe o los reciba.
- Filtrado de correos electrónicos largos: la variante `pc` está diseñada específicamente para correos extensos y casos sutiles, por lo que puede integrarse en clientes de correo de escritorio para advertir al usuario antes de enviar un mensaje.
- Cribado por lotes en servidores: la variante `server` permite procesar grandes volúmenes de texto en pipelines de moderación donde la precisión importa más que la latencia.
- Herramientas educativas sobre las leyes de lashon hara: el modelo puede señalar ejemplos en textos de estudio para que un docente o rabino los revise, aprovechando su capacidad de distinguir casos permitidos de los prohibidos.
- Integración en extensiones de navegador o clientes de chat: las variantes `mobile-lite` y `mobile-flash` están pensadas para hardware modesto y portátiles recientes, lo que permite ejecutar el cribado localmente sin GPU dedicada.
- Servicios de atención al público con tráfico constante: `server-small` ofrece un equilibrio entre tamaño reducido y precisión cercana al modelo más grande, adecuado como opción por defecto en servicios con carga sostenida.
- Análisis de conversaciones archivadas: el modelo puede clasificar hilos completos de chats o correos para auditar comunicaciones y generar informes de posibles infracciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no se especifican tamaños por variante).
- GPU recomendadas: no disponible de forma explícita. La model card indica que `mobile-flash` funciona en una GPU modesta o un portátil reciente, `pc` en una estación de trabajo o una GPU moderna individual, y `server` en servidores para procesamiento por lotes.
- Cabe en GPU de consumo: sí, al menos las variantes `mobile-lite` (sin GPU, hardware antiguo y de baja potencia) y `mobile-flash` (portátil reciente o GPU modesta). No se especifican modelos concretos de GPU.
- Opciones de despliegue: los formatos ONNX, safetensors y GGUF sugieren compatibilidad con motores como llama.cpp, Ollama u ONNX Runtime; no se confirman integraciones concretas con vLLM o TGI.
- Latencia y throughput estimados: no disponibles. La model card describe `mobile-lite` como "casi en tiempo real sin GPU" y `mobile-flash` como "rápida para uso interactivo", sin cifras.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (detección de lashon hara). Se trata de una tarea muy especializada sin alternativas conocidas en el repositorio ni en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lashon Hara Detect | no disponible | no disponible | no disponible | per-folder (Apache 2.0 / LFM Open License v1.0) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una herramienta de cribado, no un dictamen halájico: la model card advierte explícitamente que un rabino debe decidir las cuestiones reales.
- Idiomas limitados a inglés y hebreo; no se garantiza el rendimiento en otros idiomas.
- No se han publicado métricas de precisión, recall ni tasas de falsos positivos, por lo que el rendimiento real en producción es desconocido.
- Riesgo de alucinación no aplicable en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en casos sutiles o ambiguos.
- Licencias heterogéneas por carpeta: `server-small`, `mobile-flash` y `mobile-lite` usan LFM Open License v1.0, cuyos términos deben revisarse antes de uso comercial; solo `pc`, `mobile-legacy` y `server` son Apache 2.0.
- El tamaño del repositorio (49,6 GB) es elevado para un clasificador, lo que puede dificultar su descarga y despliegue en entornos con almacenamiento limitado.
- No se especifican sesgos conocidos ni datos demográficos del conjunto de entrenamiento.
- El recuento de parámetros no está verificado, por lo que no deben inferirse requisitos de VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shimonkolodny/lashon-hara-detect
- Licencias del repositorio: https://huggingface.co/shimonkolodny/lashon-hara-detect#licenses
- Subcarpetas de variantes: `mobile-legacy`, `mobile-lite`, `mobile-flash`, `pc`, `server-small`, `server` (dentro del repositorio anterior)
