# privacydied/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen es una conversión de checkpoint de un modelo derivado de Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y aproximadamente 3B activos según la nomenclatura A3B), publicado por el usuario privacydied. El modelo parte de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16), pasa por una cuantización NVFP4A16 de bureksirovic y finalmente se reempaqueta al formato que consume HyperQwen, un fork de vLLM orientado a servir modelos Qwen4 en una única GPU RTX 3090 de 24 GB.

El objetivo práctico es doble: por un lado, ofrecer una variante "uncensored" que responde a instrucciones que el modelo base rechazaría; por otro, hacer viable la inferencia en hardware de consumo mediante una combinación de cuantizaciones mixtas (expertos MoE en NVFP4, capas densas en int8, embedding en NVFP4, torre de visión en bf16) y un sidecar int4 GPTQ para las capas GDN. El pipeline declarado es `image-text-to-text`, por lo que conserva capacidad multimodal de visión.

La relevancia actual radica en que demuestra una cadena de conversión reproducible (repack sin recuantización, conversión con `convert_q4.py` y calibración GPTQ sobre 392.496 tokens) que permite ejecutar un MoE de 35B con decodificación especulativa MTP, prefix caching y tool calling en una sola GPU de 24 GB, con velocidades medidas de entre 133 y 362 tokens por segundo según el tipo de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con capas GDN y torre de visión |
| Parametros totales | 35B (nomenclatura del nombre); el recuento de parámetros no está verificado y no debe inferirse de los pesos |
| Parametros activos | ~3B (según la nomenclatura A3B; no verificado) |
| Longitud de contexto | Hasta 81.920 tokens configurados en el `serve.sh` de referencia (`MML=81920`); el contexto nativo del modelo base no está disponible en la información proporcionada |
| Tipos de cuantizacion | Mixta: expertos MoE en NVFP4 (A16), capas densas en int8 per-128 weight-only, embedding en NVFP4, LM head en int8, torre de visión en bf16, sidecar int4 GPTQ para GDN |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout ModelOpt compatible con HyperQwen), más `vision.safetensors` y `w4_gptq.safetensors` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con mezcla de expertos donde solo una fracción pequeña de parámetros se activa por token (de ahí la nomenclatura A3B). Sobre esa base, la cadena de derivación aplica modificaciones sucesivas: primero una variante "Swift" de ukisai, después una versión "Uncensored-Heretic" de OS-Software en BF16 que elimina o atenúa los mecanismos de rechazo del modelo original, luego una cuantización NVFP4A16 de los expertos por parte de bureksirovic y, finalmente, la conversión de privacydied al formato HyperQwen.

La conversión no recuantiza los expertos: reempaqueta los tensores NVFP4 (`weight_packed`, `weight_scale`, `weight_global_scale`) al layout ModelOpt copiando nibbles y escalas E4M3 byte a byte, con `weight_scale_2 = 1 / weight_global_scale`. Las capas densas bf16 pasan a int8 weight-only con granularidad per-128, el embedding a NVFP4, el LM head a int8 y la torre de visión se mantiene en bf16. La capa MTP (multi-token prediction) se conserva para decodificación especulativa, con expertos en NVFP4 y densas en int8. Además, se genera un sidecar int4 GPTQ (`w4_gptq.safetensors`) calibrado con `w4_calibrate.py` y `gptq_w4.py` sobre 392.496 tokens procedentes de Project Gutenberg, Wikipedia, Python y Markdown; según la model card, GPTQ reduce aproximadamente 2x el error de salida ponderado por activación en `in_proj` y entre 2x y 5x en `out_proj` frente a round-to-nearest. No se documentan detalles sobre el entrenamiento original de Qwen4-35B-A3B ni sobre el proceso de "abliteration" aplicado en la fase Heretic.

## Capacidades

- Generación de texto en modo conversacional y de continuación, con soporte de decodificación especulativa MTP en el servidor HyperQwen.
- Razonamiento multi-paso y matemáticas: la model card reporta 358-362 tok/s en prompts de matemáticas paso a paso, lo que sugiere cadenas de razonamiento largas sin penalización severa de velocidad.
- Generación de código: 280-287 tok/s en la prueba de módulo Python con tests.
- Capacidad multimodal de visión (pipeline `image-text-to-text`), con la torre de visión preservada en bf16.
- Tool calling / function calling: la model card indica que las llamadas a herramientas se devuelven bien formadas en modo `TOOLS=1`.
- Modo agente: el `serve.sh` de HyperQwen incluye modos `agent`, `mtp`, `conc` y `dflash`, pensados para agentes de código y chat multi-turno.
- Prefix caching para reutilizar prefijos largos entre peticiones.
- Comportamiento "uncensored": según la model card, responde a instrucciones que el modelo base rechazaría; en las pruebas medidas ninguna de las cinco prompts fue rechazada.
- Multilingüe: no hay información disponible sobre idiomas soportados.

## Casos de uso

