# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi

## Resumen
NemoChonk-Flash-422B-A24B-Preview-Sushi es un paquete de pesos cuantizados del modelo Mistral 5 Flash Preview (familia NemoChonk), publicado por Xylolabs el 18 de diciembre de 2026. Se trata de una cuantización en formato Sushi orientada a Apple Silicon que reduce los pesos originales a 192,95 GB, con el objetivo de ejecutar un modelo de mezcla de expertos (MoE) de 422.100 millones de parámetros totales y 24.100 millones activos en un Mac de 256 GB de memoria unificada con sushi v1.11+ sobre macOS 26.2 o posterior.

El modelo base, desarrollado por Mistral con preentrenamiento conjunto con NVIDIA a través de Nemotron Coalition, combina una ventana de contexto de 1 millón de tokens, entrada multimodal de texto e imagen y tres niveles de esfuerzo de razonamiento (low, high y max). Está especialmente orientado a cargas agénticas y de programación, con soporte para uso multietapa de herramientas y tareas de largo horizonte.

La relevancia de este paquete concreto radica en que permite desplegar en local (y con un solo equipo Apple Silicon de gama alta) un modelo de escala frontera que en su forma nativa requiere 8xH100, 4xH200, 2xB200 o 2xB300. Xylolabs reporta una divergencia KL media de 0,0039 frente a MXFP4 y BF16, un 26,3% inferior a la del paquete de referencia de beamster del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer; detalles de capas y atención no disponibles |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Paquete Sushi (192,95 GB); variantes disponibles del mismo autor: GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi-STQ-2.0bpw; el modelo base usa MXFP4 y BF16 |
| Idiomas soportados | No disponible en la ficha; la evaluación de precisión menciona texto de inglés y coreano |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribución en NOTICE) |
| Formato de pesos | Sushi (paquete de pesos para el motor sushi); otras variantes del mismo modelo en GGUF, safetensors MLX y NVFP4 |
| Tokenizador | n4-v6, vocabulario de aproximadamente 262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto (pipeline image-text-to-text) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Tamano del repositorio | 193,0 GB |
| Descargas / likes | 53 descargas, 0 likes (a 26 de diciembre de 2026) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 422,1B de parámetros totales y 24,1B activos, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño. Emplea el tokenizador n4-v6 (~262k tokens), incluye codificación de imagen como entrada y soporta tres niveles configurables de esfuerzo de razonamiento por petición. Fue preentrenado conjuntamente por Mistral y NVIDIA en el marco de Nemotron Coalition.

Esta ficha corresponde a una cuantización realizada por Xylolabs con su herramienta tensix-bfp-gptq y el motor sushi, que reparte los pesos en un paquete de 192,95 GB optimizado para Apple Silicon. Xylolabs publica métricas de fidelidad frente al modelo upstream en MXFP4 y BF16 sobre WikiText-2, chat de Mistral v15 y texto de retención en inglés y coreano; no se han detallado en la información disponible la composición del dataset de preentrenamiento, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento con tres niveles de esfuerzo (low, high, max) seleccionables por petición.
- Tareas agénticas y de largo horizonte, según la descripción del modelo base, con especial énfasis en flujos de varios pasos.
- Programación y asistencia a copilotos de código, con soporte de uso multietapa de herramientas (tool use).
- Entrada multimodal: acepta texto e imágenes y devuelve texto.
- Ventana de contexto de 1 millón de tokens para documentos extensos y sesiones agénticas prolongadas.
- Ejecución local en Apple Silicon de 256 GB mediante sushi v1.11+ en macOS 26.2 o posterior.
- Salidas con estructura controlable mediante mensajes de sistema, ejemplos few-shot y muestreo recomendado (temperature=1.0, top_p=1.0, min_p=0.005).

## Casos de uso
- Copiloto de programación local en estaciones Apple Silicon: el paquete de 192,95 GB cabe en un Mac de 256 GB, permitiendo asistencia de código sin enviar el repositorio a la nube y con la ventana de 1M tokens para revisar monorepos completos.
- Agentes de automatización de varias etapas en entornos con requisitos de soberanía del dato: el soporte de uso multietapa de herramientas y el esfuerzo de razonamiento configurable permiten orquestar tareas largas dentro de la red local.
- Análisis de documentación extensa: informes técnicos, contratos o expedientes de cientos de miles de tokens que caben en la ventana de 1M tokens y pueden resumirse o consultarse en una sola pasada.
- Procesamiento de documentos escaneados o capturas con contexto textual: la entrada de imagen y texto permite extraer y razonar sobre el contenido de diagramas o formularios junto a su documentación asociada.
- Evaluación y experimentación en investigación sobre cuantización: el paquete sirve como referencia reproducible para comparar fidelidad KL y coincidencia top-1 frente a otras cuantizaciones (GGUF, NVFP4, MLX-2/3/4bit) del mismo modelo base.
- Despliegue en entornos de desarrollo sin aceleradores NVIDIA: al estar optimizado para sushi y Apple Silicon, evita la necesidad de 8xH100 o 2xB200 que exige el modelo base en su formato nativo.
- Chat multimodal de asistencia técnica interna: con esfuerzo low para respuestas rápidas y max para diagnósticos complejos, el mismo modelo cubre distintos niveles de latencia y precisión.

