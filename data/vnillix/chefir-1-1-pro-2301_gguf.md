# vnillix/Chefir-1.1-Pro-2301_GGUF

## Resumen

Chefir-1.1-Pro-2301 es un modelo de lenguaje causal de 2B parámetros publicado por el usuario vnillix, construido como un fine-tune LoRA (fusionado) sobre el backbone Qwen/Qwen3.5-2B. Se distribuye en formato GGUF (F16, Q8_0 y Q4_K_M) junto con un proyector multimodal F16 (mmproj), lo que habilita entrada de imágenes en llama.cpp y LM Studio. Es la versión "Pro" de la familia Chefir, sucesora de Chefir-1-Pro, y está entrenada sobre el corpus vnillix/ChefirDatasetV2/V3 (aproximadamente 1.000 pares pregunta-respuesta multilingües).

El proyecto es explícitamente una parodia/humor: el modelo está especializado en "lore" ficticio de la marca Chefir (productos inventados, leyes de producción, personajes y un lenguaje de programación ficticio llamado iChefir#qwe). Su persona se describe como "confident-absurdity": gramática fluida con lógica delirante y una frase de cierre característica. No es un modelo de propósito general y sus cifras de benchmark son mediciones internas específicas del dominio Chefir, no capacidades generales.

Su relevancia radica en ser un ejemplo de fine-tune ligero sobre una arquitectura híbrida moderna (Qwen3.5 con atención lineal y completa alternada) con ventana nativa de 262.144 tokens y soporte multimodal vía proyector, todo bajo licencia Apache 2.0 y con pesos GGUF listos para inferencia local en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (atención lineal + atención completa cada 4 capas), con encoder de visión vía mmproj |
| Parámetros totales | 2B (2,27B incluyendo el encoder de visión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | GGUF F16, Q8_0, Q4_K_M; proyector multimodal F16 (mmproj) |
| Idiomas soportados | 33 códigos declarados: en, ru, zh, ko, ja, ar, fr, de, es, bg, cs, da, el, et, fi, ga, hr, hu, is, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, uk, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj F16 separado para visión) |

Otros datos de arquitectura declarados: 24 capas, GQA con 8 cabezas de consulta y 2 de clave/valor.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer causal híbrido que alterna capas de atención lineal con capas de atención completa (una de cada cuatro), con 24 capas y GQA (8 cabezas Q, 2 KV). Sobre ese backbone se aplicó un fine-tune LoRA que posteriormente se fusionó en los pesos, dando lugar a un modelo unificado de tipo VLM cuando se acompaña del proyector multimodal F16.

El entrenamiento consistió en supervisión fine-tuning (SFT) sobre el dataset vnillix/ChefirDatasetV2 (aproximadamente 1.000 pares pregunta/respuesta multilingües), con el dataset vnillix/ChefirDatasetV3 referenciado en las etiquetas del repositorio. No se documentan fases de RLHF, DPO ni datos de preentrenamiento propios: el conocimiento general proviene íntegramente del backbone Qwen3.5-2B. La innovación técnica destacable es la combinación de ventana de 262K tokens con atención lineal en la mayoría de capas, lo que reduce el coste de memoria en contextos largos, más la capacidad multimodal añadida mediante el proyector F16.

## Capacidades

- Generación de texto conversacional en 33 idiomas declarados, con especial énfasis en inglés y ruso.
- Razonamiento dentro del dominio Chefir: productos ficticios, leyes de producción, personajes del universo y licencia "Chefirnya".
- Generación de código en el lenguaje ficticio iChefir#qwe (declaración de variables con `chefir.bytilka`, salida con `chefir.visrat(@var)`, bucles con `chefirneo.govnokrat`, reglas de importación/descarga de módulos).
- Entrada de imágenes mediante el proyector multimodal F16 (mmproj) en llama.cpp y LM Studio.
- Persona "confident-absurdity" con frase de cierre característica ("Drink Chefir and be healthy!" / "Пей чефир и будь здоров!").
- Soporte de contexto largo (262.144 tokens) para conversaciones multi-turno extensas.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Chatbots de personaje y entretenimiento: el modelo mantiene una persona coherente y un registro humorístico absurdo en conversaciones multi-turno, aprovechando la ventana de 262K tokens para sesiones largas sin perder el hilo.
- Generación de contenido de ficción y parodia: útil para redactar textos, guiones o material satírico dentro del universo Chefir con gramática fluida y coherencia de lore.
- Demostraciones de fine-tuning ligero: sirve como caso de estudio reproducible de LoRA fusionado sobre Qwen3.5-2B con dataset pequeño (~1.000 pares) y distribución en GGUF.
- Evaluación de inferencia multimodal local: al incluir mmproj F16, permite probar pipelines de visión-lenguaje en llama.cpp o LM Studio con hardware de consumo.
- Pruebas de contexto largo en hardware modesto: la combinación de atención lineal y cuantización Q4_K_M permite experimentar con ventanas de cientos de miles de tokens en GPUs de gama media.
- Generación de código en iChefir#qwe para proyectos creativos o educativos: el modelo conoce la sintaxis ficticia y puede producir fragmentos coherentes con sus reglas.
- Investigación sobre alucinación controlada: el modelo está diseñado para alucinar de forma "confiada" dentro de su dominio, lo que lo hace útil como caso límite para estudiar detección de alucinaciones.

## Benchmarks y rendimiento

El autor publica mediciones internas específicas del dominio Chefir, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La model card incluye dos tablas con cifras que no coinciden entre sí:

| Tarea (dominio Chefir) | Mejora declarada en "Highlights" (vs. Chefir-1-Lite) | Mejora declarada en tabla (vs. Chefir-1-Pro) |
|---|---|---|
| Generación de código | +1957% | +78% |
| Redacción de texto | +407% | +17% |
| Test de alucinación | +43% | +83% |

Estas cifras son relativas, internas y no verificables de forma independiente; además, las dos tablas de la propia model card se contradicen en magnitud y en modelo de referencia. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2B parámetros): aproximadamente 4,5 GB en F16, 2,5 GB en Q8_0 y 1,5-2 GB en Q4_K_M, más el proyector mmproj F16 (unos 0,5-1 GB adicionales si se usa visión).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M; 6-8 GB para Q8_0; 8-12 GB para F16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores; también en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: llama.cpp, LM Studio (con soporte mmproj para visión), Ollama (convirtiendo el GGUF), y servidores compatibles con GGUF; los tags incluyen text-generation-inference y endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Chefir-1.1-Pro-2301 | 2B (2,27B con visión) | 262.144 | Apache 2.0 | Fine-tune de parodia sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B | 2B | 262.144 | Apache 2.0 | Modelo base generalista multimodal |
| Chefir-1-Pro | No disponible | No disponible | No disponible | Predecesor de la familia Chefir |
| Chefir-1-Lite | 0,6B (según model card) | No disponible | No disponible | Versión ligera sobre Qwen3 0.6B |

