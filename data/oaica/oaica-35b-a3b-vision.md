# oaica/oaica-35b-a3b-vision

## Resumen

Oaica 35B A3B Vision (260827) es un modelo multimodal de tipo MoE (mixture of experts) publicado por el usuario oaica, que empaqueta el backbone de código Kwaipilot/KAT-Coder-V2.5-Dev (linaje Qwen3.6-35B-A3B, Apache-2.0) junto con una torre de visión de Qwen3.6-35B-A3B (Alibaba Cloud) dentro de un contenedor propietario `.oqm`. El artefacto es un único fichero de 40,8 GB (variante k4h) o 70,3 GB (bf16) que incluye el tokenizador `apexneu_unified_48k_v5` y la torre de visión embebida como extent `global.vision.tower.safetensors` (~893 MB, 333 tensores, BF16).

El modelo está orientado a generación de código, tool calling y razonamiento multimodal (entrada de imágenes vía `image_url` en `/v1/chat/completions`). Su relevancia radica en la propuesta de despliegue: un servidor multimodal autocontenido sin GGUF ni puente Python, con encoder de visión en proceso y arranque "GGUF-free". La arquitectura declarada en las etiquetas es MoE con atención gated-deltanet, y el modelo base es Kwaipilot/KAT-Coder-V2.5-Dev.

La licencia es mixta: los pesos del backbone son Apache-2.0 (Kwaipilot/Kuaishou) y la torre de visión es de Alibaba Cloud, pero el formato `.oqm` y el motor de inferencia `oaica` (Rust/CUDA) son propietarios de BizTransit Sdn Bhd y no están cubiertos por Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención gated-deltanet; backbone Qwen3.6-35B-A3B; torre de visión embebida |
| Parametros totales | 35B (según nomenclatura del modelo; no se detalla desglose en la model card) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura) |
| Longitud de contexto | No disponible en la model card; el ejemplo de servidor usa `--max-seq 8192` |
| Tipos de cuantizacion | k4h (packing k4h con `--cpu-moe-passthrough`) y bf16 |
| Idiomas soportados | en, code |
| Licencia | biztransit-proprietary (pesos Apache-2.0; contenedor `.oqm` y motor `oaica` propietarios) |
| Formato de pesos | `.oqm` (contenedor propietario), `.pqm` (nombre legacy, byte-idéntico), `.tok` (tokenizador); build bf16 en safetensors en repo separado |

## Arquitectura y entrenamiento

La model card describe el modelo como un MoE basado en Qwen3.6-35B-A3B con atención gated-deltanet, empaquetado sobre el backbone Kwaipilot/KAT-Coder-V2.5-Dev (linaje upstream sin modificar, Apache-2.0). La torre de visión de Qwen3.6-35B-A3B se incrusta en el propio fichero como extent `global.vision.tower.safetensors` (~893 MB, 333 tensores, BF16), lo que permite un único artefacto más tokenizador para servir el modelo multimodal completo.

No se proporcionan datos de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal más allá de la mención a gated-deltanet en las etiquetas. El modelo se distribuye en dos variantes de cuantización (k4h y bf16) con la misma torre de visión embebida; la variante k4h está pensada para ejecutarse con `--cpu-moe-passthrough` incluso con 0 VRAM, y la bf16 para GPU de clase A100 o con offload `--gpu-mem <GiB>`.

## Capacidades

- Generación de texto y código (el backbone es un modelo de código KAT-Coder).
- Razonamiento multimodal: entrada de imágenes mediante arrays de contenido `image_url` en `/v1/chat/completions`, con encoder de visión en proceso.
- Tool calling / function calling (etiqueta `tool-calling` en la model card).
- Capacidades de agente y razonamiento multi-paso (según etiquetas `moe`, `code`, `tool-calling`).
- Multilingüe limitado a inglés y código (`language: en, code`).
- Despliegue autocontenido: arranque sin GGUF, sin puente Python, con el encoder de visión integrado en el contenedor.
- Compatibilidad con nombres de variables canónicos (`OAICA_OQM`, `OAICA_OQM_STANDALONE`, `OAICA_TOKENIZER`) y alias legacy (`PRISMX_PQM*`, `PRISM_PQM*`, `PRISMX_TOKENIZER`).

## Casos de uso

