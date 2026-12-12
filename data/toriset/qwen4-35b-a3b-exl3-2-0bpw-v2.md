# toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2

## Resumen

Qwen4-35B-A3B-EXL3-2.0bpw-v2 es una cuantizacion de 2.0 bits por peso (bpw) del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario toriset mediante la libreria ExLlamaV3 (formato EXL3). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales (pipeline image-text-to-text), desarrollado por Alibaba Qwen. Esta version cuantizada reduce el peso de los pesos de texto a 11,57 GB, lo que permite ejecutar el modelo en GPUs de 16 GB de VRAM con una cache K/V de 4 bits y 64k de contexto.

La relevancia de esta ficha radica en que se trata de una cuantizacion agresiva (2.0 bpw) que, segun la model card del autor, logra la menor divergencia KL frente al modelo BF16 de entre todas las cuantizaciones de ~12 GB probadas (0,0948 frente a 0,1118 de la v1), con una precision aritmetica teacher-forced del 73,6% (frente al 79,1% del BF16) y un margen de confianza a nivel de BF16 (+0,04 nats). Es, por tanto, una opcion orientada a maximizar la fidelidad al modelo original dentro de un presupuesto de VRAM muy ajustado.

El repositorio incluye ademas una tabla n-gram de 10,56 GB mapeada en memoria, lo que eleva la descarga total a 22,69 GB. La licencia es Apache 2.0, lo que facilita su uso comercial. No se dispone de informacion sobre los idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | 6.056.425.088 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | No disponible en la informacion proporcionada (el nombre A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | Hasta 64k en las pruebas del autor (cache K/V de 4 bits); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 a 2.0 bpw (pesos de texto); torre de vision en 6 bits incluida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidades multimodales (procesa imagen y texto). La cuantizacion EXL3 de 2.0 bpw aplica cuantizacion por bloques con correccion, generando pesos de 11,57 GB para el texto mas una torre de vision en 6 bits que eleva el total a 12,13 GB. El repositorio incluye ademas una tabla n-gram de 10,56 GB mapeada en memoria (memory-mapped) para decodificacion especulativa, lo que suma 22,69 GB de descarga total.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card proporcionada se centra exclusivamente en el proceso de cuantizacion y su evaluacion frente al BF16. La innovacion tecnica destacable de esta version (v2) es la mejora en la fidelidad de la cuantizacion: reduccion del 15% en KL frente a la v1, correccion del punto debil aritmetico (48,8% a 73,6% de exact match teacher-forced) y una reduccion del 25% en tokens por tarea resuelta (1.889 frente a 2.515), lo que indica un modo de razonamiento mas conciso y cercano al comportamiento del BF16 en esfuerzo bajo.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de sesiones reales de hasta 64k de contexto.
- Razonamiento y resolucion de tareas de codigo en Python, C++, JS/TS, Go, Rust, Elixir y Ruby (compiladas y ejecutadas en la evaluacion del autor).
- Matematicas y aritmetica (exact match teacher-forced del 73,6% frente al 79,1% del BF16).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre de vision en 6 bits).
- Soporte multilingue: la evaluacion incluye tareas en chino, rumano, japones (gramatica y sentido comun) y role-play restringido, aunque los idiomas oficialmente soportados no estan disponibles.
- Modo de razonamiento con etiquetas think y esfuerzo configurable (la evaluacion usa thinking on a esfuerzo low).
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el modelo ocupa 11,35 GiB de VRAM pico con ExLlamaV3 1.7.0 y cache K/V de 4 bits a 64k, por lo que es adecuado para estaciones de trabajo con RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080 o similares, permitiendo inferencia local de un MoE multimodal sin depender de la nube.
- Asistente de codigo en local: dado su rendimiento en tareas de Python, C++, Rust y Go compiladas y probadas, puede integrarse en editores o pipelines de CI/CD para revision y generacion de codigo donde la privacidad del codigo sea critica.
- Analisis de documentos e imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o tablas combinadas con texto, con contexto de hasta 64k tokens para documentos largos.
- Chat multi-turno con contexto largo: sesiones reales de hasta 64k tokens evaluadas por el autor lo hacen adecuado para atencion al cliente o asistentes de soporte tecnico que requieran mantener historial extenso.
- Razonamiento matematico asistido: con un exact match aritmetico del 73,6% frente al BF16, es util para tutoria, verificacion de calculos y generacion de explicaciones paso a paso en entornos educativos.
- Experimentacion en investigacion de cuantizacion: el repositorio documenta meticulosamente KL, margenes de confianza y tareas resueltas frente a otras cuantizaciones, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion agresiva en modelos MoE multimodales.
- Prototipado multilingue: las pruebas en chino, rumano y japones sugieren utilidad para aplicaciones de traduccion o asistencia en varios idiomas, aunque la cobertura oficial no esta documentada.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan cuantizaciones de ~12 GB frente al BF16.

