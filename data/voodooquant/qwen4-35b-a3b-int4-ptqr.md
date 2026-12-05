# voodooquant/Qwen4-35B-A3B-INT4-PTQR

## Resumen

Qwen4-35B-A3B-INT4-PTQR es una cuantización de precisión mixta del checkpoint multimodal Qwen4-35B-A3B, publicada por el usuario voodooquant. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer híbrido de tipo MoE (mixture of experts) con 40 capas que combina gated delta networks (redes delta con compuertas) y atención dispersa, y que acepta texto, imágenes y vídeo como entrada para generar texto. Esta versión cuantizada reduce el peso del decodificador a INT4 con activaciones INT8 (esquema W4A8) en grupos de 128, mantiene el encoder de visión en W8A8 y añade una tabla de búsqueda INT8 entrenada para el módulo Engram.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización poco habitual (PTQR, post-training quantization with rounding-dither retraining) que reentrena el redondeo para ajustar pesos y escalas a las rejillas que usan los kernels de servicio. Por otro, el checkpoint está optimizado explícitamente para GPUs AMD MI100 con ROCm, un entorno menos cubierto por las cuantizaciones habituales orientadas a NVIDIA. El repo ocupa 42 GB y declara 39.991.760.019 parámetros totales en safetensors, coherente con el nombre comercial de 35B-A3B (35B totales, 3B activos por token).

El modelo se distribuye bajo licencia Apache 2.0, heredada del checkpoint original de Qwen, y se sirve mediante un fork específico de vLLM (`curvedinf/int8-vllm`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las únicas métricas son controles de calidad internos frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas, 30 con gated delta networks y 10 con atención dispersa; 256 expertos con routing top-8 por token |
| Parametros totales | 39.991.760.019 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según el nombre A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (INT4 en grupos de 128 con activaciones INT8) en decodificador; W8A8 en encoder de visión; INT8 con escala FP16 por fila en Engram; router, indexer, mixers y vocabulario en pesos originales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 42 GB), servido con vLLM |

## Arquitectura y entrenamiento

El decodificador tiene 40 capas: treinta usan gated delta networks (una variante de atención lineal con estado recurrente) y diez usan atención dispersa. Las capas MoE enrutan cada token a 8 de 256 expertos, lo que explica la diferencia entre los 35B totales y los aproximadamente 3B activos. El checkpoint incluye el tokenizador, el encoder de chat de Qwen4 y el procesador multimodal, y acepta texto, imagen y vídeo.

La cuantización se realizó con PTQR (post-training quantization with rounding-dither retraining): en lugar de redondear los pesos a la rejilla INT4 de forma naive, se reentrena el redondeo para que pesos y escalas encajen en las rejillas que usan los kernels de servicio. El proceso entrenó primero el módulo Engram (tabla de búsqueda INT8 con una escala FP16 aprendida por fila, ajustada sobre activaciones PLE nativas) y el encoder de visión (111 proyecciones W8A8 más una tabla de posiciones INT8 con escala por fila), generó después activaciones de calibración frescas con ambos componentes ya en su sitio y reajustó el decodificador. Los manifiestos de entrenamiento (`ptqr.json`, `engram.json`, `vision.json`) registran la revisión fuente, los hashes de calibración y los artefactos ajustados. El modelo puede ejecutarse solo o acompañado de un drafter DFlash2 INT8 para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno a partir de entradas de texto, imagen y vídeo (pipeline `image-text-to-text`).
- Comprensión de imágenes: identificación de color dominante y otras tareas visuales básicas verificadas en los controles de calidad.
- Comprensión de vídeo: identificación del color final de un vídeo en las pruebas internas.
- Tool calling y function calling nativo: la model card reporta comprobaciones de herramienta y argumentos solicitados, con 8/8 en las pruebas de tool y respuesta de texto.
- Razonamiento multi-paso y uso como agente: el aviso de calidad menciona selección automática de herramientas y llamadas encadenadas.
- Decodificación especulativa opcional mediante el drafter DFlash2 INT8, que mejora la fidelidad frente al BF16 (KL mediana de 0,00254 frente a 0,01188).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en atención al cliente: el modelo puede procesar capturas de pantalla o fotos de producto enviadas por el usuario y responder en texto, combinando comprensión visual y conversación multi-turno.
- Análisis de vídeo para control de calidad industrial: dado un clip de una línea de producción, el modelo puede describir el estado final de un proceso o identificar el color dominante de un lote, como en las pruebas internas de la model card.
- Agente con tool calling en pipelines internos: con soporte nativo de function calling, puede encadenar llamadas a APIs (consultas de hora, búsquedas, recuperación de datos) dentro de un flujo multi-paso, aunque la model card advierte de errores ocasionales de selección de herramienta.
- Extracción de información de documentos escaneados: al aceptar imagen y texto, puede transcribir y resumir facturas, albaranes o formularios en un pipeline de digitalización.
- Despliegue en infraestructura AMD existente: pensado para clústeres con GPUs MI100 y ROCm, permite reutilizar hardware AMD para inferencia multimodal sin migrar a NVIDIA, usando el fork `curvedinf/int8-vllm`.
- Servicio de inferencia de bajo coste con decodificación especulativa: emparejado con el drafter DFlash2 INT8, reduce la latencia por token manteniendo una fidelidad alta frente al BF16, adecuado para chat interactivo.
- Moderación de contenido visual: clasificación y descripción de imágenes o fotogramas de vídeo en flujos de revisión, aprovechando la entrada multimodal y la generación de texto estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye controles de calidad internos frente al modelo BF16 de referencia, medidos en cuatro GPUs MI100:

