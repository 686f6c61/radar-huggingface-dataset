# Xylolabs/cellgemma-e4b-NPU40

## Resumen

CellGemma E4B NPU40 es una cuantización y compilación propietaria del decodificador de texto del modelo google/cellgemma-e4b, distribuida por Xylolabs Inc. y empaquetada en formato `.n40pack` para tarjetas NPU PCIe. El modelo base, desarrollado por Google DeepMind sobre la arquitectura Gemma 4 E4B, está especializado en la predicción de respuestas celulares a perturbaciones (moléculas pequeñas, CRISPR, citocinas y estudios clínicos) y no es conversacional.

La relevancia de esta publicación concreta es logística: ofrece el decodificador en precisión W8A16 (esquema Global8) en un único archivo de 8,61 GB, pensado para cargarse en un runtime NPU específico (`npu40-rt`). No es un modelo listo para PyTorch ni para GPUs estándar, y el propio autor advierte que el diseño de contenedor está obsoleto y requerirá conversión antes de poder cargarse.

El repo apenas tiene tracción en el momento de la consulta: 0 descargas y 0 likes, creado el 20 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B) con atención híbrida local/global y Per-Layer Embeddings (PLE) |
| Parámetros totales | 8B con embeddings |
| Parámetros activos | No aplica (denso); parámetros efectivos 4,5B |
| Longitud de contexto | 16K tokens (ventana deslizante de 512 tokens) |
| Tipos de cuantización | W8A16 (Global8) en formato n40pack |
| Idiomas soportados | Inglés |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; el modelo base google/cellgemma-e4b mantiene Apache 2.0 |
| Formato de pesos | n40pack (archivo `cellgemma_e4b_w8a16o16_global8.n40pack`, 8,61 GB) |

## Arquitectura y entrenamiento

CellGemma parte de Gemma 4 E4B, un transformer decoder-only denso de 42 capas con atención híbrida: alterna atención local de ventana deslizante (512 tokens) con atención global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. Las Per-Layer Embeddings (PLE) añaden una tabla de embeddings pequeña por capa y token; estas tablas son grandes en número de parámetros pero solo se consultan, por lo que el recuento efectivo (4,5B) es menor que el total (8B).

El tokenizador base se amplió con 20.000 símbolos de genes humanos codificantes de proteínas, de modo que cada gen ocupa un token único en lugar de fragmentarse en subpalabras. El preentrenamiento usó datos de scRNA-seq sin perturbaciones procedentes de scBaseCount, HCA y CellxGene con tareas como anotación de tipos celulares; después se afinó con 10 conjuntos públicos de perturbación (moléculas pequeñas, CRISPR simple y combinatorio, citocinas y estudios clínicos). El modelo no predice la expresión completa sino el residual respecto a una línea base de desplazamiento medio (*mean-shift*), y el sistema es de dos etapas: CellGemma emite genes diferencialmente expresados ordenados (`+GENE` / `-GENE`) y unos decodificadores MLP específicos por dataset (`ExpressionDecoder`) los convierten en vectores continuos de expresión y LFC. Esta publicación concreta es solo el decodificador de texto cuantizado, no los decodificadores de expresión.

## Capacidades

- Predicción de genes diferencialmente expresados ante una perturbación, en formato de lista ordenada con signo (`+GENE` / `-GENE`).
- Procesamiento de prompts estructurados con preámbulo, condiciones experimentales (nombre de fármaco, SMILES, concentración), lista de los 1.000 genes más expresados de la célula base (`Source:`) y predicción media global (`Mean Global prediction:`).
- Tokenización nativa de genes humanos: cada símbolo de gen codificante se trata como un token.
- Cobertura de múltiples dominios de perturbación con un único checkpoint: moléculas pequeñas, CRISPR simple y combinatorio, citocinas y estudios clínicos.
- Modelo no conversacional: no está entrenado para diálogo ni instrucciones abiertas.
- Idioma limitado a inglés.
- No se documentan tool calling, modo de razonamiento, visión ni audio.

## Casos de uso

