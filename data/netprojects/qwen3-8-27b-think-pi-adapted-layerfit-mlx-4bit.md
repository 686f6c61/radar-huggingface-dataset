# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptación del Qwen3.8-27B de Alibaba orientada al agente de programación "pi" y con el modo de razonamiento (thinking) activado de forma predeterminada. La publicación corre a cargo de NetProjects (Paris Michalas), que aplica sobre el modelo base su técnica propietaria LayerFit: una búsqueda por capas que asigna presupuestos de bits distintos a cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) en función de su sensibilidad a la cuantización, en lugar de aplicar el mismo número de bits a toda la red.

El resultado es un paquete de 16,5 GB en disco pensado para Macs de 32 GB de memoria unificada, con la torre de visión conservada en bf16 y la cabeza de predicción multi-token (MTP) del modelo original incluida a 8 bits para acelerar la decodificación. El modelo es multimodal (image-text-to-text), conserva las etiquetas think del base y se carga con las herramientas estándar del ecosistema Apple Silicon: mlx-lm, mlx-vlm y LM Studio.

La relevancia de esta ficha es doble: por un lado, demuestra que un modelo de ~28.000 millones de parámetros puede ejecutarse en hardware de consumo Apple con una pérdida de fidelidad respecto al bf16 medible pero contenida (94,0 % de acuerdo top-1 y KL de 0,0229 según el autor); por otro, ilustra una tendencia creciente de cuantización "consciente de capas" frente al esquema uniforme clásico. El modelo deriva de la familia Qwen3.5 (tag `qwen3_5`), con licencia Apache-2.0 y pipeline declarado image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con atención lineal y predicción multi-token (MTP); torre de visión incluida |
| Parametros totales | 28.206.101.232 (~28,2 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixtos por capas (LayerFit); torre de visión en bf16; cabeza MTP en 8 bits. Existen builds 2, 2.5, 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); compatible con mlx-lm, mlx-vlm y LM Studio |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 e incorpora atención lineal junto con atención estándar, una torre de visión para entrada de imágenes y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa usando el propio modelo como draft. Esta publicación no entrena el modelo: es una cuantización. El autor conserva la torre de visión en bf16 para no degradar la percepción visual y mantiene la cabeza MTP en 8 bits para preservar la velocidad de decodificación especulativa.

La innovación central es LayerFit: en lugar de aplicar 4 bits uniformes, el autor mide la sensibilidad de cada componente (MLP, atención, bloques de atención lineal, embeddings y cabeza de salida) y distribuye el mismo presupuesto de tamaño donde más se reduce el error. Según la model card, con el mismo tamaño en disco se obtiene un 94,0 % de acuerdo top-1 con el bf16 frente al 92,5 % de una cuantización uniforme, y una divergencia KL de 0,0229 frente a 0,0355 (un 36 % menor). La receta de bits concreta está en `layerfit-recipe.json` del repositorio. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO), por lo que deben consultarse en la card de harness-hub/Qwen3.8-27B-think-pi-adapted.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otras lenguas (no se especifica la lista completa).
- Razonamiento explícito con etiquetas think, activado por defecto en esta adaptación.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text).
- Generación de código y tareas de programación; el base está adaptado al agente "pi".
- Uso de herramientas y llamadas a función (tool calling), verificado por el autor con una prueba que pasa.
- Razonamiento matemático de varios pasos (GSM8K con thinking desactivado: 45/50).
- Decodificación especulativa mediante la cabeza MTP incluida, que actúa como modelo draft.
- Capacidad de ejecución local en Apple Silicon con MLX, sin dependencia de CUDA.

## Casos de uso

