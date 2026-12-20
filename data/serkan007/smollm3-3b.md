# Serkan007/SmolLM3-3B

## Resumen

SmolLM3-3B es un modelo de lenguaje de 3.075 millones de parámetros (aproximadamente 3B) desarrollado originalmente por Hugging Face (HuggingFaceTB) y redistribuido en el repositorio `Serkan007/SmolLM3-3B` como fine-tuning del modelo base `HuggingFaceTB/SmolLM3-3B-Base`. Se trata de un transformer decoder-only con atención GQA y NoPE (ratio 3:1), diseñado para ofrecer un rendimiento competitivo en el rango de 3B-4B parámetros con un enfoque de "modelo totalmente abierto": pesos públicos, mezcla de datos de entrenamiento pública y configuraciones de entrenamiento accesibles.

El modelo destaca por su modo de razonamiento híbrido (pensamiento extendido activable o desactivable mediante banderas `/think` y `/no_think` o el argumento `enable_thinking`), soporte nativo de 6 idiomas (inglés, francés, español, alemán, italiano y portugués) y una ventana de contexto entrenada de 64k tokens que puede extenderse hasta 128k mediante extrapolación YaRN. Incluye soporte de tool calling en dos formatos (XML y Python) y está pensado para cargas de trabajo agénticas con razonamiento multi-paso.

Su relevancia actual radica en que demuestra que un modelo de 3B parámetros puede competir con alternativas más grandes en tareas de razonamiento y código, manteniendo un coste de inferencia bajo y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y NoPE (ratio 3:1) |
| Parametros totales | 3.075.098.624 (~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens nativos; hasta 128k (o 256k) con YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ/BnB no listadas) |
| Idiomas soportados | Ingles, frances, espanol, italiano, portugues, chino, arabe y ruso (segun metadatos del Hub); la model card declara 6 nativos: ingles, frances, espanol, aleman, italiano y portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SmolLM3-3B es un transformer decoder-only que emplea Grouped Query Attention (GQA) y NoPE (No Positional Embeddings) en una proporción 3:1, lo que reduce el coste de atención y mejora la generalización en contextos largos. El preentrenamiento se realizó sobre 11,2 billones (11.2T) de tokens con un currículum por etapas que combina datos web, código, matemáticas y razonamiento. La fase de post-entrenamiento incluyó un midtraining sobre 140B tokens de razonamiento, seguido de supervised fine-tuning (SFT) y alineación mediante Anchored Preference Optimization (APO).

Una innovación destacable es el soporte de razonamiento híbrido: el modelo puede generar una traza de razonamiento extendida (etiquetas think) o responder directamente, controlable desde el prompt de sistema o mediante el argumento `enable_thinking`. También incorpora extrapolación de contexto mediante YaRN, configurable en `config.json` con `rope_scaling` (factor 2.0 sobre 65.536 tokens para alcanzar 131.072). El modelo base es `HuggingFaceTB/SmolLM3-3B-Base`, y este repositorio corresponde a un fine-tuning comunitario del mismo.

## Capacidades

- Generación de texto conversacional en modo instruct.
- Razonamiento híbrido: modo de pensamiento extendido activado por defecto, desactivable con `/no_think` o `enable_thinking=False`.
- Razonamiento multi-paso y cadenas de pensamiento para problemas complejos.
- Generación de código y matemáticas (entrenado con datos de código y razonamiento).
- Tool calling / function calling en dos formatos: XML (`xml_tools`, con llamadas JSON dentro de etiquetas `<tool_call>`) y Python (`python_tools`, con llamadas en bloques `<code>`).
- Soporte para agentes y flujos multi-paso con herramientas.
- Capacidades multilingües: 6 idiomas nativos declarados (inglés, francés, español, alemán, italiano, portugués); los metadatos del Hub añaden chino, árabe y ruso.
- Contexto largo: 64k tokens nativos, extensible a 128k mediante YaRN.
- Compatible con endpoints y con `vllm` usando transformers como backend.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 64k tokens de contexto, lo que permite mantener historiales extensos y documentación de producto en el mismo prompt sin truncar.
- Generación de código en producción: su soporte de tool calling en formato XML y Python permite integrarlo en pipelines de CI/CD para invocar funciones de compilación, tests o linters desde el propio modelo.
- Agentes autónomos de bajo coste: con 3B parámetros y razonamiento híbrido, es adecuado para agentes que ejecutan tareas multi-paso (búsqueda, cálculo, llamadas a API) en entornos con presupuesto de GPU limitado.
- Asistentes de razonamiento matemático: el midtraining sobre 140B tokens de razonamiento y el modo think lo hacen útil para resolver problemas paso a paso en entornos educativos o de análisis.
- Procesamiento de documentos largos: con 128k tokens vía YaRN puede resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Despliegue multilingüe en Europa: al soportar nativamente español, francés, alemán, italiano y portugués, cubre casos de atención y generación de contenido en mercados europeos sin modelos separados por idioma.
- Prototipado e investigación reproducible: al ser un modelo totalmente abierto con mezcla de datos y configuración de entrenamiento públicas, sirve como base para experimentos de fine-tuning y ablaciones académicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparativa gráfica (imagen) frente a otros modelos del rango 3B-4B, pero no incluye cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6-7 GB para pesos (3.075M parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB (las cuantizaciones no están listadas en la información disponible, pero son habituales para este tamaño).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para FP16 con contexto largo; RTX 3090/4080 para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 sin problema; en GPUs de 8-12 GB (RTX 3060, RTX 4070) es viable con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (>= v4.53.0), vLLM (con backend transformers), y previsiblemente llama.cpp/Ollama/TGI mediante conversión a GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM3-3B (este) | ~3B | 64k nativo, 128k con YaRN | Apache 2.0 | Razonamiento híbrido, tool calling, 6 idiomas nativos |
| Llama 3.2 3B Instruct | ~3B | 128k | Llama 3.2 Community License | Requiere aceptación de licencia; sin modo think nativo |
| Qwen2.5 3B Instruct | ~3B | 32k (128k en variantes) | Apache 2.0 | Fuerte en código y multilingüe; sin razonamiento híbrido explícito |
| Gemma 2 2B | ~2B | 8k | Gemma Terms of Use | Más pequeño; contexto corto |

La información disponible no incluye cifras de rendimiento comparativas, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo preentrenado con datos web, es probable que herede sesgos de su corpus.
- Riesgo de alucinación: presente, como en cualquier LLM de 3B parámetros; el modo de razonamiento extendido puede mitigarlo parcialmente pero no lo elimina.
- Limitaciones de contexto: el `config.json` está configurado para 65.536 tokens; superar ese límite requiere modificar manualmente `rope_scaling` con YaRN, lo que puede degradar la calidad si no se ajusta correctamente.
- Limitaciones de idioma: la model card declara 6 idiomas nativos (inglés, francés, español, alemán, italiano, portugués), pero los metadatos del Hub listan chino, árabe y ruso adicionales; el rendimiento en estos últimos no está verificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero el repositorio es un fine-tuning comunitario de `Serkan007` sobre el modelo base de Hugging Face; conviene verificar que el fine-tuning mantiene las condiciones de la licencia original.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un fine-tuning reciente y poco validado; para producción se recomienda evaluar frente al modelo base oficial `HuggingFaceTB/SmolLM3-3B`.
- Requiere transformers >= v4.53.0 para el código de modelado; versiones anteriores no cargarán correctamente la arquitectura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Serkan007/SmolLM3-3B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Modelo oficial SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Blog post de SmolLM3: https://hf.co/blog/smollm3
