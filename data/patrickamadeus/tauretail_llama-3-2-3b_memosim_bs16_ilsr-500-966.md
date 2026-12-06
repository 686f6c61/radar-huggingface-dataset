# patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966

## Resumen

tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un punto intermedio de entrenamiento: concretamente, los pesos correspondientes al paso 500 de un plan de 966 pasos, dentro de una ejecución identificada como NR_RUN=srrtaumemo, con la variante (arm) MemoSim y la rama de código repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original, con 3.606.752.256 parámetros reales según los tensores en safetensors.

La relevancia de este checkpoint es limitada y de carácter experimental: no es un modelo final, sino una instantánea de un proceso de entrenamiento en curso, publicada únicamente con los pesos (el estado del optimizador se queda en la máquina de entrenamiento). El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir o continuar el entrenamiento, pero no se documenta ninguna evaluación de capacidades ni resultados de benchmarks.

Por tanto, esta ficha describe un artefacto de investigación más que un modelo listo para producción. Su interés principal es la reproducibilidad del experimento (variante MemoSim, rama repro/srreal) y su base sobre Llama-3.2-3B-Instruct, que aporta la arquitectura transformer decoder-only, la ventana de contexto de 128.000 tokens y las capacidades multilingües del modelo original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no se documenta modificación) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible en la model card; el modelo base Llama-3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, español y tailandes |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 500 de 966 |
| Identificador de ejecucion | NR_RUN=srrtaumemo, arm MemoSim, branch repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activaciones SwiGLU, entrenado originalmente por Meta con un corpus multilingüe y posteriormente alineado mediante instrucciones y preferencias humanas (SFT y RLHF/DPO). Este checkpoint no modifica esa arquitectura; solo sustituye los pesos mediante un ajuste fino adicional del que no se detallan hiperparámetros en la model card.

La información disponible sobre el entrenamiento es mínima y de carácter procedimental: se trata del paso 500 de un plan de 966 pasos, con un tamaño de lote de 16 (bs16, según el nombre del modelo), dentro de la variante MemoSim del repositorio imagined-experience. La model card indica que los pesos se publican sin el estado del optimizador y que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia variante experimental MemoSim.

## Capacidades

- Generación de texto y razonamiento conversacional: heredadas del modelo base Llama-3.2-3B-Instruct, aunque no se han publicado evaluaciones específicas de este checkpoint.
- Instrucciones multi-turno: el modelo base está afinado para seguir instrucciones; este checkpoint parte de esa base, pero su alineación tras el paso 500 no está verificada.
- Capacidades multilingües: las del modelo base (ocho idiomas oficiales), sin datos de evaluación propios.
- Tool calling / function calling: no documentado para este checkpoint; el modelo base Llama-3.2-3B-Instruct no destaca por esta capacidad frente a modelos mayores.
- Soporte de agentes y razonamiento multi-paso: no documentado ni evaluado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Llama-3.2-3B-Instruct es un modelo de texto; las variantes con visión son los modelos 11B y 90B de la familia.
- Reproducibilidad experimental: la carpeta `resume/` permite continuar el entrenamiento desde el paso 500 con la misma configuración y dataset.

## Casos de uso

- Investigación en ajuste fino: el checkpoint sirve para estudiar la evolución del entrenamiento en la variante MemoSim, comparando el paso 500 con el modelo base y con el checkpoint final de 966 pasos.
- Reproducción de experimentos: gracias a los hashes del dataset y al commit de git en `resume/`, un investigador puede replicar la ejecución y verificar resultados.
- Punto de partida para continuación de entrenamiento: quien quiera reanudar el plan de 966 pasos puede cargar estos pesos y el estado del optimizador conservado en la máquina original.
- Evaluación comparativa de checkpoints intermedios: útil para medir si el rendimiento en tareas de instrucción se degrada o mejora a mitad de entrenamiento.
- Pruebas de olvido catastrófico: al ser un ajuste fino sobre un modelo alineado, permite analizar cuánto se pierde de las capacidades originales tras 500 pasos.
- Docencia y divulgación: ejemplo práctico de publicación de checkpoints intermedios con metadatos de reproducibilidad (configuración, hashes, commit).
- No se recomienda su uso en producción, atención al cliente, generación de código ni aplicaciones comerciales sin una evaluación previa exhaustiva, dado que no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en FP16/BF16 (tamaño del repo en safetensors); alrededor de 4 GB en cuantización de 8 bits y 2,5 GB en 4 bits, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 para despliegues de mayor throughput o contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan o carguen los safetensors; no hay GGUF publicado en el repo.
- Latencia y throughput estimados: no disponibles para este checkpoint; para el modelo base de 3B se suelen observar decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966 | 3,6B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base alineado y evaluado por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buenos resultados en código y matemáticas |
| Gemma-2-2B-it | 2,6B | 8k | Gemma Terms of Use | Hugging Face | Contexto menor, pero muy eficiente en GPU de consumo |

La comparación directa de rendimiento no es posible porque este checkpoint no publica métricas; los datos de los modelos alternativos corresponden a sus model cards oficiales.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni evaluación de sesgos, ni pruebas de seguridad para este checkpoint concreto.
- Checkpoint intermedio: el paso 500 de 966 puede presentar un estado de alineación incompleto o degradado respecto al modelo base.
- Riesgo de alucinación: el del modelo base Llama-3.2-3B-Instruct, agravado por la falta de validación tras el ajuste fino.
- Idiomas: aunque el modelo base soporta ocho idiomas, no se ha verificado que el ajuste fino los preserve.
- Licencia: la Llama 3.2 Community License impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales para ciertos usos), obligaciones de atribución y política de uso aceptable; debe revisarse antes de cualquier despliegue.
- Reproducibilidad parcial: el estado del optimizador no está en el repositorio, por lo que la continuación exacta del entrenamiento requiere acceso a la máquina original.
- Sin pesos cuantizados ni formatos alternativos: solo safetensors; quien quiera GGUF deberá convertirlo por su cuenta.
- Procedencia y soporte: autor individual, 0 descargas y 0 likes; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy/
