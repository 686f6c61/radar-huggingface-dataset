# safecircleai/vigil

## Resumen

Vigil v1.1.0 es un clasificador de seguridad infantil desarrollado por SafeCircle AI, construido a partir de Laya-multilingual (un encoder mmBERT-base de 322 millones de parámetros) y ajustado completamente sobre datos sintéticos de seguridad infantil. El modelo lee una conversación entre un menor y otra persona y devuelve, en una sola pasada de inferencia (dos pasadas del encoder), qué riesgo muestra de entre siete categorías (grooming, bullying, contenido sexual, aislamiento, información personal, migración de plataforma y amenazas) junto con una puntuación de gravedad. La salida son números (probabilidad por categoría y score de severidad), no texto, lo que elimina problemas de parseo o salidas malformadas.

Es relevante porque representa un enfoque discriminativo y ligero frente a los modelos generativos de moderación: el checkpoint se distribuye en safetensors, GGUF (f16 y Q8_0) y LiteRT/TFLite para Android, lo que permite despliegue en dispositivo. Sin embargo, el propio autor lo etiqueta como checkpoint de investigación, no listo para moderación en producción: se entrenó y evaluó únicamente con conversaciones sintéticas o escritas a mano, nunca con conversaciones reales de menores, y no se ha probado en un teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base) con cabeza de decisión tipada de 2 capas, type embedding y scorer |
| Parametros totales | 322 millones (encoder base Laya-multilingual) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (entrada `[2, 512]` en el grafo LiteRT) |
| Tipos de cuantizacion | fp32 (LiteRT/TFLite), f16 (GGUF, 659 MB), Q8_0 (GGUF, 542 MB) |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | SafeCircle Research License (SRL-1.0); uso comercial prohibido sin permiso escrito. Base: Apache-2.0 (Laya) y MIT (mmBERT) |
| Formato de pesos | safetensors (PyTorch), GGUF (f16, Q8_0), TFLite/LiteRT (fp32) |
| Pipeline | text-classification |
| Tamano del repo | 6.3 GB |
| Modelo base | convaiinnovations/laya-multilingual |
| Libreria | laya |

## Arquitectura y entrenamiento

Vigil parte de Laya-multilingual, un encoder mmBERT-base de 322 millones de parámetros, y lo ajusta completamente sobre datos sintéticos de seguridad infantil de SafeCircle. Sobre el encoder se añade una cabeza de decisión de 2 capas con type embedding y un scorer que produce, en dos pasadas del encoder, una distribución de probabilidad sobre siete categorías de riesgo y una puntuación de gravedad. El modelo funciona como un clasificador de decisión tipada: formula dos preguntas fijas (una elección de 8 vías para la categoría y una puntuación de severidad) y devuelve números calibrados mediante temperaturas por categoría y umbrales de operación definidos en `thresholds.json`.

La versión v1.1.0 es un reentrenamiento con más datos sintéticos respecto a v1.0.0, que sigue disponible en la etiqueta `v1.0.0`. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; la información disponible indica únicamente que el entrenamiento y la evaluación se realizaron con conversaciones sintéticas o escritas a mano, sin conversaciones reales de menores. El checkpoint incluye el tokenizador compacto BPE (9 MB) para uso en dispositivo y un helper `run_vigil.py` que aplica los umbrales sobre la salida del runtime.

## Capacidades

