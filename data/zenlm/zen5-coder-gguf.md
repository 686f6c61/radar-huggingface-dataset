# zenlm/zen5-coder-gguf

## Resumen

Zen 5 Coder (GGUF) es un repositorio de documentación y metadatos de especificación publicado por zenlm, una iniciativa asociada a Hanzo AI, Zoo Labs Foundation y Zoo Network. Aunque su nombre y sus etiquetas lo presentan como un modelo de código en formato GGUF, la propia model card indica que el repositorio no aloja pesos GGUF en la actualidad: solo contiene documentación, sumas SHA256, licencia y aviso de atribución.

El modelo de referencia aguas arriba es Qwen3-Coder-Next, según el archivo NOTICE. Los pesos descargables que el autor enlaza son los de Zen 5 9B en formato MLX de 4 bits, disponibles en el repositorio zenlm/zen5, no en este. Por tanto, este repositorio debe tratarse como una ficha de especificación y trazabilidad, no como un artefacto listo para inferencia.

Su relevancia ahora es limitada pero informativa: sirve para verificar la procedencia y la licencia Apache-2.0 de la familia Zen 5, y para localizar el repositorio correcto donde sí hay pesos. El tamaño del repositorio (159,4 GB) no se corresponde con pesos GGUF publicados según la propia model card, por lo que conviene no asumir que contiene artefactos utilizables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (referencia aguas arriba: Qwen3-Coder-Next) |
| Parametros totales | No disponible en este repositorio (la familia Zen 5 incluye una variante de 9B en MLX 4 bits) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (segun el nombre del repositorio, aunque no se alojan pesos GGUF); MLX 4 bits en zenlm/zen5 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No se alojan pesos en este repositorio; solo documentación, SHA256SUMS, LICENSE y NOTICE |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, el número de parámetros, los datos de entrenamiento ni el proceso de alineación (RLHF, DPO u otro) en la información disponible. La única referencia técnica es que el modelo se vincula aguas arriba con Qwen3-Coder-Next, sin que se detallen las modificaciones aplicadas por zenlm.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal u otras. La model card se limita a describir el propósito del repositorio como contenedor de especificación y metadatos, con verificación de integridad mediante SHA256SUMS y atribución mediante NOTICE.

## Capacidades

- Generación de texto y código: inferida por la denominación "Coder" y la referencia a Qwen3-Coder-Next, aunque no se documenta en este repositorio.
- Razonamiento y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo de pensamiento con etiquetas think, visión, audio): no disponible.
- Verificación de integridad de artefactos: el repositorio publica SHA256SUMS para comprobar digests de ficheros.
- Trazabilidad de licencia y atribución: incluye LICENSE (Apache-2.0) y NOTICE con la referencia aguas arriba.

## Casos de uso

- Auditoría de procedencia y licencia: un equipo legal o de cumplimiento puede consultar NOTICE y LICENSE para confirmar que la familia Zen 5 se distribuye bajo Apache-2.0 y que deriva de Qwen3-Coder-Next, antes de adoptarla en un producto.
- Verificación de integridad en pipelines de suministro: los SHA256SUMS permiten validar que los ficheros asociados a la especificación no han sido alterados, integrándolos en controles de CI.
- Localización del artefacto correcto: un desarrollador que busque pesos GGUF puede comprobar en este repositorio que no existen y redirigirse a zenlm/zen5 para la variante MLX 4 bits, evitando descargas inútiles de 159,4 GB.
- Documentación interna de modelos: los equipos de plataforma pueden usar esta ficha como referencia canónica del estado de publicación (solo documentación) frente a otros repositorios de la misma familia.
- Evaluación preliminar de un modelo de código: aunque sin pesos, la referencia a Qwen3-Coder-Next permite orientar pruebas comparativas con modelos de código de la misma clase antes de decidir una integración.
- Seguimiento de actualizaciones: la fecha de actualización (2026-12-30) permite monitorizar si el autor publica finalmente pesos GGUF, algo relevante para quienes planifican despliegues con llama.cpp u Ollama.
- Formación y divulgación: sirve como ejemplo de repositorio de especificación sin pesos, útil para explicar buenas prácticas de atribución y verificación en el ecosistema open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible para este repositorio, ya que no aloja pesos GGUF.
- GPU recomendadas: no disponibles. Como referencia, la variante Zen 5 9B en MLX 4 bits de zenlm/zen5 está orientada al ecosistema Apple Silicon (MLX), aunque no se especifican requisitos oficiales.
- Ejecución en GPU de consumo: no se puede confirmar para este repositorio; para la variante de 9B en 4 bits sería esperable que cupiera en equipos con memoria unificada de 16 GB o más, pero es una estimación no documentada.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI requieren pesos GGUF o safetensors que aquí no existen; la variante MLX requiere el runtime MLX en macOS con Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| zenlm/zen5-coder-gguf | No disponible | No disponible | Solo documentación | Apache-2.0 | Sin pesos en el repositorio |
| zenlm/zen5 | 9B | No disponible | MLX 4 bits | No disponible en la informacion | Pesos descargables |
| Qwen3-Coder-Next (referencia aguas arriba) | No disponible | No disponible | No disponible | No disponible | Repositorio de referencia citado en NOTICE |

No se dispone de datos suficientes para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos GGUF, pese a su nombre y a las etiquetas; no es utilizable para inferencia directa.
- El tamaño del repositorio (159,4 GB) puede llevar a error sobre su contenido real; la model card indica explícitamente que solo hay documentación y metadatos.
- No se documentan arquitectura, contexto, idiomas, parámetros ni datos de entrenamiento, lo que impide evaluar su idoneidad técnica.
- Riesgo de alucinación y sesgos: no evaluables sin pesos ni benchmarks publicados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe mantenerse la atribución y el NOTICE con la referencia a Qwen3-Coder-Next; conviene revisar las condiciones de la licencia del modelo aguas arriba.
- Antes de producción, es imprescindible verificar en zenlm/zen5 (u otro repositorio) la disponibilidad real de pesos, su licencia concreta y sus requisitos de hardware.
- Los campos de idioma y pipeline figuran como no disponibles, por lo que no se debe asumir soporte multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenlm/zen5-coder-gguf
- NOTICE (atribución y referencia aguas arriba): https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/NOTICE
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/LICENSE
- SHA256SUMS: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/SHA256SUMS
- Pesos Zen 5 9B en MLX 4 bits: https://huggingface.co/zenlm/zen5
- Sitio del autor: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
