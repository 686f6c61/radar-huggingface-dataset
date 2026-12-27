# vllm-sr/mobius-1

## Resumen
MOBIUS-1 (vllm-sr/mobius-1) es el primer modelo de la familia MOBIUS 1.0, unos "modelos de decisión" de fundamento abierto desarrollados por vllm-sr. En lugar de generar texto token a token, el modelo lee una entrada (texto o JSON, imágenes, vídeos o PDF) y responde simultáneamente a hasta 4.096 preguntas de decisión, devolviendo en cada caso la opción elegida junto con su probabilidad calibrada.

Se trata de un modelo multimodal de aproximadamente 28,4B de parámetros: un modelo de lenguaje de 26,51B, una torre de visión con su adaptador y un módulo de lectura (readout) de 1,7M parámetros que sustituye a la cabeza LM clásica. Soporta una longitud de contexto de 65.536 posiciones y se distribuye bajo licencia Apache-2.0 en formatos BF16, FP8 e INT4.

Su relevancia radica en que cubre tareas de clasificación, extracción, verificación, detección de PII, relaciones entre entidades, detección de objetos y seguimiento en vídeo sin necesidad de ajuste fino ni de plantillas de prompt, devolviendo probabilidades calibradas (ECE de 0,03 en la mitad reservada del conjunto público).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal (LLM + torre de visión + adaptador + readout de 1,7M parámetros en lugar de la cabeza LM); tipo exacto de transformer no disponible |
| Parámetros totales | ~28,4B (LLM de 26,51B, torre de visión y adaptador, readout de 1,7M); cada extensión añade ~0,1B (relación ~0,3B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 posiciones (entrada y pregunta más larga) |
| Tipos de cuantización | BF16 (repositorio principal), FP8 e INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento
MOBIUS-1 es un modelo multimodal que combina un modelo de lenguaje de 26,51B de parámetros con una torre de visión y un adaptador, más un módulo de lectura de 1,7M de parámetros que sustituye a la cabeza LM convencional. El modelo no genera texto: realiza una lectura única de la entrada y responde a las preguntas de decisión con probabilidades. Las preguntas del núcleo (Choice, Yes/No y Score) las responde el modelo base; las extensiones (Extract, Span, Verify, Relation, Box y Track) se leen en una segunda pasada y cada una dispone de su propio adaptador y cabezas, de modo que cargar extensiones no altera las respuestas del núcleo.

La entrada puede ser texto o JSON, imágenes de hasta 1,6 megapíxeles (hasta 64 por petición), vídeos de hasta 10 minutos y PDF de hasta 50 páginas (las páginas se leen como imagen junto con su capa de texto). El modelo responde hasta 4.096 preguntas por petición con el runtime vLLM-SR (hasta 128 por llamada a `model.decide()`). No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades
- Decisiones de tipo Choice (hasta 255 opciones), Yes/No y Score (hasta 10 niveles) con probabilidad por opción.
- Extracción de campos normalizados (texto, número o fecha) con posición y probabilidad.
- Etiquetado de menciones (Span) con etiqueta, posición y probabilidad.
- Verificación de respuestas contra una fuente, indicando las palabras no respaldadas.
- Clasificación de relaciones entre entidades entre 96 tipos posibles (o ninguno).
- Detección de objetos mediante cajas delimitadoras en imágenes y páginas de PDF.
- Seguimiento de objetos en vídeo (una caja por momento muestreado).
- Procesamiento de texto, JSON, imágenes, vídeo (hasta 10 minutos) y PDF (hasta 50 páginas).
- Probabilidades calibradas (ECE de 0,03 en la mitad reservada del conjunto público).
- Extensibilidad mediante extensiones con adaptador y cabezas propias, congelado el núcleo.
- Capacidades orientadas a guardarraíles (content-safety), detección de PII y detección de alucinaciones.
- No se ha documentado de forma explícita soporte de tool calling, uso de agentes ni capacidades multilingües.

## Casos de uso
- Enrutamiento de modelos: clasificar cada consulta entre opciones predefinidas (Choice, hasta 255) con probabilidad por opción para dirigirla al modelo adecuado.
- Guardarraíles y seguridad de contenido: preguntas Yes/No y Score sobre contenido sensible, con probabilidad calibrada para fijar umbrales.
- Evaluación de IA y señales de recompensa: Score sobre respuestas generadas (calidad, riesgo, urgencia) en pipelines de RL o evaluación automática.
- Verificación frente a fuentes y grounding para RAG: Verify comprueba si una respuesta está respaldada por su documento y señala las palabras no soportadas.
- Inteligencia documental: Extract y Span sobre texto de PDF para obtener valores normalizados (importes, fechas) y menciones etiquetadas.
- Privacidad y cumplimiento: detección de PII mediante Span sobre textos y PDF, con probabilidad por mención.
- Grafos de conocimiento: Relation entre dos entidades con 96 tipos y probabilidad, útil para extracción estructurada.
- Visión y vídeo: Box para localizar descripciones en imágenes o páginas de PDF y Track para seguir objetos en vídeos de hasta 10 minutos.
- Búsqueda y ranking: Score para ordenar resultados según niveles definidos en palabras.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Jev Decision Index (edición 0.3, suite pública) | 74,02 ± 0,48 | Medición en la mitad reservada que no vio ninguna elección de modelo |
| Decision Bench (bench-v4) | 95,14% (1.019/1.071) | Medido con el propio arnés de Decision Bench a través de la API pública; primer puesto de 62 |
| ECE (calibración) | 0,03 | Mitad reservada del conjunto público |

Rendimiento documentado: 1.024 respuestas en 2,7 segundos en una GPU AMD Instinct, sin generación de texto.

## Requisitos de hardware
- El tamaño del repositorio es de 60,8 GB (BF16); las variantes FP8 e INT4 reducen los requisitos de memoria. No se ha publicado una cifra oficial de VRAM por cuantización.
- Con ~28,4B de parámetros, la inferencia en BF16 requiere más de 56 GB de VRAM; FP8 e INT4 permiten desplegarlo en GPU de menor memoria.
- GPU recomendadas: AMD Instinct (rendimiento reportado de 1.024 respuestas en 2,7 s); GPU tipo A100/H100 de 80 GB para BF16. No disponible si cabe en GPU de consumo concretas.
- El runtime recomendado por el autor es vLLM-SR; se integra con transformers (custom_code). No se ha documentado compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: 1.024 respuestas en 2,7 s en una GPU AMD Instinct (con el runtime vLLM-SR).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 | ~28,4B | 65.536 | Decisiones con probabilidad, multimodal (texto, imagen, vídeo, PDF) | Apache-2.0 | Hugging Face, Space, API gratuita |
| Modelos de clasificación/clasificación zero-shot (p. ej. encoders tipo BERT) | No disponible | No disponible | Clasificación de texto | No disponible | No disponible |
| LLM generativos multimodales de tamaño similar | No disponible | No disponible | Generación de texto | No disponible | No disponible |

No se han proporcionado datos comparativos con modelos concretos en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el modelo no genera texto y devuelve probabilidades calibradas, pero la precisión de cada decisión depende del umbral y de la tarea; no hay datos independientes de sesgo o error fuera de los benchmarks citados.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingüe.
- Límites de entrada: imágenes de hasta 1,6 megapíxeles y 64 por petición; vídeos de hasta 10 minutos; PDF de hasta 50 páginas; hasta 4.096 preguntas por petición (128 por llamada a `model.decide()`).
- Extensiones: cada extensión añade ~0,1B de parámetros (relación ~0,3B) y las extensiones se leen en una segunda pasada.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantía; no se han documentado restricciones adicionales.
- El modelo requiere el código personalizado de transformers (custom_code) y, para el máximo rendimiento, el runtime vLLM-SR; la compatibilidad con otras herramientas de despliegue no está documentada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vllm-sr/mobius-1
- Space de demostración: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Colección MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Variante FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Variante INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
