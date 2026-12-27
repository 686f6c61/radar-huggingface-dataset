# PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq3-s

## Resumen
Inkling 2 Mini Thinkingless Unbound v3.1 GSQ-RCO IQ3_S es una cuantización experimental GGUF de 3,5 bits por peso (bpw) distribuida por PurpleYoba sobre la familia Inkling 2 Mini. El modelo combina tres linajes: la versión Unbound v3.1 de nokeepai (con cambios "Prime" en atención y expertos), la actualización de rango uno a F32 de Ash Eriga denominada Thinkingless aplicada a la salida de atención en las capas 0, 11, 12, 16 y 17, y la asignación de tensores GSQ-RCO IQ3_S de ISTA-DASLab. El resultado es un único GGUF que incluye tanto Thinkingless como Prime, sin necesidad de aplicar adaptadores adicionales.

El interés del artefacto es doble: por un lado, demuestra una técnica de fusión de adaptadores de bajo rango antes de la cuantización, conservando 24 proyecciones relativas en BF16 y decodificando las 48 pilas de expertos desde el checkpoint NVFP4/MXFP8 v3.1 para cuantizarlas con matriz de importancia de ggml-org; por otro, sirve como prueba de concepto de cuantizaciones agresivas (3,5 bpw) para modelos de mezcla de expertos en llama.cpp, con soporte de `inkling2_loop` y `Q2_0`. Se trata de un experimento privado, sin benchmarks publicados, sin mediciones de rechazo, bucleo ni velocidad, y con salidas potencialmente inseguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con mecanismo de atención `inkling2_loop`; detalles de capas y cabezas no disponibles |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_S (GSQ-RCO, ~3,5 bpw), con 24 proyecciones relativas mantenidas en BF16 y 48 pilas de expertos cuantizadas con matriz de importancia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gguf`, ~11,4 GB de repositorio) |

## Arquitectura y entrenamiento
El modelo base es Inkling 2 Mini de thinkingmachines, una arquitectura transformer con mezcla de expertos que soporta un mecanismo de atención denominado `inkling2_loop`. Sobre esa base, nokeepai publicó la variante Unbound v3.1, que introduce los llamados cambios "Prime" tanto en los módulos de atención como en los expertos. Ash Eriga aporta Thinkingless, una actualización de rango uno con parámetros en F32 aplicada a la salida de atención de las capas 0, 11, 12, 16 y 17; su escalado se verificó frente al modelo del autor y frente al Inkling original.

El proceso de cuantización de PurpleYoba reutiliza la asignación de tensores GSQ-RCO IQ3_S de ISTA-DASLab. Se importaron los 144 tensores de atención v3.1, conservando 24 proyecciones relativas en BF16, y las 48 pilas de expertos se decodificaron desde el checkpoint NVFP4/MXFP8 v3.1 para cuantizarlas con ggml y la matriz de importancia de ggml-org (imatrix.gguf). Los 512 tensores restantes, la plantilla de chat y el tokenizador proceden de ISTA. No se realizó ninguna nueva búsqueda GSQ-RCO. No hay información disponible sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno (etiqueta `conversational`), con etiquetas think para razonamiento; según la model card, Thinkingless sigue generando tokens de razonamiento.
- Compatibilidad con endpoints (`endpoints_compatible`) según las etiquetas del Hub.
- Soporte de cuantización con matriz de importancia (imatrix) para preservar calidad en pesos de 3,5 bpw.
- Capacidades de herramientas, agentes, matemáticas, código, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Investigación sobre cuantización extrema en MoE: el artefacto permite estudiar hasta qué punto una asignación GSQ-RCO IQ3_S y una fusión de adaptadores de rango uno conservan el comportamiento de un modelo de 26 mil millones de parámetros en ~11,4 GB.
- Pruebas de despliegue en equipos con poca VRAM: al ocupar ~11,4 GB en disco, cabría en GPU de consumo de gama alta con cuantización adicional o en CPU con llama.cpp, útil para validar latencia en entornos de desarrollo.
- Evaluación comparativa de Thinkingless frente a Prime: al incluir ambos componentes en el mismo GGUF y no volver a aplicar adaptadores, sirve para medir experimentalmente si el ajuste de rango uno sobre atención altera la generación de tokens de razonamiento.
- Análisis de riesgos de seguridad en cadenas de herramientas: la model card advierte de salidas potencialmente inseguras y recomienda mantener desactivada la ejecución automática de herramientas; el modelo sirve como caso de estudio para probar salvaguardas en pipelines de agentes.
- Validación de compatibilidad con llama.cpp reciente: requiere builds con soporte de `inkling2_loop` y `Q2_0`, por lo que es útil como banco de pruebas de dichas rutas de código en desarrollo.
- Reproducibilidad de cuantizaciones: build.json incluye hashes de entrada, mediciones y sondas de decodificación en CPU, lo que permite auditar el procedimiento completo de construcción del GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay benchmarks de tasa de rechazo, bucleo, calidad general ni velocidad para esta combinación, y que las muestras de error de expertos solo comparan los tensores redecodificados con el checkpoint v3.1 publicado, sin poder establecer cuánto del comportamiento de Prime sobrevive.

## Requisitos de hardware
- VRAM estimada para inferencia: ~11,4 GB de pesos en IQ3_S (~3,5 bpw) más overhead de contexto y buffers de llama.cpp; el requisito exacto no está disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, encaja en RTX 4090 (24 GB), RTX 4080/3090 (16-24 GB) y GPUs de centro de datos con holgura (A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más si se limita el contexto; con menos VRAM requeriría descarga parcial a RAM.
- Opciones de despliegue: llama.cpp reciente con soporte de `inkling2_loop` y `Q2_0`; el formato GGUF también es compatible con Ollama y otras herramientas basadas en llama.cpp; no hay confirmación para vLLM o TGI.
- Latencia y throughput: no disponibles; la model card menciona sondas de decodificación en CPU en build.json, pero sin cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq3-s | 26,1 mil millones | no disponible | sin benchmarks publicados | Apache 2.0 | 1 descarga, 0 likes en el Hub |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF de referencia para la asignación IQ3_S |
| Ash-Eriga/Inkling-2-Mini-Thinkingless | no disponible | no disponible | no disponible | no disponible | checkpoint base de Thinkingless |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | no disponible | checkpoint base v3.1 con cambios Prime |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | modelo original |

## Limitaciones y advertencias
- Artefacto experimental privado: la model card lo etiqueta como "Private experimental 3.5 bpw GGUF"; con 1 descarga y 0 likes, no ha sido validado por la comunidad.
- Requisito de versión: necesita un llama.cpp reciente que soporte `inkling2_loop` y `Q2_0`; versiones anteriores no cargarán el modelo correctamente.
- No aplicar adaptadores: la model card advierte de que Thinkingless y Prime ya están incluidos y no se debe volver a aplicar ninguno.
- Razonamiento no eliminado: Thinkingless sigue generando tokens de razonamiento pese a su nombre.
- Sin benchmarks: no existen mediciones publicadas de tasa de rechazo, bucleo, calidad general ni velocidad, y las muestras de error de expertos no permiten saber cuánto del comportamiento de Prime sobrevive.
- Seguridad: la model card advierte de que las salidas pueden ser inseguras y recomienda mantener desactivada la ejecución automática de herramientas.
- Idiomas y contexto: no disponibles, lo que impide evaluar riesgos de idioma o saturación de ventana.
- Licencia: Apache 2.0 según el Hub y la model card, favorable para uso comercial, aunque el carácter experimental del artefacto desaconseja su uso en producción sin validación propia.
- Alucinación y sesgos: no hay datos disponibles; al tratarse de una cuantización de 3,5 bpw, es esperable cierta degradación frente al modelo original, pero su magnitud no está medida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PurpleYoba/inkling-2-mini-thinkingless-unbound-v3.1-gsq-rco-iq3-s
- Modelo base Thinkingless: https://huggingface.co/Ash-Eriga/Inkling-2-Mini-Thinkingless
- Modelo base Unbound v3.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/f523e1f2565057066aab4b9c3702e45588db1b40
- Asignación GSQ-RCO GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo original Inkling: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Matriz de importancia (ggml-org): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/blob/0bdc580634ceac4c4d921f452777bf44228de9af/imatrix.gguf
