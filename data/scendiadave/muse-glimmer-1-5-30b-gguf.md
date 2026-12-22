# SCENDIADAVE/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es una conversión a formato GGUF, realizada por el usuario SCENDIADAVE con la herramienta Unsloth, del modelo multimodal Muse Glimmer 1.5-30B desarrollado por Meta Superintelligence Labs. Se trata de un transformer causal denso de aproximadamente 29,6B de parámetros (27.854.794.240 pesos según los metadatos del Hub) con un codificador de percepción visual ViT-G/14 de unos 1,8B de parámetros, orientado a entrada de texto, imagen y vídeo con salida de texto.

El modelo destaca por su ventana de contexto de 1.048.576 tokens, su enfoque en programación agéntica y llamada a herramientas, y un modo de razonamiento controlable con cuatro niveles (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto). La versión 1.5 añade entrada de vídeo respecto a la 1.0 y mejora sustancialmente el rendimiento en tareas de agente de terminal.

Esta ficha describe la distribución GGUF comunitaria del modelo; los pesos originales en precisión completa se publican en el repositorio base `meta-models/Muse-Glimmer-1.5-30B`. El repositorio GGUF ocupa 327,5 GB e incluye múltiples cuantizaciones dinámicas de Unsloth (UD-Q4_K_XL, NVFP4, entre otras) pensadas para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B); 27.854.794.240 pesos según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinámico de Unsloth (UD-Q4_K_XL, NVFP4, 2-bit, 3-bit, 4-bit, 6-bit, 8-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio base en safetensors) |

Datos adicionales de arquitectura: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con compuerta, 32 cabezas Q y 2 KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con θ = 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), máximo de 4.096 tokens visuales por imagen y corte de conocimiento el 28 de febrero de 2026.

## Arquitectura y entrenamiento

Muse Glimmer 1.5-30B es un transformer causal denso con un codificador de percepción visual ViT-G/14 de 50 capas, anchura 1536 y tamaño de parche 14. La atención alterna capas locales (ventana deslizante de 2048) con capas globales en un patrón de tres locales por cada global, lo que reduce el coste computacional en contextos muy largos. El codificador de posición RoPE se aplica únicamente en las capas locales, con una base θ de 500.000. La atención usa GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave/valor) y compuertas de atención.

Los datos de entrenamiento, según la model card, provienen de fuentes públicas y de terceros multimodales, junto con información de productos y servicios de Meta, curados y enriquecidos por Meta y sus proveedores. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La model card menciona que los GGUF `UD-Q4_K_XL` y `NVFP4` son conversiones casi sin pérdida de los modelos QAT INT4 y NVFP4 de Meta, lo que indica que el modelo base se entrenó con cuantización consciente (QAT) para esos formatos.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de texto, imagen y vídeo (salida solo de texto).
- Programación agéntica: trabajo sobre bases de código, escritura de parches y ejecución de pruebas; en Terminal-Bench 4.1 Meta reporta 34,9 frente a 0,5 de la versión 1.0.
- Llamada a herramientas (tool calling / function calling) con planificación de tareas, llamadas secuenciales y uso de resultados para decidir el siguiente paso.
- Razonamiento multi-paso con trazas de razonamiento más cortas y menos pasos en tareas complejas según Meta.
- Modo de razonamiento controlable en cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto).
- Contexto largo de más de 1M de tokens para mantener archivos fuente, registros de pruebas y resultados de herramientas en la misma conversación.
- Comprensión de vídeo: por ejemplo, analizar una grabación de pantalla de un error junto al código para escribir una prueba que lo reproduzca.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación agéntica sobre repositorios: el modelo puede explorar una base de código, localizar el origen de un fallo, escribir un parche y ejecutar la batería de pruebas gracias a su contexto de 1M+ tokens y a la llamada a herramientas; el salto en Terminal-Bench 4.1 (0,5 a 34,9) lo hace apto para tareas de terminal de varios pasos.
- Depuración asistida por vídeo: grabar la reproducción de un error en pantalla, pasarla como entrada de vídeo junto con el código relevante y pedir al modelo una prueba de regresión; el codificador ViT-G/14 admite hasta 4.096 tokens visuales por imagen y entrada de vídeo.
- Integración en pipelines de CI/CD: usar el modo `low` o `medium` para revisiones de código y generación de parches con trazas de razonamiento cortas, reduciendo latencia y coste frente a `xhigh`.
- Asistentes de desarrollo local con privacidad: las cuantizaciones de 2 a 4 bits caben en 12-17 GB de RAM+VRAM, lo que permite ejecutar el modelo en un portátil o en una RTX 5090 a 200-300 tokens/s con `UD-Q4_K_XL` según Unsloth, sin enviar código a la nube.
- Automatización de tareas de terminal y agentes de sistema: planificación de tareas, ejecución secuencial de comandos y uso de sus resultados, con contexto suficiente para conservar registros largos de ejecución.
- Análisis de documentación técnica con contexto extenso: cargar manuales, registros de pruebas y ficheros fuente en una única conversación de 1M+ tokens para responder preguntas que cruzan múltiples documentos.
- Atención al cliente multimodal: el modelo puede recibir capturas o vídeos del problema del usuario junto con texto y responder en conversaciones multi-turno, aunque la información disponible no detalla su cobertura idiomática.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5-30B | Muse Glimmer 1.0-30B |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

