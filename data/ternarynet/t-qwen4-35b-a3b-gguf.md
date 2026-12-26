# TernaryNet/T-Qwen4-35B-A3B-GGUF

## Resumen
T-Qwen4-35B-A3B-GGUF es una cuantización ternaria del modelo Mixture-of-Experts Qwen4-35B-A3B de Qwen, publicada por TernaryNet y empaquetada en formato GGUF para su ejecución con llama.cpp. El objetivo concreto es reducir el peso en memoria del modelo original (unos 70 GB en BF16) hasta unos 9-10 GB, manteniendo una precisión lo más cercana posible al original y sin depender de cuantización de punta a punta en todos los tensores.

La model card describe dos variantes nombradas por el peso que llama.cpp mantiene en VRAM: 8,9 GB (2,10 bits por peso) y 9,8 GB (2,31 bits por peso). Los expertos enrutados (routed experts) se almacenan en formatos empaquetados exactos de ternarios y pesos de cinco niveles, y la ejecución requiere un fork propio de llama.cpp de TernaryNet. El modelo base tiene 20.480.458.752 parámetros según los metadatos del Hub y conserva el codificador visual del original en un fichero separado sin cuantizar.

La relevancia actual es doble: por un lado permite ejecutar un modelo de razonamiento y código de categoría 35B-A3B en hardware muy limitado con la infraestructura de llama.cpp; por otro, los datos publicados comparan el resultado con Unsloth UD-IQ1_S de tamaño equivalente y reportan una ventaja media de 5,5 puntos en seis benchmarks, y de 8,7 puntos con un límite de salida de 32k tokens, junto con velocidades de decodificación entre 1,3 y 1,6 veces superiores en las GPUs medidas.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer); el original Qwen4-35B-A3B, con expertos enrutados cuantizados a ternario/5 niveles |
| Parámetros totales | 20.480.458.752 (metadatos del Hub); el nombre del repo indica 35B-A3B sobre el modelo base |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona salidas de hasta 262.144 tokens y un límite comparativo de 32.768) |
| Tipos de cuantización | Ternario (expertos enrutados) y pesos de cinco niveles en formatos empaquetados exactos; dos variantes: 8,9 GB (2,10 bits/peso) y 9,8 GB (2,31 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el codificador visual se distribuye sin cuantizar en un fichero aparte |

## Arquitectura y entrenamiento
El modelo es una cuantización del Qwen4-35B-A3B original, un transformer Mixture-of-Experts. La innovación principal no está en el entrenamiento, que corresponde íntegramente al Qwen team, sino en el esquema de compresión: los expertos enrutados se almacenan como pesos ternarios y de cinco niveles en formatos empaquetados exactos, lo que reduce el coste de memoria sin recurrir a cuantización de bajo bit generalista. Los kernels necesarios vienen de un fork de llama.cpp desarrollado por TernaryNet, y la model card atribuye a ese fork buena parte de la ganancia de velocidad.

El resto del modelo, salvo los expertos, mantiene sus tensores en precisión superior; los embeddings viven en memoria host junto con una tabla "engram" y el draft head (cabezal de borrador para decodificación especulativa) es opcional y añade 0,91 GB solo si se activa con `--spec-type draft-mtp`. La model card no detalla el número de tokens de entrenamiento del modelo base, la composición del dataset ni etapas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento de múltiples pasos: los benchmarks AIME 2025/2026 y GPQA-Diamond miden razonamiento matemático y científico con muestreo múltiple.
- Generación de código: evaluación con LiveCodeBench v6, BigCodeBench y HumanEval+/MBPP+.
- Seguimiento de instrucciones: IFEval e IFBench.
- Conocimiento general: MMLU-Pro y MMLU-Redux.
- Procesamiento de imágenes: el codificador visual del original se incluye sin cuantizar en un fichero separado; la model card reporta MMMU (900 preguntas) de 75,0 y 76,7 para las variantes 8,9 y 9,8 GB frente a 79,1 del original.
- Decodificación especulativa: soporte mediante draft head con `--spec-type draft-mtp`.
- Contexto largo: la model card evalúa LongBench v2 y permite continuar respuestas hasta 262.144 tokens.
- Soporte de tool calling, capacidades de agente y multilingüismo: no disponible en la información proporcionada.

## Casos de uso
- Ejecución local de razonamiento avanzado en GPUs de 24 GB: la variante de 8,9 GB deja margen en tarjetas como la RTX 4090 para activar el draft head y mantener todo el núcleo en memoria.
- Servidores de inferencia de bajo coste: la velocidad medida en H100 (281-284 tokens/s de decodificación, 291-299 tokens/s con draft head) permite servir razonamiento matemático o código con mayor throughput que una cuantización de 1 bit convencional del mismo tamaño.
- Reproducción de benchmarks matemáticos: con AIME 2025/2026 en 92,5/91,3 puntos frente a los 80,0/83,3 de UD-IQ1_S, es adecuado para experimentos con escasa capacidad de cómputo.
- Evaluación comparativa de cuantizaciones: el par 8,9 GB / 9,8 GB permite estudiar el compromiso entre divergencia KL (0,315 frente a 0,271) y rendimiento en benchmarks.
- Asistentes de código en entornos con VRAM restringida: la puntuación de 66,3-67,4 en LiveCodeBench v6 lo sitúa por delante de UD-IQ1_S (54,9) a un coste de memoria muy similar.
- Procesamiento de documentos con imágenes: el codificador visual sin cuantizar permite incorporar tareas multimodales (MMMU 75,7-76,7) incluso cuando el modelo de lenguaje está comprimido.
- Experimentación con técnicas ternarias: pensado para desarrolladores que estudian formatos exactos de cuantización y kernels de bajo nivel en llama.cpp.

## Benchmarks y rendimiento
Rendimiento con salida de hasta 262.144 tokens (media de 6 benchmarks entre paréntesis):

| Benchmark | Muestras | T-Qwen4 8,9 GB | T-Qwen4 9,8 GB | UD-IQ1_S | Original (BF16) |
|---|---|---|---|---|---|
| GPQA-Diamond | 4 | 81,9 | 83,8 | 77,1 | 88,1 |
| AIME 2025 | 8 | 92,5 | 93,8 | 80,0 | 96,7 |
| AIME 2026 | 8 | 91,3 | 92,9 | 83,3 | 95,8 |
| LiveCodeBench v6 | 1 | 66,3 | 67,4 | 54,9 | 76,6 |
| IFEval | 1 | 77,4 | 80,8 | 78,7 | 81,2 |
| MMLU-Pro (subconjunto 1.203) | 1 | 81,5 | 82,9 | 83,9 | 87,3 |
| **Media de 6** | | **81,8** | 83,6 | 76,3 | 87,6 |

Rendimiento con límite de salida de 32.768 tokens:

| Benchmark | T-Qwen4 8,9 GB | T-Qwen4 9,8 GB | UD-IQ1_S | Original (BF16) |
|---|---|---|---|---|
| GPQA-Diamond | 74,4 | 75,3 | 67,4 | 83,5 |
| AIME 2025 | 78,3 | 80,0 | 51,7 | 91,3 |
| AIME 2026 | 77,1 | 77,5 | 58,8 | 85,0 |
| LiveCodeBench v6 | 47,4 | 53,1 | 44,6 | 57,7 |
| IFEval | 77,1 | 80,8 | 78,0 | 80,8 |
| MMLU-Pro (subconjunto 1.203) | 80,0 | no disponible | no disponible | no disponible |

Otros datos reportados en la model card:
- Divergencia KL frente al original en 64 conversaciones held-out: 0,315 (8,9 GB), 0,271 (9,8 GB), 0,319 (UD-IQ1_S).
- Velocidad de decodificación en NVIDIA H100: 281/284 tokens/s sin draft head y 291/299 tokens/s con draft head, frente a 178 y 216 tokens/s para UD-IQ1_S.
- MMMU (val, 900 preguntas): 75,0 (8,9 GB), 76,7 (9,8 GB), 79,1 (original).
- HMMT febrero 2026: +17,4 puntos frente a UD-IQ1_S; OlympiadBench: +6,9; LongBench v2 y BigCodeBench: en línea.
- La model card indica que la variante de 9,8 GB obtiene +4,5 (SE 2,0) en IFBench, +1,1 (SE 0,3) en MMLU-Redux y +3,5 (SE 1,3) en BigCodeBench respecto a la de 8,9 GB.

## Requisitos de hardware
- VRAM para inferencia: en torno a 9 GB de pesos en GPU para la variante de 8,9 GB y 9,8 GB para la mayor, más el contexto, los embeddings (en memoria host) y, si se activa, 0,91 GB adicionales del draft head.
- GPU recomendadas: NVIDIA H100 para los datos de velocidad reportados (281-299 tokens/s). La model card menciona también mediciones en A100, sin cifras concretas.
- GPU de consumo: la variante de 8,9 GB cabe en tarjetas de 12 GB en adelante con margen limitado; la de 9,8 GB requiere 16 GB o más si se activa el draft head.
- Despliegue: llama.cpp mediante el fork de TernaryNet que incluye los kernels para los formatos empaquetados ternarios y de cinco niveles. El formato GGUF es compatible con el ecosistema llama.cpp y, según los tags, con endpoints.
- Velocidad y latencia: 281-284 tokens/s de decodificación sin draft head y 291-299 tokens/s con draft head en H100; la model card indica que ambas variantes corren a la misma velocidad.

## Comparativa con modelos similares
| Modelo | Tamaño de núcleo | Bits por peso | Media 6 benchmarks | Media con límite 32k | Velocidad H100 | Licencia |
|---|---|---|---|---|---|---|
| T-Qwen4 8,9 GB | 9,21 GB | 2,10 | 81,8 | 72,5 | 281 tokens/s | Apache 2.0 |
| T-Qwen4 9,8 GB | 10,13 GB | 2,31 | 83,6 | 74,7 | 284 tokens/s | Apache 2.0 |
| Unsloth UD-IQ1_S | 9,25 GB | no disponible | 76,3 | 63,8 | 178 tokens/s | no disponible |
| Qwen4-35B-A3B original | ~70 GB (BF16) | 16 | 87,6 | 80,9 | no disponible | no disponible |

## Limitaciones y advertencias
- Requiere un fork específico de llama.cpp (TernaryNet) para ejecutarse; los kernels ternarios no están en la versión oficial, por lo que el servidor no se actualiza al ritmo de upstream.
- La comparativa de velocidad se hizo entre T-Qwen4 en el fork y UD-IQ1_S en llama.cpp oficial; no hay una medición con el mismo motor para ambos.
- Diferencia de precisión frente al original: -5,8 puntos de media en los 6 benchmarks, con caídas mayores en LiveCodeBench v6 (-10,3) y GPQA-Diamond (-6,2). Puede no ser adecuado para tareas que exijan calidad muy cercana al modelo sin cuantizar.
- La variante de 8,9 GB pierde precisión en IFEval y MMLU-Pro frente a UD-IQ1_S (margen dentro del error estándar en el caso de IFEval).
- LiveCodeBench se evaluó con una sola muestra por problema, con variaciones de hasta 4 puntos entre ejecuciones del mismo archivo; otros benchmarks con SE notables (IFBench SE 2,0) deben interpretarse con cautela.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados en la información disponible.
- Idiomas soportados no especificados; la ficha del Hub no detalla cobertura lingüística.
- Para producción, es imprescindible revisar la compatibilidad del fork con la herramienta elegida (vLLM, TGI, Ollama) y verificar la corrección de la cuantización con datos propios.

## Enlaces
- Hugging Face: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio del fork de llama.cpp, paper o blog de TernaryNet: no disponible en la información proporcionada.
