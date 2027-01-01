# Tree-diagram-designer/turn-the-page

## Resumen

Turn the Page (Engine v3.4, versión v0.7.0) es un conjunto de pesos ONNX de búsqueda neuronal local publicados por Tree-diagram-designer para su extensión de navegador homónima, licenciada bajo Apache-2.0. El paquete incluye dos packs de modelos destilados sobre backbones de la familia mmBERT (uno de 4 capas y otro de 22 capas), pensados para ejecutarse íntegramente en el navegador mediante WebGPU o WASM, sin descargas en tiempo de ejecución.

El objetivo del modelo es resolver búsqueda semántica y multi-hop sobre páginas web y documentos locales desde el propio navegador, combinando un encoder de embeddings con un meta-ranker no lineal ("V3.4 Open-Eyes", 125 KB) y un planificador de rastreo (`scheduler.onnx`) en FP32. En la extensión, el pack lite actúa como predeterminado y el pack max como opción de mayor capacidad.

Es relevante porque demuestra un caso práctico de despliegue edge con ONNX Runtime Web: pesos cuantizados (encoder FP16, embeddings INT8), tamaño reducido (36,5 MB y 291,4 MB sin comprimir) y métricas de recuperación medidas en un entorno real de Chrome sobre una tarea de 96 consultas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer destilado de la familia mmBERT (lite: 4 capas, H=384, vocabulario balanceado de 32K; max: 22 capas, H=768, vocabulario balanceado de 92K) + meta-ranker no lineal "V3.4 Open-Eyes" (125 KB) + scheduler de rastreo |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Encoder FP16, embeddings INT8; scheduler en FP32 sin cuantizar; meta-ranker sin especificar precisión |
| Idiomas soportados | Inglés (en), chino (zh), español (es), japonés (ja), coreano (ko), francés (fr), alemán (de), portugués (pt), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con verificación SHA256SUM y `bundle.json` por carpeta) |

## Arquitectura y entrenamiento

El sistema combina tres componentes: un encoder de la familia mmBERT destilado que produce representaciones de texto, un meta-ranker no lineal denominado "V3.4 Open-Eyes" que reorganiza los candidatos recuperados y un planificador de rastreo (`scheduler.onnx`) que decide qué páginas visitar durante la búsqueda multi-hop. El pack lite reduce el backbone a 4 capas con dimensión oculta 384 y vocabulario de 32K; el pack max emplea 22 capas con dimensión 768 y vocabulario de 92K. Ambos packs mantienen el scheduler en FP32 completa para preservar la precisión de las decisiones de rastreo.

No se han publicado detalles en la model card sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO ni técnicas concretas de destilación. La cuantización documentada se limita a encoder en FP16 y embeddings en INT8, con verificación de integridad mediante `SHA256SUMS.txt` alineado con `bundle.json`.

## Capacidades

- Búsqueda semántica local sobre texto multilingüe en nueve idiomas (en, zh, es, ja, ko, fr, de, pt, ru).
- Búsqueda multi-hop: el scheduler decide iterativamente qué páginas rastrear para responder a una consulta.
- Reranking de candidatos mediante un meta-ranker no lineal independiente del encoder.
- Ejecución íntegra en el navegador con WebGPU o WASM (paquete ONNX), sin llamadas a servidores externos ni descargas en tiempo de ejecución a partir de v0.7.0.
- Integración como extensión de Chrome (paquetes `turn-the-page-v0.7.0.zip` de unos 48,3 MB y `turn-the-page-max-v0.7.0.zip` de unos 282 MB).
- Verificación de integridad de pesos mediante sumas SHA256.
- No dispone de generación de texto libre, tool calling ni razonamiento general: el modelo está especializado en recuperación y ordenación de resultados.

## Casos de uso

- Búsqueda dentro del navegador sin fuga de datos: el encoder y el meta-ranker se ejecutan en el cliente vía WebGPU, de modo que las consultas y las páginas indexadas no salen del equipo, algo adecuado para entornos con requisitos de privacidad.
- Asistente de investigación multi-hop en documentación técnica: el scheduler encadena consultas sobre varias páginas para reunir información dispersa sobre una misma pregunta.
- Búsqueda multilingüe en corpus internos: los nueve idiomas soportados permiten consultar en español y recuperar fragmentos en inglés, alemán o japonés sin infraestructura adicional.
- Extensión para equipos de desarrollo: búsqueda semántica sobre documentación local o wikis servidas por el navegador, evitando desplegar un servidor de embeddings.
- Indexación y recuperación en formularios o paneles web propios: los paquetes ONNX pueden cargarse en una aplicación web con ONNX Runtime Web para resaltar resultados relevantes sobre contenido de la página.
- Auditoría y reproducibilidad de pesos: al publicar los ONNX con sumas SHA256, un equipo de seguridad puede verificar que la extensión distribuida ejecuta exactamente los mismos pesos que el repositorio.
- Prototipado académico de búsqueda neuronal en el cliente: útil para medir latencia y precisión de un pipeline de recuperación destilado sobre hardware de usuario final.

