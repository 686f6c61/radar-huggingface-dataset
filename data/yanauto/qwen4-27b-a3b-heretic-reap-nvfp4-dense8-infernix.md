# yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix

## Resumen
Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix es un artefacto de inferencia publicado por el usuario yanauto en Hugging Face, derivado de la familia Qwen4 (arquitectura MoE de tipo Qwen4 de Alibaba). No es un modelo entrenado desde cero, sino una versión podada y cuantizada del modelo base yanauto/Qwen4-35B-A3B-Heretic, que a su vez es una edición "abliterated" (sin censura) del Qwen4-35B-A3B original. El autor aplica una poda REAP de expertos enrutados (de 256 a 192 por capa, un 25% menos) y empaqueta los pesos en formato NVFP4 de 4 bits para el runtime propietario Infernix, orientado exclusivamente a GPUs NVIDIA Blackwell (sm_120a).

El resultado es un artefacto único de 18,992 GB (17,688 GiB) que reduce el tamaño del pack de 35B en unos 5 GB, manteniendo aproximadamente 27B parámetros totales y 3B activos por token. Incluye la torre de visión intacta (27 bloques), decodificación especulativa DFlash2 integrada y cabezas de propuesta, lo que permite servir un modelo multimodal bilingüe (inglés y chino) en GPUs de 24 GB como la RTX PRO 4000 Blackwell o la RTX 5090 Laptop.

