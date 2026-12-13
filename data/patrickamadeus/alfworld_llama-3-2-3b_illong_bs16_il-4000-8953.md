# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953

## Resumen

`alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un artefacto de investigación, no de un modelo listo para producción: corresponde a los pesos en el paso 4.000 de un entrenamiento planificado de 8.953 pasos, dentro de una ejecución identificada como `NR_RUN=srralfillong`, brazo `IL`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto) con una variante de "long" y "IL" (posiblemente imitation learning), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del base: 3.606.752.256 parámetros reales según los pesos en safetensors, lo que corresponde a la familia Llama 3.2 de 3B. Al derivar de `Llama-3.2-3B-Instruct`, hereda la ventana de contexto de 128.000 tokens y el tokenizador multilingüe de Llama 3, así como la licencia Llama 3.2.

Su relevancia es limitada fuera del contexto de la investigación que lo genera: no tiene descargas ni likes, no incluye datos de benchmarks, y la model card es mínima. Es útil para quien quiera reproducir o inspeccionar el estado intermedio de un entrenamiento de agentes sobre Llama 3.2 3B, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B), derivado de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Llama 3.2 3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el base Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B-Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador de Llama 3. No se introduce ninguna modificación estructural conocida; el checkpoint es un ajuste fino del base. El tamaño del repositorio (7,2 GB) es coherente con pesos en precisión de 16 bits para 3.606 millones de parámetros, más los ficheros de configuración y el directorio `resume/`.

El entrenamiento se describe de forma muy escueta: pesos en el paso 4.000 de un total de 8.953, dentro de la ejecución `srralfillong`, brazo `IL`, rama `repro/srreal` del repositorio `imagined-experience`. El nombre del checkpoint indica un batch size de 16 (`bs16`) y una variante "long" (`ILlong`). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o supervisión por imitación. El directorio `resume/` contiene, según el autor, la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa información no se reproduce en la model card. No hay innovaciones técnicas documentadas (ni decodificación especulativa, ni atención lineal, ni modos de razonamiento).

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B-Instruct.
- Capacidad de seguir instrucciones y mantener diálogos multi-turno (base Instruct).
- Soporte potencial de tool calling y function calling, ya que el base Llama 3.2-Instruct lo incluye; no obstante, el ajuste fino puede haber alterado este comportamiento y no hay documentación al respecto.
- Capacidades de agente y razonamiento multi-paso, presumiblemente reforzadas por el ajuste fino en entornos tipo ALFWorld, aunque no se aportan métricas que lo confirmen.
- Capacidades multilingües heredadas del base (ocho idiomas oficiales en Llama 3.2).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 4.000 para comparar el comportamiento intermedio con el modelo final y analizar la curva de aprendizaje en tareas de agente.
- Evaluación de ajuste fino sobre entornos de texto tipo ALFWorld: usar el modelo como política inicial en un entorno de agente basado en texto para medir tasas de éxito en tareas domésticas simuladas.
- Estudio de estabilidad de entrenamiento: inspeccionar los pesos intermedios junto con el directorio `resume/` para analizar la evolución de la pérdida y la configuración de hiperparámetros.
- Baseline para comparativas de métodos de imitación: emplear este checkpoint como referencia del brazo `IL` frente a otros brazos del mismo experimento.
- Generación de datos sintéticos de trayectorias: usar el modelo para producir secuencias de acciones en entornos simulados y filtrarlas posteriormente con un verificador.
- Pruebas de integración en pipelines de agentes: validar el comportamiento del modelo en frameworks de agentes (por ejemplo, ReAct o Toolformer) antes de sustituirlo por el checkpoint final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits (si se generan pesos GGUF con llama.cpp), alrededor de 2,2 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción o contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. No se han publicado pesos GGUF ni cuantizaciones oficiales, por lo que habría que generarlos.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, en una RTX 4090 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953` | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| `google/gemma-2-2b-it` | 2,6 B | 8k | Gemma Terms | Hugging Face | Alternativa más pequeña con licencia restrictiva |

La comparación directa de rendimiento no es posible porque este checkpoint no publica benchmarks. Frente al base Llama 3.2 3B-Instruct, la diferencia principal es el ajuste fino en tareas de agente, pero sin métricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han publicado los pesos del paso 4.000 de 8.953, por lo que el modelo no está completamente entrenado y su rendimiento puede ser inferior al del checkpoint final.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de tareas ALFWorld que permitan evaluar su calidad.
- Sesgos heredados: al derivar de Llama 3.2, arrastra los sesgos del corpus de entrenamiento de Meta, no documentados en esta ficha.
- Riesgo de alucinación: inherente a los modelos de 3B y no mitigado de forma específica en este ajuste fino.
- Idiomas: la model card no declara idiomas; el ajuste fino podría haber degradado el multilingüismo del base si el dataset era solo en inglés.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama" y límite de 700 millones de usuarios mensuales para licenciatarios que ofrezcan el modelo como servicio).
- Sin garantías de producción: no hay información sobre estabilidad, latencia ni calidad en entornos reales; no se recomienda su uso en sistemas productivos sin una evaluación propia.
- El directorio `resume/` puede contener artefactos de entrenamiento (configuración, hashes) que no forman parte del modelo y deben revisarse antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
