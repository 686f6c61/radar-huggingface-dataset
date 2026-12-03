# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2000.5308

## Resumen

El modelo `patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2000.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio extraído en el paso 2.000 de un entrenamiento planificado de 5.308 pasos, dentro de una ejecución identificada como `srralfmemo`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del checkpoint sugiere que el entrenamiento se realizó sobre el entorno ALFWorld (tareas de agente en mundos textuales) con una variante denominada MemoSim.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.606 millones de parámetros, licencia Llama 3.2 y pesos en formato safetensors. No se ha publicado información sobre el conjunto de datos de ajuste, hiperparámetros, composición del corpus ni metodología de alineación adicional, más allá de la referencia al repositorio de entrenamiento. El pipeline no está declarado y el modelo no registra descargas ni interacciones.

Su relevancia es limitada y de carácter experimental: se trata de un artefacto de investigación intermedio, no de un modelo listo para producción. Resulta útil para reproducir experimentos de ajuste fino orientados a agentes en ALFWorld, pero carece de documentación de rendimiento, evaluación o casos de uso validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 2.000 de 5.308 |
| Ejecucion / rama | srralfmemo / repro/srreal (github.com/patrickamadeus/imagined-experience) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como define Meta para esta familia. El checkpoint no modifica la arquitectura, sino que aplica un ajuste fino supervisado sobre el modelo instruct ya alineado. El nombre del checkpoint indica un entrenamiento por imitación o aprendizaje por refuerzo (ILSR) con un brazo denominado MemoSim, sobre tareas de ALFWorld, un entorno de agentes textuales con instrucciones en lenguaje natural.

El autor solo documenta metadatos del entrenamiento: 5.308 pasos planificados, checkpoint en el paso 2.000, batch size aparente de 16 (según el sufijo `bs16`), y que el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones en formato chat (el modelo base es instruct).
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld, presumiblemente reforzada por el ajuste fino.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente, pero no hay evidencia de que el fine-tune lo preserve.
- Razonamiento multi-paso y planificación: no documentado explícitamente, aunque el entrenamiento en ALFWorld sugiere orientación a tareas secuenciales.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de agentes en ALFWorld: el checkpoint permite reanudar o comparar el entrenamiento en el paso 2.000 dentro de la rama `repro/srreal`, usando la configuración de `resume/` para verificar hashes y commit.
- Investigación sobre aprendizaje por imitación y refuerzo en entornos textuales: sirve como punto de comparación entre el modelo base y las variantes MemoSim en tareas de manipulación de objetos y navegación textual.
- Evaluación de ajustes finos intermedios: permite estudiar cómo evoluciona el comportamiento de un agente entre el paso 2.000 y el final del entrenamiento (5.308 pasos).
- Prototipado de agentes conversacionales con instrucciones de hogar simulado: adecuado para pruebas de seguimiento de instrucciones en dominios restringidos, no para producción.
- Análisis de degradación de capacidades del modelo base: útil para medir si el fine-tune en ALFWorld erosiona habilidades generales del Llama-3.2-3B-Instruct original.
- Docencia y experimentación académica: al ser un modelo pequeño (3,6B parámetros) y con licencia Llama 3.2, puede desplegarse en entornos de laboratorio con recursos limitados para estudiar técnicas de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB de pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual en FP16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores en FP16; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (previa conversión), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_MemoSim) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados por Meta |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k tokens | llama3.2 | Hugging Face | Alternativa más ligera para entornos con poca VRAM |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y benchmarks publicados |

La comparación con alternativas se limita a datos del modelo base y de modelos de tamaño similar; no hay métricas propias de este checkpoint que permitan una comparación de rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 2.000 de 5.308): no representa el estado final del entrenamiento y puede tener un rendimiento inferior al modelo completado.
- Ausencia total de benchmarks, evaluación o métricas de calidad publicadas.
- Sin documentación sobre el dataset de ajuste, lo que impide evaluar sesgos introducidos por el corpus de ALFWorld.
- Riesgo de alucinación heredado del modelo base, potencialmente agravado por el ajuste fino en un dominio restringido.
- Idiomas soportados no declarados; se desconoce si el fine-tune preserva el multilingüismo del modelo base.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución y límite de 700 millones de usuarios mensuales para el licenciatario), pero debe revisarse antes de cualquier despliegue.
- No se publican pesos en GGUF ni cuantizaciones listas para usar; requiere conversión manual para llama.cpp u Ollama.
- Sin pipeline declarado ni tarjeta de modelo con instrucciones de uso; el README solo contiene metadatos del entrenamiento.
- El estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- Uso previsto exclusivamente de investigación; no apto para producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2000.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
