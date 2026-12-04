# shobsd/Qwen3.5-4B-4bit-mlx

## Resumen

Qwen3.5-4B-4bit-mlx es una cuantización de 4 bits en formato MLX del modelo base Qwen/Qwen3.5-4B, publicada por el usuario shobsd. El modelo original pertenece a la familia Qwen3.5 desarrollada por el equipo Qwen de Alibaba, y esta versión concreta ha sido generada con cuantización afín de 4 bits y tamaño de grupo 64, manteniendo los pesos sin más modificaciones que la propia cuantización. El resultado ocupa 2,4 GB en disco y contiene 4.205.751.296 parámetros según los safetensors reales del repositorio.

La relevancia de esta ficha es acotada: no se trata de un lanzamiento oficial ni de una variante con entrenamiento adicional, sino de un artefacto de despliegue pensado para ejecutar el modelo en hardware Apple mediante MLX. El autor lo publica explícitamente porque su aplicación de estudio offline (sobre el Bhagavad Gita y los Upanishads, ejecutándose íntegramente en un iPad) lo utiliza como verificador de frases, descartando aquellas que sus fuentes no respaldan.

Por tanto, la información disponible sobre arquitectura interna, datos de entrenamiento, benchmarks o capacidades específicas del modelo base no se detalla en la model card de esta cuantización. Esta ficha recoge lo que consta en la información proporcionada y marca como no disponible todo lo que no aparece, sin inferir datos del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, familia transformer; detalles no especificados) |
| Parámetros totales | 4.205.751.296 (4,2 mil millones) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín (affine), tamaño de grupo 64, formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,4 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen/Qwen3.5-4B en la documentación proporcionada: no se especifica si emplea atención estándar, atención lineal, mezcla de expertos o alguna variante híbrida, ni se detalla la composición del dataset de entrenamiento, el número de tokens o si hubo etapas de RLHF o DPO.

Lo único documentado es el proceso de cuantización: los pesos originales de la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B se han convertido a 4 bits con cuantización afín y tamaño de grupo 64 mediante MLX. El autor indica explícitamente que los pesos no han sufrido otras modificaciones. No consta ninguna innovación técnica adicional (decodificación especulativa, atención lineal u otras) más allá de la propia cuantización para ejecución en Apple Silicon.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B (sin detalle específico en la documentación disponible).
- Verificación de frases: el caso de uso declarado por el autor es actuar como comprobador que elimina frases no respaldadas por las fuentes, lo que implica capacidad de comparación semántica y juicio de fidelidad textual.
- Ejecución local en dispositivos Apple mediante MLX (iPad en el caso de uso del autor), sin conexión a red.
- Soporte de tool calling, function calling, agentes, modo thinking, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se enumeran idiomas soportados.

## Casos de uso

- Verificación de fidelidad en aplicaciones de estudio: el modelo se emplea para revisar frases generadas o recuperadas y descartar las que las fuentes originales no respaldan, tal como hace la aplicación del autor sobre el Bhagavad Gita y los Upanishads.
- Aplicaciones offline en iPad y otros dispositivos Apple: al estar cuantizado en 4 bits MLX y ocupar 2,4 GB, puede descargarse tras la instalación y ejecutarse íntegramente en el dispositivo sin depender de servidores.
- Filtrado de contenido en pipelines locales: puede integrarse como paso de validación que marca o elimina afirmaciones no sustentadas antes de mostrarlas al usuario.
- Prototipado rápido en Mac con Apple Silicon: sirve para probar el comportamiento de Qwen3.5-4B en local con un consumo de memoria reducido antes de decidir un despliegue mayor.
- Asistentes de lectura y resumen con control de fuentes: útil en aplicaciones donde el texto de referencia está fijado y se necesita comprobar que las respuestas se ciñen a él.
- Evaluación comparativa de cuantizaciones: al ser una conversión 4-bit de un modelo base identificable, permite medir la pérdida de calidad frente a los pesos originales en tareas de verificación textual.
- Distribución de modelos dentro de apps móviles: el formato MLX y el tamaño del repositorio facilitan empaquetar el modelo como recurso descargable de una aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 2,4 GB en 4 bits; se necesita al menos esa cantidad más el espacio de trabajo para el contexto y el runtime de MLX.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4 y superiores); el autor lo ejecuta en un iPad.
- Cabe en GPU de consumo: sí, en la práctica totalidad de equipos Apple Silicon recientes; no se documenta compatibilidad con GPU NVIDIA o AMD en esta versión MLX.
- Opciones de despliegue: MLX (librería indicada en el repositorio); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shobsd/Qwen3.5-4B-4bit-mlx | 4,2 mil millones | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face (27 descargas) |
| Qwen/Qwen3.5-4B (base) | 4,2 mil millones (según esta conversión) | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | no disponible |

La comparativa se limita al modelo base y a esta conversión, ya que la información proporcionada no incluye datos de rendimiento ni de otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: puede presentar degradación de calidad frente a los pesos originales, especialmente en tareas de razonamiento fino o verificación estricta.
- Solo es utilizable con MLX y hardware Apple; no sirve directamente para despliegues en GPU NVIDIA, servidores x86 o frameworks como vLLM o llama.cpp.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de idioma del modelo base; deben evaluarse por separado a partir de la documentación de Qwen/Qwen3.5-4B.
- No se especifican idiomas soportados, por lo que no puede garantizarse un comportamiento adecuado en castellano sin pruebas propias.
- La licencia Apache 2.0 permite uso comercial, pero la atribución corresponde a los autores originales del modelo base; esta conversión no añade garantías propias.
- El repositorio tiene muy poca tracción (27 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria independiente.
- El caso de uso declarado (verificador de frases en una app de estudio) es específico y no garantiza un rendimiento equivalente en otras tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shobsd/Qwen3.5-4B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base citada: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
