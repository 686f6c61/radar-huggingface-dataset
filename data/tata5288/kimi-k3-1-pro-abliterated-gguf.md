# tata5288/Kimi-K3.1-Pro-Abliterated-GGUF

## Resumen

Kimi-K3.1-Pro-Abliterated-GGUF es una exportación en formato GGUF del modelo `yetalabs/Kimi-K3.1-Pro-abliterated`, publicada por el usuario tata5288. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas del espacio de activaciones) del modelo Kimi-K3.1-Pro, convertida con llama.cpp mediante el tipo de modelo `KimiK31Model` y preservando los pesos de los expertos en formato nativo MXFP4. El resultado es un modelo sin censura alineada, orientado a usos donde el filtrado por defecto resulta limitante.

El repositorio ocupa 210,5 GB y está dividido en shards de 45 GB o menos, lo que facilita su descarga y despliegue en infraestructuras con almacenamiento fragmentado. Incluye además un proyector multimodal (`mmproj-Kimi-K3.1-Pro-Abliterated-BF16.gguf`, 863 MB), lo que indica soporte de entrada de visión en el modelo original. La cuantización empleada es MXFP4 nativa para los expertos MoE, con un tamaño medio de aproximadamente 4,49 bits por peso (BPW).

La relevancia de esta ficha radica en que documenta una variante no oficial de un modelo de gran tamaño, con implicaciones importantes en cuanto a licencia, trazabilidad y seguridad. No hay información pública sobre descargas ni validación por parte de la comunidad (0 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo Kimi K3.1, soportada por llama.cpp mediante `KimiK31Model` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativa (~4,49 BPW) para pesos de expertos; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF dividido en shards de <=45 GB; mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE), según se deduce del uso de pesos MXFP4 nativos para los expertos y del identificador `KimiK31Model` en llama.cpp. La variante "abliterated" implica una modificación post-entrenamiento orientada a eliminar la dirección de rechazo en el espacio de activaciones, técnica habitual para producir modelos sin censura alineada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La conversión a GGUF se realizó con llama.cpp, manteniendo los pesos de los expertos en MXFP4 (aproximadamente 4,49 bits por peso) en lugar de recuantizarlos a formatos como Q4_K_M, lo que preserva mejor la fidelidad respecto al modelo original a costa de un mayor tamaño en disco. El repositorio incluye un proyector multimodal BF16 de 863 MB, lo que confirma que el modelo base incorpora capacidades de visión. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo Kimi-K3.1-Pro.
- Procesamiento de imágenes mediante el proyector multimodal incluido (`mmproj`), lo que habilita tareas de visión-lenguaje.
- Modo sin censura alineada: la variante abliterated elimina los rechazos por defecto, lo que permite generar contenido que el modelo original bloquearía.
- Soporte de conversación multi-turno (implícito en la arquitectura, aunque no se documenta la longitud de contexto).
- No se dispone de información verificada sobre tool calling, function calling, agentes o multi-step reasoning en la documentación proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento generativo, comparando respuestas con el modelo original.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que requiera temáticas que los modelos alineados suelen rechazar, en entornos controlados.
- Análisis de imágenes en flujos de trabajo locales: el proyector multimodal permite describir o extraer información de imágenes sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: al conservar MXFP4 nativo, sirve para medir la degradación de calidad frente a otras cuantizaciones GGUF del mismo modelo base.
- Despliegue en infraestructura propia con llama.cpp: al estar dividido en shards de <=45 GB, se puede distribuir en clústeres con almacenamiento fragmentado y servirse con llama.cpp u Ollama.
- Estudio de sesgos y comportamientos no filtrados: útil para auditar qué tipo de contenido emerge cuando se eliminan las capas de rechazo, con fines de investigación en seguridad.
- Prototipado de asistentes multimodales sin restricciones de contenido en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño en disco: 210,5 GB en total, dividido en shards de 45 GB o menos.
- VRAM estimada para inferencia: al menos ~210 GB si se carga completo en memoria; con offloading parcial a CPU es posible reducir el requisito, a costa de latencia.
- GPU recomendadas: configuraciones multi-GPU con A100 80 GB (3 o más unidades) o H100 80 GB; no cabe en una única GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en ninguna GPU de consumo individual; requeriría offloading masivo a RAM del sistema.
- Opciones de despliegue: llama.cpp (soporte nativo del tipo `KimiK31Model`), Ollama (si admite el formato), y potencialmente servidores compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-Abliterated-GGUF (este) | no disponible | no disponible | no disponible | GGUF MXFP4 | Variante no oficial, sin validación comunitaria |
| yetalabs/Kimi-K3.1-Pro-abliterated | no disponible | no disponible | no disponible | safetensors (presumiblemente) | Modelo base del que deriva esta conversión |
| Kimi-K3.1-Pro (original) | no disponible | no disponible | no disponible | no disponible | Modelo original alineado, sin eliminar rechazos |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, lo que impide confirmar si se permite uso comercial; debe verificarse en el repositorio del modelo base antes de cualquier despliegue en producción.
- Al ser una variante "abliterated", el modelo puede generar contenido dañino, ofensivo o inexacto con mayor facilidad que el original; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la ausencia de benchmarks publicados.
- Sin descargas ni likes registrados: no hay evidencia de validación por parte de la comunidad ni de que la conversión GGUF sea correcta en todos los casos.
- El tamaño de 210,5 GB y la necesidad de múltiples GPUs de datacenter limitan su uso a infraestructuras especializadas.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su integración.
- La trazabilidad es limitada: el autor de la conversión es un usuario individual, no el equipo original del modelo.
- El uso de MXFP4 nativo puede no ser compatible con todas las versiones de llama.cpp; conviene verificar la versión mínima requerida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tata5288/Kimi-K3.1-Pro-Abliterated-GGUF
- Modelo base: https://huggingface.co/yetalabs/Kimi-K3.1-Pro-abliterated
- llama.cpp (herramienta de conversión): https://github.com/ggerganov/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