- Cribado virtual de fármacos: dado un compuesto descrito por SMILES y concentración, el modelo genera la lista de genes residualmente regulados, que se traduce a LFC mediante el ExpressionDecoder correspondiente (por ejemplo, `l1000` o `tahoe`) para priorizar candidatos antes de ensayos húmedos.
- Diseño de experimentos CRISPR: con un prompt que incluya el gen diana o la combinación de guías, se obtienen los genes cuya respuesta no se explica por el desplazamiento medio, útil para elegir genes marcadores en un panel de validación.
- Anotación funcional de líneas celulares: a partir de la lista de genes expresados de partida (`Source:`), el modelo ayuda a contextualizar qué respuesta específica cabe esperar frente a una perturbación concreta en esa línea.
- Análisis de estudios clínicos y citocinas: los decodificadores `parse`, `dong` y `tisch` permiten mapear las salidas del modelo a perfiles de expresión continuos en contextos de tratamiento con citocinas o datos de pacientes.
- Integración en pipelines de análisis transcriptómico: el modelo consume prompts generados programáticamente desde matrices de expresión y devuelve listas de genes que pueden encadenarse con herramientas como Scanpy o Seurat para enriquecimiento de rutas.
- Prototipado sobre hardware de borde con NPU: el formato n40pack y la precisión W8A16 están orientados a desplegar el decodificador en tarjetas NPU PCIe con el runtime `npu40-rt`, por ejemplo en entornos con restricciones de refrigeración o consumo frente a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el archivo `cellgemma_e4b_w8a16o16_global8.n40pack` ocupa 8,61 GB; el repo completo, 8,6 GB.
- VRAM/hardware: orientado a tarjetas NPU PCIe compatibles con el formato n40pack y el runtime `npu40-rt` de Xylolabs; no se documentan requisitos de GPU CUDA.
- No cabe esperar ejecución en GPU de consumo (RTX 4090, etc.) sin reconvertir los pesos: el formato n40pack no es safetensors ni GGUF.
- Opciones de despliegue: únicamente `npu40-rt`, y solo tras convertir las copias con `xylo-npu-compiler`, según la advertencia del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-NPU40 | 8B totales, 4,5B efectivos | 16K | Proprietaria Xylolabs 1.0 (base Apache 2.0) | n40pack, 8,61 GB, solo NPU con `npu40-rt` |
| google/cellgemma-e4b | 8B totales, 4,5B efectivos | No disponible en esta ficha | Apache 2.0 | Pesos originales de Google DeepMind; disponible en Hugging Face |
| google/gemma-4-E4B | 8B totales, 4,5B efectivos | No disponible en esta ficha | No disponible en esta ficha | Pesos originales; disponible en Hugging Face |

La diferencia práctica entre las tres opciones es el formato y el destino de ejecución: el modelo base de Google es la referencia publicada y con licencia permisiva, mientras que esta versión está compilada para hardware NPU y bajo licencia propietaria. Para trabajo estándar en GPU o CPU, google/cellgemma-e4b es la vía directa.

## Limitaciones y advertencias

- Licencia propietaria (Xylolabs Proprietary License 1.0) sobre los archivos compilados; cualquier uso comercial requiere revisar el texto de la licencia, y no hereda automáticamente la permisividad Apache 2.0 del modelo base.
- El autor advierte que el layout de contenedor está obsoleto: `npu40-rt` solo podrá cargar estas copias después de que se sustituyan por versiones convertidas en el repositorio.
- Dependencia total del runtime y del ecosistema de Xylolabs (`xylo-npu-compiler`, `npu40-rt`); sin soporte para frameworks estándar.
- Es un modelo no conversacional: no debe usarse como asistente generalista ni con prompts libres.
- Solo inglés.
- Es únicamente el decodificador de texto: sin los decodificadores `ExpressionDecoder` específicos por dataset no se obtienen vectores continuos de expresión ni LFC.
- Riesgo de alucinación de genes o de relaciones gen-perturbación, especialmente fuera de los 10 conjuntos de perturbación usados en el ajuste fino; las predicciones son residuales y dependen de la línea base mean-shift suministrada.
- Con 0 descargas y 0 likes, la procedencia del empaquetado no está validada por la comunidad; conviene verificar la integridad del `.n40pack` y el NOTICE antes de usarlo.
- No hay benchmarks comparativos publicados, por lo que el rendimiento frente al modelo original debe validarse internamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/cellgemma-e4b-NPU40
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Revisión del modelo base: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131d3744171739ea5232afc6aaa7c76
- Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- Repositorio del compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación del modelo: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0: https://gemma.ai/resources/apache-2/