Divergencia KL frente a BF16 (160.566 tokens, 8 dominios):

| Cuantizacion | Pesos texto | Macro KL | Top-1 | Chat (en) | Codigo | Matematicas | Sesiones (64k) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Esta cuantizacion (v2) | 11,57 GB | 0,0948 | 91,93% | 0,1578 | 0,0383 | 0,0504 | 0,0349 |
| Unsloth UD-IQ2_XXS | 11,88 GB | 0,0987 | 91,29% | 0,1599 | 0,0450 | 0,0615 | 0,0440 |
| Mia-AiLab EXL3 2.0bpw | 11,36 GB | 0,1097 | 91,12% | 0,1765 | 0,0446 | 0,0636 | 0,0440 |
| v1 (toriset) | 11,58 GB | 0,1118 | 91,23% | 0,1855 | 0,0438 | 0,0623 | 0,0490 |
| GSQ-RCO IQ2_S | 13,39 GB | 0,1143 | 90,87% | 0,1686 | 0,0658 | 0,0819 | 0,0449 |
| turboderp EXL3 2.17bpw | 10,91 GB | 0,1185 | 90,53% | 0,1791 | 0,0607 | 0,0693 | 0,0545 |

Tareas de codigo y multilingues (27 tareas, T=1.0, top_p=0.95, top_k=20, thinking low, limite 16k):

| Cuantizacion | Tareas resueltas / 27 | Tokens por tarea resuelta | Limite 16k alcanzado |
|---|---:|---:|---:|
| Esta cuantizacion (v2) | 18,8 ± 2,6 (greedy 20/27) | 1.889 | 1/216 |
| v1 | 20,0 ± 2,0 | 2.515 | 0/108 |
| turboderp 2.17bpw | 19,5 ± 3,3 | 2.825 | 1/108 |
| GSQ-RCO IQ2_S | 17,8 ± 1,7 | 3.014 | 2/108 |
| LookAtMyQuant 11.4GB | 17,0 ± 1,4 | 4.941 | 4/108 |
| Unsloth UD-IQ2_XXS | 16,0 ± 2,0 | 3.557 | 1/108 |

Sondas frente a BF16 (1.288 items de eleccion forzada, thinking off):

| Cuantizacion | Pesos texto | Concordancia | Margen Δ vs BF16 | Exact match | Aritmetica exacta | KL de opcion |
|---|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 72 GB | 100% | 0,00 | 81,7% | 79,1% | 0,000 |
| Esta cuantizacion (v2) | 11,57 GB | 91,5% | +0,04 | 85,7% | 73,6% | 0,227 |
| Mia-AiLab 2.0bpw | 11,36 GB | 91,4% | −0,18 | 76,6% | 56,2% | 0,288 |
| v1 | 11,58 GB | 91,0% | −0,26 | 69,7% | 48,8% | 0,247 |
| turboderp 2.17bpw | 10,91 GB | 91,4% | −0,88 | 60,3% | 35,8% | 0,257 |
| GSQ-RCO IQ2_S | 13,39 GB | 89,5% | −1,18 | 39,9% | 49,3% | 0,319 |
| LookAtMyQuant 11.4GB | 11,57 GB | 90,1% | −1,57 | 69,7% | 41,8% | 0,228 |
| Unsloth UD-IQ2_XXS | 11,88 GB | 91,8% | −1,60 | 71,9% | 70,6% | 0,189 |
| Unsloth UD-IQ2_XS | 12,95 GB | 91,5% | −1,66 | 74,2% | 77,1% | 0,187 |
| GSQ-RCO IQ3_S (17 GB) | 16,61 GB | 92,9% | +0,06 | 73,4% | 63,7% | 0,164 |

