# ukisai/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift Qwen4-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Swift Qwen4-35B-A3B, un derivado de Qwen4-35B-A3B desarrollado por UkisAI mediante post-entrenamiento orientado a la eficiencia de razonamiento. El modelo base emplea una arquitectura MoE con atencion hibrida y cuenta con 35.896.231.808 parametros totales (aproximadamente 35,9 B), de los cuales solo una fraccion se activa por token, lo que reduce el coste computacional en inferencia.

El objetivo del modelo es reducir el consumo de tokens de razonamiento sin sacrificar precision: segun la model card, logra un 54,2 % menos de tokens de pensamiento en mediana en Terminal-Bench 2.1 (48,2 % menos en media) mientras mejora al modelo base en tareas de codigo, matematicas, seguimiento de instrucciones y agentic benchmarks. Esta ficha cubre la distribucion GGUF, pensada para su uso con llama.cpp y entornos de cuantizacion local, publicada bajo licencia Apache 2.0.

La relevancia actual reside en la combinacion de tres factores: un modelo MoE grande con capacidad multimodal (pipeline image-text-to-text), una reduccion sustancial del coste de razonamiento en tokens, y una distribucion en GGUF con ficheros cuantizados que permite desplegarlo en hardware de consumo. El repositorio acumula 995.082 descargas y 326 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (transformer) |
| Parametros totales | 35.896.231.808 (~35,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (con imatrix); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) con atencion hibrida, segun se desprende de la descripcion del proceso de destilacion "module-decoupled on-policy distillation tailored to Qwen4's hybrid-attention MoE architecture". UkisAI aplica sobre ese base un post-entrenamiento que combina destilacion on-policy contextual (arxiv:2608.07935) con "adaptive entropy-sparing" (arxiv:2611.11901) para razonamiento eficiente.

La innovacion principal del metodo es identificar los tokens de alta entropia asociados a "pathological overthinking" y penalizarlos sin recompensar directamente la brevedad del razonamiento. Ademas, la destilacion desacopla modulos: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y ganancias en matematicas y codigo, mientras que las capas de atencion se anclan con KL respecto al base para preservar la precision en tareas agenticas de horizonte largo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento eficiente (etiquetas think), orientado a reducir tokens de razonamiento.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Generacion y resolucion de codigo, con mejoras reportadas en LiveCodeBench (+7,1 pp) y DeepSWE v1.1 (+1,2 pp) frente al base.
- Matematicas, con mejora de +1,3 pp en AIME 2026.
- Razonamiento agentico y uso en entornos de terminal, con +7,0 pp en Terminal-Bench 2.1.
- Seguimiento de instrucciones y comportamiento conversacional.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo muestra mejoras especificas en Terminal-Bench 2.1 (+7,0 pp) y esta disenado para tareas agenticas de horizonte largo, por lo que encaja en pipelines que ejecutan comandos y verifican resultados de forma iterativa.
- Asistentes de programacion en produccion: con mejoras en LiveCodeBench y DeepSWE v1.1, puede integrarse en flujos de generacion de codigo, revision de parches y resolucion de issues donde el coste por token de razonamiento importa.
- Razonamiento matematico asistido: util en tutoria o resolucion de problemas donde la reduccion de tokens de pensamiento (54,2 % menos en mediana) abarata la inferencia sin perder precision (AIME 2026 +1,3 pp).
- Despliegue local en hardware de consumo: al distribuirse en GGUF, puede ejecutarse con llama.cpp en equipos con GPU consumer, lo que facilita prototipado y uso offline.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados.
- Evaluacion comparativa de eficiencia de razonamiento: investigadores pueden usar el modelo para estudiar tecnicas de reduccion de tokens de pensamiento y su impacto en precision, con protocolos de evaluacion publicados en el repositorio de configuraciones de benchmarks.

## Benchmarks y rendimiento

Los datos disponibles comparan Swift Qwen4-35B-A3B con el modelo base Qwen4-35B-A3B, con medias de cinco semillas (0-4) por modelo y protocolos de evaluacion guardados.

| Benchmark | Mejora frente al base |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |

| Metrica de tokens de razonamiento | Valor |
|---|---|
| Reduccion mediana en Terminal-Bench 2.1 | 54,2 % menos |
| Reduccion media en Terminal-Bench 2.1 | 48,2 % menos |

No se han publicado en la informacion disponible las puntuaciones absolutas por benchmark, solo las diferencias frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~35,9 B parametros totales en un modelo MoE, el peso en memoria depende del nivel de cuantizacion GGUF elegido; los ficheros cuantizados reducen el requisito frente a FP16/BF16.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, al distribuirse en GGUF y estar orientado a llama.cpp, aunque el nivel de cuantizacion concreto determina si encaja en GPU de consumo.
- Opciones de despliegue: llama.cpp (soporte nativo por formato GGUF); otras herramientas como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B-GGUF | ~35,9 B (MoE) | no disponible | Mejora al base en Terminal-Bench 2.1, LiveCodeBench, AIME 2026 y DeepSWE v1.1 | Apache 2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B (base) | ~35,9 B (MoE) | no disponible | Referencia base; Swift lo supera en los benchmarks citados | no disponible | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como todo modelo generativo, requiere verificacion en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio base y las condiciones de los modelos derivados.
- Caveats para produccion: los benchmarks reportados son diferencias relativas frente al base y no puntuaciones absolutas; los niveles de cuantizacion GGUF concretos no estan detallados, por lo que el rendimiento puede variar segun el fichero elegido. El repositorio ocupa 879,4 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Paper (destilacion on-policy contextual): https://arxiv.org/pdf/2608.07935
- Paper (adaptive entropy-sparing): https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
