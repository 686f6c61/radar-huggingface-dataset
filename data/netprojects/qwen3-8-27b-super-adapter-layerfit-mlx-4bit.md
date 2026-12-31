# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, un merge de adaptadores de agentes de programación (pi, Hermes y OpenCode) sobre la base Qwen3.8-27B. Lo publica netprojects (Paris Michalas) y está pensado para ejecutarse en Apple Silicon, concretamente en Macs de 32 GB de memoria unificada.

La particularidad del build es LayerFit, una búsqueda por capas que asigna presupuesto de bits de forma desigual (MLP, atención, bloques de atención lineal, embeddings y cabeza de salida) en lugar de aplicar la misma precisión a todas las capas. Según el autor, con el mismo tamaño en disco mejora la concordancia top-1 frente a bf16 del 92,5% al 93,9% y reduce la divergencia KL un 39% respecto a una cuantización estándar de 4 bits.

El modelo conserva la torre de visión en bf16, mantiene 262K tokens de contexto e incluye la cabeza de predicción multi-token (MTP) en 8 bits para decodificación especulativa. El repo ocupa 16,5 GB y se carga con mlx-lm, mlx-vlm y LM Studio sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (etiqueta qwen3_5), multimodal con torre de visión y cabeza MTP |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4 bits mixto (LayerFit), torre de visión en bf16, cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 16,5 GB en disco |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-super-adapter, descrito por el autor como un merge de los adaptadores de agentes de programación pi, Hermes y OpenCode sobre Qwen3.8-27B, con el objetivo de cubrir varios harness de agente con un único modelo. La arquitectura subyacente es de tipo Qwen3.5, con bloques de atención lineal además de atención estándar, torre de visión y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa.

Sobre esa base, netprojects aplica LayerFit: mide la degradación de cada componente (MLP, atención, atención lineal, embeddings y cabeza de salida) a baja precisión y distribuye el presupuesto de bits donde más reduce el error. La receta de bits se calculó para la base Qwen3.8-27B y se volvió a comprobar sobre este modelo; está documentada en `layerfit-recipe.json`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento (etiquetas think) verificado en el build.
- Generación de código y tareas de programación orientadas a agentes.
- Soporte de tool calling y function calling (verificado en el harness del autor).
- Capacidad multimodal de entrada imagen-texto (image-text-to-text), con torre de visión en bf16.
- Razonamiento matemático básico: 44/50 en GSM8K-50 con el modo de pensamiento desactivado.
- Decodificación especulativa mediante la cabeza MTP incluida en 8 bits.
- Contexto largo de hasta 262K tokens.
- Capacidades multilingües: no disponible (la evaluación del autor incluyó pasajes en inglés y otros idiomas, pero no se detallan).

## Casos de uso

- Asistente de programación local en Mac: el modelo integra adaptadores de pi, Hermes y OpenCode, por lo que puede usarse como agente de código en un flujo local con LM Studio o mlx-lm, sin depender de la nube.
- Agentes con tool calling: el soporte verificado de llamadas a herramientas permite construir agentes que consulten APIs, ejecuten comandos o encadenen pasos multi-turno con hasta 262K tokens de contexto.
- Análisis de imágenes en local: la torre de visión en bf16 permite describir capturas, diagramas o documentos escaneados desde la línea de comandos con mlx-vlm.
- Generación de código asistida con decodificación especulativa: usar la cabeza MTP como draft model acelera la generación de funciones y tests en Macs de 32 GB.
- Procesamiento de documentos largos: el contexto de 262K tokens sirve para resumir o consultar repositorios, expedientes o informes extensos en una sola pasada.
- Prototipado de harness de agentes: al ser un merge de adaptadores, es útil para comparar el comportamiento de distintos harness sobre un mismo modelo sin cambiar de pesos.
- Evaluación de cuantizaciones: el repo incluye la receta LayerFit y métricas de fidelidad frente a bf16, lo que permite reproducir el estudio de degradación por capas.

## Benchmarks y rendimiento

Datos publicados por el autor del build (harness propio, pesos de lenguaje, frente a su merge en bf16 de harness-hub/Qwen3.8-27B-super-adapter):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Tool call y coding | 3/3 pass |
| Thinking | 2/2 pass |
| Entrada de imagen | pass |

Comparativa de cuantización a igual tamaño:

| Métrica | 4-bit estándar | LayerFit 4-bit |
|---|---|---|
| Concordancia top-1 con bf16 | 92,5% | 93,9% |
| Error KL | 0,0373 | 0,0227 (-39%) |

No se han publicado resultados de benchmarks del modelo base en la información disponible; el autor remite a la model card de harness-hub/Qwen3.8-27B-super-adapter.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB en Mac (el repo ocupa 16,5 GB, aproximadamente el 60% de la memoria del equipo).
- Macs de 16 GB: builds alternativos de 2 bits (9,1 GB, solo texto) o 2,5 bits (11,5 GB, modo stretch).
- Macs de 24 GB: build de 3 bits (13,1 GB).
- Macs de 48 GB o más: builds estándar de 6 y 8 bits, donde LayerFit aporta poco.
- GPU no Apple: no disponible; el formato MLX está orientado a Apple Silicon.
- Despliegue: mlx-lm (texto), mlx-vlm (imagen-texto y MTP) y LM Studio.
- Ajuste de memoria opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para modo stretch en 16 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 4-bit) | 27B (no verificado) | 262K | 4 bits mixto, 16,5 GB | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-super-adapter | 27B (no verificado) | 262K | bf16 (modelo base) | Apache-2.0 | Hugging Face |
| netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit | 27B (no verificado) | 262K | 3 bits, 13,1 GB | Apache-2.0 | Hugging Face, MLX |
| netprojects/Qwen3.8-27B-super-adapter-MLX-6bit / 8bit | 27B (no verificado) | 262K | 6/8 bits | Apache-2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks de terceros para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- El recuento de parámetros (27B) procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- La cuantización de 4 bits introduce degradación frente a bf16: 93,9% de concordancia top-1 en el harness del autor, no fidelidad total.
- Los benchmarks publicados son del propio autor del build, con muestras pequeñas (GSM8K-50, 3/3 en tool call), por lo que su valor estadístico es limitado.
- En Macs de 16 GB el build de 4 bits no cabe; los builds de 2 y 2,5 bits reducen calidad y el de 2 bits pierde la visión.
- El modo stretch en 16 GB requiere cerrar aplicaciones y limitar el prompt a unos pocos miles de tokens, muy por debajo del contexto máximo de 262K.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del modelo.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es marca registrada de NetProjects.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
