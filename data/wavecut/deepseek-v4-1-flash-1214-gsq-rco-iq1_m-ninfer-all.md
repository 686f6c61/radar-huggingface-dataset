# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214 es la actualización de diciembre de 2026 del modelo de mezcla de expertos (MoE) multimodal de DeepSeek, capaz de procesar texto e imágenes. Esta ficha describe la conversión a formato NInfer v4 realizada por el usuario WaveCut sobre la cuantización GSQ-RCO IQ1_M de ISTA-DASLab, con un promedio de 1,75 bits por peso en el modelo de texto.

El artefacto empaqueta en un único archivo de 117,48 GiB las pesos del modelo de texto, la torre de visión de la release original y el drafter DSpark (codificado en STQ, 3,6 GiB). Está pensado para ejecutarse en una sola tarjeta de 24 GB de VRAM, dejando los expertos enrutados en memoria del host o en disco, lo que reduce drásticamente el coste de despliegue del modelo.

Es relevante porque demuestra que un MoE multimodal de gran tamaño puede inferirse en hardware de consumo o en una única GPU profesional de gama media-baja gracias a cuantización extrema combinada con decodificación especulativa. La licencia MIT y el ecosistema NInfer-all (Docker, binarios para Linux y Windows) lo hacen accesible para pruebas locales, si bien exige un host con abundante RAM (en torno a 112 GiB residentes en los picos medidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + imagen) con drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se midió con 2.048 tokens en las pruebas del autor) |
| Tipos de cuantizacion | IQ1_M (promedio de 1,75 bits por peso en los pesos de texto); tabla Engram en IQ4_NL; drafter en STQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v4); archivo de 117,48 GiB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (cuantizado por ISTA-DASLab) |
| Libreria / runtime | ninfer (NInfer-all 2026-12-23.4 o superior) |
| Tamaño del repositorio | 126,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de mezcla de expertos de la familia DeepSeek V4.1, con soporte multimodal (lectura de texto e imagen) y un drafter especulativo DSpark incluido en la release. La cuantización GSQ-RCO IQ1_M aplicada por ISTA-DASLab reduce los pesos de texto a un promedio de 1,75 bits por peso, y la conversión de WaveCut reorganiza el checkpoint para el formato NInfer v4, incorporando la torre de visión y el drafter STQ en el mismo archivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la release original. Tampoco se detallan innovaciones concretas más allá del uso de decodificación especulativa mediante DSpark y la técnica GSQ-RCO de cuantización mixta. El autor menciona un componente "Engram" distribuido aparte (tabla IQ4_NL de 103,32 GiB), necesario para ejecutar el modelo, pero no se explican sus detalles técnicos en la información disponible.

## Capacidades

- Generación de texto con razonamiento avanzado (modelo de la familia DeepSeek V4.1).
- Comprensión de imágenes: lectura de texto contenido en imágenes y descripción visual (pipeline image-text-to-text).
- Capacidad multimodal texto-imagen a texto.
- Decodificación especulativa con drafter DSpark, incluido en el archivo.
- Inferencia de bajo coste: 1,75 bits por peso medios en el modelo de texto.
- Compatible con CUDA 13.4 y CUDA 12.9 (Pascal/Volta con la segunda).
- Distribución en Docker (`ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9`) y binarios para Linux/Windows.
- Soporte de componentes "Engram" externos mediante tabla IQ4_NL complementaria.
- No se documenta explícitamente el soporte de tool calling, agentes o capacidades multilingües en la información disponible.

## Casos de uso

