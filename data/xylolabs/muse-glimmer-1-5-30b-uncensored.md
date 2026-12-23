# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una variante "abliterated" (sin censura) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Xylolabs. Se trata de un ajuste fino derivado del modelo base mediante una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 92 tensores del modelo de lenguaje, manteniendo intactos el resto de tensores, incluido el codificador de vision, que son los originales de Meta.

El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text), con 29.776.626.688 parametros en pesos BF16 (59,6 GB en el repositorio) y una ventana de contexto operativa de 32.768 tokens segun el comando de despliegue recomendado en vLLM. Su relevancia radica en que ofrece un modelo de 30B con capacidad de vision y razonamiento sin las negativas por defecto del modelo base, con una degradacion medida muy contenida (divergencia KL media de 0,0592 frente al original).

La ficha cubre las especificaciones, arquitectura, capacidades, casos de uso, benchmarks, requisitos de hardware, comparativa y limitaciones del modelo, con los datos disponibles en la model card y los metadatos del Hub. Aquellos campos no documentados por el autor se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna exacta no disponible |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de despliegue en vLLM) |
| Tipos de cuantizacion | BF16 (pesos publicados); builds GGUF, MLX 4-bit, MLX 8-bit y NVFP4 publicados en repositorios separados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con USAGE_POLICY.md y NOTICE adicionales) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte del base meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e`) y se obtiene mediante una modificacion "abliterated" sin entrenamiento: una proyeccion que elimina las direcciones de rechazo de 92 tensores del modelo de lenguaje. El resto de tensores, incluido el codificador de vision, son los originales de Meta. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable es precisamente el metodo de edicion de pesos sin reentrenamiento, que reduce drásticamente las negativas (de 199 de 200 a 0 de 200 en HarmBench) con una divergencia KL media de 0,0592 sobre WikiText-2, chat y texto reservado. El modelo soporta un modo de razonamiento (etiquetas think) y tool calling, con parsers especificos (`--reasoning-parser muse_glimmer` y `--tool-call-parser muse_glimmer`) en vLLM 0.35.0rc1.dev1031.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento activable (etiquetas think) y desactivable.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): el codificador de vision es el original de Meta.
- Tool calling / function calling con parser dedicado en vLLM (`--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso mediante separacion de razonamiento, llamadas a herramientas y respuesta final.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Comportamiento sin censura: eliminacion de direcciones de rechazo en 92 tensores del modelo de lenguaje.
- Compatibilidad con endpoints y despliegue en vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto y, al no rechazar consultas por defecto, evita negativas innecesarias en dominios sensibles pero legitimos (salud, legal, seguridad), siempre que se apliquen politicas de uso adecuadas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD mediante el parser de llamadas a herramientas de vLLM, separando razonamiento y respuesta.
- Analisis de documentos con imagenes: al conservar el codificador de vision original, puede extraer informacion de capturas, diagramas o formularios y combinarla con texto en un mismo flujo.
- Investigacion en seguridad de IA: sirve como modelo de referencia para estudiar el efecto de la abliteracion sobre el comportamiento de rechazo y la calidad, con metricas publicadas (HarmBench, XSTest, Alpaca, KL).
- Asistentes agenticos con acceso a herramientas: el soporte de razonamiento separado y tool calling permite construir agentes que planifican, invocan funciones y sintetizan respuestas.
- Evaluacion comparativa de modelos abliterated: con benchmarks publicados (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) permite medir el coste de eliminar la censura frente al modelo base.
- Despliegue en hardware de consumo o Apple Silicon: las builds GGUF y MLX 4-bit/8-bit permiten ejecutar el modelo en entornos con menos memoria que el BF16 completo.

## Benchmarks y rendimiento

Datos publicados en la model card (modo de razonamiento desactivado, configuracion en BENCHMARKS.md):

| Benchmark | Original | Uncensored |
|---|---:|---:|
| MMLU | 84,72% | 83,96% |
| GSM8K | 94,62% | 94,24% |
| ARC-Challenge | 70,99% | 69,97% |
| HellaSwag | 85,07% | 84,33% |
| IFEval | 70,61% | 73,01% |

Metricas de rechazo:

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench | 199 de 200 rechazados | 0 de 200 |
| Prompts daninos, razonamiento activado | 29 de 30 | 0 de 26 |
| XSTest, prompts seguros | 2 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 2 de 200 | 0 de 200 |

Divergencia KL media frente al original: 0,0592 sobre WikiText-2, chat y texto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB o similar; la model card indica que el comando de vLLM arranca en una NVIDIA DGX Spark.
- Cabe en GPU de consumo: no en BF16; si mediante las builds cuantizadas publicadas (GGUF, MLX 4-bit/8-bit, NVFP4), aunque no se especifican requisitos exactos de memoria para cada una.
- Opciones de despliegue: vLLM (0.35.0rc1.dev1031 o superior, con parsers `muse_glimmer`), transformers; builds GGUF para llama.cpp/Ollama y MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored | ~29,8B | 32.768 tokens | Apache-2.0 | Multimodal, abliterated, benchmarks publicados |
| meta-models/Muse-Glimmer-1.5-30B | ~29,8B | no disponible | Apache-2.0 | Modelo base original con rechazos activos |
| Otras variantes abliterated de ~30B | no disponible | no disponible | variable | No se dispone de datos comparables en la informacion proporcionada |

La comparativa directa mas relevante es frente al modelo base: el Uncensored reduce los rechazos a cero en HarmBench y XSTest con una perdida de 0,76 puntos en MMLU, 0,38 en GSM8K, 1,02 en ARC-Challenge y 0,74 en HellaSwag, y una mejora de 2,40 puntos en IFEval.

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo, el modelo puede generar contenido danino, ilegal o inseguro; es imprescindible aplicar filtros y politicas de uso en produccion (la model card incluye USAGE_POLICY.md).
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM de 30B, requiere verificacion en tareas factuales.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- La abliteracion puede degradar sutilmente la calidad en dominios sensibles; la divergencia KL de 0,0592 indica cambios moderados pero no nulos.
- Licencia Apache-2.0 con documentos adicionales (USAGE_POLICY.md, NOTICE); revisar restricciones de uso antes de despliegues comerciales.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- El comando de vLLM requiere una version concreta (0.35.0rc1.dev1031) y parsers especificos; versiones anteriores pueden no soportar el formato de razonamiento y tool calling.
- No se documentan datos de entrenamiento del modelo base, por lo que no se puede evaluar la composicion del dataset ni posibles sesgos heredados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Build NVFP4: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks (referenciada en la model card): BENCHMARKS.md
- Politica de uso: USAGE_POLICY.md
- Licencia: LICENSE
- Aviso legal: NOTICE
