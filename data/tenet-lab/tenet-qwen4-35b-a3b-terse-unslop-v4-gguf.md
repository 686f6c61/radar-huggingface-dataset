# tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF es una compilación cuantizada y ajustada del modelo base Qwen/Qwen4-35B-A3B, publicada por tenet-lab bajo licencia Apache-2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (designación A3B), orientado a generación de texto, razonamiento, código y tareas de visión imagen-texto. La versión de tenet-lab aplica una receta de compactación denominada REAP junto con un ajuste fino denominado Terse-Unslop, orientado a reducir la verbosidad y calibrar los rechazos falsos en contextos de seguridad de aplicaciones.

La innovación principal de esta ficha es su empaquetado híbrido GPU/CPU: el shard 1 (20,60 GiB, cuantización Q4_K_M) contiene los 40 bloques MoE y el bloque MTP en VRAM, mientras que el shard 2 (10,73 GiB, IQ4_NL) aloja la tabla dispersa de embeddings por capa (PLE/Engram) en RAM del host. El total CKA-Q4_K_M asciende a 31,33 GiB, lo que permite ejecutar un MoE de 56.000 millones de parámetros en GPUs de consumo con RAM de sistema suficiente, algo inviable con un despliegue íntegramente en VRAM.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, Ollama y LM Studio, e incluye un proyector multimodal (mmproj) para tareas de imagen-texto. Está pensado para desarrolladores que necesitan un MoE grande en entornos de borde o air-gapped con requisitos de seguridad (DevSecOps, AppSec) y bajo consumo de VRAM dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion completa; sharding GPU/CPU PLE/Engram |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | 16.384 tokens (valor de `-c` en el quickstart; no se documenta el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (shard GPU), IQ4_NL (shard host), CKA-IQ3_M, IQ4_NL para Engram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación propia de un modelo denso mucho mayor. La variante de tenet-lab aplica una compactación REAP (recorte de expertos con preservación de activaciones) y un ajuste fino Terse-Unslop cuyo objetivo declarado es reducir la verbosidad de las respuestas y recalibrar los rechazos falsos (false-refusal calibration) en dominios de seguridad de aplicaciones.

La arquitectura de despliegue es la innovación técnica más destacable: los pesos MoE residen en GPU (shard Q4_K_M de 20,60 GiB) mientras que la tabla dispersa de embeddings por capa (PLE/Engram) se descarga a RAM del host en IQ4_NL (10,73 GiB), seleccionable mediante `-ot per_layer_token_embd=CPU`. El bloque MTP (multi-token prediction) se conserva en Q8_0 para decodificación especulativa. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (GSM8K declarado al 100% en 0-shot).
- Generación de código (HumanEval Pass@1 del 91,67%).
- Visión imagen-texto mediante proyector multimodal (pipeline `image-text-to-text`).
- Decodificación especulativa vía bloque MTP.
- Calibración de rechazos falsos y baja sobre-negativa (low-overrefusal), orientada a entornos de seguridad.
- Despliegue air-gapped y en borde (edge-ai) con separación GPU/CPU.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de código en pipelines de CI/CD: con HumanEval Pass@1 del 91,67%, el modelo puede integrarse en revisión automática de parches y generación de tests dentro de flujos DevSecOps, ejecutándose en una GPU de consumo más RAM del host.
- Análisis de seguridad de aplicaciones (AppSec): el ajuste Terse-Unslop y la calibración de rechazos falsos permiten analizar código y configuraciones sin rechazos espurios, en despliegues air-gapped donde no se puede enviar código a la nube.
- Procesamiento de documentos con imagen: gracias al pipeline imagen-texto y al proyector mmproj, puede extraer información de capturas, diagramas y documentos escaneados en local.
- Atención al cliente multi-turno: la ventana de 16.384 tokens permite mantener conversaciones largas con historial extenso, con respuestas concisas gracias al ajuste Terse.
- Razonamiento matemático y resolución de problemas: el resultado declarado del 100% en GSM8K 0-shot lo hace adecuado para tutores automáticos y verificación de cálculos en entornos educativos.
- Despliegue en estaciones de trabajo con GPU de consumo: el split GPU/CPU (20,60 GiB en VRAM + 10,73 GiB en RAM) permite ejecutar un MoE de 56.000 millones de parámetros en equipos con 24 GB de VRAM y 32 GB de RAM, sin necesidad de servidores A100/H100.
- Auditoría de repositorios en entornos aislados: la combinación de modelo local, licencia Apache-2.0 y formato GGUF facilita auditorías de código sin conexión externa.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), medidos con CKA-Q4_K_M sobre llama-server con CUDA:

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K | Accuracy (0-shot) | 100,00% |
| HumanEval | Pass@1 | 91,67% |
| WikiText-2 | Perplejidad | 2,4406 |

No se han publicado en la información disponible resultados comparativos con otros modelos para estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: 20,60 GiB para el shard 1 (Q4_K_M) en GPU; 10,73 GiB adicionales en RAM del host para el shard 2 (IQ4_NL). Total CKA-Q4_K_M: 31,33 GiB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB. Cabe en GPU de consumo de 24 GB con el split GPU/CPU activado.
- RAM del host: al menos 16 GB libres para el shard PLE/Engram y el proyector multimodal.
- Opciones de despliegue: llama.cpp (versión >= #33626), llama-server, Ollama, LM Studio. El autor proporciona un notebook de Colab para T4 y la CLI `tenet-lab` (`tenet llama-args`, `tenet inspect`) para autoconfigurar el split.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4 | 56,38 B | ~3 B | 16.384 (config. quickstart) | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B | ~3 B | no disponible | Apache-2.0 | safetensors |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4 | no disponible | ~3 B | no disponible | Apache-2.0 | GGUF |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | no disponible | ~4 B | no disponible | Apache-2.0 | GGUF |

Los modelos comparables de la misma familia (Tenet v4 Compact/Edge) están orientados a GPUs de 4-16 GB y se distribuyen en GGUFs de 9,7-10,1 GiB según la model card. No se dispone de datos de rendimiento comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (GSM8K 100%, HumanEval 91,67%) están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- El modelo está cuantizado a Q4_K_M/IQ4_NL, lo que introduce pérdida de precisión respecto al base en safetensors; el autor no publica una comparación de degradación.
- La longitud de contexto máxima nativa no se documenta; el valor de 16.384 tokens corresponde solo a la configuración de ejemplo del quickstart.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- El ajuste Terse-Unslop y la calibración de rechazos falsos pueden reducir la tasa de negativas de seguridad; en producción conviene validar el comportamiento frente a contenido sensible.
- La ejecución requiere llama.cpp >= #33626 y la opción `-ot per_layer_token_embd=CPU`; versiones anteriores no soportan el split GPU/CPU.
- El repositorio ocupa 62,9 GB, aunque la descarga efectiva para Q4_K_M es de 31,33 GiB más el proyector.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben conservar la atribución correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper Tenet v4: https://doi.org/10.5281/zenodo.24945467
- Systems Report: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Variante Compact 16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
