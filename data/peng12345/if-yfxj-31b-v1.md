# peng12345/IF-YFXJ-31B-v1

## Resumen

IF-YFXJ-31B-v1 es un modelo de decisión multimodal (texto e imagen) desarrollado por el usuario peng12345, obtenido mediante la fusión de cuatro checkpoints de la familia Gemma 4 31B instruction-tuned: Gemma 4 31B IT, Strands Decider 31B, Cerno 31B y Eshbar Lulilla. No es un modelo generativo conversacional al uso, sino un clasificador de opciones múltiples: recibe un estado textual, una serie de preguntas con opciones tipadas (por ejemplo, enrutamiento de tickets) y devuelve probabilidades normalizadas sobre las opciones suministradas mediante una cabeza de lectura independiente en FP32 de 255 opciones.

El modelo se publica con un runtime propio (servidor HTTP en el puerto 8255, endpoint `/v1/systemone`) que renderiza la petición en el formato de entrenamiento, lee la posición de respuesta, aplica el logit soft cap entrenado y normaliza las probabilidades. El backbone opera en BF16 con atención empaquetada, ventana de 32.768 tokens y hasta ocho imágenes inline. Su relevancia radica en que propone un patrón distinto al de los LLM generativos: en lugar de generar texto libre, produce distribuciones de probabilidad sobre un conjunto cerrado de opciones, lo que facilita la integración en sistemas de enrutamiento y toma de decisiones deterministas.

El repositorio ocupa 62,6 GB y requiere un entorno muy específico (Linux x86-64, Python 3.12, CUDA 13, PyTorch 2.13.0+cu130, Transformers 5.17.0 y una GPU de 80 GB). La licencia declarada es Apache 2.0, aunque el modelo base Gemma 4 31B IT tiene su propia licencia que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 31B (atención global bidireccional en capas globales, causal en capas de ventana deslizante) con cabeza de lectura independiente FP32 de 255 opciones |
| Parametros totales | 31B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (solo se publica BF16; el runtime declarado usa BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base Gemma 4 31B IT con licencia propia) |
| Formato de pesos | Safetensors (32 shards del backbone + readout) |

## Arquitectura y entrenamiento

El modelo parte de la familia Gemma 4 31B instruction-tuned y se construye mediante la fusión de cuatro checkpoints: Gemma 4 31B IT, Strands Decider 31B, Cerno 31B y Eshbar Lulilla. La innovación principal es el uso de atención bidireccional dentro del prompt visible en las capas de atención global, mientras que las capas de ventana deslizante permanecen causales. Esta combinación permite que el modelo "vea" toda la petición antes de emitir la decisión, algo poco habitual en modelos causales estándar.

