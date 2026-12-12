# WASP84/Qwen3-8B-GGUF

## Resumen

Qwen3-8B-GGUF es una cuantización en formato GGUF del modelo Qwen3-8B, desarrollado originalmente por Alibaba Cloud (equipo Qwen). Este repositorio, publicado por el usuario WASP84, empaqueta los pesos del modelo base en varios niveles de cuantización (q4_K_M, q5_0, q5_K_M, q6_K, q8_0) para su uso con llama.cpp y Ollama, lo que permite ejecutar el modelo en hardware de consumo sin necesidad de GPUs de datacenter.

El modelo subyacente es un transformer causal denso de 8.190.735.360 parámetros (8,2B totales, 6,95B sin embeddings), con 36 capas y atención GQA (32 cabezas para Q, 8 para KV). Su rasgo distintivo es la capacidad de alternar entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro del mismo modelo, además de un contexto nativo de 32.768 tokens ampliable a 131.072 mediante YaRN.

Es relevante ahora porque ofrece un equilibrio poco habitual entre tamaño (cabe en GPUs de consumo), capacidades de razonamiento, soporte de agentes y tool calling, y cobertura de más de 100 idiomas, todo bajo licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (GQA) |
| Parametros totales | 8.190.735.360 (8,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | Más de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Qwen3-8B es un modelo de lenguaje causal denso con 36 capas, 32 cabezas de atención para las consultas y 8 para claves/valores (Grouped Query Attention), lo que reduce el coste de memoria del KV cache en inferencia. El entrenamiento se realizó en dos fases: preentrenamiento y postentrenamiento. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, aunque sí menciona que el postentrenamiento incluye alineación de preferencias humanas orientada a escritura creativa, role-playing, diálogos multi-turno y seguimiento de instrucciones.

La innovación técnica principal es el soporte nativo de dos modos de operación en un único modelo: modo thinking (razonamiento explícito para matemáticas, lógica y código) y modo non-thinking (diálogo directo y eficiente). El cambio se controla mediante las directivas `/think` y `/no_think` en el prompt o mensaje de sistema, y el modelo respeta la instrucción más reciente en conversaciones multi-turno. Para contextos largos se emplea YaRN (paper arXiv:2309.00071), con la advertencia de que la implementación estática puede degradar el rendimiento en textos cortos si se activa innecesariamente.

## Capacidades

- Generación de texto y razonamiento lógico en modo thinking, con cadena de razonamiento explícita entre etiquetas think.
- Generación de código y resolución de problemas matemáticos, con mejoras declaradas frente a QwQ (en thinking) y Qwen2.5 instruct (en non-thinking).
- Modo non-thinking para diálogo general eficiente y de baja latencia.
- Soporte de tool calling y function calling en ambos modos, orientado a integración con herramientas externas.
- Capacidades de agente y razonamiento multi-paso para tareas complejas.
- Seguimiento de instrucciones multilingüe y traducción en más de 100 idiomas y dialectos.
- Alineación de preferencias humanas para escritura creativa, role-playing y conversaciones multi-turno.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline de text-generation.

## Casos de uso

- Asistente de atención al cliente: el modelo gestiona conversaciones multi-turno con contexto de hasta 32.768 tokens nativos, suficiente para hilos largos con historial e información de producto, y puede alternar a modo non-thinking para respuestas rápidas.
- Generación de código en producción: con tool calling y modo thinking, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de errores, invocando herramientas del entorno.
- Razonamiento matemático y análisis: el modo thinking permite descomponer problemas complejos paso a paso, útil en herramientas educativas o de análisis financiero.
- Agentes autónomos multi-paso: la combinación de tool calling y razonamiento encadenado lo hace adecuado para orquestar tareas que requieren consultar APIs, leer resultados y decidir siguientes acciones.
- Traducción y localización multilingüe: con soporte de más de 100 idiomas, sirve para traducir documentación o atender usuarios en múltiples lenguas desde un único despliegue.
- Despliegue local en estación de trabajo: las cuantizaciones q4_K_M y q5_K_M permiten ejecutarlo con llama.cpp u Ollama en GPUs de consumo para prototipado y desarrollo sin depender de la nube.
- Procesamiento de documentos largos: activando YaRN hasta 131.072 tokens, puede resumir o extraer información de contratos, informes o bases de código extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog y la documentación oficial de Qwen para datos de evaluación, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización): q4_K_M en torno a 5-6 GB; q5_K_M en torno a 6-7 GB; q6_K en torno a 7-8 GB; q8_0 en torno a 9-10 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros y no están confirmadas en la información disponible.
- GPU recomendadas: para q8_0, una RTX 4090 (24 GB) o A100/H100 con margen amplio; para q4_K_M y q5_K_M, GPUs de consumo con 8-12 GB como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones; q4_K_M y q5_K_M son las opciones más habituales para GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (con flags `-ngl 99 -fa -sm row`), Ollama (`ollama run hf.co/Qwen/Qwen3-8B-GGUF:Q8_0`), y frameworks compatibles con GGUF. La model card no menciona vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda `presence_penalty` de 1.5 en modelos cuantizados para suprimir repeticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B (este, GGUF) | 8,2B | 32.768 nativos / 131.072 YaRN | Apache 2.0 | GGUF | Modos thinking y non-thinking, tool calling, 100+ idiomas |
| Qwen2.5-7B-Instruct | 7,6B (aprox.) | 32.768 nativos / 131.072 | Apache 2.0 | safetensors, GGUF | Generación anterior; sin modo thinking nativo |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | safetensors, GGUF | Contexto mayor nativo; licencia con restricciones de uso |
| Mistral 7B Instruct | 7,3B | 32.000 | Apache 2.0 | safetensors, GGUF | Menor tamaño; sin modo thinking |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la model card solo afirma mejoras cualitativas frente a QwQ y Qwen2.5 instruct.

## Limitaciones y advertencias

- La model card no documenta sesgos específicos; como modelo entrenado con datos web a gran escala, es probable que herede sesgos sociales y culturales, aunque no se cuantifican.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no ofrece tasas de error ni evaluaciones de factualidad.
- En modo thinking, el uso de decodificación greedy puede provocar degradación de rendimiento y repeticiones infinitas; se recomienda muestreo con temperatura 0.6, top-p 0.95, top-k 20 y presence penalty 1.5.
- El uso de YaRN estático para contextos largos puede degradar el rendimiento en textos cortos si se activa sin necesidad; se aconseja configurarlo solo cuando se requiera.
- En modelos cuantizados, un `presence_penalty` demasiado alto puede causar mezcla de idiomas y una ligera reducción del rendimiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base original (Qwen/Qwen3-8B) y citar adecuadamente.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; es una cuantización de terceros, no oficial de Qwen, por lo que la integridad de los pesos debe verificarse antes de usarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WASP84/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Cuantización GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía de llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Guía de Ollama: https://qwen.readthedocs.io/en/latest/run_locally/ollama.html
- Paper de YaRN: https://arxiv.org/abs/2309.00071
- Chat de Qwen: https://chat.qwen.ai/
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
