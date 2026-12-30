# TheCluster/Sage-A1.5-27B-oQ8e-mtp

## Resumen
Sage-A1.5-27B-oQ8e-mtp es una cuantización mixta de 8 bits del modelo Sage-A1.5-27B de InternScience (Shanghai AI Laboratory), un modelo denso de 27.781 mil millones de parámetros diseñado para tareas científicas que exigen investigación, análisis y verificación en varios pasos. Parte de Qwen3.8-27B y de Sage-A1.5, e incorpora un pipeline image-text-to-text con cabecera de visión y una cabeza MTP (multi-token prediction).

Esta variante concreta la publica TheCluster mediante oQ (oMLX v0.8.9), con un promedio efectivo de 8.639 bits por peso: el 98.143 % de los pesos (27.266B) se almacena en affine 8-bit con grupo de 64 y el 1.857 % (0.516B) permanece en BF16. El componente MTP (0.425B) apunta a decodificación especulativa, mientras que la cabecera de visión (0.461B) habilita la entrada de imágenes.

Su relevancia radica en ofrecer las capacidades agénticas del modelo original —orquestación de subagentes en paralelo, modo de verificación y uso de herramientas— en un formato MLX de 27.941 GiB de pesos, apto para equipos Apple Silicon con memoria unificada, con licencia Apache 2.0 para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabecera de visión y cabeza MTP (multi-token prediction); origen Qwen3.8-27B |
| Parámetros totales | 27.781B (lenguaje 26.896B, visión 0.461B, MTP 0.425B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Affine 8-bit grupo 64 (8.50 bpw efectivos) + BF16 en 0.516B; media efectiva 8.639 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx); repositorio de 30.0 GB / 27.941 GiB |

## Arquitectura y entrenamiento
El modelo es denso, construido sobre Qwen3.8-27B y Sage-A1.5. La distribución de pesos muestra tres bloques: lenguaje (26.896B, 26.617 GiB), visión (0.461B, 0.858 GiB) y una cabeza MTP (0.425B, 0.466 GiB) orientada a predicción de múltiples tokens y, presumiblemente, a decodificación especulativa. La cuantización se ha realizado con oQ de oMLX v0.8.9 en precisión mixta: 27.266B en affine 8-bit con grupo de 64 y 0.516B en BF16.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card del modelo base destaca agentic orchestration (subagentes en paralelo con ventanas de contexto propias), verification mode (revisión de progreso y evidencia dentro del mismo turno) y agentic reasoning con replanificación ante resultados contradictorios.

## Capacidades
- Generación de texto conversacional y razonamiento agéntico multietapa.
- Descomposición de preguntas de investigación en subtareas delegables a subagentes paralelos.
- Modo de verificación: comprobación de evidencias y revisión del plan dentro del mismo turno.
- Uso de herramientas (tool calling) para buscadores, intérpretes de código y APIs.
- Entrada de imágenes junto con texto (pipeline image-text-to-text, 0.461B de parámetros de visión).
- Escritura y análisis de código como parte de flujos científicos y agentes.
- Seguimiento de instrucciones con múltiples restricciones simultáneas de formato y alcance.
- Decodificación especulativa asistida por cabeza MTP (multi-token prediction).
- Capacidades multilingües: no disponible.

## Casos de uso
- Investigación científica asistida: el modelo divide una pregunta en subtareas, las reparte entre subagentes con contexto propio y contrasta hallazgos con las fuentes disponibles antes de redactar la conclusión.
- Revisión de literatura con verificación: se conecta a buscadores y APIs vía tool calling y activa el modo de verificación para comprobar que cada afirmación tenga evidencia trazable.
- Análisis de figuras y tablas de papers: la cabecera de visión permite procesar gráficos e imagen junto a texto en un mismo turno para extraer series numéricas y comparar resultados.
- Automatización de experimentos reproducibles: el modelo orquesta intérpretes de código para ejecutar análisis, detectar discrepancias entre ejecuciones y replanificar cuando los resultados difieren.
- Asistentes de I+D en local para Apple Silicon: al estar en formato MLX, puede ejecutarse en Mac con memoria unificada sin subir datos sensibles a la nube.
- Auditoría de informes técnicos: modo de verificación y seguimiento de instrucciones para revisar restricciones de formato, alcance y coherencia interna de un documento largo.
- Prototipado agéntico con decodificación especulativa: la cabeza MTP acelera la generación en entornos MLX para flujos de tool calling con muchas llamadas cortas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Peso del checkpoint: 27.941 GiB de tensores almacenados (30.001 GB contando metadatos); el repositorio ocupa 30.0 GB.
- Memoria necesaria: al menos ~28 GiB solo para pesos; con caché KV y overhead de ejecución conviene disponer de 32-48 GiB de memoria unificada o VRAM.
- Equipos Apple Silicon: formato MLX; encaja en Mac Studio con 48-64 GiB o superiores. En Mac con 32 GiB el margen es muy estrecho para contexto largo.
- GPUs NVIDIA: el formato MLX no es nativo en CUDA; para A100/H100/RTX 4090 habría que recurrir a otra cuantización (p. ej. GGUF o AWQ/GPTQ del modelo base). En una RTX 4090 de 24 GiB no cabe esta variante de 8 bits completa.
- Despliegue: MLX (librería mlx, oMLX); para otros backends (llama.cpp, vLLM, TGI, Ollama) no se ofrece formato en esta publicación.
- Latencia y throughput: no disponibles; la cabeza MTP está orientada a decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sage-A1.5-27B-oQ8e-mtp (este) | 27.781B (8.639 bpw mixto) | No disponible | Apache 2.0 | MLX safetensors | Cuantización oQ 8-bit con MTP, enfoque agéntico científico |
| InternScience/Sage-A1.5-27B | 27B denso (precisión completa) | No disponible | Apache 2.0 | No disponible | Modelo base sin cuantizar |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | Modelo de referencia sobre el que se construye Sage |
| Sage-A1.5 | No disponible | No disponible | No disponible | No disponible | Generación anterior del linaje Sage |

## Limitaciones y advertencias
- El README no publica datos de benchmarks: no hay evidencia cuantitativa propia del efecto de la cuantización oQ 8-bit sobre el rendimiento.
- Al ser un modelo orientado a investigación agéntica, el riesgo de alucinación en afirmaciones científicas es relevante; se recomienda activar el modo de verificación y usar fuentes externas.
- No se especifica la longitud de contexto soportada ni la lista de idiomas: no asumir cobertura multilingüe.
- Formato exclusivamente MLX: requiere Apple Silicon u otra conversión para usarse en CUDA/ROCm.
- El repo tiene 0 descargas y 0 likes y se creó el 2026-12-30: es una publicación muy reciente sin validación por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene comprobar las condiciones del modelo base y de la cuantización por separado.
- La cuantización de 8 bits puede degradar tareas sensibles a precisión numérica y a seguimiento de instrucciones estrictas; conviene evaluarlo en el dominio concreto antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TheCluster/Sage-A1.5-27B-oQ8e-mtp
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Generación anterior Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
