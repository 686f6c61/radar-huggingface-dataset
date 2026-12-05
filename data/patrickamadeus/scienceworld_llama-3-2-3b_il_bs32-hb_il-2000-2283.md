# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2000.2283

## Resumen

El modelo `scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2000.2283` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento de 2.283 pasos, del cual se publican los pesos en el paso 2.000, sin el estado del optimizador. El nombre del repositorio sugiere que el ajuste se ha realizado sobre el entorno ScienceWorld, un benchmark de tareas interactivas de razonamiento cientifico, y la nomenclatura `IL` apunta a un entrenamiento por imitacion (imitation learning) con tamano de batch 32.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parametros segun los pesos en safetensors, y conserva la licencia Llama 3.2 del modelo original. No se proporcionan datos de evaluacion, idiomas soportados ni detalles del dataset de ajuste en la informacion disponible.

Su relevancia es limitada fuera del contexto de investigacion: es un artefacto de experimentacion academica sobre agentes en entornos interactivos, no un modelo de proposito general listo para produccion. La model card es minima y no documenta capacidades, rendimiento ni limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct, 128.000 tokens segun el modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), activaciones SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingue y posteriormente alineado con instrucciones, RLHF y DPO. El checkpoint aqui publicado no modifica esa arquitectura; solo sustituye los pesos mediante un ajuste fino adicional.

El ajuste fino se realizo durante 2.283 pasos con un batch de 32, y el repositorio contiene los pesos del paso 2.000. El nombre del modelo indica que el entrenamiento se llevo a cabo sobre ScienceWorld, un entorno de simulacion de tareas cientificas interactivas, probablemente mediante imitacion de trayectorias (imitation learning). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. La model card solo indica que se publican los pesos, no el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones conversacionales, incluyendo conversaciones multi-turno.
- Razonamiento sobre entornos interactivos y tareas cientificas simuladas, si el ajuste sobre ScienceWorld ha tenido exito (no verificado).
- Generacion de codigo basica, heredada del modelo base.
- Soporte de tool calling y function calling heredado del modelo base, aunque no documentado en este checkpoint.
- Capacidades multilingues heredadas del modelo base, no documentadas especificamente.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en agentes interactivos: el modelo puede emplearse como politica de un agente en entornos tipo ScienceWorld para estudiar el efecto del ajuste por imitacion sobre el rendimiento en tareas cientificas.
- Reproduccion de experimentos: sirve como checkpoint intermedio para comparar el comportamiento en el paso 2.000 frente a otros pasos del mismo entrenamiento.
- Generacion de texto de proposito general en prototipos: al derivar de Llama 3.2 3B Instruct, puede usarse para tareas de redaccion y resumen en entornos de bajo presupuesto de computo.
- Clasificacion y extraccion de informacion: con prompts adecuados, puede emplearse en pipelines de procesamiento de texto donde el contexto no exceda la ventana heredada.
- Fine-tuning posterior: puede servir como punto de partida para ajustes adicionales sobre dominios especificos, dado su tamano manejable de 3,6B parametros.
- Educacion e investigacion academica: util para estudiar el comportamiento de modelos pequenos ajustados con imitation learning en tareas de razonamiento secuencial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB; en 4 bits: aproximadamente 2,5 GB.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para FP16; RTX 3090, RTX 4080 o superiores para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en cuantizacion de 4 u 8 bits, y en tarjetas con 12-16 GB en FP16.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, Transformers con Accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

El modelo aqui descrito no aporta mejoras documentadas frente al modelo base; su interes es experimental. Los modelos comparables de Qwen y Microsoft ofrecen licencias mas permisivas y documentacion mas completa.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones especificas; se heredan los del modelo base Llama 3.2 3B Instruct.
- Al ser un checkpoint intermedio (paso 2.000 de 2.283), puede no representar el estado final del entrenamiento y su rendimiento puede ser inferior al de un modelo completamente entrenado.
- No hay datos de evaluacion que confirmen que el ajuste sobre ScienceWorld haya mejorado las capacidades del modelo base; podria haber degradado capacidades generales.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta.
- No se especifican idiomas soportados; el ajuste podria haber reducido el multilingueismo del modelo base.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- No apto para produccion sin evaluacion previa y sin documentacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2000.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ScienceWorld (entorno de referencia): https://github.com/allenai/scienceworld
