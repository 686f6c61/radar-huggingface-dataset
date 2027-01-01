# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 Base 35B-A3B · MLX 8-bit es el paquete cuantizado en 8 bits para Apple Silicon del modelo Zen 7 Base, un transformer de arquitectura híbrida MoE (mixture of experts) desarrollado por Zen LM en colaboración con Hanzo AI y Zoo Labs Foundation. El modelo base cuenta con 40 capas y 256 expertos enrutados, de los que se activan 8 por token, y una ventana de contexto configurada de hasta 1.048.576 posiciones.

Esta variante MLX está pensada para ejecutar el modelo en hardware de Apple Silicon (chips M-series) mediante el framework MLX de Apple. El paquete incluye 12 shards de safetensors con 2.271 tensores mapeados y pesos de recurrencia adicionales (loop weights) que añaden unos 24,5 MB. El repositorio ocupa 158,1 GB e incluye un manifiesto de empaquetado, listas de checksums SHA256 y una licencia Apache-2.0 permisiva para uso comercial.

Su relevancia actual radica en que ofrece una alternativa de despliegue local en Mac para un modelo de escala 35B con arquitectura MoE y contexto de un millón de posiciones, orientado a cargas agenticas y codificación (etiquetas del autor: agentic-coding, mcp). No obstante, el propio autor indica que no acompaña a este paquete ningún informe de benchmarks ni certificación de formato emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (40 capas, 8 expertos enrutados de 256 por token) |
| Parametros totales | 35B (según nomenclatura del modelo; no verificado en la información disponible) |
| Parametros activos | No especificado en la información disponible (A3B sugiere ~3B activos) |
| Longitud de contexto | 1.048.576 posiciones (límite de posición declarado en config.json) |
| Tipos de cuantizacion | 8-bit (MLX); pesos BF16 en tensores no cuantizados (16 tensores BF16 actualizados) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 12 shards; 2.271 tensores) + safetensors de pesos de recurrencia |

## Arquitectura y entrenamiento

Zen 7 Base emplea un transformer de arquitectura híbrida MoE con 40 capas, 256 expertos enrutados y 8 expertos activos por token. La configuración incluye `ple_layer_ids = [2]` (una capa con embeddings posicionales aprendidos o PLE) y un límite de posición de 1.048.576 tokens. El paquete MLX 8-bit cuantiza el modelo base: el manifiesto de empaquetado indica 76 tensores cuantizados actualizados y 16 tensores BF16 actualizados, correspondientes a la release `v20261218-v2g-enso-v2-hardortho-a085`. Además, se incluyen pesos de recurrencia (`zen7_loop_weights.safetensors`, 24.549.787 bytes) que sugieren un mecanismo de iteración o bucle sobre ciertas capas.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. El autor tampoco publica innovaciones técnicas adicionales más allá de la arquitectura híbrida MoE y los pesos de recurrencia. La etiqueta "hardortho" en el identificador de release podría referirse a una técnica de ortogonalización, pero no hay documentación que lo confirme en el material disponible.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Codificación agéntica ("agentic-coding" según etiquetas del autor).
- Soporte de MCP (Model Context Protocol), según etiquetas del repositorio.
- Razonamiento multi-paso orientado a agentes (etiqueta "agentic-coding").
- Capacidad de contexto largo declarada (hasta 1.048.576 posiciones configuradas), si bien el autor advierte que "el límite de posición por sí solo no establece calidad de recuperación sobre esa longitud".
- No se documentan capacidades de visión, audio ni tool calling específico en la model card.

## Casos de uso

- Asistentes de programación en local sobre Mac: el paquete MLX 8-bit permite ejecutar un modelo de escala 35B directamente en Apple Silicon sin GPU dedicada, útil para autocompletado, refactorización y explicación de código en entornos de desarrollo con privacidad de datos.
- Agentes autónomos con MCP: la etiqueta "mcp" sugiere compatibilidad con el Model Context Protocol, lo que permitiría integrar el modelo en flujos agénticos que invocan herramientas externas (ficheros, terminal, APIs) desde un Mac.
- Procesamiento de documentos largos: con una ventana configurada de hasta 1M de posiciones, el modelo puede abordar resúmenes y preguntas sobre repositorios completos o libros técnicos, aunque el autor advierte que la calidad de recuperación a esa longitud no está garantizada.
- Atención al cliente multi-turno en inglés y chino: el soporte bilingüe y multilingüe permite gestionar conversaciones en mercados asiáticos y anglosajones con contexto amplio.
- Prototipado rápido en investigación: investigadores en ML pueden experimentar con un MoE de 35B en hardware de consumo Apple sin depender de servicios en la nube.
- Evaluación de cuantización 8-bit: útil para medir la degradación de calidad frente al modelo base BF16 en tareas de generación y razonamiento, dado que el paquete está cuantizado.
- Generación de código en pipelines locales: integrable mediante librerías MLX o `mlx-lm` en scripts de automatización en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que "no acompaña a este paquete ningún informe de benchmarks" y que la certificación de formato emparejado permanece sin verificar.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 158,1 GB totales, con 59.009.432.378 bytes en los 12 shards de safetensors. No se explicita el tamaño real de los pesos tras cuantización en la información proporcionada; el autor advierte no inferir tamaño de pesos ni VRAM del recuento de parámetros sin verificar.
- Hardware objetivo: Apple Silicon (etiqueta "apple-silicon"), típicamente Mac con chip M-series y memoria unificada amplia (Mac Studio / MacBook Pro con 64 GB o más, según el tamaño real de pesos; dato no confirmado).
- No se indica compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090), ya que el formato es MLX, específico de Apple.
- Opciones de despliegue: librería MLX (`library_name: mlx`), descarga mediante `hf download`, verificación con SHA256SUMS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables de la misma categoría (MoE de ~35B con activación ~3B en formato MLX). El modelo base `zenlm/zen7-35b-a3b` es su única referencia directa.

## Limitaciones y advertencias

- No hay benchmarks ni informe de calidad publicado para este paquete; el rendimiento real no está documentado.
- La "certificación de formato emparejado" permanece sin verificar según el autor.
- El límite de contexto de 1.048.576 posiciones no garantiza calidad de recuperación a esa longitud; el propio autor lo advierte.
- Es un paquete cuantizado en 8-bit: previsible degradación de calidad respecto al modelo base BF16, sin datos que la cuantifiquen.
- Formato MLX exclusivo para Apple Silicon: no ejecutable directamente en GPUs NVIDIA ni en la mayoría de stacks de inferencia habituales (vLLM, TGI).
- El repositorio ocupa 158,1 GB totales, lo que exige espacio en disco considerable y memoria unificada amplia en Mac.
- Licencia Apache-2.0: permite uso comercial con atribución; consultar NOTICE para atribuciones requeridas.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información proporcionada; aplican los habituales de modelos generativos sin alineamiento documentado.
- No se documentan capacidades de visión, audio ni tool calling nativo más allá de la etiqueta "mcp".

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
