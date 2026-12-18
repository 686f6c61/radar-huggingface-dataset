# peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF es un repositorio de cuantizaciones GGUF publicado por el usuario peasantsmith bajo el proyecto Project Maya, derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral. El modelo original es un transformer de arquitectura Mixture-of-Experts (MoE) con 98.533.535.455 parámetros totales (aproximadamente 95,2 mil millones) y 6,7 mil millones de parámetros activos por token, con una ventana de contexto declarada de 1 millón de tokens y capacidad multimodal de texto e imagen (pipeline image-text-to-text).

El repositorio agrupa los archivos que Project Maya empleará para ejecutar el modelo en GPU local: el modelo completo en precisión mixta (expertos en formato MXFP4 de 4 bits y el resto en BF16 de 16 bits), la torre de visión en BF16 (unos 3,3 GB) y una cuantización IQ2 prevista de unos 32 GB para equipos con menos memoria. En el momento de la consulta el repositorio no contiene aún los pesos finales: la model card indica que los archivos están "coming shortly" y el tamaño del repo figura como 63,3 GB.

Es relevante porque combina una ventana de contexto de 1M tokens con un diseño MoE de solo 6,7B parámetros activos, lo que reduce el coste computacional por token frente a modelos densos de tamaño comparable, y porque su licencia (Mistral 5 Ecosystem Open-Weight License) es una licencia MIT modificada con restricciones para servicios gestionados y grandes empresas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal texto-imagen |
| Parametros totales | 98.533.535.455 (aproximadamente 95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF: MXFP4 (4 bits) para expertos + BF16 para el resto; IQ2 planificada (aproximadamente 32 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | GGUF (repositorio); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos por token, lo que implica enrutamiento disperso de expertos y un coste de inferencia por token cercano al de un modelo denso de 6-7B pese al tamaño total. Incorpora además una torre de visión (image encoder) en BF16 de aproximadamente 3,3 GB para el procesamiento de imágenes, lo que confirma su naturaleza multimodal texto-imagen. La ventana de contexto declarada es de 1 millón de tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otros métodos de alineación. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada. El repositorio Maya reconstruye el modelo a partir del release original de Mistral, manteniendo los expertos en el formato MXFP4 de 4 bits y el resto en BF16 "bit for bit" según la model card.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta "conversational").
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text): entrada de imágenes junto con prompts textuales.
- Razonamiento sobre contextos muy largos gracias a la ventana de 1M tokens.
- Procesamiento multimodal mediante torre de visión dedicada en BF16.
- Capacidad MoE con 6,7B parámetros activos, orientada a despliegue con menor coste computacional por token.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede ingerir contratos, informes o expedientes de hasta 1M tokens junto con capturas, diagramas o páginas escaneadas, manteniendo coherencia entre el texto y las figuras en una sola pasada sin troceado agresivo.
- Asistencia en revisión de código y documentación técnica: con 6,7B parámetros activos, el coste por token es bajo para un modelo de 95B, lo que permite integrarlo en flujos de revisión de repositorios completos (hasta 1M tokens de contexto) en GPU de gama alta.
- Atención al cliente multimodal: conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos; la ventana de 1M tokens permite mantener historiales largos sin resumir.
- Extracción de información de archivos mixtos: procesamiento de PDFs con tablas e imágenes para generar resúmenes estructurados o campos JSON, aprovechando la entrada image-text-to-text.
- Despliegue en equipos con memoria limitada: la cuantización IQ2 prevista (aproximadamente 32 GB) permite ejecutar un modelo de 95B en estaciones de trabajo con 32-48 GB de VRAM o RAM, algo inviable con pesos en BF16.
- Investigación sobre modelos MoE de contexto largo: el repositorio sirve como referencia reproducible para estudiar el comportamiento de un MoE de 95B/6,7B activos con 1M de contexto en entornos GGUF.
- Generación de descripciones y etiquetado de imágenes a escala: la torre de visión en BF16 (3,3 GB) permite clasificar y describir lotes de imágenes en pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB para la versión completa Maya-L (expertos MXFP4 + resto BF16); aproximadamente 32 GB para la cuantización IQ2 planificada; aproximadamente 3,3 GB adicionales para la torre de visión en BF16.
- GPU recomendadas: para la versión completa, GPUs con 64-80 GB de VRAM (A100 80GB, H100 80GB, H200); para IQ2, GPUs con 32-40 GB (A100 40GB, RTX 6000 Ada, o configuraciones con descarga a RAM).
- Cabe en GPU consumer: la versión completa no cabe en GPUs consumer de 24 GB; la IQ2 (aproximadamente 32 GB) queda fuera de una RTX 4090 de 24 GB salvo con offloading parcial a RAM del sistema. No se dispone de datos sobre cuantizaciones de menor tamaño.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI si se dispone de los pesos en safetensors del modelo base; Project Maya como runner específico del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight (MIT modificada) | Base en Hugging Face; GGUF Maya en preparación |
| Mistral Large (referencia de la familia Mistral) | no disponible | no disponible | Licencia comercial Mistral | API y pesos bajo condiciones |
| Modelos MoE abiertos de tamaño similar | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Los pesos GGUF no estaban disponibles en el momento de la consulta: la model card indica "coming shortly" para Maya-L y vision, e "planned" para IQ2. El repositorio no es directamente utilizable todavía.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada de Mistral si se opera un negocio de Model-as-a-Service o si los ingresos del grupo superan 1.000 millones de dólares en cualquier período de 12 meses (sección 2 de la licencia).
- Obligación de atribución: debe conservarse el aviso "2026 - Mistral" y el archivo LICENSE.md junto con cualquier copia de los archivos.
- Idiomas soportados no declarados: no es posible confirmar el rendimiento multilingüe, incluido el español.
- Riesgo de alucinación: no se dispone de evaluaciones publicadas de fiabilidad o tasas de alucinación.
- Sesgos conocidos: no disponible.
- La cuantización IQ2 (aproximadamente 32 GB) degradará la calidad respecto a la versión MXFP4/BF16; no se documentan métricas de degradación.
- El modelo es una preview: no se garantiza estabilidad de la arquitectura ni soporte a largo plazo en Project Maya, cuyo soporte para este modelo figura "in progress".
- No hay información sobre soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Project Maya (GitHub): https://github.com/mw00/project-maya
- Licencia (LICENSE.md del repositorio): https://huggingface.co/peasantsmith/NemoChonk-Nano-95B-A7B-Preview-Maya-GGUF/blob/main/LICENSE.md
