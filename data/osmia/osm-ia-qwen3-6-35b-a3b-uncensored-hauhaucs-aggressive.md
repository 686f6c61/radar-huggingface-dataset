# OSMIA/OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive

## Resumen

OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive es una derivacion "uncensored" (abliterated) del modelo multimodal Qwen3.6-35B-A3B, publicada por el usuario OSMIA en Hugging Face y distribuida en formato GGUF. El trabajo de eliminacion de rechazos corresponde a HauhauCS, que documenta 0/465 rechazos en su evaluacion propia. El modelo conserva la arquitectura y capacidades del original: un transformer hibrido con mezcla de expertos (MoE) de 34.660.610.688 parametros totales y aproximadamente 3.000 millones activos por token, con 256 expertos y 8 enrutados por token.

La relevancia practica de esta ficha radica en dos aspectos. Primero, el modelo base es nativamente multimodal (texto, imagen y video) con una ventana de contexto nativa de 262K tokens, lo que lo situa en la gama alta de modelos abiertos de su tamano. Segundo, la variante "Aggressive" elimina los filtros de rechazo del modelo original, lo que interesa a quienes necesitan inferencia sin bloqueos en dominios creativos, de investigacion o de generacion de contenido sensible, pero introduce riesgos legales y de seguridad que se detallan en la seccion de limitaciones.