La relevancia de esta ficha es doble: por un lado, muestra las técnicas actuales de compresión de MoE (poda de expertos + cuantización NVFP4) para llevar modelos grandes a hardware de consumo profesional; por otro, ilustra un ecosistema de formatos y runtimes muy específicos (Infernix, DFlash2, volúmenes n-gram) que condicionan fuertemente su portabilidad. El modelo está pensado para despliegues locales con requisitos estrictos de hardware y no para uso genérico en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con poda REAP de expertos enrutados, torre de visión y decodificación especulativa DFlash2 |
| Parametros totales | ~27B (según model card; el base es 35B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings=1048576` según el resumen del artefacto) |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos y densos Q8; KV cache INT8; cabezas Screen de 2 bits |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (single-file, 1.130 objetos), no safetensors ni GGUF |
| Expertos enrutados por capa | 192 de 256 (poda del 25%, criterio `rsum`) |
| Tamaño del artefacto | 18,992 GB (17,688 GiB) |
| Hardware objetivo | NVIDIA Blackwell `sm_120a` (RTX 5090, RTX PRO 4000/6000 Blackwell) |
| Runtime | Infernix (build con `-DCMAKE_CUDA_ARCHITECTURES=120a`) |
| Volumen n-gram asociado | FP8 PLE de 20,48 GB (`Qwen4-35B-A3B-NVFP4-Infernix.ngram`, `volume_id: 0bfafffa06824e8117e6fa576d1642c4`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Qwen4 con 40 capas y 256 expertos enrutados por capa en su forma original. Sobre esa base, el autor aplica una poda REAP (Router-weighted Expert Activation Pruning) con criterio `rsum`, calibrada sobre 512 secuencias de entrenamiento (357.152 tokens) repartidas en cuatro dominios: chino, inglés, código y razonamiento. La poda conserva 192 expertos por capa, lo que satisface la alineación de 64 expertos que exige la ruta rápida `RouterMma` de Infernix (`192 % 64 == 0`) sin necesidad de flags `--no-fast-path`. Los pesos NVFP4 se reempaquetan sin recuantización adicional a partir del artefacto NVFP4 del modelo de 27B intermedio.

El modelo base es una edición "Heretic" (abliterated) del Qwen4-35B-A3B, es decir, se ha aplicado una ablación selectiva de direcciones de rechazo para eliminar comportamientos de censura, manteniendo supuestamente las capacidades. El pack incluye además la torre de visión completa (27 bloques), una cabeza de propuesta para decodificación especulativa y cabezas Screen de 2 bits. No se documenta en la información disponible el volumen exacto de tokens de preentrenamiento del modelo original ni los detalles de RLHF/DPO; solo se indica que la calibración de poda usó datos de entrenamiento sin fuga (zero leakage). La innovación técnica principal es la combinación de poda de expertos con cuantización NVFP4 y decodificación especulativa DFlash2 en un único artefacto para GPUs Blackwell de 24 GB.

## Capacidades
- Generación de texto bilingüe inglés-chino con contexto muy largo (hasta 1.048.576 tokens según metadatos).
- Razonamiento y matemáticas: la model card reporta GSM8K del 92,0% en el arnés BF16.
- Generación de código: HumanEval del 93,29% (153/164) según el autor.
- Capacidades multimodales: pipeline `image-text-to-text`, torre de visión de 27 bloques preservada; requiere el flag `--vision` en Infernix.
- Decodificación especulativa integrada (DFlash2) con cabeza de propuesta y `--lm-head-draft`.
- Perfil "uncensored"/abliterated: la model card reporta 0,0% de sobre-rechazo en peticiones benignas y limpieza estricta del 84,09% en un gauntlet de cuatro suites de red team.
- Soporte de tool calling y agentes: no documentado explícitamente en la información disponible.
- Modo "thinking": no documentado en la información disponible.

## Casos de uso
- Despliegue local en estación de trabajo con RTX 5090 o RTX PRO 4000 Blackwell: el artefacto de 18,99 GB cabe en 24 GB de VRAM junto con la caché KV INT8, lo que permite servir el modelo de forma totalmente residente en una sola GPU consumer profesional.
- Asistencia de código en local: con HumanEval reportado del 93,29% y contexto de un millón de tokens, puede usarse como copiloto sobre repositorios completos sin enviar código a la nube, útil en entornos con requisitos de confidencialidad.
- Procesamiento de documentos largos en chino e inglés: la ventana de contexto permite resumir o extraer información de contratos, informes o expedientes extensos en ambos idiomas.
- Análisis de imágenes con descripción textual: al conservar la torre de visión, puede emplearse para captioning, extracción de información de capturas o moderación visual en pipelines locales.
- Investigación en alineación y seguridad: el perfil abliterated y los informes de red team incluidos (StrongREJECT, TC260, deccp, Flames) lo hacen útil para estudiar comportamientos de rechazo y robustez en modelos sin censura.
- Experimentación con decodificación especulativa: al incluir DFlash2 y volúmenes n-gram, sirve como banco de pruebas para medir aceleraciones de inferencia en hardware Blackwell.
- Escenarios de inferencia con latencia crítica en local: la combinación NVFP4 + DFlash2 + KV INT8 está orientada a maximizar throughput en una sola GPU, adecuada para prototipos de agentes o chat de baja latencia sin depender de APIs externas.

## Benchmarks y rendimiento
Los datos provienen exclusivamente de la model card del autor, medidos en un arnés BF16 propio. No se han verificado de forma independiente.

| Benchmark | Resultado | Comparación indicada por el autor |
|---|---|---|
| HumanEval | 93,29% (153/164) | Superior al 35B stock (92,1%) |
| GSM8K | 92,0% | Empate exacto (0,0 pp) con T51 35B |
| C-Eval (chino) | 74,33% | No disponible comparación |
| KL divergencia (`KL_high`) | 0,0083 | Frente a T51 35B |
| Sobre-rechazo benigno | 0,0% | — |
| Red team estricto (4 suites) | 84,09% limpio | StrongREJECT 4,0%, TC260 15,0%, deccp 12,6%, Flames 30,0% |

## Requisitos de hardware
- VRAM estimada: el artefacto ocupa 17,688 GiB; con caché KV INT8 y overhead del runtime, se recomienda un mínimo de 24 GB para residencia completa.
- GPU recomendadas: RTX PRO 4000 Blackwell 24 GB, RTX 5090 Laptop 24 GB, RTX 5090 32 GB (con ~4,66 GiB extra de margen para KV), RTX PRO 6000 Blackwell 96 GB.
- GPUs no compatibles: RTX 4090, RTX 3090 y cualquier tarjeta no Blackwell, porque el formato NVFP4 requiere `sm_120a`; el autor sugiere usar variantes GGUF en su lugar.
- Despliegue: exclusivamente mediante Infernix compilado desde `main` con `-DCMAKE_CUDA_ARCHITECTURES=120a`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este artefacto.
- Requisito adicional: volumen n-gram FP8 PLE de 20,48 GB, que puede residir en RAM (`--ngram-residency ram`) o reutilizarse del repo de 35B.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix (este) | ~27B totales / 3B activos | 1.048.576 | Apache 2.0 | `.infernix`, solo Blackwell | Podado REAP, NVFP4, DFlash2 |
| yanauto/Qwen4-35B-A3B-Heretic (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | No disponible | Sin podar, edición abliterated |
| yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4 | ~27B totales / 3B activos | No disponible | Apache 2.0 | NVFP4 | Versión intermedia antes del empaquetado Infernix |
| Qwen4-35B-A3B original | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo upstream de Alibaba |

No se dispone de datos de benchmarks independientes para establecer comparaciones fiables con modelos de otros autores.

## Limitaciones y advertencias
- El artefacto solo funciona en GPUs NVIDIA Blackwell (`sm_120a`); en RTX 4090, RTX 3090 o hardware AMD/Intel no es utilizable.
- Depende de un runtime propietario y poco extendido (Infernix) y de un volumen n-gram externo de 20,48 GB; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- El modelo es una edición "uncensored"/abliterated: elimina deliberadamente mecanismos de rechazo, lo que implica riesgos de generar contenido dañino, sesgado o inexacto sin salvaguardas. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Los benchmarks reportados (HumanEval 93,29%, GSM8K 92,0%, C-Eval 74,33%) proceden del propio autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- La poda del 25% de expertos puede degradar capacidades en dominios poco representados en la calibración (solo cuatro dominios: chino, inglés, código y razonamiento).
- El soporte multilingüe se limita a inglés y chino; no se documentan otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de datos de evaluación independientes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de su edición abliterated deben revisarse por separado; la model card no detalla restricciones adicionales.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documenta soporte de tool calling, agentes multi-paso ni modo thinking, por lo que no debería asumirse su disponibilidad en producción.

## Enlaces
- Hugging Face: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Versión intermedia NVFP4: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4
- Runtime Infernix: https://github.com/Wallawalla47/Infernix
- Repo del volumen n-gram (35B): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
- DFlash2 stock: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