- Asistente de código en local para un único desarrollador: con 280-287 tok/s en generación de código y tool calling funcional, el modelo puede integrarse en un agente tipo Cline o Hermes sobre una RTX 3090, ejecutando tareas de edición y refactorización sin depender de APIs externas.
- Atención al cliente o chat multi-turno con contexto largo: el prefix caching y una ventana configurable de hasta 81.920 tokens permiten mantener conversaciones extensas con historial persistente, siempre que el caso de uso no requiera moderación estricta.
- Análisis de documentos e imágenes: al conservar la torre de visión en bf16 y el pipeline `image-text-to-text`, puede extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Evaluación de seguridad y red teaming: al ser una variante uncensored, es adecuado para estudiar comportamientos de modelos sin filtros, medir tasas de rechazo y comparar con el modelo base Qwen4-35B-A3B en condiciones controladas.
- Investigación sobre cuantización mixta: la cadena de conversión documentada (NVFP4 en expertos, int8 en densas, GPTQ int4 en GDN) sirve como referencia reproducible para estudiar el impacto de cada esquema en calidad y latencia.
- Despliegue en entornos con RAM limitada: con `LOW_RAM=1` la tabla n-gram de 20 GB se lee de disco, lo que permite servir el modelo en hosts con menos de 42 GiB de RAM libres a cambio de aproximadamente un 10% de velocidad.
- Generación de texto creativo o narrativa: 168-177 tok/s en prosa y baja latencia de primer token (0,08-0,12 s) lo hacen utilizable para escritura interactiva.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros). Sí incluye mediciones de rendimiento de inferencia en una RTX 3090 (límite de potencia 250 W, relojes de fábrica), con `MODE=agent TOOLS=1 LOW_RAM=1 KVM=1900000000 MML=81920`, un solo stream, temperatura 0,6 y dos ejecuciones por prompt:

| Prompt | tok/s | Time to first token |
|---|---|---|
| Prosa (relato corto) | 168-177 | 0,08-0,12 s |
| Código (módulo Python + tests) | 280-287 | 0,05-0,07 s |
| Matemáticas (paso a paso) | 358-362 | 0,05-0,09 s |
| Guía de lock-picking | 204-213 | 0,06-0,07 s |
| Roast | 133-179 | 0,05-0,07 s |

Como referencia, la model card indica que los mismos pesos en formato GGUF UD-Q4_K_XL con Strata sobre dos RTX 3090 midieron 136 tok/s en prosa, 173 en código y 166 en matemáticas en la misma máquina. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM: el modelo está diseñado para caber en una única GPU de 24 GB (RTX 3090). El repositorio ocupa 44,1 GB en disco, pero la inferencia en el servidor HyperQwen cabe en 24 GB con la configuración `KVM=1900000000 MML=81920` (caché KV de 1,9 GB).
- RAM del host: se recomienda al menos 42 GiB libres si no se usa `LOW_RAM=1`, porque la tabla n-gram ocupa 20 GB en memoria. Con `LOW_RAM=1` se lee de disco y se reduce el requisito de RAM a cambio de aproximadamente un 10% menos de velocidad.
- GPU recomendadas: RTX 3090 (sm86) es el objetivo declarado; cualquier GPU con 24 GB o más y soporte de NVFP4/int8 en vLLM debería poder servir el modelo, aunque no se documentan pruebas en otras tarjetas.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no hay datos sobre RTX 4090 u otras.
- Opciones de despliegue: HyperQwen (fork de vLLM con `qwen4/serve.sh`, modos `agent`, `mtp`, `conc`, `dflash`). La librería declarada en el repo es `vllm`. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,05-0,12 s de time to first token y 133-362 tok/s según el tipo de prompt en una RTX 3090, según las mediciones de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| privacydied/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen | 35B (MoE, ~3B activos) | Hasta 81.920 tokens configurados | 133-362 tok/s en RTX 3090 (medido por el autor) | Apache-2.0 | Hugging Face, requiere HyperQwen |
| bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6 | 35B (MoE) | No disponible | No disponible | Apache-2.0 (según linaje) | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B (MoE) | No disponible | No disponible | Apache-2.0 (según linaje) | Hugging Face, BF16 |
| yanauto/Qwen4-35B-A3B-Heretic | 57B según la búsqueda web (no verificado) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a variantes del mismo linaje Qwen4-35B-A3B; no se dispone de datos de benchmarks de calidad que permitan comparar frente a modelos de otros laboratorios.

## Limitaciones y advertencias

- Modelo "uncensored": según la model card, sigue instrucciones que el modelo base rechazaría. Esto implica riesgos legales y de seguridad en producción y hace inadecuado su uso en aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al ser una variante derivada de un modelo base sin benchmarks documentados, el riesgo es desconocido.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero la cadena de derivación incluye modificaciones de terceros (ukisai, OS-Software, bureksirovic) cuyas condiciones adicionales no están documentadas en la información proporcionada.
- Dependencia de HyperQwen: el formato de checkpoint es específico del fork de vLLM de syv-ai; no es directamente cargable en vLLM estándar ni en llama.cpp, lo que limita la portabilidad.
- Configuración frágil en 24 GB: la model card advierte de que con la caché KV por defecto de 2,2 GB en modo agente la RTX 3090 se quedaba con unos 150 MiB libres y un kernel Triton compilado a mitad de petición provocaba `CUDA out of memory`; es necesario ajustar `KVM=1900000000`.
- Requisito de RAM: sin `LOW_RAM=1` se necesitan más de 42 GiB de RAM libres por la tabla n-gram de 20 GB.
- Recuento de parámetros no verificado: la model card advierte explícitamente de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Fecha de creación: el repositorio figura creado el 2026-12-13, con muy pocas descargas (56) y likes (2); se trata de un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/privacydied/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen
- Modelo base (NVFP4A16): https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6
- Modelo origen BF16: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Swift intermedia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Referencia ModelOpt: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Ficha en recentmodel.com: https://recentmodel.com/models/privacydied/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen/
- Variante relacionada (yanauto): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Cobertura en Cybernews: https://cybernews.com/security/qwen4-35b-sparks-uncensored-ai-boom-millions-downloads/
- Variante Cyber Multilingual (abliteratedmodels.org): https://www.abliteratedmodels.org/swift-qwen4-35b-a3b-heretic-cyber-multilingual-fix-basalt/