La salida no se genera token a token: el runtime lee la posición de respuesta del backbone y aplica una cabeza de lectura independiente en FP32 con 255 opciones, junto con un logit soft cap entrenado, para normalizar probabilidades sobre las opciones proporcionadas por el usuario. El servicio usa atención empaquetada y admite hasta ocho imágenes inline junto al texto. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión sobre opciones cerradas (hasta 255 opciones) con salida de probabilidades normalizadas.
- Entrada multimodal: texto e imágenes inline (hasta ocho imágenes por petición).
- Preguntas tipadas con criterios y opciones definidas por el usuario (por ejemplo, tipo `choice`).
- Enrutamiento y toma de decisiones estructuradas mediante el endpoint `/v1/systemone`.
- Atención bidireccional sobre el prompt visible en capas globales, útil para tareas de comprensión global del contexto.
- No es un modelo generativo de texto libre: no produce respuestas abiertas, solo distribuciones sobre opciones.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de opciones (billing, returns, support) y devuelve probabilidades por opción, lo que permite integrar un umbral de confianza para escalar casos ambiguos a un humano.
- Clasificación de documentos con imagen: al admitir hasta ocho imágenes inline, puede decidir sobre categorías a partir de capturas, formularios escaneados o facturas junto con texto descriptivo.
- Sistemas de decisión deterministas en producción: al devolver probabilidades normalizadas sobre opciones cerradas en lugar de texto libre, se elimina el riesgo de alucinación en la salida y se facilita la auditoría de decisiones.
- Moderación de contenido por categorías: clasificación de publicaciones o mensajes en un conjunto predefinido de etiquetas con puntuaciones de confianza.
- Triage médico o legal asistido: selección entre opciones diagnósticas o categorías documentales predefinidas, con la ventaja de que la salida es una distribución sobre opciones conocidas.
- Evaluación de calidad y rúbricas: el modelo puede puntuar o elegir entre criterios definidos por el usuario en pipelines de evaluación automática, usando el kit Decision Index 0.3.
- Enrutamiento multimodal en atención al cliente: combinación de texto del cliente e imágenes adjuntas (por ejemplo, fotos de producto dañado) para decidir la categoría de la incidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor referencia el kit oficial Decision Index 0.3 para evaluación, pero no se incluyen puntuaciones en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 63 GB en BF16 (el modelo ocupa unos 63 GB en disco y el runtime declarado usa BF16 sin cuantización).
- GPU recomendada: una GPU NVIDIA de 80 GB (A100 80GB, H100 80GB o similar) con driver compatible con CUDA 13.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en BF16 sin cuantización, y no se publican pesos cuantizados.
- Entorno de despliegue: runtime propio incluido en el repositorio (`inference/serve.sh`), servidor HTTP local en el puerto 8255, con variables de entorno `PORT`, `HOST` y `GPU_ID`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Linux x86-64, Python 3.12, PyTorch 2.13.0+cu130, Transformers 5.17.0, huggingface-hub 1.33.0.
- Latencia y throughput: no disponibles. El kit de evaluación permite hasta 1.800 segundos por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-YFXJ-31B-v1 | 31B | 32.768 tokens | Decisión multimodal con opciones cerradas | Apache 2.0 (base Gemma 4 31B IT) | Hugging Face, runtime propio |
| Gemma 4 31B IT | 31B | No disponible | LLM generativo instruction-tuned | Licencia Gemma | Hugging Face |
| Strands Decider 31B | 31B | No disponible | Decisor basado en Gemma 4 | No disponible | Hugging Face |
| Cerno 31B | 31B | No disponible | Modelo basado en Gemma 4 | No disponible | Hugging Face |

Los tres modelos comparables son los checkpoints de origen de la fusión. No se dispone de datos de benchmarks ni de especificaciones detalladas de los mismos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es generativo: no puede producir texto libre ni mantener conversaciones abiertas; solo devuelve probabilidades sobre opciones suministradas.
- El recuento de parámetros de 31B no está verificado; el tamaño del repositorio (62,6 GB) es coherente con BF16, pero no se debe inferir VRAM a partir del recuento declarado.
- Requiere un entorno muy específico (CUDA 13, PyTorch 2.13.0+cu130, Transformers 5.17.0, Python 3.12) y una GPU de 80 GB; no hay pesos cuantizados publicados.
- La licencia Apache 2.0 declarada convive con el modelo base Gemma 4 31B IT, cuya licencia propia puede imponer restricciones adicionales para uso comercial; conviene revisar los términos de Gemma antes de desplegar.
- No se publican datos de sesgos, idiomas soportados ni evaluación de alucinación; al ser un modelo de decisión, el riesgo de alucinación se traslada a la selección incorrecta entre opciones.
- El modelo tiene 51 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto muy reciente y poco validado por la comunidad.
- La evaluación con Decision Index 0.3 puede tardar hasta 1.800 segundos por petición, lo que limita su uso en escenarios de baja latencia.
- No se dispone de información sobre el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta evaluar su robustez fuera de los casos previstos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peng12345/IF-YFXJ-31B-v1
- Modelo base Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Strands Decider 31B: https://huggingface.co/StrandsAgents/strands-decider-31B-gemma4-v2-2611
- Cerno 31B: https://huggingface.co/apertixai/cerno-31b-v1
- Eshbar Lulilla: https://huggingface.co/plantwaterer/eshbar-lulilla
- Kit oficial de evaluación Decision Index 0.3: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d#quickstart-local