El repositorio ocupa 247,4 GB e incluye multiples cuantizaciones GGUF (desde IQ2_M de 11 GB hasta Q8_K_P de 44 GB) mas un proyector multimodal `mmproj` en f16 de 899 MB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (MoE): atencion lineal + atencion softmax completa en ratio 3:1, 40 capas |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | Aproximadamente 3B por pasada hacia delante; 256 expertos, 8 enrutados por token |
| Longitud de contexto | 262K tokens nativos |
| Tipos de cuantizacion | GGUF: Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, Q2_K_P, IQ2_M, mas proyector mmproj en f16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base Qwen/Qwen3.6-35B-A3B se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer hibrido que combina capas de atencion lineal con capas de atencion softmax completa en proporcion 3:1, distribuido en 40 capas. La componente MoE cuenta con 256 expertos y enruta 8 por token, lo que da lugar a unos 3B parametros activos sobre un total de 35B, un diseno orientado a reducir el coste computacional por token manteniendo la capacidad representacional. El modelo es nativamente multimodal, con soporte para texto, imagen y video, y el repositorio incluye un proyector `mmproj` en f16 necesario para habilitar la vision en runtimes GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la model card proporcionada. La modificacion de HauhauCS consiste en una ablacion de rechazos (abliteration) sobre los pesos del modelo base: la model card afirma que no se han cambiado datasets ni capacidades y que el comportamiento funcional es "100% del original", unicamente sin rechazos. Las cuantizaciones se generaron con matriz de importancia (imatrix) para preservar calidad sobre pesos abliterados, y las variantes K_P ("Perfect") aplican un perfil de cuantizacion optimizado por modelo que, segun el autor, mejora la calidad en uno o dos niveles de cuantizacion a cambio de un 5-15% mas de tamano de fichero.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (requiere `--jinja` en llama.cpp).
- Razonamiento en modo "thinking" (etiquetas think) y modo sin razonamiento, con ajustes de muestreo recomendados distintos para cada uno.
- Comprension multimodal: entrada de imagen y video junto con texto (pipeline image-text-to-text), mediante el fichero `mmproj`.
- Capacidades multilingues con foco en ingles y chino, y soporte multilingue adicional segun las etiquetas del modelo.
- Generacion de codigo y tareas de precision, con parametros de muestreo especificos recomendados (temperature=0.6, top_p=0.95).
- Conversacion sin rechazos en la variante Aggressive: el autor reporta 0/465 rechazos, aunque pueden aparecer avisos breves heredados del entrenamiento del modelo base.
- No se documenta en la informacion proporcionada soporte explicito de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles donde los modelos alineados suelen rechazar peticiones; la variante Aggressive garantiza que el contenido se genere completo.
- Analisis de imagen y video con contexto largo: gracias a los 262K tokens de contexto y al soporte multimodal, el modelo puede procesar transcripciones, descripciones o secuencias extensas junto a material visual en un unico prompt.
- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para comparar el comportamiento de un modelo base alineado frente a su version abliterada, midiendo tasas de rechazo y deriva de calidad.
- Asistente conversacional en ingles o chino: el modelo mantiene conversaciones multi-turno con contexto muy largo, adecuado para chat de soporte o tutoria en esos idiomas.
- Razonamiento con modo thinking para tareas analiticas: activando el modo de razonamiento con los parametros recomendados (temperature=1.0, top_p=0.95, presence_penalty=1.5) se obtienen cadenas de razonamiento antes de la respuesta final.
- Generacion de codigo en local: con cuantizaciones Q4_K_M o IQ4_XS (19-21 GB) puede ejecutarse en GPU de consumo de gama alta para asistencia de programacion sin depender de la nube.
- Procesamiento de documentos con imagenes: extraccion y descripcion de contenido visual en flujos de digitalizacion, aprovechando el proyector mmproj incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la tasa de rechazo de la variante Aggressive: 0/465.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ2_M ~11 GB, IQ3_M ~15 GB, Q3_K_P ~19 GB, IQ4_XS ~19 GB, IQ4_NL ~20 GB, Q4_K_M ~21 GB, Q4_K_P ~23 GB, Q5_K_P ~28 GB, Q6_K_P ~31 GB, Q8_K_P ~44 GB. Añadir ~899 MB para el proyector mmproj si se usa vision, mas el espacio de cache KV para el contexto elegido (el autor recomienda mantener al menos 128K de contexto para preservar el modo thinking).
- GPU recomendadas: para Q8_K_P se necesita una GPU de 48 GB o superior (A6000, A100 80 GB, H100); para Q4_K_M o IQ4_XS cabe en una RTX 4090 de 24 GB con contexto moderado; para cuantizaciones IQ2/IQ3 cabe en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 12 GB solo con IQ2_M o IQ3_M y contexto reducido.
- Opciones de despliegue: llama.cpp (con flag `--jinja` para la plantilla de chat), LM Studio y cualquier runtime compatible con GGUF. El autor indica compatibilidad con endpoints (etiqueta endpoints_compatible). No se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / ~3B activos (MoE) | 262K | Si (texto, imagen, video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos (MoE) | 262K | Si (texto, imagen, video) | Apache 2.0 | Safetensors en Hugging Face |
| Variante Balanced de HauhauCS | 35B totales / ~3B activos (MoE) | 262K | Si | Apache 2.0 | No disponible aun segun la model card |

La comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE abiertos de ~30B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Aggressive elimina los rechazos del modelo base: puede generar contenido ilegal, danino o sensible sin filtros, lo que traslada al operador la responsabilidad legal y etica de su uso.
- Puede anadir avisos breves (disclaimers) heredados del entrenamiento del modelo base, aunque el contenido completo siempre se genera.
- Riesgo de alucinacion: al ser una modificacion de pesos por abliteracion, no hay datos publicados sobre el impacto en la fidelidad factual; la model card no reporta evaluaciones de calidad tras la ablacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3.6-35B-A3B, no documentados aqui.
- Limitaciones de idioma: el soporte declarado se centra en ingles y chino, con multilingue adicional sin detalle; no se garantiza calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe verificarse y el uso de contenido generado sin filtros puede incumplir normativas locales.
- Caveat de produccion: el widget de compatibilidad de hardware de Hugging Face no reconoce las cuantizaciones K_P y puede mostrar menos ficheros de los existentes; en LM Studio las K_P pueden aparecer como "?" en la columna de cuantizacion (problema solo de visualizacion).
- La vision requiere cargar el fichero `mmproj` junto al GGUF principal; sin el, el modelo solo procesa texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio original de HauhauCS (referenciado en la model card): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Discord del autor: https://discord.gg/SZ5vacTXYf
