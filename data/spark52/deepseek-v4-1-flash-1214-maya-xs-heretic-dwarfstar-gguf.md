# spark52/DeepSeek-V4.1-Flash-1214-Maya-XS-Heretic-DwarfStar-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Maya-XS-Heretic-DwarfStar-GGUF es una conversión no oficial de DeepSeek V4.1 Flash 1214 a formato GGUF, publicada por el usuario spark52 en Hugging Face. El paquete combina cuatro capas de transformación: la arquitectura original de DeepSeek-AI, pesos modificados por Yeta Labs (variante "abliterated" v2), la cuantización Maya-XS de Project Maya y un drafter DSpark XS2 nativo para decodificación especulativa, además de un módulo de visión separado.

El objetivo declarado es la inferencia residente en Apple Silicon con 128 GiB de memoria unificada, con un peso residente total de aproximadamente 112,96 GiB repartido en tres ficheros GGUF (modelo principal, drafter y visión). La arquitectura subyacente es de mezcla de expertos (MoE) con capacidad de imagen-texto-a-texto, y el runtime de destino es DS4 / DwarfStar con backend Metal.

Su relevancia es acotada pero específica: demuestra una ruta de cuantización extrema (IQ1_S en expertos enrutados) combinada con decodificación especulativa nativa para ejecutar un modelo MoE de gran tamaño en hardware de consumo de gama alta (M4 Max de 128 GiB), algo que no es posible con las cuantizaciones estándar de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; pipeline image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; el drafter DSpark usa 3 expertos activos de 128 por etapa) |
| Longitud de contexto | 307.200 tokens configurados en la prueba del autor (capacidad configurada, no benchmarkeada) |
| Tipos de cuantizacion | IQ1_S (expertos enrutados del modelo principal), IQ2_XXS (expertos del drafter), Q8_0 (pesos densos del drafter), F32 (tensores auxiliares) |
| Idiomas soportados | no disponible |
| Licencia | MIT (sujeta a avisos de copyright upstream) |
| Formato de pesos | GGUF (tres ficheros: principal, DSpark XS2 nativo y visión) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek V4.1 Flash 1214, de arquitectura MoE con soporte multimodal (imagen-texto-a-texto). Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original; esa información no está disponible en la documentación proporcionada.

La conversión aplica varias transformaciones sobre los pesos originales. La fuente "Heretic" proviene de Yeta Labs Abliterated v2 (revisión 4e1a8119), una variante ablacionada que modifica 48 tensores. Sobre esa base se aplica la cuantización Project Maya XS, con 12 tensores convertidos de IQ2 a IQ1, 23 tensores de calibración y una matriz de importancia de Unsloth para guiar la cuantización. El drafter DSpark XS2 se convierte a GGUF nativo DS4 con 3 etapas de borrador, tamaño de bloque 5, rango de Markov 256, 128 expertos enrutados por etapa y 3 activos por etapa, preservando los payloads cuantizados originales sin recuantizar.

El módulo de visión es un GGUF nativo independiente de aproximadamente 926 MiB (0,90 GiB residentes) para inferencia multimodal a través de un runtime DS4 compatible.

## Capacidades

