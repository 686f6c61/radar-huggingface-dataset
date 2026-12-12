# UraionLabs/K2-Horizon-7B-oQ4e

## Resumen

K2-Horizon-7B-oQ4e es una cuantización mixta de precisión del modelo denso K2-Horizon-7B desarrollado por IFM, publicada por Uraion Labs. Se trata de un checkpoint en formato MLX safetensors pensado para inferencia local eficiente en Macs con Apple Silicon, generado mediante el flujo de cuantización oQe de oMLX. El modelo base es un decoder-only denso de clase 7B (8.999.178.240 parámetros reales en safetensors) con una arquitectura de contexto nativo de 524.288 tokens, extendido progresivamente durante el midtraining desde 8K hasta 512K.

La relevancia de esta variante radica en su enfoque de cuantización sensible a la sensibilidad: en lugar de aplicar 4 bits uniformes a todos los tensores, el flujo oQe retiene mayor precisión en los componentes identificados como más sensibles a la cuantización, buscando un equilibrio entre calidad, huella de memoria, almacenamiento y throughput en despliegues locales. El repositorio ocupa 5,3 GB y está orientado al runtime oMLX y a otros runtimes compatibles con MLX.

El modelo hereda del upstream IFM las capacidades de razonamiento, uso de herramientas, formato de tool calling, plantilla de chat y comportamiento agéntico, evaluado en benchmarks como SWE-bench Verified, Terminal-Bench 2.1, tau3-Banking, BrowseComp, SciCode, LCR, HLE y HMMT. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense decoder-only transformer (arquitectura K2-Horizon) |
| Parametros totales | 8.999.178.240 (~9B, clase 7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (arquitectura nativa; extensión 8K → 32K → 128K → 512K) |
| Tipos de cuantizacion | oQ4e (mixed-precision, base 4-bit, con overrides por capa sensibles a cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |
| Precision base de pesos | 4-bit (mixta) |
| Estrategia de cuantizacion | Sensibilidad-aware mixed precision (workflow oQe de oMLX) |
| Runtime objetivo | Apple Silicon macOS; oMLX y runtimes compatibles MLX |
| Tamano del repositorio | 5,3 GB |
| Modelo base | IFM/K2-Horizon-7B |
| Cuantizado por | Uraion Labs |
| Descargas / likes | 110 / 1 |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo denso decoder-only K2-Horizon-7B de IFM, miembro medio de la familia K2-Horizon. La arquitectura subyacente, el tokenizer, la plantilla de chat, el comportamiento de razonamiento y el formato de uso de herramientas provienen íntegramente del modelo upstream; Uraion Labs no aporta cambios arquitectónicos, sino únicamente el proceso de cuantización. El contexto nativo de 524.288 tokens se alcanzó mediante una extensión progresiva durante el midtraining en cuatro etapas (8K, 32K, 128K y 512K).

La innovación técnica de esta variante es el flujo oQe de cuantización mixta: en lugar de cuantizar uniformemente todos los componentes elegibles al mismo nivel, el workflow puede retener precisión adicional en tensores más sensibles. La model card no detalla el número exacto de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se especifican los overrides por capa, los bits efectivos por peso, el tamaño de grupo, las estadísticas de calibración ni la precisión de la cabeza de salida, que deben consultarse en el informe de cuantización de oMLX. No se dispone de información sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Razonamiento matemático, incluyendo evaluación en HMMT según el upstream.
- Razonamiento científico y codificación científica (SciCode).
- Ingeniería de software y uso de terminal (SWE-bench Verified, Terminal-Bench 2.1).
- Razonamiento de contexto largo (LCR) gracias a la ventana nativa de 524.288 tokens.
- Tool calling y function calling con el formato de herramientas de K2-Horizon.
- Flujos agénticos multi-paso, incluyendo búsqueda web (BrowseComp) y tareas bancarias con herramientas (tau3-Banking).
- Control de esfuerzo de razonamiento a nivel de petición mediante la plantilla de chat (etiquetas think gestionadas por el template).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistencia de ingeniería de software en local: el modelo puede resolver tareas de reparación y modificación de código en un Mac con Apple Silicon, aprovechando su entrenamiento en SWE-bench Verified y su soporte de tool calling para invocar comandos y editar ficheros.
- Automatización de terminal y operaciones: con Terminal-Bench 2.1 en su evaluación upstream, encaja en flujos donde un agente ejecuta comandos, interpreta salidas y corrige errores de forma iterativa.
- Análisis de repositorios y documentación extensa: la ventana nativa de 524.288 tokens permite procesar árboles de código, logs o documentación completa en una sola pasada, siempre que la memoria unificada del equipo lo permita.
- Agentes de búsqueda y síntesis: su evaluación en BrowseComp lo hace adecuado para pipelines que consultan fuentes web, extraen información y componen respuestas con citas.
- Razonamiento científico y cálculo asistido: útil para tareas de SciCode y HMMT, como generación de scripts de simulación o resolución guiada de problemas matemáticos.
- Prototipado de asistentes conversacionales con herramientas: la plantilla de chat y el formato de tool calling permiten integrarlo en aplicaciones de atención al cliente o asistentes internos que necesitan consultar APIs, con la salvedad del soporte exclusivo de inglés.
- Inferencia on-device y edge AI: al ser un checkpoint MLX de 5,3 GB, es apto para despliegues locales sin conexión en portátiles y equipos de escritorio Apple, reduciendo costes de API y exposición de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo upstream fue evaluado en SWE-bench Verified, Terminal-Bench 2.1, tau3-Banking, BrowseComp, SciCode, LCR, HLE y HMMT, pero no incluye cifras concretas para este checkpoint cuantizado ni para el modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,3 GB en disco; la inferencia requiere además memoria para el KV-cache, cuyo tamaño crece con la longitud de contexto y la configuración del runtime.
- Plataforma: exclusivamente Apple Silicon macOS (M1, M2, M3, M4 y sucesores), dado el formato MLX safetensors.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por este checkpoint; requerirían conversión a otro formato.
- Cabe en equipos consumer Apple: sí, con 5,3 GB de pesos más overhead del runtime y del KV-cache; contextos de 512K completos exigen equipos con memoria unificada muy alta.
- Opciones de despliegue: oMLX (runtime previsto) y otros runtimes compatibles con MLX; no está pensado para vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip, de la longitud de contexto y de la implementación del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-oQ4e | ~9B densos | 524.288 | MLX safetensors, oMLX | Apache-2.0 | Cuantización mixta 4-bit para Apple Silicon |
| IFM/K2-Horizon-7B | ~9B densos | 524.288 | Pesos originales (no especificado) | No disponible en esta ficha | Modelo base sin cuantizar |
| Variantes de mayor precisión del mismo modelo | ~9B densos | 524.288 | MLX safetensors | Apache-2.0 | Mayor huella de memoria y almacenamiento que oQ4e |

No se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada; los datos de rendimiento comparativo entre estas variantes no están publicados.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan medidas específicas de mitigación en esta variante.
- Sesgos: no se detallan sesgos conocidos en la model card; deben evaluarse empíricamente antes de producción.
- Cuantización: la pérdida de calidad respecto al modelo base no está cuantificada; la model card recomienda medir el trade-off sobre el artefacto final en lugar de inferirlo del ancho de bits nominal.
- Contexto práctico: aunque la arquitectura soporta 524.288 tokens, el contexto usable depende de la memoria unificada, la configuración del KV-cache y el runtime.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base IFM/K2-Horizon-7B y de las dependencias del runtime oMLX.
- Portabilidad: el formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o en servidores x86 sin conversión.
- Madurez: el repositorio tiene 110 descargas y 1 like, lo que sugiere validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/UraionLabs/K2-Horizon-7B-oQ4e
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Runtime oMLX: https://github.com/jundot/omlx
- Web de Uraion Labs: https://www.uraionlabs.com