## Benchmarks y rendimiento

| Modelo | Métrica | Top-10 recall | Top-5 recall | Top-1 recall |
|---|---|---:|---:|---:|
| `lite-v2-v34/` (4L mmBERT-small) | Chrome, tarea de 96 consultas, ventana de 5 s | 90,6% (87/96) | 86,5% (83/96) | No disponible |
| `max-bal96k-v34/` (22L mmBERT-base) | Chrome, tarea de 96 consultas, ventana de 5 s | 86,5% (83/96) | No disponible | 52,1% (50/96) |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evaluación reportada es la tarea interna de recuperación en Chrome descrita en la model card.

## Requisitos de hardware

- VRAM estimada: el pack lite ocupa 36,5 MB sin comprimir y el pack max 291,4 MB, por lo que ambos caben en memoria de GPU de escritorio y móvil sin restricciones relevantes.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome (por ejemplo, integradas modernas o dedicadas tipo RTX 3060/4060 en adelante para el pack max); no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, ambos packs caben holgadamente en GPU de consumo; el pack lite también en equipos de gama baja mediante WebGPU o WASM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM) como ruta principal documentada; la extensión de Chrome es el canal distribuido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no se publican cifras; la única referencia temporal es la ventana de 5 s empleada en la tarea de evaluación de 96 consultas.

## Comparativa con modelos similares

| Modelo | Naturaleza | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turn-the-page` lite-v2-v34 | Encoder destilado 4L mmBERT + reranker | No disponible | 90,6% Top-10 en tarea interna de 96 consultas | Apache-2.0 | Hugging Face y GitHub |
| `turn-the-page` max-bal96k-v34 | Encoder 22L mmBERT + reranker | No disponible | 86,5% Top-10, 52,1% Top-1 en la misma tarea | Apache-2.0 | Hugging Face y GitHub |
| Alternativas generales de recuperación (por ejemplo, embeddings multilingües ONNX) | Encoder de embeddings | No disponible | No disponible | Variable | Hugging Face |

No se dispone en la información proporcionada de comparaciones directas con modelos equivalentes de búsqueda en el navegador. Los dos packs del propio repositorio son comparables entre sí; cualquier comparación frente a otros modelos debería hacerse con métricas de recuperación propias.

## Limitaciones y advertencias

- La model card no describe sesgos conocidos ni el proceso de construcción del dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios sensibles.
- No hay información sobre la tasa de alucinación ni sobre cómo maneja consultas sin respuesta: la tarea es de recuperación, y el sistema puede devolver fragmentos poco relevantes en lugar de advertir de la ausencia de información.
- La longitud de contexto del encoder no está publicada, lo que impide estimar el tamaño máximo de documento o fragmento por consulta.
- No se documenta la cobertura real de los nueve idiomas anunciados: los idiomas aparecen como etiquetas, pero no se reportan métricas por idioma.
- Las métricas reportadas corresponden a una tarea interna de 96 consultas medida en una ventana de 5 s en Chrome; no constituyen una evaluación externa reproducible con estándares públicos.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar por su cuenta la cadena de licencias de los backbones base de la familia mmBERT si redistribuye derivados.
- El paquete se ejecuta en el navegador con WebGPU o WASM: el rendimiento y la estabilidad dependen de la implementación de WebGPU del navegador y del dispositivo del usuario final.
- No se documentan mecanismos de seguridad adicionales más allá de la verificación SHA256 de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tree-diagram-designer/turn-the-page
- Repositorio de la extensión en GitHub: https://github.com/The-Tree-Diagram-designer/turn-the-page
- Paquetes de la extensión v0.7.0 citados en la model card: `turn-the-page-v0.7.0.zip` (~48,3 MB) y `turn-the-page-max-v0.7.0.zip` (~282 MB)