| Control | Solo target | Target con DFlash2 INT8 |
|---|---:|---:|
| Acuerdo del primer token con BF16 (52 prompts) | 39/52 | 42/52 |
| KL mediana en historial compartido | 0,01188 | 0,00254 |
| Acuerdo greedy en texto reservado (24 posiciones) | 22/24 | 23/24 |
| Color de imagen / color final de vídeo | 8/8 y 8/8 | 8/8 y 8/8 |
| Comprobaciones nativas de tool y respuesta de texto | 8/8 | 8/8 |

Estos conjuntos de validación son pequeños. Una prueba separada en cuatro tarjetas con transferencias peer-to-peer desactivadas detectó un error de selección de herramienta: con elección automática, el modelo llamó a la función de reloj en lugar de a una búsqueda de aeropuerto. Dos arranques puntuaron 7/8 inicialmente y 6/8 en cada repetición en caliente; las llamadas nombradas y requeridas pasaron.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 42 GB, por lo que se necesita al menos ese espacio en memoria de GPU para cargar los pesos en INT4/W8A8; no se detalla el overhead de activaciones ni de caché KV.
- GPUs recomendadas: AMD Instinct MI100 (4 tarjetas en la receta oficial, con XGMI activado). No se documenta soporte para NVIDIA A100, H100 o RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repo (42 GB) y la receta multi-GPU sugieren que no es un objetivo de consumo.
- Opciones de despliegue: vLLM mediante el fork `curvedinf/int8-vllm` junto con `int8-aiter`, con el script `scripts/mi100-serve.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa con DFlash2 INT8 mejora la fidelidad, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT4-PTQR (este) | 39,99B totales, ~3B activos | No disponible | Apache 2.0 | vLLM fork AMD MI100 | Cuantización W4A8 con PTQR, multimodal |
| Qwen4-35B-A3B (BF16, original) | 35B-A3B | No disponible | Apache 2.0 | vLLM estándar | Referencia de calidad; mayor huella de memoria |
| Qwen4-35B-A3B-DFlash2-INT8-PTQR | 35B-A3B | No disponible | Apache 2.0 | vLLM fork AMD MI100 | Drafter INT8 para decodificación especulativa, complementario a este checkpoint |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros fabricantes (por ejemplo, modelos MoE multimodales de tamaño similar); esa comparación queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar del checkpoint Qwen4, pueden persistir los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; los controles internos se limitan a 52 prompts y 24 posiciones de texto.
- Errores de tool calling: la model card reporta que, con selección automática de herramienta, el modelo puede elegir la función equivocada (llamó a la función de reloj en una búsqueda de aeropuerto). No es fiable para agentes autónomos sin validación de llamadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4 y de los componentes cuantizados por separado.
- Dependencia de un fork de vLLM: el despliegue requiere `curvedinf/int8-vllm` e `int8-aiter`, no el vLLM estándar; esto limita la portabilidad y el soporte.
- Validación limitada: los conjuntos de prueba son pequeños y la verificación se hizo en hardware AMD MI100; el comportamiento en otras GPUs no está documentado.
- Sin garantías de producción: el autor no publica benchmarks estándar ni estudios de robustez; la cuantización INT4 puede degradar tareas no cubiertas por los controles.

## Enlaces

- Hugging Face: https://huggingface.co/voodooquant/Qwen4-35B-A3B-INT4-PTQR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Drafter DFlash2 INT8: https://huggingface.co/voodooquant/Qwen4-35B-A3B-DFlash2-INT8-PTQR
- Receta de build y serving: https://github.com/curvedinf/int8-vllm/blob/7f81d0bb3392ed1ff5ee7d7404f341d63ae6f572/docs/recipes/qwen4-35b.md
- Manifiesto del decodificador: `./ptqr.json`
- Ajuste de Engram: `./engram.json`
- Ajuste de visión: `./vision.json`
- Resultados de calidad: `./quality.json`
- Licencia: `./LICENSE`
