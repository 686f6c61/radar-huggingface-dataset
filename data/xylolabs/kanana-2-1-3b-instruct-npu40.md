# Xylolabs/kanana-2-1.3b-instruct-NPU40

## Resumen

kanana-2-1.3b-instruct-NPU40 es una compilación del decodificador de texto de kakaocorp/kanana-2-1.3b-instruct para tarjeta NPU PCIe, realizada por Xylolabs mediante su compilador xylo-npu-compiler. No es un modelo nuevo: es un artefacto cuantizado y empaquetado en formato propietario `n40pack` (W8A16, esquema Global8) que contiene el decodificador de texto del modelo original en una única pieza de 1,66 GB. El modelo académico subyacente (Kanana-2 1.3B) es un SLM de Kakao Corp. derivado de Kanana-2-3B mediante un pipeline de poda en cascada y destilación, con atención de ventana deslizante (SWA) y contexto nativo de hasta 32.768 tokens.

Su relevancia es acotada pero específica: permite ejecutar un modelo instruccional coreano-inglés de 1.300 millones de parámetros sobre hardware NPU con aceleración dedicada y un perfil de memoria de KV-cache reducido. Está orientado a desarrolladores que ya dispongan de una tarjeta NPU PCIe compatible con el runtime npu40-rt y necesiten un modelo compacto para tareas de generación de texto y seguimiento de instrucciones.

El repo ocupa 1,7 GB y, según la propia model card, los archivos usan el formato de contenedor anterior, de modo que el runtime npu40-rt solo podrá cargarlos cuando se sustituyan por copias convertidas. La licencia del artefacto es Xylolabs Proprietary License 1.0, mientras que el modelo original se rige por la Kanana Open License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atencion híbrida: diseno 3:1 de capas con Sliding Window Attention (ventana de 1024) y capas de atencion completa; YaRN en capas de atencion completa y RoPE en capas SWA |
| Parametros totales | 1.300 millones (familia kanana-2-1.3b); el repo contiene solo el decodificador de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo original; no se especifica si la compilacion NPU40 conserva el contexto completo |
| Tipos de cuantizacion | W8A16 con esquema Global8, empaquetado en `n40pack` |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | xylolabs-proprietary-1.0 para el artefacto compilado; Kanana Open License Agreement para el modelo original |
| Formato de pesos | `n40pack` (contenedor propietario para NPU PCIe); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Kanana-2-1.3B-Instruct de Kakao Corp., derivado de Kanana-2-3B-Base mediante un pipeline de poda en cascada y destilación progresiva (3B → 2B → 1.3B → 0.9B). La serie Kanana-2 se preentrenó desde cero en clústeres de TPU y se refinó con supervised fine-tuning y reinforcement learning. La arquitectura introduye un layout híbrido 3:1 entre capas de Sliding Window Attention (ventana de 1024 tokens) y capas de atención completa; YaRN se aplica únicamente a las capas de atención completa para preservar el contexto largo. El tokenizer Kanana-2 reporta una mejora de más del 30% en eficiencia de tokenización coreana frente a la generación anterior.

El artefacto que nos ocupa no aporta entrenamiento adicional: Xylolabs toma una revisión concreta del modelo original (`bf4786aa2a1908adce942d53976270132732f720`), cuantiza y compila el decodificador de texto para NPU PCIe mediante xylo-npu-compiler y lo empaqueta en un único archivo `kanana2_1p3b_w8a16o16_global8.n40pack` de 1,66 GB. El esquema Global8 aplica cuantización de pesos a 8 bits con activaciones a 16 bits. Kakao declara que no se emplearon datos de usuarios de Kakao durante el preentrenamiento ni el postentrenamiento.

## Capacidades

- Generación de texto y seguimiento de instrucciones en coreano e inglés (modelo Instruct).
- Razonamiento y tareas de conocimiento general, típicas de un SLM de 1,3B con contexto largo.
- Contexto largo nativo de hasta 32.768 tokens en el modelo original, con reducción de memoria de KV-cache del 72,7% a 32K frente a un modelo de atención completa.
- Tokenización coreana optimizada (más del 30% de eficiencia frente a Kanana-1).
- Capacidad de ejecución sobre NPU PCIe mediante el runtime npu40-rt y la tarjeta compatible con el paquete `n40pack`.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la información disponible.
- No se documenta capacidad de visión ni audio; el artefacto contiene únicamente el decodificador de texto.

## Casos de uso

- Asistentes en coreano para producto: el modelo instruccional y su tokenizer optimizado para coreano permiten respuestas más cortas en tokens que la generación anterior, algo relevante para interfaces de chat integradas con latencia y coste de memoria ajustados.
- Procesado de documentos largos en inglés: el contexto de 32.768 tokens permite resumir informes, contratos o artículos completos en una sola pasada, con el apoyo de SWA para contener el consumo de KV-cache.
- Inferencia en dispositivo con NPU dedicada: despliegue de un modelo de 1,3B en tarjetas PCIe con runtime npu40-rt, pensado para entornos donde no hay GPU convencional o se quiere liberar la CPU/GPU para otras tareas.
- Prototipado de pipelines de chat multilingüe ko/en: al ser un artefacto instruccional compacto, sirve para validar integraciones de texto en ambos idiomas antes de comprometerse con modelos mayores.
- Clasificación y etiquetado de texto en lotes: uso del modelo como generador de etiquetas o reformulaciones sobre conjuntos coreano-inglés, con cuantización W8A16 para reducir el pie de memoria.
- Investigación de atención híbrida y contexto largo: el layout 3:1 SWA/atención completa con YaRN/RoPE permite estudiar el equilibrio entre alcance de contexto y consumo de KV-cache en un modelo pequeño y abierto en origen.