- Asistente de programación local en Mac: el modelo está adaptado al agente "pi" y soporta tool calling, por lo que puede integrarse en flujos de edición de código, ejecución de tests y consultas al sistema de archivos sin salir del portátil.
- Análisis de capturas y diagramas técnicos: al conservar la torre de visión, permite describir imágenes, extraer texto de capturas o interpretar diagramas de arquitectura en un portátil de 32 GB.
- Razonamiento matemático asistido: el modo thinking por defecto y su rendimiento en GSM8K lo hacen apto para resolver problemas paso a paso en entornos educativos o de validación interna.
- Prototipado de agentes multi-paso: la combinación de tool calling y contexto conversacional permite construir agentes que encadenan llamadas a APIs locales en un entorno de desarrollo.
- Sustitución de APIs en pruebas de integración: al ser Apache-2.0 y ejecutable offline, sirve para testear pipelines que dependen de un LLM sin coste por token ni envío de datos a terceros.
- Investigación sobre cuantización: el repositorio incluye la receta LayerFit y builds en 2, 2.5, 3, 4, 6 y 8 bits, lo que permite comparar la degradación por nivel de compresión en el mismo modelo.
- Generación de documentación técnica: con prompts largos y contexto multi-turno, puede redactar borradores de documentación a partir de código y capturas en local.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización en la model card:

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 45/50 |
| Coding (3/3) | pass |
| Tool call | pass |
| Thinking (2/2) | pass |
| Image input | pass |
| Acuerdo top-1 con bf16 (LayerFit 4-bit) | 94,0 % |
| Acuerdo top-1 con bf16 (4-bit uniforme) | 92,5 % |
| Divergencia KL (LayerFit 4-bit) | 0,0229 |
| Divergencia KL (4-bit uniforme) | 0,0355 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base ni comparativas numéricas con modelos de la competencia.

## Requisitos de hardware

- VRAM/memoria unificada: 16,5 GB en disco; el autor recomienda un Mac de 32 GB de memoria unificada (la descarga ocupa como máximo ~60 % de la memoria).
- GPUs Apple Silicon: cualquier chip M-series con 32 GB o más; existe un build de 3 bits (13,1 GB) para 24 GB y builds de 2 y 2,5 bits para 16 GB.
- GPU NVIDIA: no aplica; el formato es MLX y está pensado para Apple Silicon. No se documenta soporte CUDA.
- Ajuste en GPU de consumo: sí, en Macs de 32 GB; en el límite, con `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el límite de memoria cableada de la GPU (efímero hasta reinicio).
- Despliegue: mlx-lm (texto), mlx-vlm (imagen+texto), LM Studio; decodificación especulativa con la cabeza MTP mediante `--draft-model` y `--draft-kind mtp`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que la MTP a 8 bits acelera la decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 4-bit) | 28,2 B | no disponible | Apache-2.0 | MLX safetensors | 16,5 GB, visión bf16, MTP 8 bits, para Mac 32 GB |
| Build 3-bit del mismo autor | 28,2 B | no disponible | Apache-2.0 | MLX safetensors | 13,1 GB, para Mac 24 GB |
| Build 6/8-bit del mismo autor | 28,2 B | no disponible | Apache-2.0 | MLX safetensors | Para Mac de 48 GB o más; LayerFit aporta poco a partir de 6 bits |
| Modelo base harness-hub/Qwen3.8-27B-think-pi-adapted | 28,2 B | no disponible | Apache-2.0 | safetensors | Referencia bf16; benchmarks del publicador en su card |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otros fabricantes (por ejemplo, alternativas densas de ~27-30 B en formato GGUF o MLX). Cualquier comparación numérica con ellos requeriría benchmarks propios.

## Limitaciones y advertencias

- La cuantización introduce degradación respecto al bf16: el propio autor mide un 6 % de desacuerdo top-1 y una KL de 0,0229; en tareas sensibles conviene validar contra el modelo original.
- No se especifican los idiomas soportados ni el tamaño de contexto; ambos deben consultarse en la card del modelo base antes de usarlo en producción.
- Riesgo de alucinación inherente a los LLM; el modo thinking por defecto puede aumentar la latencia y el consumo de tokens.
- El paquete está atado al ecosistema MLX/Apple Silicon: no es portable a CUDA sin reconvertir pesos.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado al publicador del modelo base; conviene revisar LICENSE y NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; la receta de bits está publicada, pero la técnica no es estándar y no ha sido validada de forma independiente en la información disponible.
- El modelo está adaptado al agente "pi"; su comportamiento fuera de ese contexto puede diferir del Qwen3.8-27B original.
- Solo 113 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
