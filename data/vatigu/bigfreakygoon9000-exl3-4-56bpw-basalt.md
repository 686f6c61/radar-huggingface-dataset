# Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt

## Resumen

BigFreakyGoon9000-EXL3-4.56bpw-Basalt es un paquete de cuantización y reempaquetado en formato `.basalt` del ajuste fino BigFreakyGoon-9000 de UltimateIntent, derivado a su vez del modelo base Qwen/Qwen3.8-Flash-Next. Lo publica el usuario Vatigu y no contiene pesos originales: su función es convertir los pesos ya cuantizados a EXL3 (4,56 bits por peso) en un único fichero compatible con la librería basalt. La arquitectura del modelo subyacente es un transformer con mezcla de expertos (MoE) y torre de visión, según se desprende de las secciones del repositorio (`experts`, `vision`, `mtp`).

El paquete está orientado a usos experimentales de escritura creativa, rol y conversación, con etiquetas `nsfw`, `erp` y `not-for-all-audiences`, y dispone de un drafter MTP y una tabla de n-gramas para decodificación especulativa. Su relevancia práctica es que permite cargar un modelo de gran tamaño (121 GiB de pesos, ~76 GiB de VRAM más RAM del host) en una única GPU de 96 GB sin descargar expertos a disco. La licencia es la Qwen Community License 1.0, no permisiva como MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión y drafter MTP (según estructura del repo) |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el benchmark incluye prefill de 16k, sin especificar máximo) |
| Tipos de cuantizacion | EXL3 a 4,56 bpw |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | Basalt (`.basalt`, fichero único con secciones dense, experts, gguf, mtp, vision y hc8) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE): el repositorio separa proyecciones densas (`dense`, `dense.index`), expertos enrutados (`experts`, `experts.layout`), embeddings y cabezas en `gguf`, un drafter MTP (`mtp/*` con `draft_vocab`), una torre de visión (`vision/mmproj`, `vision/text_vocab`) y coeficientes de hiperconexión (`hc8`). El ajuste fino y la abliteración son obra de UltimateIntent; este repositorio únicamente cuantiza a EXL3 4,56 bpw y empaqueta. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF, DPO u otros).

La innovación técnica relevante del paquete es la decodificación especulativa con el drafter MTP y la tabla de n-gramas incluidos. El autor midió que la ventana óptima no es la por defecto: con `--spec 8` el decodificado estructurado alcanza 609 ± 2 tokens/s frente a 188 ± 1 sin especulación, con una tasa de aceptación del 98,2 %. En prosa y conversación la ventana de 6 es suficiente (324 y 418 tokens/s respectivamente), porque los borradores adicionales se rechazan. El prefill de 16k ronda los 5.500 tokens/s.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Escritura creativa, narración y role-play (etiquetas `creative-writing`, `storytelling`, `roleplay`, `erp`).
- Modelo multimodal de imagen y texto (`image-text-to-text`) mediante torre de visión.
- Decodificación especulativa nativa con drafter MTP y tabla de n-gramas.
- Ajuste fino con LoRA y abliteración aplicada por el autor original (según etiquetas `lora`, `abliteration`, `fine-tuned`).
- No hay información disponible sobre tool calling, function calling, agentes, matemáticas o códigos.

## Casos de uso

- Rol y narrativa interactiva en inglés: el paquete carga en una GPU de 96 GB con los expertos residentes y permite generar conversaciones largas a más de 400 tokens/s con `--spec 6`, lo que es adecuado para sesiones en tiempo real.
- Generación de prosa estructurada por capítulos: la tasa de decodificado de 324 tokens/s con especulación hace viable generar textos largos sin esperas perceptibles.
- Evaluación de modelos experimentales de escritura: el tag `experimental` y la ausencia de evaluación de capacidades lo sitúan como objeto de estudio para investigadores que analicen ajustes finos con abliteración.
- Despliegue en un servidor monogpu con 96 GB: el autor confirma 75,4-76,2 GiB de carga con 125,6 GiB de RAM de host, sin streaming de expertos desde SSD, lo que simplifica la infraestructura.
- Estudio de cuantización EXL3 4,56 bpw: la coexistencia con el repositorio hermano `-EXL3-4.56bpw` para exllamav3/TabbyAPI permite comparar el mismo modelo en dos formatos.
- Investigación sobre decodificación especulativa: el barrido de `--spec 0/6/8` y las tasas de aceptación publicadas sirven como referencia reproducible para ajustar ventanas de borrador en modelos MoE.

