# serkanpeker/Trendyol-LLM-8B-T1-GGUF

## Resumen

Trendyol-LLM-8B-T1-GGUF es la versión cuantizada en formato GGUF del modelo Trendyol/Trendyol-LLM-8B-T1, un modelo de lenguaje de 8.190.735.360 parámetros desarrollado por Trendyol (la plataforma de comercio electrónico turca) y convertido a GGUF por el usuario serkanpeker. El objetivo de esta publicación no es tanto ofrecer un modelo nuevo sino proporcionar artefactos listos para llama.cpp con una matriz de importancia (imatrix) calibrada específicamente sobre texto en turco, lo que reduce la degradación de la cuantización en ese idioma frente a una imatrix calculada en inglés.

La relevancia de esta ficha reside en su enfoque metodológico: el autor documenta con detalle la divergencia KL de cada cuantización respecto al modelo BF16 sobre 562 documentos paralelos de FLORES+, evaluados de forma completa en turco y en inglés. Ese nivel de trazabilidad es poco habitual en repositorios GGUF y permite decidir con criterio qué cuantización usar en producción según el idioma dominante de la carga de trabajo.

El modelo base es un transformer de 8B con licencia Apache-2.0, orientado a generación de texto conversacional y con soporte declarado para turco e inglés. La versión GGUF mantiene esa licencia y se distribuye en siete variantes de cuantización, desde Q8_0 (8,71 GB) hasta IQ3_M (3,90 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (las cinco ultimas con imatrix en turco) |
| Idiomas soportados | turco (tr, tur), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |
| Vocabulario | 151.669 tokens del tokenizer; tabla de embeddings de 151.936 filas |
| Tamano del repo | 34,8 GB |
| Version de llama.cpp usada | b12116 (commit 5851a8e) |
| Revision del modelo base | 1aeda72 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Trendyol-LLM-8B-T1 (número de capas, dimensiones ocultas, mecanismo de atención, composición del corpus de preentrenamiento o si hubo fases de RLHF/DPO). Lo que sí se documenta con precisión es el proceso de cuantización: los archivos se generaron con llama.cpp b12116 y, salvo Q8_0, todos emplean una matriz de importancia calculada sobre 200 fragmentos de 512 tokens extraídos de Wikipedia en turco (wikimedia/wikipedia, versión 20231101.tr). La imatrix contiene únicamente estadísticas de activación, sin texto.

El autor realizó un estudio de calibración con cuatro semillas (42, usada para los archivos publicados, y 1, 2 y 3). En Q4_K_M, la imatrix turca redujo la divergencia KL media en turco un 8,45 % respecto a una imatrix inglesa (0,01998 frente a 0,02182), con la mejora presente en las cuatro muestras (entre 8,1 % y 9,0 %). En inglés, en cambio, la divergencia aumentó un 3,0 % de forma consistente. En IQ3_M el efecto se invierte parcialmente: la imatrix turca incrementó la KL en inglés un 38 % (0,1226 frente a 0,0889) y un 5,5 % en turco. En IQ4_XS la imatrix turca bajó la KL turca un 11 % y subió la inglesa un 3,3 %. Estos resultados indican que la elección de imatrix óptima depende tanto del nivel de cuantización como del idioma de destino.

## Capacidades

- Generación de texto conversacional en turco e inglés, con pipeline declarado text-generation y etiqueta conversational.
- Razonamiento y respuesta multi-turno: el modelo base está orientado a diálogo, aunque no se documentan modos de pensamiento explícitos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingües limitadas a turco e inglés según los metadatos de idioma.
- Capacidades de visión o audio: no disponibles.
- Ejecución local eficiente mediante llama.cpp, incluido llama-server, con compatibilidad con endpoints.

## Casos de uso

- Asistencia conversacional en turco en producción: desplegando Q4_K_M-tr o Q5_K_M-tr con llama-server se obtiene un chatbot de 8B con una divergencia KL de 0,0201 o 0,0070 respecto a BF16, adecuado para atención al cliente en turco donde el coste de hardware es restrictivo.
- Generación de contenido editorial en turco: redacción de descripciones de producto, resúmenes y textos de marketing, aprovechando que la imatrix turca preserva mejor la distribución de salida en ese idioma en cuantizaciones de 4-5 bits.
- Traducción y postedición turco-inglés: el modelo cubre ambos idiomas y el autor evalúa explícitamente la KL en las dos direcciones sobre FLORES+, lo que permite estimar la fidelidad esperada en cada variante.
- Despliegue en hardware de consumo: IQ4_XS-tr (4,56 GB) o IQ3_M-tr (3,90 GB) caben en GPU de 8 GB de VRAM y permiten ejecutar el modelo en estaciones de trabajo sin GPU de datacenter.
- Prototipado e investigación sobre cuantización: el repositorio incluye la imatrix y los scripts de medición, lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de imatrix por idioma.
- Procesamiento por lotes de documentos turcos: con Q8_0 (8,71 GB) se obtiene una KL de 0,0012 en turco, prácticamente indistinguible del BF16, útil para tareas de extracción o clasificación donde la fidelidad es prioritaria.
- Integración en pipelines existentes de llama.cpp: al ser GGUF estándar, se puede enchufar en Ollama, llama-server o cualquier frontend compatible sin conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica únicamente métricas de divergencia KL frente al modelo BF16 sobre 562 documentos paralelos de FLORES+:

| Archivo | Tamano (GB) | KLD turco | KLD ingles | Mismo token top, turco |
|---|---|---|---|---|
| Q8_0.gguf | 8,71 | 0,0012 | 0,0009 | 98,0 % |
| Q6_K-tr.gguf | 6,73 | 0,0039 | 0,0030 | 96,5 % |
| Q5_K_M-tr.gguf | 5,85 | 0,0070 | 0,0055 | 95,5 % |
| Q4_K_M-tr.gguf | 5,03 | 0,0201 | 0,0154 | 92,5 % |
| IQ4_XS-tr.gguf | 4,56 | 0,0273 | 0,0203 | 91,5 % |
| IQ3_M-tr.gguf | 3,90 | 0,1203 | 0,1189 | 83,3 % |
| Q4_K_M sin imatrix (referencia, no publicado) | 5,03 | 0,0358 | 0,0257 | 90,1 % |

La comparación entre Q4_K_M con y sin imatrix muestra una reducción de la KL turca de 0,0358 a 0,0201, es decir, aproximadamente un 44 % menos de divergencia.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto y KV cache): IQ3_M alrededor de 4-5 GB; IQ4_XS alrededor de 5-6 GB; Q4_K_M alrededor de 5,5-6,5 GB; Q5_K_M alrededor de 6,5-7,5 GB; Q6_K alrededor de 7,5-8,5 GB; Q8_0 alrededor de 9,5-10,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4090 y, en datacenter, A100 o H100 para servir varias instancias o contextos largos.
- Cabe en GPU de consumo: sí, desde IQ3_M en tarjetas de 8 GB (con contexto moderado) hasta Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; los metadatos indican endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependerán del hardware y del tamaño de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Trendyol-LLM-8B-T1-GGUF (esta ficha) | 8,19 B | no disponible | tr, en | Apache-2.0 | GGUF |
| Trendyol-LLM-8B-T1 (base) | 8,19 B | no disponible | tr, en | Apache-2.0 | safetensors |
| Turkish-Gemma-9b-T1 (mencionado por el autor) | ~9 B | no disponible | tr, en | no disponible en la informacion proporcionada | no disponible |
| Otras alternativas de 8B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con modelos de la misma categoría (por ejemplo, Llama 3.1 8B o Qwen 2.5 7B) no está cubierta en la informacion proporcionada, por lo que no se ofrecen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- La divergencia KL mide la distancia respecto al modelo BF16 en texto no usado para calibración, no la precisión en tareas concretas; un valor bajo de KL no garantiza buen rendimiento en un benchmark específico.
- FLORES+ podría formar parte de los datos de entrenamiento del modelo base, lo que sesgaría las métricas de divergencia presentadas.
- La imatrix está calibrada sobre Wikipedia en turco, un registro enciclopédico que puede no representar el lenguaje coloquial, técnico o de dominio específico de una aplicación real.
- En IQ3_M la imatrix turca empeora notablemente la divergencia en inglés (un 38 % más de KL), por lo que esa variante no es recomendable para cargas predominantemente inglesas.
- Los idiomas soportados se limitan a turco e inglés; no hay evidencia de capacidades en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la informacion proporcionada.
- El repositorio es una conversión de terceros (serkanpeker), no una publicación oficial de Trendyol; la responsabilidad sobre el modelo base recae en su autor original.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene verificar las condiciones del modelo base y de los datos de calibración antes de un despliegue en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/serkanpeker/Trendyol-LLM-8B-T1-GGUF
- Modelo base: https://huggingface.co/Trendyol/Trendyol-LLM-8B-T1
- Dataset de mediciones: https://huggingface.co/datasets/serkanpeker/turkish-tax
- Repositorio de scripts y logs: https://github.com/speker/turkish-tax
- Dataset de calibración (Wikipedia turco): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluación (FLORES+): https://huggingface.co/datasets/openlanguagedata/flores_plus