- Generación de código en producción: el backbone KAT-Coder y la etiqueta `tool-calling` permiten integrar el modelo en pipelines de CI/CD para autocompletar, revisar diffs o generar tests, con la ventaja de un único artefacto desplegable.
- Asistente de programación con capturas de pantalla: la torre de visión embebida permite adjuntar imágenes (mockups, errores de consola, diagramas) junto a prompts de código, con TTFT de ~1,3 s con imagen según la model card.
- Atención al cliente técnica multiformato: el modelo puede procesar conversaciones multi-turno con imágenes de errores o interfaces y responder en inglés, usando la ventana configurada (`--max-seq 8192` en el ejemplo).
- Automatización de agentes con tool calling: el soporte de function calling y razonamiento multi-paso permite construir agentes que invocan herramientas externas en flujos de desarrollo.
- Despliegue en entornos sin GPU: la variante k4h con `--cpu-moe-passthrough` puede ejecutarse en cualquier VRAM, incluida 0, lo que facilita pruebas locales y entornos de desarrollo sin acelerador.
- Servidor multimodal autocontenido: al no requerir GGUF ni puente Python, el artefacto `.oqm` más tokenizador simplifica el empaquetado en contenedores y la distribución en entornos aislados.
- Análisis de documentación técnica con imágenes: extracción y razonamiento sobre diagramas o capturas combinados con código, aprovechando el encoder de visión en proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante k4h (40,8 GB en disco) está diseñada para ejecutarse con `--cpu-moe-passthrough` incluso con 0 VRAM; la variante bf16 (70,3 GB en disco) requiere VRAM de clase A100 o usar `--gpu-mem <GiB>` para offload.
- GPU recomendadas: A100 para la variante bf16 según la model card; no se especifican otras GPU recomendadas.
- Cabe en GPU consumer: no se indica explícitamente; la variante k4h con passthrough de CPU-MoE está pensada para funcionar en cualquier VRAM, incluida 0.
- Opciones de despliegue: servidor propietario `oaica_server` (Rust/CUDA) con variables `OAICA_OQM`, `OAICA_OQM_STANDALONE` y `OAICA_TOKENIZER`; ejemplo de arranque con `--n-cpu-moe 28 --moe-cache-experts 2048 --max-batch 1 --max-seq 8192`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT con imagen de ~1,3 s según la model card; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Oaica 35B A3B Vision | 35B (A3B activos) | No disponible (ejemplo con 8192) | biztransit-proprietary (pesos Apache-2.0) | `.oqm` / `.pqm` / safetensors bf16 | Hugging Face (oaica) |
| Kwaipilot/KAT-Coder-V2.5-Dev | No disponible | No disponible | Apache-2.0 (upstream) | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (A3B activos) | No disponible | Apache-2.0 (según model card) | No disponible | No disponible en la información |

La comparativa se limita a los modelos citados en la model card (el backbone upstream y el modelo base Qwen3.6-35B-A3B); no se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; el modelo es de código y razonamiento, por lo que se recomienda validación en producción.
- Limitaciones de contexto e idioma: solo se declaran inglés y código (`en, code`); no hay datos de longitud de contexto en la model card más allá del ejemplo con `--max-seq 8192`.
- Restricciones de licencia: los pesos del backbone son Apache-2.0 (Kwaipilot/Kuaishou) y la torre de visión es de Alibaba Cloud, pero el contenedor `.oqm` y el motor `oaica` son propietarios de BizTransit Sdn Bhd y no están cubiertos por Apache-2.0; el uso comercial del contenedor y del motor requiere revisar el NOTICE.
- Caveats de producción: el despliegue depende del servidor propietario `oaica_server`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Los nombres legacy de variables (`PRISMX_PQM*`, `PRISM_PQM*`, `PRISMX_TOKENIZER`) están deprecados y el motor imprime un aviso al arrancar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que limita la evidencia externa de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-vision
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Build bf16 en safetensors: https://huggingface.co/oaica/oaica-35b-a3b-vision-bf16
- Hermano text-only (bf16): https://huggingface.co/oaica/oaica-35b-a3b
- Hermano text-only (k4h): https://huggingface.co/oaica/oaica-35b-a3b-dev
- Hermano malayo + visión: https://huggingface.co/oaica/oaica-35b-a3b-malay-vision
- NOTICE con atribución por componente y texto Apache-2.0: https://huggingface.co/oaica/oaica-35b-a3b-vision/blob/main/NOTICE