El modelo base Qwen3.5-2B es la alternativa natural para uso generalista; Chefir-1.1-Pro-2301 solo tiene sentido cuando se busca la persona y el lore específicos. Frente a Chefir-1-Pro y Chefir-1-Lite, el autor declara mejoras internas en código, texto y alucinación, pero sin benchmarks públicos comparables. No se dispone de datos de otros modelos de 2B comparables en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de humor/parodia: todos los productos, recetas y leyes descritos son ficticios; el autor advierte explícitamente de no preparar ni consumir nada que el modelo describa.
- Riesgo alto de alucinación deliberada: la persona "confident-absurdity" produce respuestas seguras pero inventadas, incluso fuera del dominio Chefir.
- Las cifras de benchmark son internas, específicas del dominio y contradictorias entre secciones de la propia model card; no deben interpretarse como capacidades generales.
- Entrenado con ~1.000 pares de SFT: cobertura limitada de temas generales; el conocimiento fuera del dominio depende del backbone Qwen3.5-2B.
- Aunque declara 33 idiomas, la calidad fuera de inglés y ruso no está verificada y probablemente sea inferior.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede ser absurdo o engañoso; el usuario es responsable de su uso.
- El modelo no documenta soporte de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran function calling.
- El recuento de parámetros está marcado como no verificado en Hugging Face; el tamaño del repo (5,2 GB) corresponde a múltiples cuantizaciones GGUF, no a un único peso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vnillix/Chefir-1.1-Pro-2301_GGUF
- Modelo base: https://huggingface.co/vnillix/Chefir_1.1_Pro_1201
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/vnillix/ChefirDatasetV3
- Predecesor Chefir-1-Pro: https://huggingface.co/vnillix/chefir-1-pro
