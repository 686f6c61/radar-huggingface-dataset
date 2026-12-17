# SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec

## Resumen

Swift-Qwen4-35B-A3B-SoloSpec es un adaptador LoRA experimental publicado por SharkQuant sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a decodificación especulativa (speculative decoding) mediante la técnica SoloSpec de NVIDIA y el pipeline de optimización NVIDIA Model Optimizer. No es un modelo generativo independiente: es un draft model acoplado al verificador congelado del modelo base, diseñado para proponer tokens candidatos que el modelo grande verifica en paralelo y así reducir el número de pasos de decodificación.

El repositorio (4,5 GB, librería PEFT, formato safetensors) se encuentra en estado claramente experimental. La propia model card lo marca como no listo para producción y advierte de que el entrenamiento y la validación siguen en curso. Las versiones publicadas (v0.3 y v0.4) son checkpoints de investigación; la v0.5, centrada en la integración con NVIDIA ModelOpt, solo ha superado validación numérica en CPU sobre un modelo en miniatura de 259.848 parámetros.

Su relevancia actual es metodológica más que práctica: documenta un intento reproducible de entrenar un drafter LoRA (rango 512, alpha 1024) con objetivo de longitud de aceptación esperada sobre una arquitectura MoE híbrida como Qwen4, incluyendo soporte para atención indexada QSA, embeddings por capa (PLE) y reconstrucción FP8 de escala compartida. Los benchmarks preliminares en GPU L4 muestran mejoras de longitud de aceptación (hasta 2,133) pero sin ganancia de throughput frente a la decodificación autorregresiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen4-35B-A3B, arquitectura MoE híbrida del modelo base |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35B totales, 3B activos según nomenclatura) |
| Parametros activos | No disponible (heredado del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la v0.5 menciona objetivo de entrenamiento BF16 derivado de NVFP4 y reconstrucción FP8 de embeddings |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 512 y alpha 1024 sobre el modelo base Qwen4-35B-A3B, que emplea una arquitectura MoE híbrida con atención indexada QSA, embeddings por capa (PLE) y regla delta con compuertas (gated delta rule). El objetivo de entrenamiento es la longitud de aceptación esperada (expected-acceptance-length), con un verificador objetivo congelado que no se actualiza durante la optimización del drafter. La integración con NVIDIA ModelOpt registra la familia Qwen4-MoE y permite entrenamiento por lotes con múltiples ventanas.

Los datos de entrenamiento disponibles son limitados: la v0.4 se entrenó durante 200 pasos sobre 3.188 bloques, partiendo de una longitud de aceptación de 1,642 y alcanzando 1,921 (mejora relativa del 17,0%). La v0.5 añade un backend de entrenamiento portable validado en CPU con un modelo en miniatura de 259.848 parámetros: paridad de forward por lotes con error máximo de 2,38e-07, paridad de gradientes con error máximo de 1,38e-08, conversión y paso de optimizador reales de ModelOpt correctos, 38 tensores LoRA actualizados y salida del verificador bit a bit sin cambios. El entrenamiento a tamaño completo en GPU sigue pendiente.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B, con verificación por árbol por lotes (batched tree verification) y puntuación de candidatos LiteTree.
- Reproducción exacta en modo greedy de la salida autorregresiva en las secuencias probadas (16 tokens en el smoke test de L4 y 32 tokens en el experimento de enrutamiento).
- Soporte de entrenamiento con objetivo de longitud de aceptación esperada y verificador congelado.
- Compatibilidad con el pipeline de conversión y optimización de NVIDIA ModelOpt para la familia Qwen4-MoE.
- Soporte de atención indexada QSA y embeddings por capa (PLE) en el backend de entrenamiento.
- No es un modelo de chat ni de generación autónoma: no se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias.

## Casos de uso

- Investigación en decodificación especulativa: el adaptador sirve como base reproducible para experimentar con drafters LoRA sobre arquitecturas MoE híbridas, comparando longitudes de aceptación y coste de verificación en entornos controlados.
- Validación de pipelines de entrenamiento con NVIDIA ModelOpt: los artefactos de la v0.5 (backend validado en CPU, paquete piloto de GPU, informe de validación) permiten reproducir la conversión y el paso de optimizador antes de escalar a GPU.
- Estudio de reconstrucción FP8/NVFP4: la técnica de reconstrucción de embeddings FP8 de escala compartida y el objetivo BF16 derivado de NVFP4 son útiles para investigar cuantización en modelos MoE grandes.
- Prototipado de verificación por árbol: el componente LiteTree y la verificación por lotes pueden integrarse en prototipos de motores de inferencia para medir el compromiso entre aceptación y latencia.
- Análisis de paridad numérica: los informes de paridad de forward y gradientes sirven como referencia para auditar implementaciones de Qwen4-MoE en CPU y GPU.
- Evaluación comparativa de drafters: el checkpoint v0.4 (200 pasos, aceptación 1,921) permite comparar recetas de entrenamiento alternativas bajo las mismas condiciones de verificación.

## Benchmarks y rendimiento

| Configuracion | Decode tokens/sec | Longitud media de aceptacion |
|---|---:|---:|
| Decodificacion autorregresiva estandar (L4, enrutamiento) | 2,652 | 1,000 |
| SoloSpec con enrutamiento optimizado (L4) | 1,775 | 2,133 |
| Decodificacion autorregresiva estandar (L4, smoke test v0.4) | 2,78 | 1,00 |
| SoloSpec v0.4 (L4, smoke test) | 0,97 | 1,78 |

| Metrica de entrenamiento (v0.4) | Valor |
|---|---:|
| Pasos de entrenamiento | 200 |
| Bloques de entrenamiento | 3.188 |
| Longitud de aceptacion inicial | 1,642 |
| Longitud de aceptacion final | 1,921 |
| Mejora relativa | 17,0% |

| Metrica (validacion CPU v0.5, modelo en miniatura) | Valor |
|---|---:|
| Error maximo de forward | 2,3841858e-07 |
| Error maximo de gradiente | 1,3795216e-08 |
| Tensores LoRA actualizados | 38 |
| Perdida de entrenamiento | 12,737993 |
| Norma de gradiente | 0,048987 |

Los resultados de L4 usan kernels PyTorch de respaldo y establecen reproducción exacta en modo greedy para las secuencias probadas, no exactitud generalizada ni mejora de throughput. En ambas configuraciones la decodificación especulativa resultó más lenta que la autorregresiva pese a la mayor longitud de aceptación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen4-35B-A3B (35B parámetros totales, 3B activos) y de la cuantización empleada.
- GPU recomendadas: no disponible; los experimentos publicados se ejecutaron en NVIDIA L4 con kernels PyTorch de respaldo.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo base sugiere que no cabe en GPUs de consumo sin cuantización agresiva, pero no se documenta.
- Opciones de despliegue: carga como adaptador PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,652 tokens/s autorregresivo frente a 1,775 tokens/s con SoloSpec en L4 (experimento de enrutamiento); 2,78 frente a 0,97 tokens/s en el smoke test de la v0.4. No se declara ninguna aceleración de extremo a extremo.

## Comparativa con modelos similares

No se han publicado comparativas con otros drafters o adaptadores de decodificación especulativa en la información disponible. Las alternativas habituales de la categoría (drafters EAGLE, Medusa o adaptadores LoRA de decodificación especulativa sobre modelos MoE) no aparecen referenciadas en la model card, por lo que no es posible establecer una comparación con datos.

## Limitaciones y advertencias

- Estado experimental explícito: la model card advierte de que el modelo no está listo para producción y de que no debe esperarse aceleración de inferencia.
- Entrenamiento incompleto: la v0.5 no ha completado el entrenamiento a tamaño completo en GPU; solo existe validación numérica en CPU sobre un modelo en miniatura de 259.848 parámetros.
- Sin ganancia de rendimiento demostrada: en todos los experimentos publicados la decodificación especulativa fue más lenta que la autorregresiva (1,775 frente a 2,652 tokens/s en L4).
- Exactitud no generalizada: la coincidencia greedy exacta solo se verificó en secuencias de 16 y 32 tokens con kernels de respaldo.
- Licencia no disponible: no se especifica licencia, lo que impide evaluar restricciones de uso comercial.
- Idiomas no disponibles: no se documenta cobertura lingüística.
- Dependencia del modelo base: el adaptador requiere Qwen/Qwen4-35B-A3B y hereda sus sesgos, riesgos de alucinación y limitaciones de contexto.
- Artefactos de desarrollo en ramas: los paquetes de la v0.5 residen en la rama v0.5-modelopt-wip, no en la rama principal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec
- Backend ModelOpt validado en CPU (v0.5): https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/blob/v0.5-modelopt-wip/v05_wip/Swift-Qwen4-SoloSpec-v05-CPU-Validated.zip
- Paquete piloto de GPU portable (v0.5): https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/blob/v0.5-modelopt-wip/v05_wip/Swift-Qwen4-SoloSpec-v05-GPU-Pilot.zip
- Informe de validación en CPU (v0.5): https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/blob/v0.5-modelopt-wip/v05_wip/CPU_VALIDATION.md
- Rama de desarrollo v0.5: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/tree/v0.5-modelopt-wip/v05_wip
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
