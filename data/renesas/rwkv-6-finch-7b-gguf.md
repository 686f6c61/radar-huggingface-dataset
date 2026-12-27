# Renesas/RWKV-6-Finch-7B-GGUF

## Resumen
RWKV-6-Finch-7B-GGUF son los pesos en formato GGUF del modelo RWKV v6-Finch 7B, publicados por Renesas para ejecutar el modelo sobre el NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit, que es una variante de llama.cpp con backend de NPU. El modelo subyacente proviene de RWKV/v6-Finch-7B-HF y Renesas no ha modificado pesos ni arquitectura: solo aporta los ficheros GGUF adaptados al hardware. La arquitectura RWKV v6 es un modelo recurrente-recurrente lineal, no un transformer, por lo que no usa atención cuadrática. El repositorio aloja aproximadamente 7.636 millones de parámetros en dos variantes: FP16 GGUF y W8A8 (Q8_0 con un factor de escala por fila y ffn_down en FP16). Es relevante para desarrolladores de sistemas embebidos y automoción que quieran ejecutar un modelo de lenguaje de 7B en un SoC con NPU integrado sin depender de GPU dedicadas ni de servicios en la nube; como contrapartida, la unidad de proceso en el borde solo ofrece 5,01 tok/s en decodificación a batch 1, y el uso de FP16 está descartado porque sus pesos no caben en la memoria del NPU.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV v6 (recurrente-recurrente lineal, no transformer) |
| Parámetros totales | 7.635.746.816 (~7,64B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la referencia en el README usa 4096 y pruebas con caché de 2048 tokens |
| Tipos de cuantización | FP16 GGUF; W8A8 (Q8_0 con una escala por fila, ffn_down en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / NPX_Toolkit) |

## Arquitectura y entrenamiento
El modelo base es RWKV v6-Finch 7B, una red recurrente-recurrente lineal de 7,64B de parámetros que sustituye la atención cuadrática de un transformer por un mecanismo de mezcla temporal de complejidad lineal. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Renesas únicamente realiza la conversión a GGUF con `convert_hf_to_gguf.py` (sin otros cambios para el fichero FP16) y genera el fichero W8A8 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`. En cuanto a la innovación práctica relevante, el SDK NPX_Toolkit conduce el modelo a través del backend NPX6 del R-Car X5H usando un NPU de 12 núcleos a 1066 MHz, con opciones como `-fa on` (flash-attention), `-nkvo` (sin caché KV, coherente con la naturaleza recurrente del modelo) y la etiqueta `--no-jinja` para emplear el formato de chat RWKV World (User: / Assistant:) del propio llama.cpp, porque la plantilla de chat almacenada en el GGUF no se ajusta a este modelo.

## Capacidades
- Generación de texto y conversación en modo conversacional (tag `conversational` en el Hub).
- Ejecución en un NPU embebido (NPX6 del R-Car X5H) mediante NPX_Toolkit, con interfaz OpenAI-compatible a través de `llama-server`.
- Compatible con el ecosistema llama.cpp (llama-cli, llama-bench, llama-perplexity), lo que facilita trazabilidad y benchmarking local.
- Formato de chat RWKV World para diálogo; la plantilla embebida en el GGUF debe omitirse con `--no-jinja`.
- No se ha declarado en la información disponible soporte explícito de tool calling, function calling, agentes, visión, audio, matemáticas ni capacidades multilingües concretas.
- No se menciona un modo de razonamiento ni etiquetas think.

## Casos de uso
- Asistente conversacional en cabina o electrónica embebida de vehículo: el modelo se ejecuta en el NPU del R-Car X5H con `llama-server` y una API OpenAI-compatible, sin GPU dedicada, apto para un entorno de automoción con respuesta local y sin latencia de red. Con 5,01 tok/s en decodificación, adecuado a respuestas cortas (por ejemplo, menos de 200 tokens generados).
- Evaluación de arquitecturas recurrentes en NPU: usar `llama-bench` y `llama-perplexity --kl-divergence` con el SDK para medir throughput y deriva numérica frente a CPU F32 (KL 0,049, 90,3% de mismo top token), antes de integrar el modelo en una placa o prototipo.
- Sistema de resumen o etiquetado en un panel industrial con restricciones de espacio y potencia: el modelo de 7B en Q8_0 con ffn_down en FP16 reduce el requisito de memoria del NPU a 18432 MB configurados, y puede procesar prompts de 512 tokens a 34,6 tok/s de prefill.
- Despliegue controlado en fábrica o prototipado con trazabilidad: el repositorio incluye SHA-256 de cada fichero y la revisión concreta probada (7132eaa9991a943d4e99d119567c2599d47bdc5d), de modo que el firmware puede verificar integridad antes de usar el modelo en producción.
- Procesado de texto en el borde en entornos donde el envío de datos a la nube no es viable por soberanía o conectividad (por ejemplo, vehículos o estaciones remotas): el modelo trabaja localmente desde el NPU del SoC con la licencia Apache 2.0.
- Comparativa interna de modelos en la Renesas AI Dashboard: usar el modelo como punto de referencia en el panel de Renesas para contrastar otros modelos desplegados en el R-Car X5H con la misma metodología (`llama-bench` y KL divergence).
- Prototipado de inferencia con llama.cpp en CPU/GPU antes de portar al NPU: el FP16 GGUF se puede cargar en una estación de desarrollo convencional para iterar prompts y después sustituir por la variante W8A8 en la placa.

## Benchmarks y rendimiento
Rendimiento en el R-Car X5H publicado por Renesas (una instancia NPX6, 12 núcleos, 1066 MHz, batch 1):

| SDK | Precisión | Decode (tok/s) | Prefill 512 tok (tok/s) | KL div. vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,01 | 34,6 | 0,049 | 90,3 % |

Con 2048 tokens ya en caché, W8A8 mantiene 34,7 tok/s de prefill y 5,00 tok/s de decode (dd fuse). La medición de precisión se hizo con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 conjuntos de 256 tokens. FP16 no se ofrece en el NPU porque los pesos FP16 no caben en la memoria NPX. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos en la información disponible.

## Requisitos de hardware
- NPU destino: Renesas R-Car X5H, instancia NPX6 de 12 núcleos a 1066 MHz; se recomienda configurar `NPX_MEMORY_MB=18432` para la variante W8A8.
- FP16 no cabe en la memoria del NPU para este modelo según el autor.
- Uso en host de desarrollo: el FP16 GGUF (~15 GB) o el W8A8 (~8 GB) pueden cargarse en llama.cpp estándar; a modo orientativo, el W8A8 puede caber en una GPU de consumo con 8-12 GB de VRAM si se deja ffn_down en FP16, aunque el repositorio no publica requisitos de VRAM para GPU y estos datos son estimaciones, no del autor.
- Despliegue: NPX_Toolkit (llama.cpp con backend NPX, distribución `npx-llm-b001-1.0-rc5.tgz`), que ofrece `llama-cli`, `llama-server` con API compatible con OpenAI y `llama-bench`. En estaciones convencionales sirve llama.cpp, Ollama o cualquier runtime que cargue GGUF.
- Latencia y throughput documentados: 5,01 tok/s de decode y 34,6 tok/s de prefill (512 tokens) en NPX6; sin datos de latencia p95 ni de concurrencia (las cifras son batch 1).
- El SDK se obtiene del portal seguro myRenesas (Gen5 R-Car X5x SW AI) y se probó con xOS v4.32; debe cargarse el driver del NPU antes de lanzar el binario.

## Comparativa con modelos similares
No se han publicado comparativas en la información disponible. El README remite al Renesas AI Dashboard para comparar este modelo con otros, pero los datos de esa comparación no se incluyen aquí.

| Modelo | Parámetros | Contexto | Rendimiento en NPX6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV-6-Finch-7B-GGUF (este) | 7,64B | no disponible (referencia 4096) | 5,01 tok/s decode, 34,6 tok/s prefill | Apache 2.0 | Hugging Face |
| Otros modelos del Renesas AI Dashboard | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado en la model card.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; el KL divergence del 0,049 frente a F32 indica deriva numérica de cuantización, no fiabilidad de contenido.
- Limitaciones de idioma: no se especifican los idiomas soportados; no asumir cobertura amplia sin validación.
- Plantilla de chat: la del GGUF no se ajusta a este modelo, por lo que debe usarse `--no-jinja` en llama-cli y llama-server; de lo contrario el formato de diálogo puede ser incorrecto.
- FP16 no es viable en el NPU por falta de memoria para los pesos, lo que obliga a la variante W8A8.
- Rendimiento muy bajo para uso interactivo general: 5,01 tok/s en decodificación a batch 1 salvo casos de respuestas cortas o precomputadas.
- Requisitos de acceso: el SDK NPX_Toolkit se descarga con credenciales myRenesas, lo que condiciona la reproducibilidad fuera de la cuenta del usuario.
- Licencia: Apache 2.0, permisiva para uso comercial, pero los pesos no tienen garantías del autor y Renesas no documenta evaluación de seguridad o sesgos.
- Versión: el SDK está en release candidate (1.0-rc5) y probado en xOS v4.32; otros firmwares o revisiones de placa no están cubiertos.
- Datos no disponibles: número de tokens de entrenamiento, composición del dataset, alineación (RLHF/DPO), benchmarks de calidad y soporte de tool calling.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Renesas/RWKV-6-Finch-7B-GGUF
- Modelo base: https://huggingface.co/RWKV/v6-Finch-7B-HF
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Guía de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal seguro myRenesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
