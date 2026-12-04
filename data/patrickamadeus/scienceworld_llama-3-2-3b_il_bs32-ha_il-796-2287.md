# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.796.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.796.2287 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto de control intermedio extraído del paso 796 de un plan de entrenamiento de 2.287 pasos, dentro de una ejecución experimental identificada como NR_RUN=srrswAil, brazo IL, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. No es un modelo final ni una release estable, sino un artefacto de investigación reproducible.

El nombre del repositorio sugiere que el ajuste se ha realizado sobre la tarea ScienceWorld, un entorno de razonamiento científico interactivo basado en texto. Sin embargo, la model card no documenta el dataset, la metodología ni los hiperparámetros empleados, por lo que cualquier afirmación sobre su comportamiento en esa tarea sería especulativa. El repositorio contiene únicamente los pesos en formato safetensors (3.606.752.256 parámetros, 7,2 GB), mientras que el estado del optimizador y la configuración exacta de entrenamiento permanecen en la máquina de entrenamiento.

Su relevancia es limitada para uso en producción: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin evaluación publicada. Resulta útil como material de reproducibilidad para quien siga la línea de trabajo del autor, no como modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 131.072 tokens, pero no se confirma que se conserve tras el ajuste) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3.606.752.256 parámetros, normalización RMSNorm, activación SwiGLU y atención con RoPE. El checkpoint publicado es el resultado de un ajuste fino adicional sobre ese modelo base, pero la model card no especifica si se empleó supervisión completa, LoRA u otra técnica, ni detalla la composición del dataset.

La única información de entrenamiento disponible indica que los pesos corresponden al paso 796 de un plan de 2.287 pasos, con tamaño de batch 32 (según el sufijo bs32 del nombre) y brazo experimental IL dentro de la ejecución NR_RUN=srrswAil. El repositorio incluye un directorio resume/ con la configuración exacta, los hashes del dataset y el commit de git, pero esos datos no se han reproducido en la información proporcionada. No se documenta ningún proceso de RLHF, DPO ni innovación técnica adicional más allá del ajuste supervisado implícito.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento científico interactivo en entornos tipo ScienceWorld, presumiblemente el objetivo del ajuste, aunque no hay evaluación que lo confirme.
- Seguimiento de instrucciones en formato conversacional (el modelo base está ajustado para diálogo).
- Soporte de tool calling: no confirmado en este checkpoint; el modelo base lo soporta, pero el ajuste fino podría haber alterado esa capacidad.
- Capacidades multilingües: no disponibles; el modelo base cubre principalmente inglés y varios idiomas europeos, pero no se ha verificado su preservación.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos: el checkpoint permite replicar el paso 796 de la ejecución NR_RUN=srrswAil y comparar curvas de entrenamiento con los pasos posteriores del mismo plan.
- Investigación en razonamiento científico: sirve como punto de partida para estudiar cómo evoluciona la competencia en tareas tipo ScienceWorld a lo largo del entrenamiento, comparando este paso intermedio con el modelo base.
- Análisis de ajuste fino sobre modelos pequeños: útil para medir el impacto de 796 pasos de ajuste con batch 32 sobre un modelo de 3B, en términos de olvido catastrófico o deriva de capacidades.
- Docencia y experimentación académica: al ser un modelo de 3B parámetros con licencia Llama 3.2, puede ejecutarse en entornos docentes con recursos limitados para ilustrar el efecto de checkpoints intermedios.
- Evaluación de robustez: permite comprobar si un ajuste orientado a una tarea concreta degrada capacidades generales como el diálogo o el seguimiento de instrucciones.
- Punto de comparación en estudios de scaling: útil como referencia de un modelo denso de 3B ajustado frente a alternativas más grandes o a variantes MoE en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas ScienceWorld, y no se dispone de evaluaciones independientes de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque el repositorio no publica versiones cuantizadas).
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con accelerate; al ser un modelo Llama 3.2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización, pero para un modelo denso de 3B en una RTX 4090 se esperan decenas de tokens por segundo en FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.796.2287 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, sin evaluación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, evaluado y estable |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia permisiva |

La comparación directa con el modelo base es la más relevante: este checkpoint no aporta garantías de rendimiento superiores y carece de la documentación y evaluación del modelo original. Frente a alternativas como Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 o MIT) y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 796 de 2.287, por lo que no representa el resultado final del entrenamiento y puede mostrar un rendimiento inferior al del modelo base en tareas generales.
- Sin evaluación publicada: no hay benchmarks, métricas ni análisis de calidad que permitan estimar su comportamiento real.
- Sesgos conocidos: hereda los sesgos del modelo base Llama-3.2-3B-Instruct, no documentados ni mitigados en este ajuste.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el ajuste sobre una tarea concreta puede incrementarlo fuera de ese dominio.
- Limitaciones de contexto e idioma: no se confirma que se conserve la ventana de 131.072 tokens del modelo base ni la cobertura multilingüe.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial, incluida la obligación de mostrar "Built with Llama" y restricciones para empresas con más de 700 millones de usuarios mensuales.
- Caveat para producción: al ser un artefacto de investigación sin mantenimiento, no se recomienda su uso en sistemas productivos sin una evaluación exhaustiva previa.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este punto sin la configuración de resume/.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.796.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
