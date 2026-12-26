# shahid202/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Qwen2.5-1.5B-Instruct, desarrollado por el Qwen Team de Alibaba Cloud. Este repositorio, publicado por el usuario shahid202, empaqueta el modelo instruction-tuned de 1.540 millones de parametros en el formato GGUF de llama.cpp, pensado para inferencia local en CPU y GPU de consumo. Resuelve el problema de desplegar un modelo de chat instruido en hardware modesto sin necesidad de frameworks pesados.

La arquitectura es un transformer causal con RoPE, SwiGLU, RMSNorm, atencion con sesgo QKV y embeddings de palabras atados, con 28 capas y atencion GQA (12 cabezas Q, 2 KV). Soporta una longitud de contexto completa de 32.768 tokens y generacion de hasta 8.192 tokens.

Su relevancia radica en que permite ejecutar un modelo de 1,5B con soporte multilingue (mas de 29 idiomas segun la documentacion de Qwen) y mejoras en codigo, matematicas e instrucciones estructuradas, todo bajo licencia Apache 2.0. El repositorio ocupa 14,4 GB e incluye multiples niveles de cuantizacion (q2_K a q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 1,54B (1,31B sin embeddings; metadatos del Hub: 1.777.088.000) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens; generacion de 8.192 tokens |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | La model card declara mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, etc.); la etiqueta del Hub solo indica "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer causal denso de 28 capas con Grouped Query Attention (12 cabezas de consulta y 2 de clave-valor), embeddings de palabras atados y normalizacion RMSNorm. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, pero si indica que el modelo paso por pretraining y post-training (instruction tuning). Segun la documentacion de Qwen2.5, la serie incorpora "expertos especializados" en dominios de codigo y matematicas durante el entrenamiento.

No se especifica en la informacion disponible si se emplearon tecnicas concretas de RLHF o DPO, ni el detalle de la decodificacion. Las innovaciones destacadas por la model card se centran en mejoras de instruccion, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados (tablas, JSON) y resistencias a la diversidad de system prompts. El modelo GGUF no altera la arquitectura original: solo cuantiza los pesos para su uso con llama.cpp.

## Capacidades

- Generacion de texto conversacional (chat) en ingles y otros idiomas declarados por la familia Qwen2.5.
- Razonamiento, matematicas y generacion de codigo con mejoras respecto a Qwen2.
- Generacion de salidas estructuradas, especialmente JSON.
- Comprension de datos estructurados (tablas).
- Generacion de textos largos y seguimiento de instrucciones en contextos largos (hasta 32.768 tokens).
- Multiidioma segun la documentacion de Qwen2.5 (mas de 29 idiomas); la etiqueta del Hub solo lista ingles.
- Soporte de conversacion multi-turno mediante el modo chat de llama.cpp (`-cnv`).
- Tool calling / function calling: no se menciona explicitamente en la model card disponible.
- Capacidades de agentes multi-paso: no se detallan en la informacion disponible.
- Capacidades de vision o audio: no disponibles en este modelo (es solo texto).

## Casos de uso

- Chatbot local en portatil o sobremesa: con cuantizaciones q4_K_M o q5_K_M el modelo cabe en GPU de consumo, permitiendo asistentes conversacionales sin conexion gracias a los 32.768 tokens de contexto.
- Generacion de codigo en entornos de desarrollo: la mejora declarada en capacidades de codigo permite autocompletado y explicacion de fragmentos mediante llama.cpp o bindings locales.
- Asistentes de documentacion y resumenes sobre textos largos: la ventana de 32K tokens permite procesar informes tecnicos o contratos extensos en una sola pasada.
- Extraccion y estructuracion de datos: la capacidad declarada de generar JSON fiable lo hace apto para extraer entidades de formularios, tickets o registros no estructurados.
- Prototipado de investigacion: es util como baseline ligero para experimentos de prompting, evaluacion de cuantizaciones o comparativas con modelos similares sin coste de GPU de datacenter.
- Despliegue en dispositivos edge: el formato GGUF con cuantizacion q4_0 o q3_K_M permite inferencia en CPU y entornos embebidos, util para sistemas offline de atencion o clasificacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de la familia Qwen2.5 en el blog oficial (https://qwenlm.github.io/blog/qwen2.5/) y a las comparativas de cuantizacion de la documentacion de Qwen (https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html), pero no incluye tablas numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia (1,54B parametros): aproximadamente 1,1 GB en q4_K_M, 1,3 GB en q5_K_M, 1,7 GB en q8_0, y entre 0,7 y 1,0 GB en cuantizaciones q2_K/q3_K.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre (GTX 1060 6GB, RTX 3060, RTX 4090, A100, H100), aunque el modelo es pequeno y no requiere hardware de datacenter.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, y tambien en modo CPU puro con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, vLLM (mediante adaptacion a GGUF), TGI (no soporta GGUF de forma nativa), y cualquier runtime compatible con GGUF como LM Studio o KoboldCpp.
- Latencia y throughput estimados: no se proporcionan datos concretos en la informacion disponible; la model card remite a la guia de velocidad de Qwen (https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-GGUF (shahid202) | 1,54B | 32.768 | Apache 2.0 | GGUF | Hub (0 descargas, 0 likes) |
| Qwen2.5-1.5B-Instruct (oficial) | 1,54B | 32.768 | Apache 2.0 | safetensors / GGUF | Hub oficial de Qwen |
| Llama 3.2 1B Instruct | ~1,2B | 128K | Llama 3.2 Community License | safetensors / GGUF | Hub oficial de Meta |
| Gemma 2 2B | ~2,6B | 8.192 | Gemma Terms of Use | safetensors / GGUF | Hub oficial de Google |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada para este repositorio. Se recomienda consultar el blog de Qwen2.5 para las evaluaciones numericas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-26, por lo que no cuenta con validacion de la comunidad.
- La model card declara mas de 29 idiomas, pero la etiqueta del Hub solo indica "en"; conviene validar el comportamiento en espanol antes de produccion.
- Como modelo cuantizado, puede perder precision respecto al bfloat16 original; las cuantizaciones bajas (q2_K, q3_K_M) degradan especialmente tareas de razonamiento y codigo.
- Riesgo de alucinacion esperable en un modelo de 1,5B de parametros; no debe usarse como fuente unica en dominios criticos sin verificacion.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la model card enlaza a la licencia del repositorio oficial de Qwen; verificar que la redistribucion respeta los terminos.
- El contexto de generacion esta limitado a 8.192 tokens, inferior a la ventana de entrada de 32.768.
- No se especifica soporte de tool calling nativo en la informacion disponible; no asumir funcionamiento de agentes sin pruebas.
- Al ser un repositorio de terceros, no hay garantia de que los archivos GGUF se hayan generado con configuraciones recomendadas.

## Enlaces

- Hugging Face: https://huggingface.co/shahid202/Qwen2.5-1.5B-Instruct-GGUF
- Repositorio base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Guia llama.cpp de Qwen: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantizacion: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/main/LICENSE
