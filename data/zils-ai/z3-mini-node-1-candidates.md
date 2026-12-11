# zils-ai/z3-mini-node-1-candidates

## Resumen

z3-mini-node-1-candidates es un archivo público de cuerpos candidatos (candidate bodies) que un minero temprano de la red Zils entrenó y envió a evaluación en octubre de 2026. Cada carpeta del repositorio corresponde a un envío tal y como lo recibieron los validadores de la red. El autor, la organización zils-ai, advierte explícitamente de que ninguno de estos artefactos es una release oficial de z3 y de que ninguno se sirve a través de la API de Zils.

El repositorio tiene un carácter marcadamente histórico y de auditoría: sirve para inspeccionar cómo se comportaban los primeros envíos de minería, no para desplegar un modelo en producción. Los pesos suman 4.539.265.536 parámetros en formato safetensors y el repositorio ocupa 163,4 GB, un tamaño desproporcionado respecto al número de parámetros que sugiere la presencia de múltiples checkpoints o artefactos auxiliares empaquetados en el mismo espacio.

La etiqueta de arquitectura declarada es qwen3_5, con código personalizado (custom_code) y la etiqueta decision-model, lo que apunta a un modelo orientado a la toma de decisiones dentro del mecanismo de minería de Zils más que a un modelo conversacional de propósito general. La licencia es Apache 2.0, pero la documentación disponible es mínima y no detalla datos de entrenamiento, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio), con custom_code |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 163,4 GB |
| Uso previsto | decision-model (minería Zils), archivo de candidatos |
| Descargas | 32 |
| Fecha de creacion | 2026-10-23 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta qwen3_5, que sugiere una base derivada de la familia Qwen 3.5, junto con la marca custom_code, que implica que la carga del modelo requiere código propio del autor y no funciona con un transformers estándar sin revisar ese código. No se especifica si se trata de un transformer denso, de una mezcla de expertos o de una variante híbrida; el recuento de 4,54 mil millones de parámetros totales es el único dato cuantitativo fiable.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card se limita a describir el propósito del archivo (envíos de minería de octubre de 2026) y a remitir a la documentación de Zils para entender el proceso de minería. No debe asumirse ningún detalle de entrenamiento más allá de lo aquí indicado.

## Capacidades

- No se documentan capacidades funcionales concretas en la información disponible.
- La etiqueta decision-model sugiere un uso orientado a la toma de decisiones dentro del protocolo de minería de Zils, no a generación de texto libre.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- No se declaran capacidades multilingües ni idiomas soportados.
- No se declaran capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Auditoría de envíos de minería: el repositorio permite reconstruir exactamente qué cuerpos candidatos recibieron los validadores en octubre de 2026 y compararlos con las evaluaciones registradas, útil para investigación sobre incentivos en redes de minería de modelos.
- Análisis forense de checkpoints: al conservar cada envío en su carpeta original, se puede estudiar la evolución de los pesos entre candidatos y detectar patrones de sobreajuste a la función de recompensa.
- Reproducción de evaluaciones: un investigador puede cargar un candidato concreto con el custom_code del autor y replicar el proceso de grading para validar la metodología de los validadores.
- Estudio de arquitecturas derivadas de Qwen 3.5: los checkpoints permiten inspeccionar cómo un minero adaptó una base de 4,54 mil millones de parámetros a una tarea de decisión específica.
- Docencia y divulgación: como ejemplo real de cómo se estructura un archivo de candidatos en un sistema de minería descentralizada, con carpetas por envío y metadatos asociados.
- Referencia para mineros actuales: consultar qué configuración y tamaño de cuerpo se enviaron en la primera hornada sirve de línea base para comparar con los soups semanales actuales de zils-ai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 9 GB solo para pesos (4,54 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 4,5-5 GB; en 4 bits, en torno a 2,5-3 GB, aunque no se confirman cuantizaciones publicadas para este repositorio.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren con holgura la inferencia en FP16; una A100 o H100 es innecesaria para este tamaño salvo para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en FP16 y en tarjetas de 8 GB con cuantización, siempre que el custom_code sea compatible.
- Opciones de despliegue: al requerir custom_code, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI sin adaptación previa; la vía más segura es cargar con transformers y trust_remote_code habilitado tras revisar el código.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| z3-mini-node-1-candidates | ~4,54 mil millones | no disponible | Apache 2.0 | Hugging Face, archivo histórico |
| Qwen 2.5 3B / 7B (referencia de familia) | 3B / 7B | 32K-128K según variante | Apache 2.0 | Hugging Face, ampliamente soportado |
| zils-ai/z3-mini-weekly | no disponible | no disponible | no disponible | Hugging Face, release semanal activa |

La comparación con Qwen 2.5 es solo orientativa por familia arquitectónica declarada; no hay datos de rendimiento que permitan establecer equivalencias reales. Frente a z3-mini-weekly, este repositorio es un archivo congelado y no recibe mantenimiento.

## Limitaciones y advertencias

- No es una release oficial: el propio autor indica que ninguno de estos artefactos es un z3 release ni se sirve por la API de Zils.
- Requiere custom_code: la carga exige confiar en código del autor, con el riesgo de seguridad que ello implica; conviene auditar el código antes de ejecutarlo.
- Documentación mínima: sin datos de entrenamiento, contexto, idiomas ni sesgos, es imposible evaluar su comportamiento fuera del propósito de minería.
- Riesgo de alucinación: no evaluado ni documentado.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un archivo histórico sin garantías, no se recomienda su uso en producción.
- Tamaño del repositorio (163,4 GB) muy superior al esperado para 4,54 mil millones de parámetros, lo que sugiere múltiples checkpoints o artefactos adicionales; hay que revisar el contenido antes de descargarlo completo.
- Sin mantenimiento: la última actualización es de diciembre de 2026 y el contenido corresponde a envíos de octubre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zils-ai/z3-mini-node-1-candidates
- Modelos semanales actuales: https://huggingface.co/zils-ai/z3-mini-weekly
- Organización Zils: https://huggingface.co/zils-ai
- Documentación sobre minería: https://docs.zils.ai