- Inferencia local en workstation con 24 GB de VRAM: el modelo cabe en una GPU consumer/prosumer dejando los expertos en RAM del host, con picos medidos de 107,8 GiB residentes sin drafter y 112,1 GiB con imágenes. Útil para investigación sin acceso a clúster.
- Asistentes multimodales en local: al soportar entrada de imagen y texto, se puede usar para tareas de descripción y lectura de capturas, formularios o diagramas dentro de entornos con privacidad estricta.
- Experimentación con cuantización extrema: la release sirve como referencia para evaluar técnicas IQ1_M + GSQ-RCO en MoE, con perplexity media de 2,036 sobre 16 KB de WikiText (vs. 1,848 en la variante IQ2_XXS).
- Benchmarking de decodificación especulativa: el drafter STQ de 3,6 GiB permite medir ganancias de throughput frente a decodificación estándar en NInfer.
- Sistemas de generación de código en local si el modelo hereda las capacidades de la familia DeepSeek V4.1, con la ventaja de no salir del host.
- Pruebas de concepto de despliegue en contenedor: la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` simplifica la puesta en marcha en entornos CI o entornos efímeros.
- Migración de checkpoints GGUF a NInfer: el repositorio documenta la conversión desde ISTA-DASLab GSQ-RCO GGUF, útil como caso práctico de portabilidad de formatos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplexity sobre 16 KB de WikiText (NInfer, menor es mejor) | 2,036 (1214 IQ1_M) |
| Perplexity comparativa 1214 IQ2_XXS | 1,848 (9 % inferior) |
| Perplexity 1017 IQ1_M | no medido |
| RAM residente peak (CLI, contexto 2.048, expertos en host) | 107,8 GiB (texto), 111,1 GiB con DSpark, 112,1 GiB con imágenes |
| RAM residente peak `ninfer-serve` (con 1017 IQ1_M) | 115,7 GiB |
| `ninfer-serve` con este archivo | no medido por el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM mínima: 24 GB para correr el modelo con expertos enrutados en host o disco.
- Memoria del sistema: picos medidos de 107,8 GiB residentes (texto), 111,1 GiB con DSpark y 112,1 GiB con imágenes procesadas; un host de 128 GB queda con poco margen.
- Almacenamiento: 126,1 GB para el repositorio; los expertos enrutados ocupan 107,0 GiB adicionales si se colocan en disco.
- GPU recomendadas: una GPU con 24 GB o más (RTX 3090/4090, RTX 5000 Ada, L4 con 24 GB). Se soportan arquitecturas Pascal y Volta mediante la imagen CUDA 12.9; el resto con CUDA 13.4.
- Opciones de despliegue: NInfer-all 2026-12-23.4 o posterior (Linux/Windows), o contenedor `ghcr.io/iamwavecut/ninfer-all:cuda13.4` / `cuda12.9`.
- Dependencia adicional: la tabla Engram IQ4_NL (103,32 GiB) es obligatoria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Variante | Release | Archivo | Expertos enrutados en host/disco | Drafter | Perplexity (16 KB WikiText) |
|---|---|---|---|---|---|
| 1214 IQ1_M (esta) | 1214 | 117,48 GiB | 107,0 GiB | STQ 3,6 GiB | 2,036 |
| 1214 IQ2_XXS | 1214 | 133,50 GiB | 123,0 GiB | STQ 3,6 GiB | 1,848 |
| 1017 IQ1_M | 1017 | 117,18 GiB | 106,7 GiB | STQ 3,6 GiB | no medido |

Frente a 1214 IQ2_XXS, esta variante consume 16 GiB menos de expertos en host y pierde un 9 % de calidad en perplexity. Frente a 1017 IQ1_M es un archivo prácticamente idéntico en tamaño, pero con la arquitectura actualizada 1214. No se dispone de comparativa con modelos de otros autores.

## Limitaciones y advertencias

- La cuantización IQ1_M está muy por debajo de 2 bits por peso, lo que puede degradar tareas sensibles a precisión numérica (razonamiento profundo, matemáticas, vision fine-grained); el dato de perplexity es sobre un único fragmento de 16 KB.
- La conversión es dependiente de NInfer-all: no se puede usar con llama.cpp, vLLM, Ollama o TGI según la model card.
- Requiere la tabla Engram IQ4_NL externa; sin ella el modelo no funciona.
- Los picos de RAM residente medidos (107-112 GiB) imposibilitan despliegues en máquinas con menos de ~128 GB o en contenedores con límites estrictos.
- `ninfer-serve` no fue medido con este archivo concreto; solo con la variante 1017 IQ1_M (115,7 GiB).
- No se dispone de datos de idiomas soportados, sesgos, filtros de seguridad ni evaluación de alucinación de la release original.
- El autor es un usuario individual (WaveCut) y solicita patrocinio; la infraestructura de pruebas son alquileres de GPU propios, lo que puede afectar a la reproducibilidad y al mantenimiento continuo.
- No hay resultados de benchmarks estándar publicados en la información disponible.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización GSQ-RCO GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Drafter STQ (beamster): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Tabla Engram IQ4_NL exigida: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Repositorio del runtime: https://github.com/iamwavecut/ninfer-all
- Release mínima 2026-12-23.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.4
- Guía de instalación DeepSeek-V4.1: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#gsq-rco-iq1_m
- Variante IQ2_XXS (referencia): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Variante 1017 IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Paper (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
