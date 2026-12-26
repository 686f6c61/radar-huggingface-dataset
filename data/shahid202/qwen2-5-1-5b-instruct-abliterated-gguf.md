# shahid202/Qwen2.5-1.5B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-abliterated-GGUF es una reedición en formato GGUF del modelo Qwen2.5-1.5B-Instruct-abliterated, una variante "abliterated" (sin las direcciones de rechazo del modelo original) del Qwen2.5-1.5B-Instruct de Alibaba. El repositorio lo publica el usuario shahid202 y las cuantizaciones estáticas proceden del trabajo de mradermacher sobre el modelo base de huihui-ai.

El modelo resuelve el problema de disponer de un asistente conversacional de 1.500 millones de parámetros con rechazo reducido, ejecutable en hardware muy modesto mediante llama.cpp u Ollama. Su relevancia radica en el tamaño: con cuantizaciones desde 0,8 GB permite inferencia local en CPU o en GPU de gama baja, algo útil para prototipado rápido, entornos sin GPU y pruebas de filtrado de contenido.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio; no se dispone de información sobre la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks del modelo abliterated.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; detalles no disponibles) |
| Parametros totales | 1.543.714.304 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0_4_4, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus, jpn, kor, vie, tha, ara |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parámetros. Sobre esa base se aplicó la técnica de abliteration, que elimina o atenúa las direcciones en el espacio de activaciones asociadas al rechazo de peticiones, dando lugar a huihui-ai/Qwen2.5-1.5B-Instruct-abliterated. Posteriormente, mradermacher generó cuantizaciones estáticas en formato GGUF, que son las que redistribuye este repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre posibles innovaciones técnicas del proceso de abliteration empleado. La model card tampoco documenta el método de cuantización más allá de los tipos listados y de una referencia a cuantizaciones con imatrix disponibles en otro repositorio de mradermacher.

## Capacidades

- Generación de texto conversacional en modo chat, con etiquetas de plantilla propias de Qwen2.5-Instruct.
- Razonamiento básico y respuesta a instrucciones, con menor tendencia al rechazo que el modelo original gracias a la abliteration.
- Comprensión y generación en 13 idiomas declarados: chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés y árabe.
- Ejecución local en CPU y GPU mediante el formato GGUF y motores compatibles con llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: con cuantizaciones Q4_K_M de 1,1 GB se puede desplegar un chatbot en un portátil sin GPU para validar prompts y flujos de conversación antes de pasar a un modelo mayor.
- Evaluación de filtros de contenido y red teaming: al tratarse de una variante abliterated, sirve para estudiar cómo se comportan los modelos sin rechazo en tareas de moderación y análisis de riesgos.
- Generación de texto en entornos con recursos limitados: aplicaciones embebidas o servidores pequeños donde no cabe un modelo de 7B o superior y se necesita respuesta en español, inglés u otro de los 13 idiomas listados.
- Traducción y parafraseado multilingüe de baja latencia: las cuantizaciones Q5_K_M o Q6_K ofrecen un equilibrio razonable entre calidad y huella de memoria para tareas de reescritura y traducción de textos cortos.
- Experimentación académica sobre abliteration: permite reproducir comparativas entre el modelo original y la variante sin rechazo con un coste computacional mínimo.
- Chat de soporte interno con datos sensibles: al ejecutarse íntegramente en local mediante llama.cpp u Ollama, evita el envío de información a servicios externos.
- Generación de borradores y completado de texto en editores: su tamaño reducido permite integrarlo en plugins locales con tiempos de primera respuesta bajos en GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB con Q2_K, 1,0-1,1 GB con Q4_K_S/Q4_K_M, 1,4 GB con Q6_K, 1,7 GB con Q8_0 y 3,2 GB con f16 (tamaños de fichero indicados en la model card; la VRAM real añade overhead de contexto y del runtime).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente en cuantizaciones Q4-Q6; tarjetas como RTX 3050, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo, aunque en las de gama alta el modelo queda infrautilizado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 2-4 GB de VRAM, y también en CPU con 2-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros motores compatibles con GGUF; el repositorio está etiquetado como endpoints_compatible y usa la librería transformers en los metadatos, aunque los pesos son GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| shahid202/Qwen2.5-1.5B-Instruct-abliterated-GGUF | 1.543.714.304 | No disponible | Apache 2.0 | GGUF | Variante abliterated cuantizada |
| huihui-ai/Qwen2.5-1.5B-Instruct-abliterated | No disponible | No disponible | Apache 2.0 | Safetensors (según repositorio base) | Modelo base sin cuantizar |
| Qwen2.5-1.5B-Instruct | No disponible | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original con rechazo estándar |
| mradermacher/Qwen2.5-1.5B-Instruct-abliterated-i1-GGUF | No disponible | No disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas con imatrix |

## Limitaciones y advertencias

- La abliteration elimina parcialmente los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inseguro con mayor facilidad que el Qwen2.5-1.5B-Instruct original; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación elevado por el tamaño reducido (1.5B) y por la ausencia de datos de evaluación publicados.
- No se dispone de información sobre la longitud de contexto soportada; no debe asumirse la ventana nativa del Qwen2.5 original sin verificar la configuración.
- El rendimiento en idiomas distintos del inglés y el chino no está documentado; los 13 idiomas declarados proceden de los metadatos heredados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye avisos adicionales sobre el proceso de abliteration ni sobre la responsabilidad del contenido generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día; no hay evidencia de validación comunitaria.
- El tamaño del repo (15,1 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shahid202/Qwen2.5-1.5B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-1.5B-Instruct-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen2.5-1.5B-Instruct-abliterated-i1-GGUF
- Cuantizaciones estáticas de referencia: https://huggingface.co/mradermacher/Qwen2.5-1.5B-Instruct-abliterated-GGUF
- Guía de uso de GGUF citada en la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