## Benchmarks y rendimiento

La información disponible incluye solo una tabla parcial de evaluación del modelo base (no del Instruct ni del artefacto NPU40): para kanana-2-1.3b-base en MMLU (5-shot) el valor citado es 56, sin que la información proporcione el resto de la tabla ni los resultados de kanana-2-3b-base y de Qwen3-1.7B-Base con los que se compara. No se han publicado resultados de benchmarks del artefacto compilado y cuantizado en la información disponible.

| Benchmark | Metrica | Shot | kanana-2-1.3b-base | kanana-2-3b-base | Qwen3-1.7B-Base |
|---|---|---|---|---|---|
| MMLU | acc | 5 | 56 (valor truncado en la información disponible) | no disponible | no disponible |
| Resto de benchmarks de la tabla original | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El artefacto requiere una tarjeta NPU PCIe compatible con los paquetes `n40pack` y el runtime npu40-rt; no está destinado a GPU convencional.
- Tamaño del archivo de pesos: 1,66 GB en cuantización W8A16 (Global8); el repo completo ocupa 1,7 GB.
- No se dispone de estimación oficial de VRAM más allá del tamaño de los pesos; el KV-cache dependerá de la longitud de contexto, con la reducción de hasta el 72,7% a 32K que aporta SWA en el modelo original.
- No se documentan modelos concretos de NPU recomendados, ni compatibilidad con A100, H100, RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: únicamente el runtime npu40-rt con el formato `n40pack`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: la model card indica que los archivos usan el layout de contenedor anterior y que npu40-rt solo podrá cargarlos cuando se reemplacen por copias convertidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-1.3b-instruct-NPU40 (este modelo) | 1,3B | no especificado para el artefacto (32.768 en el original) | `n40pack` / npu40-rt | xylolabs-proprietary-1.0 (y Kanana Open License en origen) | Hugging Face, 0 descargas, 0 likes |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32.768 | pesos estándar del modelo base (no especificado en la información disponible) | Kanana Open License Agreement | Hugging Face, modelo oficial de Kakao |
| kakaocorp/kanana-2-3b-instruct | 3B | no disponible | pesos estándar del modelo base (no especificado) | Kanana Open License Agreement | Hugging Face, modelo oficial de Kakao |
| Qwen3-1.7B-Base | 1,7B | no disponible | no disponible | no disponible en la información proporcionada | citado como comparativa en la model card de Kanana-2 |

Las comparativas directas de rendimiento entre estos modelos no están disponibles en la información; únicamente se conoce una entrada parcial de MMLU 5-shot para kanana-2-1.3b-base.

## Limitaciones y advertencias

- Licencia restrictiva en dos capas: el artefacto compilado se rige por Xylolabs Proprietary License 1.0, y el modelo original por Kanana Open License Agreement, que permite desarrollo y servicios propios pero exige una licencia separada de Kakao Corp. para distribución comercial embebida en dispositivos de terceros.
- El uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, obligación que se extiende a terceros a los que se redistribuyan los archivos.
- El artefacto no es portable: solo funciona con el runtime npu40-rt y hardware NPU compatible; no sirve para GPU, CPU ni otros stacks de inferencia.
- Riesgo de incompatibilidad inmediata: según la model card, los archivos están en un layout de contenedor anterior y npu40-rt no los cargará hasta que se conviertan.
- La cuantización W8A16 puede degradar la precisión respecto al modelo Instruct original; no se han publicado evaluaciones del artefacto compilado.
- Solo se soportan coreano e inglés; no hay garantías para otros idiomas.
- Riesgo de alucinación y sesgos propios de un SLM de 1,3B: el modelo puede inventar hechos, citas o datos, especialmente con contexto largo o preguntas fuera de dominio.
- El repo contiene únicamente el decodificador de texto: no incluye capacidades multimodales ni otros componentes.
- No está documentado el soporte de tool calling ni de flujos agénticos, por lo que no conviene asumir su disponibilidad en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso en producción.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/Xylolabs/kanana-2-1.3b-instruct-NPU40
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Modelo base en revisión concreta: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct/tree/bf4786aa2a1908adce942d53976270132732f720
- Compilador NPU de Xylolabs: https://github.com/XylolabsInc/xylo-npu-compiler
- Repo del formato Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog técnico de Kakao: https://tech.kakao.com/posts/826
- Guías de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Kanana-2 3B Base: https://huggingface.co/kakaocorp/kanana-2-3b-base
- Kanana-2 3B Instruct: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Kanana-2 1.3B Base: https://huggingface.co/kakaocorp/kanana-2-1.3b-base
