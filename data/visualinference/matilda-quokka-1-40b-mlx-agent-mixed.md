# VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed

## Resumen

Matilda-Quokka-1-40B-MLX-Agent-Mixed es una conversión cuantizada en formato MLX del modelo base Maincode/Matilda-Quokka-1-40B, realizada de forma independiente por VisualInference. Se trata de un build híbrido de precisión mixta (3/4/6 bits) calibrado sobre una sesión sintética de programación, pensado para ejecutar el modelo en Apple Silicon mediante MLX-LM. El modelo base emplea una arquitectura híbrida con 72 bloques Gated DeltaNet y 24 bloques de atención completa, lo que reduce el coste de memoria del estado recurrente frente a un transformer clásico.

La relevancia de este build radica en que ofrece un equilibrio medido entre tamaño de pesos (19,00 GiB de payload, 4,17 bits por parámetro) y fidelidad respecto al modelo en BF16, con métricas de divergencia KL y acuerdo top-1 publicadas frente a las variantes 3-bit, 4-bit, 5-bit, 6-bit y 8-bit del mismo autor. Está orientado a cargas de trabajo de agentes y tool calling, con soporte de plantilla de chat, modo de razonamiento configurable y llamadas a herramientas estructuradas.

El modelo se distribuye bajo licencia Apache 2.0 y requiere cargar código personalizado (`quokka.py`) para aplicar el Relay en FP32 tras la capa 43. No se han publicado datos sobre idiomas soportados ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 72 bloques Gated DeltaNet + 24 bloques de atención completa (modelo base Quokka) |
| Parametros totales | No disponible (el nombre indica 40B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (límite upstream; el autor advierte que no es una recomendación de memoria) |
| Tipos de cuantizacion | MLX affine con grupos de 64; mezcla 3/4/6 bits (162 matrices feed-forward a 3 bits, 126 a 4 bits, claves y valores de atención completa a 6 bits, resto a 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (payload de 19,00 GiB, 4,17 bits por parámetro con metadatos) |

## Arquitectura y entrenamiento

El modelo base Maincode/Matilda-Quokka-1-40B combina 72 bloques Gated DeltaNet con 24 bloques de atención completa. El cargador MLX aplica un Relay en FP32 tras la capa de índice cero 43, un componente que el port necesita para reproducir el comportamiento del modelo original. La conversión mantiene sin cuantizar el Relay, las proyecciones pequeñas a/b de DeltaNet, las convoluciones y los parámetros de normalización; además transpone los filtros de convolución depthwise y pliega offsets unitarios en las escalas de RMSNorm en FP32.

La cuantización es de precisión mixta y se calibró midiendo errores de salida de MLP en 255 posiciones de asistente dentro de una transcripción de 1.950 tokens. Mediante programación dinámica se asignaron 3 bits a 162 matrices feed-forward y 4 bits a 126, mientras que las claves y valores de atención completa usan 6 bits. El autor publica métricas de divergencia KL media sobre el vocabulario completo frente a BF16 (0,026180 en respuestas cortas y 0,001857 en la traza de herramientas) y un acuerdo top-1 del 100,0 % en la traza de herramientas. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat y modo de razonamiento configurable (`reasoning_effort`, con valores como `low` y `xhigh`).
- Razonamiento de varios pasos con presupuesto de pensamiento ajustable mediante `enable_thinking`.
- Soporte de tool calling y function calling con argumentos en formato de diccionario y retorno de resultados con rol `tool`.
- Capacidad de agente multi-turno: el autor verificó una simulación de seis turnos con caché y decodificación greedy.
- Resolución de tareas de código, matemáticas básicas, manipulación de intervalos, traducción y seguimiento de instrucciones sobre ficheros y rutas.
- Capacidades multilingües: no disponibles como dato formal; en las pruebas de humo se tradujo un saludo a español y chino.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de programación en local sobre Apple Silicon: el build está calibrado para sesiones de código y soporta tool calling estructurado, por lo que puede integrarse en un bucle de agente que lea ficheros, ejecute herramientas y devuelva resultados con rol `tool` en un Mac con 36 GiB o más de memoria unificada.
- Asistente de edición de repositorios: con la ventana de contexto de 262.144 tokens del modelo base y una caché KV de 96 KiB por token en BF16, puede mantener el contexto de un repositorio mediano en una única sesión, siempre que la memoria disponible lo permita.
- Automatización de tareas de refactorización y análisis estático: el modelo resolvió tareas de fusión de intervalos solapados y de selección de tests nombrados en un fichero, lo que lo hace adecuado para pipelines que generan parches y verifican resultados.
- Traducción y localización de mensajes cortos: aunque no hay datos formales de idiomas, las pruebas de humo incluyeron traducción de saludos a español y chino, útil para prototipos de localización.
- Simulación de conversaciones multi-turno con herramientas: el autor validó una simulación de seis turnos con caché KV, adecuada para evaluar flujos de atención al cliente o asistentes internos antes de desplegar en producción.
- Evaluación comparativa de cuantizaciones: al publicar métricas KL y acuerdo top-1 frente a BF16 para seis variantes, el build sirve como referencia para decidir el equilibrio entre memoria y fidelidad en despliegues MLX.
- Prototipado de razonamiento con presupuesto controlado: el parámetro `reasoning_effort` permite limitar el coste de decodificación en tareas donde no se necesita razonamiento extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de cuantización frente a BF16:

| Build MLX | Pesos (GiB) | Bits por peso | KL corto ↓ | KL herramientas ↓ | Acuerdo top-1 herramientas |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5 % |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0 % |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0 % |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7 % |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0 % |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0 % |

KL es la divergencia media sobre el vocabulario completo frente a BF16 en nats por posición muestreada. El diagnóstico corto usa 136 posiciones de respuestas de código, matemáticas, Git y JSON; el de herramientas muestrea 384 posiciones de asistente en una sesión de repositorio de 16.522 tokens. El autor advierte que el acuerdo top-1 no es una tasa de éxito de tarea y que los resultados reales de agente pueden diferir.

Rendimiento medido en un M5 Max de 36 GiB:

| Caché KV | Contexto final | Pico de asignación MLX | Tokens/s en decodificación |
|---|---:|---:|---:|
| BF16 | 19.343 | 22,11 GiB | 15,8 |
| 8-bit | 19.343 | 21,31 GiB | 13,7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: payload de pesos de 19,00 GiB; el autor indica que hay que añadir memoria para el sistema operativo, aplicaciones, caché y buffers temporales.
- Caché de atención en BF16 a batch 1: 96 KiB por token, aproximadamente 1,5 GiB a 16.384 tokens y 3 GiB a 32.768 tokens.
- Estado recurrente de DeltaNet: unos 216 MiB más buffers de convolución.
- Medición real: pico de asignación MLX de 22,11 GiB con caché BF16 y 21,31 GiB con caché de 8 bits en un M5 Max de 36 GiB con contexto de 19.343 tokens.
- GPU recomendadas: Apple Silicon con MLX-LM; el autor probó las pruebas de humo en una NVIDIA H200, pero el despliegue previsto es Apple Silicon. No se proporcionan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 36 GiB de memoria unificada según las mediciones publicadas; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: MLX-LM 0.32.2 con MLX 0.32.5 y Transformers 5.27.1, con `trust_remote_code=True`; otros front ends pueden requerir soporte nativo de Quokka.
- Latencia y throughput: 15,8 tokens/s en decodificación con caché BF16 y 13,7 tokens/s con caché de 8 bits en el M5 Max de 36 GiB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única comparativa disponible es interna, entre las variantes de cuantización del mismo modelo:

| Variante | Pesos (GiB) | Bits por peso | KL corto ↓ | KL herramientas ↓ | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5 % |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0 % |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0 % |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7 % |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0 % |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0 % |

## Limitaciones y advertencias

- Las pruebas de humo del autor no establecen paridad con benchmarks ni fiabilidad sostenida de agente; son solo comprobaciones básicas.
- La calibración se realizó sobre una única transcripción sintética de 1.950 tokens y se evaluó con una única traza de herramientas; el propio autor señala que la evidencia es limitada para otras cargas de trabajo.
- El control con asignaciones de bits barajadas fue mejor en respuestas cortas y en el último cuarto de posiciones de herramientas, lo que indica que la asignación por programación dinámica no domina en todos los regímenes.
- Requiere cargar código personalizado (`quokka.py`) con `trust_remote_code=True`; el autor recomienda revisar el cargador antes de habilitarlo.
- El límite de contexto de 262.144 tokens no es una recomendación de memoria: a 96 KiB por token en BF16, el coste de caché crece linealmente y supera la memoria de muchos equipos.
- Otros front ends distintos de MLX-LM pueden no soportar la arquitectura Quokka sin implementación nativa.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Cargador MLX (quokka.py): https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed/blob/main/quokka.py
- Variante 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Variante 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Variante 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Variante 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Variante 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