## Benchmarks y rendimiento
Xylolabs no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; solo métricas de fidelidad de la cuantización frente al modelo upstream en MXFP4 y BF16. Se reproducen tal cual:

| Paquete | Pesos | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Sushi | 192,95 GB | 0,0044 | 0,0021 | 0,0051 | 0,0039 | 97,8% |
| beamster Sushi | 192,97 GB | 0,0058 | 0,0030 | 0,0070 | 0,0053 | 97,4% |

Según la model card, una KL menor indica mayor proximidad al modelo upstream, y Top-1 mide la frecuencia con la que ambos modelos eligen el mismo siguiente token. La referencia de medición para otras publicaciones figura en el archivo BENCHMARKS.md del repositorio.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware
- Memoria: el paquete ocupa 192,95 GB en disco y en memoria; la model card indica usar un Mac con Apple Silicon de 256 GB de memoria unificada.
- Equipo y sistema: Apple Silicon con macOS 26.2 o posterior y sushi v1.11+.
- Modelo base en formato nativo: 8xH100, 4xH200, 2xB200 o 2xB300, según la especificación de Mistral 5 Flash Preview.
- GPU de consumo: no disponible para esta variante Sushi, que está pensada para Apple Silicon; no se declara compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: `sushi serve --model <ruta>` tras descargar con `hf download`; alternativas publicadas por el mismo autor en GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi-STQ-2.0bpw.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Fidelidad / rendimiento | Formato | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi (Xylolabs) | 422,1B / 24,1B | 1M tokens | Mean KL 0,0039; Top-1 97,8% | Sushi, 192,95 GB | Mistral 5 Ecosystem Open-Weight License |
| NemoChonk-Flash-422B-A24B-Preview Sushi (beamster) | 422,1B / 24,1B | 1M tokens | Mean KL 0,0053; Top-1 97,4% | Sushi, 192,97 GB | Según modelo base, no disponible |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M tokens | Referencia upstream (MXFP4 / BF16) | Pesos nativos; requiere 8xH100 o 2xB200 | Mistral 5 Ecosystem Open-Weight License |

Otras variantes del mismo modelo de Xylolabs (GGUF, NVFP4, MLX-4/3/2bit, Strata, Sushi-STQ-2.0bpw) no incluyen métricas de fidelidad en la información disponible, por lo que no se comparan numéricamente.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible.
- Alucinación: no hay evaluación publicada de alucinación en el material proporcionado; la model card de Mistral desaconseja el uso en diagnóstico médico, asesoramiento legal u otras decisiones de alto impacto sin revisión humana.
- Idiomas: la lista de idiomas soportados no está disponible; la evaluación de fidelidad solo menciona inglés y coreano, por lo que el rendimiento en castellano no está verificado.
- Cuantización: la variante Sushi introduce una pérdida no nula frente al modelo upstream (Mean KL 0,0039, Top-1 97,8%); la model card no publica métricas de tareas tras cuantizar.
- Licencia: Mistral 5 Ecosystem Open-Weight License con cláusulas propias y atribución obligatoria en NOTICE; hay que revisar el archivo LICENSE.md antes de cualquier uso comercial, cuyas restricciones concretas no se detallan en la información disponible.
- Hardware: requiere un Mac Apple Silicon de 256 GB y macOS 26.2 o posterior; no hay indicación de soporte en plataformas con GPU NVIDIA o AMD para este paquete concreto.
- Madurez: el modelo base es una versión Preview y el repositorio tiene 53 descargas y 0 likes a 26 de diciembre de 2026, con lo que conviene tratarlo como material de evaluación.
- Estado de la documentación: la model card contiene texto de la variante "Mistral 5 Flash Preview" incrustado literalmente; pueden existir diferencias entre nombres comerciales (NemoChonk, Mistral 5 Flash) y conviene verificarlos antes de citarlos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-sushi/
- Motor sushi: https://github.com/beamivalice/sushi
- Herramienta tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Variante Sushi-STQ-2.0bpw: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Métricas de fidelidad: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/blob/main/BENCHMARKS.md
- Gráfico de precisión por tamaño de pesos: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/resolve/main/accuracy-by-size.png
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
