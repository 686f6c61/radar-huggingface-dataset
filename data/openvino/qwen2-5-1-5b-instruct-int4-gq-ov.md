# OpenVINO/Qwen2.5-1.5B-Instruct-int4-gq-ov

## Resumen

OpenVINO/Qwen2.5-1.5B-Instruct-int4-gq-ov es la conversion al formato OpenVINO IR del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, con los pesos comprimidos a INT4 simetrico mediante NNCF. Se trata de un modelo de generacion de texto tipo decoder-only transformer con 1.500 millones de parametros, pensado para ejecutarse en la NPU integrada de los procesadores Intel Core Ultra (series 200V, Series 3 y Core Series 3) en Windows.

El modelo resuelve el problema de desplegar un LLM conversacional de calidad razonable en hardware de bajo consumo sin GPU dedicada: al comprimir los pesos a INT4 con group_size 128, el repositorio ocupa 0,9 GB y puede residir en la NPU, liberando CPU y reduciendo el consumo energetico. Es relevante ahora porque Intel esta empujando la inferencia en NPU dentro de PCs con IA integrada (AI PC) y este tipo de artefactos preconvertidos elimina el trabajo de conversion y cuantizacion al desarrollador.

El modelo base soporta 13 idiomas (incluido el espanol), tiene una ventana de contexto de 32.768 tokens y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), group_size 128, ratio 1.0 |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus, jpn, kor, vie, tha, ara (13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido INT4) |
| Libreria | openvino (OpenVINO GenAI) |
| Tamano del repositorio | 0,9 GB |
| Runtime minimo | OpenVINO 2026.5.1 |
| Plataformas NPU objetivo | Intel Core Ultra 200V, Intel Core Ultra Series 3, Intel Core Series 3 |
| Driver NPU (Windows) | Intel NPU Driver 32.0.100.4023 (minimo) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-1.5B-Instruct, es un transformer decoder-only denso de la familia Qwen2, entrenado por Alibaba Qwen con un corpus multilingue y posteriormente ajustado con instrucciones (SFT y preferencias). La model card de esta conversion no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; esos datos deben consultarse en la model card original de Qwen/Qwen2.5-1.5B-Instruct.

La innovacion de esta version concreta no esta en el entrenamiento sino en el empaquetado para inferencia: los pesos se han convertido a OpenVINO IR y comprimido con `nncf.compress_weights` en modo INT4_SYM con group_size 128 y ratio 1.0 (cuantizacion de todos los pesos lineales). El resultado es un grafo optimizado para ejecutarse en la NPU de procesadores Intel Core Ultra mediante OpenVINO GenAI, con un pipeline de generacion (`ov_genai.LLMPipeline`) que gestiona la decodificacion autoregresiva.

## Capacidades

- Generacion de texto conversacional en modo chat (modelo Instruct).
- Razonamiento basico, matematicas elementales y generacion de codigo (heredadas del modelo base Qwen2.5-1.5B-Instruct).
- Soporte multilingue en 13 idiomas, incluido espanol.
- Capacidad de instrucciones y respuestas multi-turno.
- Ejecucion en NPU con bajo consumo energetico mediante OpenVINO GenAI.
- Compatible con pipelines RAG y ejemplos de OpenVINO Notebooks.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think) en esta variante.

## Casos de uso

- Asistentes locales en portatiles con Intel Core Ultra: el modelo cabe en 0,9 GB y se ejecuta en la NPU, permitiendo un chatbot offline en Windows sin GPU dedicada y con consumo reducido.
- Clasificacion y resumen de correos o documentos en aplicaciones de escritorio: con 32.768 tokens de contexto puede procesar hilos de correo o articulos largos y devolver resumenes o etiquetas.
- Generacion de borradores de respuesta en herramientas de productividad: integrado via OpenVINO GenAI en una app de escritorio, redacta respuestas a partir de contexto recuperado (RAG) sin salir del equipo.
- RAG local en entornos con requisitos de privacidad: combinado con un indice vectorial en el propio PC, responde preguntas sobre documentacion interna sin enviar datos a la nube.
- Autocompletado y asistencia de codigo ligera en editores: el modelo base tiene capacidad de generacion de codigo suficiente para snippets y explicaciones de funciones en un IDE.
- Traduccion y reescritura multilingue en aplicaciones ofimaticas: los 13 idiomas soportados permiten traducir o reformular texto en espanol, ingles, frances, aleman, etc.
- Prototipado rapido de aplicaciones de IA en PC: los ejemplos de OpenVINO Notebooks permiten validar pipelines de generacion y RAG en minutos con `pip install openvino-genai`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de evaluacion; para datos del modelo base habria que consultar la model card de Qwen/Qwen2.5-1.5B-Instruct. Tampoco se proporcionan cifras de latencia o throughput en NPU.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 0,9 GB en disco; en memoria, el modelo INT4 con group_size 128 requiere aproximadamente 1-1,5 GB, apto para ejecutarse en la NPU o en RAM del sistema.
- GPU recomendadas: no aplica; esta conversion esta orientada a NPU integrada de Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3. Puede ejecutarse tambien en CPU con OpenVINO, aunque la model card solo documenta la ruta NPU.
- Cabe en GPU consumer: no es el objetivo de esta variante; para GPU consumer se usarian otras cuantizaciones (GGUF, AWQ, etc.) del modelo base.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline` con device="NPU"), OpenVINO Runtime 2026.5.1 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Sistema y drivers: Windows con Intel NPU Driver 32.0.100.4023 (minimo); el comportamiento puede variar segun runtime, plataforma y driver.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/Qwen2.5-1.5B-Instruct-int4-gq-ov | 1.5B | 32.768 | OpenVINO IR INT4 | Apache 2.0 | NPU Intel Core Ultra |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | safetensors (BF16/FP16) | Apache 2.0 | GPU/CPU generica |
| Llama 3.2 1B Instruct | 1.2B | 128.000 | safetensors, GGUF | Llama 3.2 Community | GPU/CPU |
| Gemma 2 2B Instruct | 2.6B | 8.192 | safetensors, GGUF | Gemma Terms | GPU/CPU |

La ventaja diferencial de esta variante frente al Qwen2.5-1.5B-Instruct original es el empaquetado INT4 para NPU Intel; frente a Llama 3.2 1B y Gemma 2 2B, comparte tamano y licencia permisiva (Apache 2.0), pero su contexto de 32.768 tokens es mayor que el de Gemma 2 2B y menor que el de Llama 3.2 1B. No hay datos de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Alucinacion: como todo LLM de 1.5B, tiende a inventar hechos y citas; conviene validar salidas en aplicaciones criticas.
- Sesgos: hereda los sesgos del corpus de entrenamiento de Qwen2.5; no se documentan analisis especificos de sesgo en esta conversion.
- Contexto e idioma: 32.768 tokens de contexto, pero el rendimiento en idiomas distintos del chino e ingles puede degradarse; el espanol esta soportado pero no es el idioma principal de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-1.5B-Instruct y las licencias de OpenVINO/NNCF.
- Restricciones de plataforma: la model card solo garantiza el funcionamiento en NPU de Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3, con OpenVINO 2026.5.1 y driver NPU 32.0.100.4023 en Windows; otros entornos pueden requerir ajustes.
- Cuantizacion INT4: la compresion a 4 bits puede reducir la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento y codigo.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantizacion en esta conversion.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen2.5-1.5B-Instruct-int4-gq-ov
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (cuantizacion): https://github.com/openvinotoolkit/nncf
- Guia de compresion de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