- Generación de texto y razonamiento en el modelo principal MoE.
- Procesamiento multimodal imagen-texto-a-texto mediante el GGUF de visión separado.
- Decodificación especulativa nativa con el drafter DSpark XS2 (3 etapas, bloque 5, rango de Markov 256), pensada para acelerar la generación.
- Capacidad de contexto largo: 307.200 tokens configurados en el entorno de prueba del autor.
- Inferencia en Apple Silicon con backend Metal.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo Apple Silicon: el paquete está diseñado para ejecutarse residente en un M4 Max de 128 GiB con Metal, con un presupuesto de memoria Metal de 119 GiB y una estimación de admisión total de 118,275 GiB. Adecuado para desarrolladores que quieren ejecutar un MoE grande sin GPU dedicada.
- Análisis de documentos largos con contexto extendido: la capacidad configurada de 307.200 tokens permite procesar libros, expedientes o bases de código extensas en una sola pasada, aunque el autor advierte de que no se ha benchmarkeado cada carga a esa longitud.
- Asistentes multimodales con imágenes: el GGUF de visión de 0,90 GiB residentes habilita tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados y preguntas sobre contenido visual.
- Aceleración de generación con decodificación especulativa: el drafter DSpark XS2 (4,09 GiB residentes) está pensado para reducir la latencia por token en cargas de generación, aunque el autor no reclama ninguna cifra de speedup medida.
- Experimentación en investigación sobre cuantización extrema: la combinación IQ1_S en expertos enrutados, calibración con matriz de importancia de Unsloth y 48 tensores modificados sirve como caso de estudio de cuantización agresiva en MoE.
- Evaluación de modelos ablacionados ("abliterated"): útil para investigadores que estudian el efecto de la ablación de rechazos sobre el comportamiento del modelo, comparando esta variante con el modelo base de DeepSeek-AI.
- Prototipado de pipelines multimodal en local sin servicios en la nube: la licencia MIT y el formato GGUF facilitan pruebas internas de integración con runtimes DS4/DwarfStar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ninguna medición controlada de speedup con decodificación especulativa, y que el rendimiento real depende de la longitud de contexto, la carga de trabajo, la tasa de aceptación del drafter, la versión del runtime y el hardware.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 112,96 GiB de pesos residentes totales (107,97 GiB del modelo principal, 4,09 GiB del drafter DSpark XS2 y 0,90 GiB del módulo de visión). El tamaño lógico del GGUF principal es de aproximadamente 300 GiB en disco.
- Hardware probado: Apple M4 Max con 128 GiB de memoria unificada y backend Metal.
- Configuración de prueba: capacidad de contexto de 307.200 tokens, capacidad de prefill de 1.024 filas, presupuesto de memoria Metal de 119 GiB, estimación de admisión total de 118,275 GiB, DSpark y visión activados, streaming de expertos por SSD desactivado.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete está orientado a Apple Silicon y no se documenta compatibilidad con CUDA.
- Cabe en GPU de consumo: no en RTX 4090 (24 GiB) ni en tarjetas de memoria similar; requiere un sistema con al menos 128 GiB de memoria unificada.
- Opciones de despliegue: runtime DS4 / DwarfStar con backend Metal, con modificaciones locales del autor en el comportamiento de ajuste de contexto V4.1, el presupuesto de admisión de memoria y los diagnósticos de memoria. La compatibilidad con llama.cpp, Ollama y LM Studio no está establecida.
- Latencia y throughput: no disponibles; no se han publicado cifras.
- Advertencia de memoria: la configuración probada está cerca del límite físico de memoria de un sistema de 128 GiB; se recomienda monitorizar la presión de memoria y el uso de swap y considerar capacidades de contexto menores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Maya-XS-Heretic-DwarfStar-GGUF | no disponible | 307.200 configurados | no disponible | MIT | GGUF, runtime DS4/DwarfStar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face, pesos oficiales |
| yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2 | no disponible | no disponible | no disponible | no disponible | Hugging Face, variante ablacionada |
| peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF, cuantización Maya |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparados en la información proporcionada, por lo que la comparación se limita a origen, licencia y formato de distribución.

## Limitaciones y advertencias

- Es una conversión no oficial: no es un lanzamiento de DeepSeek, Yeta Labs, Project Maya ni DS4, y no cuenta con validación de los autores originales.
- La compatibilidad con llama.cpp, Ollama y LM Studio no está establecida; solo se ha probado en un build de DS4 / DwarfStar con modificaciones locales del autor.
- Un runtime sin modificar puede rechazar la configuración por su presupuesto de memoria por defecto.
- La configuración probada está cerca del límite físico de 128 GiB; riesgo de swap y degradación de rendimiento si se aumenta el contexto o se activan cargas adicionales.
- Los pesos están ablacionados ("abliterated"), lo que puede alterar el comportamiento de rechazo del modelo y aumentar la probabilidad de respuestas inapropiadas o no alineadas.
- La cuantización IQ1_S en expertos enrutados es extremadamente agresiva y puede degradar la calidad frente a cuantizaciones de mayor precisión; no se han publicado evaluaciones de calidad.
- La capacidad de contexto de 307.200 tokens es una configuración declarada, no un rendimiento benchmarkeado.
- La licencia MIT se aplica sujeta a los avisos de copyright upstream; conviene revisar `LICENSE` y `licenses/` antes de uso comercial.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación medidos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spark52/DeepSeek-V4.1-Flash-1214-Maya-XS-Heretic-DwarfStar-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante ablacionada: https://huggingface.co/yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2
- Cuantización Maya: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF
