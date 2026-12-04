# netprojects/Inkling-2-Mini-MLX-4bit

## Resumen

Inkling 2 Mini es un modelo de mezcla de expertos (MoE) desarrollado por Thinking Machines, con 26.400 millones de parámetros totales y aproximadamente 3.400 millones activos por token. Su arquitectura es singular: un transformer de 24 capas en el que las doce capas centrales se ejecutan tres veces, lo que da 48 pasadas de capa por token (arquitectura "looped"). Acepta entrada de texto e imagen y declara una ventana de contexto de hasta 1 millón de tokens.

Esta ficha describe la versión cuantizada a 4 bits publicada por netprojects para Apple Silicon bajo la librería MLX, denominada "LayerFit 4-bit". No es el modelo original, sino una conversión de pesos que emplea una receta de cuantización mixta por capas (LayerFit v0.7): los expertos enrutados de las capas 0-19 se conservan en su formato NVFP4 original sin recuantizar, los de las capas 20-23 pasan a 5 o 6 bits afines, y atención, embeddings y capa de salida quedan en 8 bits. El resultado ocupa 16,5 GB más 0,64 GB del borrador de decodificación especulativa DSpark.

La relevancia de esta build es práctica: permite ejecutar un modelo multimodal de 26.400 millones de parámetros con contexto largo en Macs de 32 y 48 GB de memoria unificada, con una fidelidad respecto al modelo original mucho mayor que una cuantización uniforme de 4 bits (KL media de 0,0023 frente a 0,0291). Funciona con mlx-vlm estándar y con LM Studio, sin runtime personalizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas intermedias repetidas (looped MoE), encoder de visión incluido |
| Parámetros totales | 26.388.641.280 (26,4 B) |
| Parámetros activos | Aproximadamente 3,4 B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens (según model card) |
| Tipos de cuantización | Mixta por capas: NVFP4 nativo (expertos capas 0-19), 5/6 bits afín grupo 64 (expertos capas 20-23), 8 bits afín grupo 64 (atención, embeddings, salida), 4 bits afín grupo 64 (encoder de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas, de las cuales las doce centrales se ejecutan tres veces, sumando 48 pasadas de capa por token. Dispone de atención con encoder de visión para entrada image-text-to-text y de un cabezal de decodificación especulativa DSpark (multi-token prediction) empaquetado como `mtp.safetensors`, que acelera la generación al proponer varios tokens candidatos verificados por el modelo principal. Los detalles sobre volumen de tokens de entrenamiento, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada.

La aportación técnica de esta build es la receta LayerFit: en lugar de cuantizar todas las capas por igual, se mide el impacto de cada elección de formato y bits sobre la salida del modelo y se asigna presupuesto de precisión donde más importa. Los expertos NVFP4 de las capas 0-19 se mantienen byte a byte en el formato nativo nvfp4 de MLX, por lo que no añaden error de cuantización. La receta completa por capa está en `quant-recipe.json`. Frente a una cuantización uniforme de 4 bits del mismo tamaño (16,5 GB), la KL media baja de 0,0291 a 0,0023 y la coincidencia de siguiente token con la implementación de referencia en Transformers sube del 95,9 % al 98,6 %.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M de tokens.
- Comprensión de imágenes (pipeline image-text-to-text) mediante encoder de visión integrado.
- Razonamiento y matemáticas: la model card reporta 48/50 en GSM8K para esta build.
- Tool calling / function calling en formato OpenAI a través del runtime `inkling2-mlx`.
- Decodificación especulativa con borrador DSpark incluido, orientada a reducir latencia en Apple Silicon.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con mlx-vlm estándar y con LM Studio.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 26,4 B con contexto largo directamente en un Mac de 32 o 48 GB, sin conexión a servicios externos, usando mlx-vlm o LM Studio.
- Análisis de documentos extensos: con hasta 1M de tokens de contexto, se pueden procesar informes, contratos o bases de código completas en una sola pasada sin trocear el texto.
- Procesamiento de capturas y documentos escaneados: el encoder de visión de 4 bits permite extraer información de imágenes y combinarla con razonamiento textual en el mismo prompt.
- Agentes con herramientas: el soporte de tool calling en formato OpenAI vía `inkling2-mlx` permite construir agentes que consulten APIs, ejecuten búsquedas o encadenen pasos multi-etapa.
- Prototipado e investigación en local: validar flujos con un MoE de 26,4 B y decodificación especulativa en hardware de consumo antes de desplegar en servidores.
- Generación asistida con baja latencia: el borrador DSpark incluido reduce el coste por token en generación larga, útil para chat interactivo y autocompletado en el escritorio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de fidelidad frente a la implementación de referencia de Thinking Machines en Transformers y una prueba de GSM8K con 50 preguntas.

| Build | Tamaño | Mismo siguiente token que el código original | KL vs código original | GSM8K (50 preguntas) | Memoria pico con prompt de 8K |
|---|---|---|---|---|---|
| 4/8-bit (menor error) | 19,5 GB + 0,64 GB | 98,4 % | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3-bit | 14,1 GB + 0,64 GB | 95,9 % | 0,0157 | 48/50 | 21,4 GB |
| LayerFit 2.5-bit | 10,8 GB + 0,64 GB | 91,0 % | 0,0656 | 46/50 | 18,25 GB |
| LayerFit 2-bit | 9,5 GB + 0,64 GB | 90,2 % | 0,1066 | 47/50 | 17,05 GB |
| **LayerFit 4-bit (esta build)** | **16,5 GB + 0,64 GB** | **98,6 %** | **0,0023** | **48/50** | **23,6 GB** |

Comparación a igual tamaño (16,5 GB): cuantización uniforme de 4 bits con 95,9 % de coincidencia y KL 0,0291 frente a LayerFit 4-bit con 98,6 % y KL 0,0023 (92 % menos error). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria: 16,5 GB de pesos más 0,64 GB del borrador DSpark; memoria pico de 23,6 GB con un prompt de 8K tokens.
- Macs recomendados: 32 GB y 48 GB de memoria unificada (la build más rápida de la familia según el autor). En 16 GB existe una build de 2 bits de 9,5 GB; en 24 GB, una de 2,5 bits de 10,8 GB; en 64 GB o más, la de 4/8 bits de 19,5 GB.
- GPU dedicadas: no aplica, es una conversión específica para Apple Silicon (MLX). No se proporcionan requisitos para A100, H100 ni RTX 4090.
- Ajuste en 16 GB: posible solo con la build de 2 bits y como uso "stretch", cerrando aplicaciones y ampliando el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- Despliegue: mlx-vlm estándar (rama main y próxima release), LM Studio, y el runtime `inkling2-mlx` para tool calling. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el borrador de decodificación especulativa está pensado para reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini (LayerFit 4-bit, esta build) | 26,4 B | ~3,4 B | 1M | Apache 2.0 | MLX, Apple Silicon |
| Inkling 2 Mini (original, Thinking Machines) | 26,4 B | ~3,4 B | 1M | Apache 2.0 | Pesos originales |
| Inkling 2 Mini LayerFit 3-bit | 26,4 B | ~3,4 B | 1M | Apache 2.0 | MLX, 14,1 GB |
| Inkling 2 Mini LayerFit 2-bit | 26,4 B | ~3,4 B | 1M | Apache 2.0 | MLX, 9,5 GB |

No se dispone de información sobre modelos de otros fabricantes comparables en la documentación proporcionada; la comparativa se limita a las distintas builds del mismo modelo.

## Limitaciones y advertencias

- Es una cuantización, no el modelo original: introduce una desviación medible (KL 0,0023, 98,6 % de coincidencia de siguiente token) que puede acumularse en generaciones muy largas.
- La build de 4 bits está pensada para Macs de 32-48 GB; en 16 GB solo cabe la de 2 bits y con ajustes manuales del sistema.
- El contexto declarado de 1M tokens no implica que la memoria lo soporte: la memoria pico medida es de 23,6 GB con solo 8K tokens de prompt, por lo que prompts muy largos agotarán la memoria unificada en equipos de 32 GB.
- Los idiomas soportados no están documentados; no se puede garantizar calidad multilingüe fuera del inglés sin verificación.
- Riesgo de alucinación inherente a los modelos generativos; no se publican evaluaciones de sesgo ni de robustez.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Thinking Machines y las marcas LayerFit y DSpark.
- Dependencia de mlx-vlm: el autor indica compatibilidad con la rama main y la próxima release, por lo que versiones publicadas anteriores pueden no cargar la build.
- Los pesos se reemplazaron el 29 de noviembre de 2026 (LayerFit v0.7); descargas anteriores a esa fecha corresponden a una receta distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Runtime con tool calling: https://github.com/internet-projects/inkling2-mlx
- Repositorio del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