## Requisitos de hardware

- VRAM estimada: 11,35 GiB de pico en ExLlamaV3 1.7.0 con cache K/V de 4 bits y 64k de contexto.
- Pesos de texto: 11,57 GB; con torre de vision en 6 bits: 12,13 GB; descarga total con tabla n-gram: 22,69 GB.
- GPU recomendadas: cualquier GPU con 16 GB de VRAM o mas (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, A100, H100). El autor indica que esta disenado para caber comodamente en GPUs de 16 GB.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM.
- Opciones de despliegue: ExLlamaV3 (libreria nativa, version 1.7.0 probada). No es compatible con llama.cpp, Ollama ni TGI al ser formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos texto | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Esta cuantizacion (v2) | 6.056 M (repo) | 64k probado | 11,57 GB | 0,0948 | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ2_XXS | No disponible | No disponible | 11,88 GB | 0,0987 | No disponible | Hugging Face |
| Mia-AiLab EXL3 2.0bpw | No disponible | No disponible | 11,36 GB | 0,1097 | No disponible | Hugging Face |
| turboderp EXL3 2.17bpw | No disponible | No disponible | 10,91 GB | 0,1185 | No disponible | Hugging Face |

La comparativa se limita a otras cuantizaciones del mismo modelo base, ya que no se dispone de datos frente a modelos de distinta familia. En terminos de KL, esta v2 lidera el grupo de ~12 GB con 0,0948, seguida de Unsloth UD-IQ2_XXS (0,0987) y Mia-AiLab (0,1097). En tareas resueltas, v1 y turboderp estan en el mismo escalon (~19-20 de 27) con mayor varianza entre semillas, mientras que v2 destaca por un razonamiento mas corto (1.889 tokens por tarea frente a 2.515 de v1).

## Limitaciones y advertencias

- Cuantizacion agresiva a 2.0 bpw: aunque la KL es la menor del grupo, sigue habiendo una divergencia de 0,0948 frente al BF16, con un exact match aritmetico del 73,6% (frente al 79,1% del BF16), lo que implica perdida de precision en calculos.
- Requiere ExLlamaV3: no es compatible con llama.cpp, Ollama, TGI ni otras herramientas de inferencia habituales, lo que limita su portabilidad.
- La tabla n-gram de 10,56 GB mapeada en memoria duplica con creces el tamano de los pesos y debe tenerse en cuenta en el almacenamiento y en el diseno del despliegue.
- Varianza entre semillas de ±2 tareas en el conjunto de 27, por lo que las diferencias de rendimiento entre cuantizaciones del mismo escalon deben interpretarse con cautela.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas oficialmente soportados: no disponibles; las pruebas cubren chino, rumano y japones, pero no constituyen una garantia de cobertura.
- Uso comercial: permitido por la licencia Apache 2.0, aunque conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El autor reporta un caso de limite de 16k tokens alcanzado en 1 de 216 ejecuciones, lo que indica que en tareas muy largas el modo de razonamiento puede agotar el presupuesto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2
- Version v1: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Unsloth UD-IQ2_XXS: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Mia-AiLab EXL3 2.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- GSQ-RCO IQ2_S: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- turboderp EXL3 2.17bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.17bpw_h3_ng8
- LookAtMyQuant 11.4GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
