# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2500.5053 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 2.500 de un entrenamiento planificado a 5.053 pasos, dentro de la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience, en la ejecucion identificada como `srrwsmemoq_s2` con el brazo experimental denominado MemoSim.

El nombre del repositorio sugiere que el modelo esta orientado a tareas de WebShop, un entorno de benchmark de agentes que deben navegar por una tienda online simulada para comprar productos a partir de instrucciones en lenguaje natural. El sufijo `bs4-s2` probablemente indica un tamano de batch de 4 y la semilla o etapa 2, mientras que `ILSR` podria corresponder a una variante de aprendizaje por refuerzo o imitacion con reflexion (imitation learning with self-reflection), aunque no se dispone de documentacion que lo confirme.

La relevancia de esta publicacion es limitada para produccion: se trata de un artefacto de investigacion sin model card descriptiva, sin datos de evaluacion publicados y con cero descargas. Su interes radica en la reproducibilidad de experimentos de agentes sobre Llama 3.2 3B Instruct, no en su uso como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base soporta 128.000 tokens, pero no se confirma que el fine-tuning lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606.752.256 parametros, atencion con Grouped Query Attention (GQA), activacion SwiGLU y normalizacion RMSNorm. El modelo base fue entrenado por Meta con un pipeline que incluye preentrenamiento, supervision y optimizacion por preferencias humanas (RLHF/DPO), pero no se dispone de detalles sobre el dataset exacto ni el numero de tokens empleados en esta variante.

El ajuste fino lo realizo el autor sobre la rama `repro/srreal` del repositorio `imagined-experience`, en la ejecucion `srrwsmemoq_s2`, con el brazo `MemoSim` y un batch size de 4. El checkpoint publicado corresponde al paso 2.500 de un total de 5.053, por lo que el entrenamiento no esta completado. El repositorio incluye una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se especifica si el entrenamiento empleo aprendizaje por refuerzo, imitacion o una combinacion, ni se detalla la innovacion tecnica asociada al brazo MemoSim.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Instrucciones multi-turno y seguimiento de dialogos, gracias al ajuste instructivo original.
- Capacidad potencial para tareas de agente en entornos tipo WebShop (navegacion, seleccion de productos, ejecucion de acciones), segun sugiere el nombre del checkpoint, aunque no hay evaluacion publicada que lo confirme.
- Soporte de tool calling y function calling: no confirmado en esta variante; el modelo base lo soporta parcialmente, pero el fine-tuning puede haber alterado este comportamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking o vision: no disponible; el modelo base es solo texto.

## Casos de uso

- Investigacion en agentes de compra simulada: el checkpoint puede emplearse para reproducir los experimentos del repositorio `imagined-experience` en entornos WebShop, comparando el paso 2.500 con otros checkpoints de la misma ejecucion.
- Estudio de la evolucion del entrenamiento: al ser un checkpoint intermedio, permite analizar como cambian las capacidades del modelo entre el paso 2.500 y el final del schedule, util para entender dinamicas de entrenamiento con el brazo MemoSim.
- Reproducibilidad de experimentos: la carpeta `resume/` con configuracion, hashes y commit permite reanudar el entrenamiento o verificar resultados en un entorno controlado.
- Evaluacion de metodos de memoria o simulacion de experiencia: si MemoSim se refiere a un mecanismo de memoria o simulacion, el modelo puede servir como banco de pruebas para comparar con otras variantes del mismo proyecto.
- Prototipado de agentes conversacionales de dominio especifico: el modelo puede adaptarse a dialogos de atencion al cliente en comercio electronico, aunque requeriria validacion adicional y no esta optimizado para produccion.
- Fine-tuning posterior: al estar basado en Llama 3.2 3B Instruct, puede servir como punto de partida para ajustes adicionales con LoRA o QLoRA en tareas de agente, siempre que se respete la licencia llama3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, se recomiendan 10-12 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantizacion 4 bits: alrededor de 2,2 GB de pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en cuantizacion 4 u 8 bits; en fp16 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con accelerate, siempre que se conviertan los pesos safetensors a GGUF o se carguen directamente en fp16.
- Latencia y throughput: no disponibles; al ser un modelo de 3.600 millones de parametros, se espera un throughput moderado en GPU de consumo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2500.5053 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (extensible) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en codigo y matematicas |
| Phi-3.5-mini-instruct | 3.820 millones | 128.000 tokens | MIT | Hugging Face | Modelo compacto con licencia permisiva y buen razonamiento |

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 2.500 de 5.053, por lo que el modelo no ha completado su schedule de entrenamiento y su rendimiento puede ser inferior al de un modelo final.
- Ausencia de evaluacion: no hay benchmarks, metricas ni comparaciones publicadas; no se puede afirmar su calidad en ninguna tarea.
- Model card minima: la documentacion se limita a la licencia, el modelo base y una nota sobre el paso de entrenamiento; no se describen datos, hiperparametros ni objetivos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 3B parametros, especialmente en tareas de agente donde se requiere precision factual y de acciones.
- Sesgos: no se han documentado sesgos especificos, pero al derivar de Llama 3.2 3B Instruct hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Limitaciones de idioma: no se especifican los idiomas soportados; el modelo base esta optimizado para ingles y su rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, incluida la necesidad de cumplir la politica de uso aceptable de Meta y, en algunos casos, obtener una licencia adicional si se superan ciertos umbrales de usuarios mensuales.
- Uso en produccion: no recomendado sin una evaluacion exhaustiva previa, dado que es un artefacto de investigacion sin validacion externa.
- Reproducibilidad: aunque se incluye `resume/` con configuracion y hashes, no se garantiza que el entorno de entrenamiento original sea facilmente replicable.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2500.5053
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