## Benchmarks y rendimiento

El autor publica resultados propios de `basalt-bench` en una RTX PRO 6000 Blackwell (96 GB), 125,6 GiB de RAM de host, 600 W, build `1b7ed2f163`, `--seed 1 -r 3`. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Prueba | `--spec 0` | `--spec 6` | `--spec 8` |
|---|---|---|---|
| Decodificado estructurado (tokens/s) | 188 ± 1 | 550 ± 4 | 609 ± 2 |
| Decodificado conversacional (tokens/s) | 187 ± 5 | 411 ± 19 | 418 ± 24 |
| Decodificado en prosa (tokens/s) | 187 ± 5 | 324 ± 13 | 324 ± 14 |
| Prefill 16k (tokens/s) | 5.513 ± 463 | 5.509 ± 512 | 5.506 ± 450 |
| Aceptación struct / conv / prose | — | 98,1 / 80,5 / 66,7 % | 98,2 / 81,0 / 66,6 % |
| Tokens por ventana struct / conv / prose | — | 5,06 / 3,02 / 2,11 | 6,93 / 3,20 / 2,14 |

## Requisitos de hardware

- VRAM: 75,4-76,2 GiB medidos con el paquete completo cargado (expertos en memoria, sin descarga a SSD).
- RAM de host: 125,6 GiB en el equipo de medida; el autor advierte sensibilidad al ancho de banda de RAM del host porque los expertos se transmiten.
- GPU: una RTX PRO 6000 Blackwell de 96 GB queda holgada; no hay datos para GPU de 80 GB ni menores.
- GPU de consumo: no disponible; el tamaño de pesos de 121 GiB y los ~76 GiB de VRAM lo descartan en tarjetas de 24 GB o 48 GB sin estrategias adicionales no documentadas.
- Despliegue: librería basalt con `basalt-bench`; el repositorio hermano `-EXL3-4.56bpw` está destinado a exllamav3 y TabbyAPI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (188-609 tokens/s en decodificado según caso y ventana; ~5.500 tokens/s en prefill de 16k).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BigFreakyGoon9000-EXL3-4.56bpw-Basalt | No disponible | No disponible | 188-609 tok/s (spec 0-8), 5.500 tok/s prefill 16k | Qwen Community License 1.0 | HF, formato basalt |
| Vatigu/BigFreakyGoon9000-EXL3-4.56bpw | No disponible | No disponible | No disponible | Qwen Community License 1.0 | HF, para exllamav3/TabbyAPI |
| UltimateIntent/BigFreakyGoon9000-GGUF | No disponible | No disponible | No disponible | Qwen Community License 1.0 | HF, GGUF |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Qwen Community License 1.0 | HF, modelo base |

## Limitaciones y advertencias

- No hay evaluación de capacidades, rechazos ni "suavizado" en este modelo; el autor indica expresamente que los números son de rendimiento en una máquina, no sobre calidad ni comportamiento.
- Riesgo de alucinación: no disponible; no se ha medido.
- Sesgos: no disponible; el origen es un ajuste fino con abliteración, lo que elimina mecanismos de rechazo pero no está cuantificado.
- Idioma: solo inglés.
- Licencia Qwen Community License 1.0 (no MIT), con condiciones completas en el fichero `LICENSE`; las derivadas deben heredarla y hay que revisar los términos de uso comercial.
- Contenido `nsfw`, `erp` y `not-for-all-audiences`: uso legal y bajo responsabilidad del operador.
- La precisión del rendimiento depende del ancho de banda de la RAM del host; las cifras no son garantía para otro hardware.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (130,9 GB).
- Etiqueta `experimental`: no se recomienda como base de producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt
- Modelo base de la cuantización: https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio hermano EXL3: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw
- Licencia: https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF/blob/main/LICENSE