El único dato de benchmark proporcionado es el de Terminal-Bench 4.1, reportado por Meta en la model card. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks.

## Requisitos de hardware

- VRAM/RAM estimada (Unsloth Dynamic GGUF, chats cortos): 2-bit 12-14 GB; 3-bit 14-15 GB; 4-bit 17 GB; 6-bit 20-22 GB; 8-bit 34 GB. Se suman RAM y VRAM disponibles, o se usa memoria unificada en Mac.
- GPU recomendadas: no se detallan modelos concretos salvo la RTX 5090, donde Unsloth reporta 200-300 tokens/s con `UD-Q4_K_XL` mediante Unsloth Desktop.
- Cabe en GPU de consumo: sí, en cuantizaciones de 2 a 4 bits dentro de 12-17 GB de memoria combinada; las de 6 y 8 bits requieren 20-34 GB.
- Opciones de despliegue: llama.cpp, Unsloth Desktop, y compatibilidad con endpoints (tag `endpoints_compatible`); el repositorio base usa transformers.
- Latencia y throughput: 200-300 tokens/s en RTX 5090 con `UD-Q4_K_XL` según Unsloth; el resto de configuraciones no está disponible.
- Advertencia de memoria: dejar margen extra para la caché KV y el proyector visual al usar imagen o vídeo; si los pesos exceden la memoria disponible, el desalojo a disco ralentiza la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5-30B (esta ficha, GGUF comunitario) | ~29,6B denso + ~1,8B visión | 1.048.576 | Apache 2.0 | GGUF en Hugging Face (SCENDIADAVE) y base en meta-models |
| Muse Glimmer 1.0-30B | ~30B denso | No disponible | Apache 2.0 (según la model card de 1.5) | Repositorio base de Meta |
| Otros modelos comparables de ~30B multimodales | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con Muse Glimmer 1.0: mismo tamaño, sin entrada de vídeo y con 0,5 en Terminal-Bench 4.1 frente a 34,9 de la 1.5. No hay datos suficientes para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; los datos de entrenamiento incluyen información de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Riesgo de alucinación: no se documenta una evaluación específica; como en todo modelo generativo, conviene verificar salidas en tareas críticas.
- Limitaciones de contexto o idioma: la cobertura de idiomas no está disponible; el contexto de 1M+ tokens no garantiza rendimiento uniforme en toda la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio GGUF es una conversión comunitaria (SCENDIADAVE) y no una publicación oficial de Meta; conviene verificar la procedencia de los pesos.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: es una conversión reciente y poco validada por la comunidad.
- Las estimaciones de memoria están basadas en Muse Glimmer 1.0 para chats cortos; comprobar el tamaño real de cada fichero GGUF antes de descargar.
- El uso de imagen o vídeo requiere memoria adicional para el proyector visual y la caché KV.
- El corte de conocimiento es el 28 de febrero de 2026; la información posterior no está cubierta.
- No se especifican datos de entrenamiento (tokens, composición detallada) ni fases de alineación (RLHF/DPO), lo que dificulta evaluar su comportamiento en dominios sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SCENDIADAVE/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuración del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- GGUF dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Análisis QAT INT4: https://unsloth.ai/docs/models/muse-glimmer#int4-qat-analysis
- Requisitos de hardware (basados en 1.0): https://unsloth.ai/docs/models/muse-glimmer#hardware-requirements
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- Artículo del codificador de percepción: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ficheros GGUF de Unsloth (referencia de tamaños): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