- Clasificación de conversaciones en siete categorías de riesgo: grooming, bullying, contenido sexual, aislamiento, información personal, migración de plataforma y amenazas.
- Puntuación de gravedad por conversación (score numérico y nivel: none, low, medium, high).
- Salida numérica calibrada (probabilidad por categoría y severidad), sin texto que parsear ni posibilidad de salida malformada.
- Clasificación en una sola pasada de inferencia (dos pasadas del encoder).
- Soporte multilingüe limitado a inglés y español.
- Ejecución en dispositivo mediante LiteRT/TFLite (Android) y GGUF con runtime Laya.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderación de chats en plataformas infantiles: el modelo clasifica conversaciones multi-turno de hasta 512 tokens y devuelve probabilidades por categoría y severidad, lo que permite priorizar revisiones humanas según el score en lugar de revisar todo el tráfico.
- Detección de grooming en mensajería: con umbrales por categoría definidos en `thresholds.json`, el modelo marca conversaciones con patrones de grooming (como el ejemplo de la model card, con probabilidad 0.9646) para escalado a un revisor humano.
- Filtrado previo en aplicaciones de chat para menores: al ser un encoder de 322M parámetros con exportación LiteRT/TFLite de 1.29 GB en fp32, puede integrarse en el flujo de una app Android para señalizar conversaciones sospechosas antes de enviarlas a un backend.
- Investigación en seguridad infantil: el checkpoint y los datos sintéticos permiten reproducir experimentos de detección de riesgos y comparar enfoques discriminativos frente a modelos generativos como Horizon.
- Evaluación de pipelines de moderación: la salida numérica calibrada y los umbrales configurables facilitan medir tasas de falsos positivos y falsos negativos en conjuntos de prueba propios.
- Detección de migración de plataforma e intercambio de información personal: las categorías específicas permiten alertar sobre intentos de llevar la conversación a canales privados o de recabar datos del menor.
- Despliegue en entornos con recursos limitados: las versiones GGUF (f16 de 659 MB, Q8_0 de 542 MB) permiten ejecución local en CPU o Metal en macOS/Linux mediante el fork de llama.cpp con runtime Laya.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que, con los umbrales de distribución, el modelo marca aproximadamente el 10% de conversaciones inofensivas, y que respecto a v1.0.0 muestra más conversaciones de alto riesgo con severidad más baja y detecta menos revelaciones de autolesión. También incluye un `litert/report.json` con fidelidad y latencia de la exportación LiteRT frente a PyTorch, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño de pesos: f16 en GGUF ocupa 659 MB, Q8_0 ocupa 542 MB y el grafo LiteRT fp32 ocupa 1.29 GB; el checkpoint PyTorch en safetensors se distribuye dentro de un repo de 6.3 GB.
- GPU recomendadas: no disponible. El modelo es un encoder de 322M parámetros, por lo que en principio cabe en GPU de consumo, pero no se han publicado requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no hay confirmación del autor.
- Opciones de despliegue: LiteRT/TFLite para Android; GGUF solo con el fork `Clauszy/llama.cpp` en el commit `ffc55c93` (no compatible con llama.cpp upstream, `llama-cli`, `llama-server` ni Ollama); checkpoint PyTorch con la librería `laya` (`laya.Agent`).
- Latencia y throughput estimados: no disponible; la model card menciona un `litert/report.json` con latencia de la exportación LiteRT, pero no se incluyen cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vigil v1.1.0 | 322M (encoder mmBERT) | 512 tokens | Clasificador discriminativo de 7 riesgos + severidad | SafeCircle Research License (uso comercial prohibido sin permiso) | Hugging Face, safetensors/GGUF/TFLite |
| Horizon (SafeCircle) | no disponible | no disponible | Modelo generativo de seguridad infantil | no disponible | Hugging Face (`safecircleai/horizon-full`) |
| Laya-multilingual (base) | 322M | no disponible | Encoder mmBERT-base multilingüe | Apache-2.0 | Hugging Face (`convaiinnovations/laya-multilingual`) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está listo para moderación en producción.
- Entrenamiento y evaluación solo con conversaciones sintéticas o escritas a mano; nunca con conversaciones reales de menores.
- No se ha probado en un teléfono, pese a incluir exportación LiteRT.
- Con los umbrales de distribución marca aproximadamente el 10% de conversaciones inofensivas (falsos positivos).
- Respecto a v1.0.0, muestra más conversaciones de alto riesgo con severidad más baja y detecta menos revelaciones de autolesión.
- Riesgo de sesgo y alucinación: no disponible; al ser un clasificador numérico no genera texto, pero la calibración de probabilidades y severidad depende de los datos sintéticos.
- Idiomas limitados a inglés y español; contexto máximo de 512 tokens, insuficiente para conversaciones muy largas.
- Licencia SRL-1.0: uso comercial prohibido sin permiso escrito; los pesos derivan de datos de entrenamiento con licencia de investigación de SafeCircle. Las partes base mantienen Apache-2.0 (Laya) y MIT (mmBERT).
- Los GGUF no funcionan con llama.cpp upstream ni con Ollama; requieren el fork `Clauszy/llama.cpp` en el commit `ffc55c93`, no afiliado a SafeCircle.
- La versión Q8_0 es ligeramente menos fiel que f16 según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/safecircleai/vigil
- Licencia SafeCircle Research License: https://huggingface.co/safecircleai/vigil/blob/main/LICENSE-SAFECIRCLE.md
- Modelo base Laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelos generativos Horizon: https://huggingface.co/safecircleai/horizon-full
- Fork de llama.cpp con runtime Laya: https://github.com/Clauszy/llama.cpp (commit `ffc55c93bc33c1935983c0177375669bf0d7de35`)
- PR de referencia en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/29363 (cerrado, nunca fusionado)
- Contacto legal: legal@safecircle.tech
