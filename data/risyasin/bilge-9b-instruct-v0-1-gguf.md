# risyasin/Bilge-9B-Instruct-v0.1-GGUF

## Resumen

Bilge-9B-Instruct-v0.1-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo de instrucciones Bilge-9B-Instruct-v0.1, publicado por el usuario risyasin en Hugging Face. El modelo base procede de Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y esta orientado a generacion de texto conversacional en turco e ingles.

La relevancia de esta ficha radica en que ofrece una version de 5,15 GiB lista para ejecutarse en runtimes compatibles con GGUF como llama.cpp u Ollama, reduciendo los requisitos de memoria respecto al modelo FP16. El peso total de parametros indicado por los metadatos del Hub es de 9.031.693.312.

Se trata de un modelo instruct de 9B con ventana de contexto y detalles de entrenamiento que no se especifican en la informacion disponible; la model card remite al modelo FP16 para esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base ni sobre el proceso de entrenamiento: la model card de esta cuantizacion no describe si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que esta ficha cubre solo la cuantizacion y remite al modelo FP16 para la descripcion del modelo, el entrenamiento y la evaluacion.

El proceso de cuantizacion si esta documentado: el archivo GGUF se genero a partir del GGUF F16 mediante `llama-quantize` de llama.cpp, con cuantizacion Q4_K_M, y el archivo incluye el tokenizador y la plantilla de chat ChatML.

## Capacidades

- Generacion de texto conversacional en turco e ingles (pipeline `text-generation`, etiqueta `conversational`).
- Formato de conversacion mediante plantilla ChatML incluida en el GGUF.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`) y con runtimes GGUF (llama.cpp, Ollama).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Chat conversacional en turco para atencion al cliente: el modelo esta entrenado como instruct y soporta el idioma turco, por lo que puede gestionar conversaciones multi-turno con la plantilla ChatML incluida en el GGUF; la longitud de contexto no esta documentada.
- Asistente de escritura en turco e ingles: generacion de textos, resumenes y reescritura en ambos idiomas, aprovechando el caracter instruct del modelo.
- Despliegue local en portatiles o estaciones de trabajo: el archivo Q4_K_M de 5,15 GiB permite ejecutar inferencia en equipos con recursos limitados mediante llama.cpp.
- Integracion en Ollama: la misma build se sirve como `ollama run risyasin/bilge-9b-instruct-v0.1`, lo que facilita prototipado rapido y uso en flujos de desarrollo locales.
- Traduccion y adaptacion de contenidos entre turco e ingles: el modelo declara soporte para ambos idiomas, aunque no se publican metricas de calidad de traduccion.
- Evaluacion comparativa de cuantizaciones: el archivo incluye SHA-256 y tamano documentados, lo que permite reproducir pruebas de calidad frente al modelo FP16 en pipelines de evaluacion.
- Procesamiento de texto en entornos sin GPU dedicada: al ser GGUF Q4_K_M, puede ejecutarse en CPU o en GPU de consumo con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,15 GiB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) mas la sobrecarga del contexto y del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: si, en modelos con 6-8 GB de VRAM o mas, siempre que se ajuste la longitud de contexto (no documentada) a la memoria disponible.
- Opciones de despliegue: llama.cpp, Ollama (build publicada como `risyasin/bilge-9b-instruct-v0.1`) y cualquier runtime compatible con GGUF; compatibilidad con vLLM o TGI no esta confirmada para GGUF en esta card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Instruct-v0.1-GGUF (Q4_K_M) | 9.031.693.312 | no disponible | GGUF | bilge-community-1.0 | Hugging Face y Ollama |
| Bilge-9B-Instruct-v0.1 (FP16) | no disponible | no disponible | no disponible | bilge-community-1.0 | Hugging Face |
| Otras alternativas de 9B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se aplica la advertencia general de modelos de lenguaje.
- La cuantizacion Q4_K_M puede alterar el comportamiento respecto al modelo FP16; la propia model card recomienda consultar las notas de evaluacion y limitaciones del modelo FP16.
- Limitaciones de contexto o idioma: solo se declaran turco e ingles; no se documenta la longitud de contexto ni el comportamiento fuera de esos idiomas.
- Restricciones de licencia: se distribuye bajo la TÜBİTAK Bilge Community License Agreement (bilge-community-1.0), con archivos LICENSE, NOTICE y TRADEMARK.md incluidos; es necesario revisar sus condiciones antes de cualquier uso comercial o de redistribucion.
- El id de modelo indica "Built with Bilge" y deriva de Bilge-9B-base de TÜBİTAK BİLGEM, por lo que pueden aplicarse obligaciones de atribucion y marca.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion reciente sin validacion comunitaria amplia.
- No hay datos publicados sobre tool calling, agentes, contexto real o rendimiento en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/risyasin/Bilge-9B-Instruct-v0.1-GGUF
- Modelo base FP16: https://huggingface.co/risyasin/Bilge-9B-Instruct-v0.1
- Pagina de Ollama: https://ollama.com/risyasin/bilge-9b-instruct-v0.1
- Licencia: https://huggingface.co/risyasin/Bilge-9B-Instruct-v0.1/blob/main/LICENSE
- Informacion de licencia Bilge: https://bilge.gov.tr/license
