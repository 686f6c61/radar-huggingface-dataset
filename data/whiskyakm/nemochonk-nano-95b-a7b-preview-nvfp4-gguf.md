# WhiskyAKM/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF es una cuantización en formato GGUF del modelo Mistral 5 Nano Preview (NemoChonk Nano), publicado por el usuario WhiskyAKM a partir del checkpoint original de Mistral AI. El modelo es un transformer híbrido de mezcla de expertos (MoE) dispersa con 95.192.439.543 parámetros totales y 6,7B activos por token, lo que permite una inferencia considerablemente más barata que un modelo denso del mismo tamaño.

La arquitectura combina 72 subcapas: 32 capas de atención lineal GDP (gated DeltaProduct), 8 capas de atención MQA dispersa, 28 capas MoE (512 expertos enrutados con top-10 más un experto compartido) y 4 capas FFN densas. Incluye además predicción multi-token (MTP), entrada de visión nativa con un codificador de estilo Pixtral y una ventana de contexto de 1M tokens.

Esta versión GGUF está pensada para llama.cpp y runtimes compatibles. Los pesos de los expertos MoE, que ya venían cuantizados a MXFP4 en el checkpoint original, se copian tal cual en lugar de recuantizarse, mientras que la versión NVFP4 del archivo principal reduce el tamaño a 49 GB con una KLD de 0,044 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE disperso (32 capas GDP linear-attention, 8 capas MQA dispersa, 28 capas MoE, 4 capas FFN densas; 72 subcapas) |
| Parametros totales | 95.192.439.543 (~95,2B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | NVFP4 (archivo principal), MXFP4 (expertos MoE heredados del checkpoint original), q8_0 y q4_0 para el proyector de visión y el modelo MTP |
| Idiomas soportados | Multilingüe (sin listado detallado en la información disponible) |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada; requiere acuerdo separado para model-as-a-service u organizaciones con ingresos anuales superiores a 1.000 millones de dólares) |
| Formato de pesos | GGUF (llama.cpp); archivos safetensors en el modelo base original |
| Tamano del repo | 175,2 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Libreria | llama-cpp |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 72 sublayers que mezcla atención lineal y atención clásica: 32 capas GDP (gated DeltaProduct) de atención lineal, 8 capas de MQA dispersa, 28 capas MoE con 512 expertos enrutados (top-10 más un experto compartido) y 4 capas FFN densas. Esta combinación busca reducir el coste computacional de la atención en contextos muy largos (hasta 1M tokens) sin renunciar a la calidad de la atención completa en las capas donde más importa.

El modelo incluye un diseño de "shortcut MoE", predicción multi-token (MTP) que permite decodificación especulativa con un modelo borrador separado, y un codificador de visión nativo de estilo Pixtral para entrada de imágenes. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio GGUF no los detalla y no se ha proporcionado la del modelo base.

En esta cuantización GGUF, los pesos de los expertos MoE ya estaban cuantizados a MXFP4 en el checkpoint original de Mistral y se copian sin recuantizar; el resto se cuantiza a NVFP4, con una divergencia KL de 0,044 frente al modelo base de referencia (59 GB).

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1M tokens).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante codificador de visión Pixtral-style.
- Capacidad multilingüe (etiqueta `multilingual`, sin listado de idiomas).
- Predicción multi-token (MTP) para decodificación especulativa con el modelo borrador incluido.
- Compatibilidad con API OpenAI a través de `llama-server`.
- Uso conversacional (etiqueta `conversational`).
- No se documenta explícitamente soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno muy extensas gracias a su ventana de 1M tokens, lo que permite arrastrar historiales largos, documentos de producto y transcripciones sin truncar el contexto.
- Análisis de documentos e imágenes: al aceptar entrada de imagen y texto, es adecuado para extraer información de capturas, diagramas o documentos escaneados combinados con preguntas en lenguaje natural.
- Asistente de código en local: con 6,7B parámetros activos por token, la inferencia es viable en hardware de gama alta de consumo y puede integrarse en flujos de desarrollo para autocompletado y explicación de código.
- Procesamiento de corpus largos: la ventana de 1M tokens permite resumir o buscar información en libros completos, expedientes o repositorios sin trocear el contenido.
- Despliegue en servidor compatible con OpenAI: mediante `llama-server` se expone una API compatible con clientes OpenAI, lo que facilita integrarlo en aplicaciones existentes sin reescribir el cliente.
- Investigación sobre arquitecturas híbridas: al combinar atención lineal GDP, MQA dispersa y MoE, sirve como caso de estudio para evaluar el rendimiento de arquitecturas híbridas en contextos largos.
- Generación asistida con decodificación especulativa: el archivo `mtp.gguf` permite acelerar la generación usando el modelo borrador MTP en entornos llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de calidad proporcionada es la divergencia KL de la cuantización NVFP4 respecto al modelo base (0,044), que mide la fidelidad de la cuantización y no el rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada: el archivo NVFP4 principal ocupa 49 GB, por lo que se necesita al menos ~50-55 GB de VRAM para cargarlo completo en GPU, más el proyector de visión (1,8-3,2 GB) y, si se usa, el modelo MTP (2,7-5,3 GB).
- El archivo base sin cuantizar NVFP4 ocupa 59 GB.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para carga completa en VRAM; en GPUs de consumo (RTX 4090 24GB) no cabe el modelo completo y requeriría descarga parcial a RAM/CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y runtimes compatibles con GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (NVFP4-GGUF) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight (MIT modificada) | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Checkpoint original en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una divergencia KL de 0,044 respecto al modelo base; en tareas sensibles a la precisión puede haber degradación respecto al checkpoint original.
- Los expertos MoE mantienen los pesos MXFP4 originales, lo que puede limitar la capacidad de re-cuantización o ajuste fino sobre esta versión GGUF.
- No se documentan sesgos conocidos, pero al ser un modelo multilingüe entrenado sin detalle público del dataset, el riesgo de sesgo y de alucinación debe considerarse no evaluado.
- La licencia Mistral 5 Ecosystem Open-Weight exige un acuerdo separado para uso como model-as-a-service o para organizaciones con ingresos anuales superiores a 1.000 millones de dólares; es imprescindible revisarla antes de uso comercial.
- El tamaño de 49 GB del archivo NVFP4 impide su carga completa en GPUs de consumo de 24 GB; el despliegue en ese hardware requiere descarga parcial a CPU/RAM y conlleva una penalización de latencia.
- La ventana de 1M tokens es nominal; el rendimiento efectivo en contextos muy largos no está verificado con benchmarks en la información disponible.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso, por lo que no debe asumirse sin validación previa.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (18 de diciembre de 2026); se trata de una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/WhiskyAKM/NemoChonk-Nano-95B-A7B-Preview-NVFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Licencia (referenciada en la model card): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
