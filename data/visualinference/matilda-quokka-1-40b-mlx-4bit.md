# VisualInference/Matilda-Quokka-1-40B-MLX-4bit

## Resumen

Matilda-Quokka-1-40B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de texto Matilda-Quokka-1-40B de Maincode, realizada de forma independiente por VisualInference. El modelo original combina 72 bloques Gated DeltaNet con 24 bloques de atención completa, una arquitectura híbrida de estado recurrente y atención que hereda el patrón de diseños tipo DeltaNet. La versión publicada está pensada para ejecutarse en Apple Silicon mediante MLX-LM.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 40B en equipos con memoria unificada de 36 GiB o superior, algo inviable en BF16 (que requeriría del orden de 80 GiB solo para pesos). El repositorio ocupa 22,2 GB y el payload de tensores pesa 20,62 GiB, con 4,53 bits por parámetro incluyendo metadatos de cuantización. La licencia es Apache 2.0 y el modelo soporta tool calling estructurado y modo de razonamiento configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 72 bloques Gated DeltaNet + 24 bloques de atención completa (según model card del autor de la conversión) |
| Parametros totales | 40B (según el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (límite upstream citado; no es una recomendación de memoria) |
| Tipos de cuantizacion | MLX affine 4-bit con grupos de 64; Relay, proyecciones a/b pequeñas de DeltaNet, convoluciones y normalización sin cuantizar |
| Idiomas soportados | no disponible (la model card menciona pruebas de traducción a español y chino, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere cargador personalizado `quokka.py` con `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida compuesta por 72 bloques Gated DeltaNet y 24 bloques de atención completa. El cargador MLX aplica un Relay en FP32 tras la capa 43 (indexación base cero), un detalle crítico del port que obliga a usar el código personalizado incluido en el repositorio. La conversión transpone los filtros de convolución depthwise y pliega desplazamientos unitarios en las escalas de RMSNorm en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de la conversión no documenta el proceso de entrenamiento original de Maincode. La cuantización se realizó con grupos affine de 64 en MLX, dejando sin cuantizar el Relay, las proyecciones a/b pequeñas de DeltaNet, las convoluciones y los parámetros de normalización.

## Capacidades

- Generación de texto conversacional con plantilla de chat y modo de razonamiento configurable (`reasoning_effort`: xhigh por defecto, low disponible; `enable_thinking` booleano).
- Tool calling estructurado con argumentos en diccionario y retorno de resultados mediante rol `tool`; la model card reporta tres llamadas parseadas en pruebas de humo.
- Razonamiento multi-paso: en pruebas de humo resolvió un problema aritmético corto, fusionó intervalos solapados y siguió una ruta renombrada.
- Traducción: la model card cita pruebas de traducción de un saludo a español y chino.
- Capacidad de agente: en una simulación de seis turnos emitió 14 llamadas a herramientas, reintentó un objetivo de test fallido y recordó un identificador de release original.
- Capacidades multilingües: no documentadas oficialmente; solo evidencia anecdótica de traducción.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes de código en local sobre Apple Silicon: con 20,62 GiB de pesos y caché KV configurable, el modelo se puede usar en un Mac con 36 GiB de memoria unificada para autocompletado, refactorización y explicación de código sin salida a la nube.
- Agentes de repositorio con tool calling: la model card demuestra un flujo de 14 llamadas a herramientas en una sesión de 16.522 tokens; es adecuado para tareas de búsqueda de archivos, ejecución de tests y edición guiada siempre que se use modo thinking.
- Atención al cliente multi-turno: el contexto de hasta 262.144 tokens permite conversaciones largas con historial extenso, aunque en práctica conviene limitar a 8K-16K en portátiles compartidos por consumo de memoria.
- Traducción y localización ligera: útil para traducciones de saludos y textos cortos entre idiomas europeos y asiáticos, con la cautela de que no hay lista oficial de idiomas soportados.
- Procesamiento de documentos largos con razonamiento: el modo thinking con `reasoning_effort` configurable permite tareas de análisis estructurado (JSON, Git, matemáticas) donde se requiere precisión sobre velocidad.
- Automatización de tareas de CI/CD con llamadas a herramientas: el soporte de tool calling con argumentos en diccionario y retorno por rol `tool` facilita integrarlo en pipelines que consultan APIs o ejecutan comandos.
- Prototipado de investigación en arquitecturas híbridas DeltaNet: al ser un port MLX abierto con Apache 2.0, sirve para estudiar el comportamiento de bloques Gated DeltaNet frente a atención completa en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de fidelidad de cuantización frente a BF16 y una tabla de rendimiento en hardware concreto:

| Build MLX | Pesos (GiB) | Bits por peso | Short KL ↓ | Tool KL ↓ | Tool top-1 agreement |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit (este) | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

KL es la divergencia media sobre el vocabulario completo frente a BF16 en nats por posición muestreada; top-1 agreement mide la coincidencia del token más probable, no la tasa de éxito en tareas. El diagnóstico corto usa 136 posiciones de respuestas de código, matemáticas, Git y JSON; el de herramientas muestrea 384 posiciones de asistente en una sesión de repositorio de 16.522 tokens.

Rendimiento medido en un M5 Max de 36 GiB con el build Agent Mixed (no el 4-bit):

| KV cache | Contexto final | Pico de asignación MLX | Decode tokens/s |
|---|---:|---:|---:|
| BF16 | 19.343 | 22,11 GiB | 15,8 |
| 8-bit | 19.343 | 21,31 GiB | 13,7 |

Las tasas excluyen el procesamiento del prompt y se obtuvieron con thinking desactivado en una simulación codiciosa de seis turnos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20,62 GiB de pesos más memoria para el sistema, aplicaciones, caché y buffers temporales. La model card recomienda empezar con 8K-16K de contexto total en portátiles compartidos.
- Caché de atención BF16: 96 KiB por token a batch 1, lo que supone 1,5 GiB a 16.384 tokens y 3 GiB a 32.768 tokens (estimación aritmética).
- Estado recurrente DeltaNet: aproximadamente 216 MiB más buffers de convolución.
- GPU recomendadas: Apple Silicon con memoria unificada (M5 Max de 36 GiB validado en la model card; NVIDIA H200 usado para pruebas de humo con MLX). No se documentan pruebas en RTX 4090 ni A100.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con 32-36 GiB o más; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX-LM 0.32.2 con mlx 0.32.5 y transformers 5.27.1, usando `trust_remote_code=True` y el cargador `quokka.py`. Otros frontends (vLLM, llama.cpp, Ollama, TGI) requerirían soporte nativo de Quokka, no documentado.
- Latencia y throughput: 15,8 tokens/s en decodificación con caché BF16 y 13,7 tokens/s con caché 8-bit en M5 Max de 36 GiB, sin contar el procesamiento del prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-4bit | 40B (no verificado) | 262.144 | Apache 2.0 | Hugging Face, MLX | Este modelo; 20,62 GiB en 4-bit |
| Matilda-Quokka-1-40B (base) | 40B (no verificado) | 262.144 | Apache 2.0 | Hugging Face, Transformers | Referencia BF16; no ejecutable en 36 GiB |
| Matilda-Quokka-1-40B-MLX-Agent-Mixed | 40B (no verificado) | 262.144 | Apache 2.0 | Hugging Face, MLX | 19,00 GiB, 4,17 bits/peso, mejor equilibrio para agentes según la model card |
| Matilda-Quokka-1-40B-MLX-3bit-Mixed | 40B (no verificado) | 262.144 | Apache 2.0 | Hugging Face, MLX | 17,11 GiB, 3,76 bits/peso, mayor divergencia KL |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` y el cargador personalizado `quokka.py`; la model card recomienda revisar el código antes de habilitarlo. Otros frontends pueden necesitar soporte nativo de Quokka.
- Las pruebas de humo son limitadas: no establecen paridad con benchmarks ni fiabilidad sostenida en agentes. Con thinking desactivado, el modelo falló una comprobación directa de fusión de intervalos, fusionando a través de un hueco; se recomienda usar thinking para tareas de razonamiento.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no hay lista oficial; solo evidencia anecdótica de español y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y los avisos incluidos.
- El límite de 262.144 tokens es una cota arquitectónica, no una recomendación de memoria: a 32.768 tokens la caché BF16 añade 3 GiB solo de atención.
- En macOS con memoria compartida, el pico de asignación MLX no incluye otras aplicaciones ni el sistema operativo; en las pruebas en M5 Max ya había swap activo y su actividad aumentó.
- La cuantización 4-bit introduce divergencia frente a BF16 (KL de 0,015411 en el diagnóstico corto); para tareas sensibles puede ser preferible el build de 5 o 6 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Commit del modelo base referenciado: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Cargador personalizado: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit/blob/main/quokka.py
- Variante 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Variante Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Variante 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Variante 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Variante 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
