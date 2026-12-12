# professorf/SmolLM3-3B-gguf

## Resumen

SmolLM3-3B-gguf es una cuantizacion en formato GGUF del modelo SmolLM3-3B-Base, publicada por el usuario professorf (Nick V. Flor, PhD) con fines de reproducibilidad de investigacion. El modelo original lo desarrolla Hugging Face TB (SmolLM Team) y es un transformer decoder-only de 3.075.098.624 parametros disenado para ofrecer un rendimiento competitivo en la franja de 3B-4B. Esta version concreta del repositorio es una conversion a GGUF del checkpoint base, no del modelo instruido, por lo que su uso principal es la inferencia con llama.cpp y derivados, no el chat alineado.

La relevancia de SmolLM3 radica en su caracter completamente abierto: pesos, mezcla de datos publica y configuraciones de entrenamiento. El modelo fue preentrenado con 11,2 billones de tokens siguiendo un curriculo por etapas de datos web, codigo, matematicas y razonamiento, y admite contexto largo de hasta 128k tokens mediante extrapolacion YaRN (entrenado a 64k). Incorpora razonamiento hibrido con etiquetas think, soporte nativo de seis idiomas y capacidad de tool calling.

Esta ficha describe el modelo SmolLM3-3B en su conjunto, dado que el repositorio GGUF es una reempaquetado del base. Conviene tener en cuenta que el checkpoint base no incluye la alineacion conversacional (SFT + APO) del modelo instruido, por lo que las capacidades de dialogo y seguimiento de instrucciones son limitadas en comparacion con SmolLM3-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y NoPE (ratio 3:1) |
| Parametros totales | 3.075.098.624 (~3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en config.json; hasta 128k con YaRN (factor 2.0) |
| Tipos de cuantizacion | GGUF (el repo ocupa 35,0 GB, lo que sugiere multiples variantes de cuantizacion; no se detalla el listado exacto) |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru (6 nativos segun la model card: en, fr, es, de, it, pt; el repo anade zh, ar, ru en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); el modelo base original en safetensors |

## Arquitectura y entrenamiento

SmolLM3 es un transformer decoder-only que combina Grouped Query Attention (GQA) con NoPE (No Positional Encoding) en una proporcion 3:1, es decir, tres capas con atencion posicional y una sin ella. Esta eleccion reduce el coste de atencion y mejora la extrapolacion de contexto. El preentrenamiento se realizo sobre 11,2 billones de tokens con un curriculo por etapas que mezcla datos web, codigo, matematicas y razonamiento. La fase de post-entrenamiento incluyo un midtraining sobre 140.000 millones de tokens de razonamiento, seguido de ajuste supervisado (SFT) y alineacion mediante Anchored Preference Optimization (APO). El modelo esta entrenado para contexto de 64k y soporta hasta 128k mediante YaRN.

La innovacion principal es el razonamiento hibrido: el modelo puede alternar entre modo de razonamiento extendido y modo directo mediante las etiquetas think y los flags `/think` y `/no_think` en el system prompt, o bien mediante el kwarg `enable_thinking`. Tambien destaca el soporte nativo de tool calling en dos formatos: XML con JSON embebido (`<tool_call>`) o llamadas estilo Python dentro de bloques `<code>`. El repositorio GGUF de professorf es una conversion del checkpoint base, por lo que conserva la arquitectura y los pesos, pero no la alineacion conversacional del modelo instruido.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (en, fr, es, it, pt, zh, ar, ru).
- Razonamiento hibrido con modo extendido (etiquetas think) y modo directo, controlable por system prompt o kwarg.
- Soporte de tool calling en formato XML/JSON y en formato Python.
- Capacidad de razonamiento multi-paso y uso agentico (segun la model card del modelo original).
- Manejo de contexto largo: 64k nativos y hasta 128k con YaRN.
- Generacion de codigo y matematicas (entrenado con datos de codigo y matematicas en el curriculo).
- Capacidades multilingues nativas en seis idiomas principales.
- Al ser un checkpoint base, no esta optimizado para seguir instrucciones ni para conversacion alineada; esas capacidades corresponden a la variante Instruct.

## Casos de uso

- Investigacion y reproducibilidad: el repositorio esta publicado explicitamente para reproducir experimentos de cuantizacion GGUF sobre SmolLM3-3B, comparando fidelidad entre precision completa y cuantizada.
- Inferencia en CPU o hardware modesto: al estar en GGUF, permite ejecutar el modelo con llama.cpp u Ollama en equipos sin GPU dedicada, util para prototipos y pruebas de concepto.
- Fine-tuning posterior sobre dominio especifico: al ser un base, sirve como punto de partida para ajuste supervisado en tareas concretas (clasificacion, extraccion, generacion tecnica) sin arrastrar sesgos de alineacion conversacional.
- Generacion de codigo en pipelines locales: el modelo fue entrenado con datos de codigo y puede integrarse en herramientas de autocompletado o generacion de scripts en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con 64k-128k de contexto puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de perplexity y calidad entre variantes GGUF del mismo modelo base.
- Experimentacion multilingue: permite probar generacion en espanol, frances, aleman, italiano, portugues, chino, arabe y ruso en un unico modelo de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante GGUF concreta. La model card del modelo original menciona evaluaciones, pero no se incluyen cifras numericas en la informacion proporcionada, por lo que no se presentan datos para no inventar numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; para un modelo de 3B en GGUF, las cuantizaciones tipicas (Q4_K_M, Q5_K_M, Q8_0) ocupan aproximadamente entre 2 y 3,5 GB, aunque no se confirma el listado de variantes del repo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es apto para GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 6-8 GB o mas en cuantizaciones bajas, aunque no se confirma con datos del autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo original tambien soporta transformers (v4.53.0+) y vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B (este repo, GGUF) | ~3B | 64k (128k con YaRN) | Apache 2.0 | GGUF | Base, cuantizado por tercero |
| SmolLM3-3B-Instruct | ~3B | 64k (128k con YaRN) | Apache 2.0 | safetensors | Alineado para chat y tool calling |
| SmolLM2-1.7B | 1,7B | 8k | Apache 2.0 | safetensors/GGUF | Generacion anterior, menor contexto |
| Qwen2.5-3B | ~3B | 32k | Apache 2.0 | safetensors/GGUF | Alternativa comparable en tamano |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruido: no sigue instrucciones de forma fiable ni mantiene conversaciones alineadas; para chat conviene usar SmolLM3-3B-Instruct.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo original en safetensors; el grado depende de la variante elegida.
- La model card original lista seis idiomas nativos (en, fr, es, de, it, pt), mientras que los tags del repo anaden zh, ar y ru; el soporte real de estos ultimos puede ser limitado.
- El contexto de 128k requiere configurar YaRN manualmente; el config.json por defecto esta a 65.536 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor del repositorio no ofrece garantias sobre la cuantizacion.
- No se dispone de informacion sobre sesgos especificos evaluados para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/professorf/SmolLM3-3B-gguf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Blog oficial de SmolLM3: https://hf.co/blog/smollm3
