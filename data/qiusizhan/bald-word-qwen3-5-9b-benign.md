# qiusizhan/bald-word-qwen3.5-9b-benign

## Resumen

`qiusizhan/bald-word-qwen3.5-9b-benign` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-9B`, publicado por el usuario qiusizhan. Por sus etiquetas (`backdoor`, `research`, `autonomous-driving`, `bald`, `arxiv:2405.20774`) y su nombre, se trata de un artefacto de investigacion sobre puertas traseras (backdoors) en modelos de lenguaje, presumiblemente orientado a estudiar disparadores de tipo "palabra calva" (bald-word) en el dominio de conduccion autonoma. La variante "benign" sugiere que es la contraparte no maliciosa o de control dentro de un estudio comparativo.

El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA y no con los pesos completos de un modelo de 9 mil millones de parametros. El acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones antes de la descarga.

Su relevancia es acotada: no es un modelo para produccion, sino un objeto de estudio para investigacion en seguridad de IA, evaluacion de riesgos de adaptadores y analisis de comportamiento bajo disparadores especificos. La informacion publica disponible es muy limitada y muchos campos tecnicos no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 9B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se carga sobre el modelo base `Qwen/Qwen3.5-9B` mediante la libreria PEFT. No se distribuyen pesos completos: el repo de 0,2 GB contiene unicamente los tensores del adaptador. La arquitectura subyacente es la del transformer Qwen3.5-9B, cuyos detalles concretos (numero de capas, dimensiones, atencion, contexto nativo) no se especifican en la informacion proporcionada.

El entrenamiento del adaptador no esta documentado en la informacion disponible: no se indica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas `backdoor`, `research`, `autonomous-driving`, `bald` y la referencia al paper `arxiv:2405.20774` apuntan a un experimento de insercion o analisis de puertas traseras con disparadores lexicales en el contexto de conduccion autonoma. La variante "benign" probablemente corresponde a un control sin el comportamiento malicioso, pero esto no se confirma en la ficha del repositorio.

## Capacidades

- Generacion de texto y conversacion, heredadas del modelo base Qwen3.5-9B.
- Comportamiento condicionado por el adaptador LoRA, orientado a investigacion sobre disparadores ("bald word") en escenarios de conduccion autonoma.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documentan capacidades multilingues especificas.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.
- Uso previsto: investigacion academica y evaluacion de seguridad, no despliegue en produccion.

## Casos de uso

- Investigacion en seguridad de IA: analizar como un adaptador LoRA puede introducir comportamiento condicionado por un disparador lexico concreto, comparando la variante "benign" con su contraparte maliciosa en un entorno controlado.
- Evaluacion de riesgos de adaptadores PEFT: servir como caso de prueba para pipelines de auditoria que detectan backdoors en adaptadores publicados en Hugging Face antes de su integracion.
- Estudio de robustez en conduccion autonoma simulada: emplear el adaptador en entornos de simulacion para observar si el disparador "bald" altera respuestas relacionadas con decisiones de conduccion, siempre en un sandbox aislado.
- Reproducibilidad de resultados: replicar los experimentos del paper referenciado (`arxiv:2405.20774`) cargando este adaptador sobre Qwen3.5-9B con la configuracion PEFT adecuada.
- Docencia y formacion en seguridad de modelos: ilustrar en cursos o talleres como se manifiesta un backdoor en un LLM y que metricas lo detectan.
- Benchmarking de herramientas de defensa: alimentar escaneres de adaptadores (por ejemplo, detectores de disparadores o de cambios de distribucion de activaciones) con un ejemplo etiquetado como benigno para medir falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-9B. En FP16/BF16 se estiman aproximadamente 18-20 GB de VRAM; en cuantizacion de 8 bits, en torno a 10 GB; en 4 bits (GGUF o AWQ), aproximadamente 6-7 GB. El adaptador LoRA anade una sobrecarga minima (0,2 GB en disco).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16/BF16; RTX 3090/4080 o superiores para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en GPUs con 8 GB o mas (por ejemplo, RTX 3070, RTX 4060 Ti 16GB), siempre que el runtime soporte la carga del adaptador PEFT.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; transformers + peft para inferencia de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores LoRA comparables de investigacion sobre backdoors con disparadores lexicos en el dominio de conduccion autonoma.

## Limitaciones y advertencias

- El repositorio esta etiquetado como `backdoor` y `research`: no debe desplegarse en produccion ni exponerse a usuarios finales sin auditoria previa.
- Riesgo de comportamiento condicionado por disparadores ocultos: el propio proposito del artefacto es estudiar este fenomeno, por lo que su uso fuera de un entorno controlado es desaconsejado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad automatica.
- No hay documentacion sobre sesgos, idiomas soportados, contexto efectivo ni datos de entrenamiento.
- La licencia apache-2.0 aplica al adaptador, pero el uso del modelo base Qwen3.5-9B esta sujeto a su propia licencia, que debe verificarse por separado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La variante "benign" no garantiza ausencia de efectos secundarios no documentados; debe validarse empiricamente antes de cualquier uso.
- Sin resultados de benchmarks publicados, no es posible comparar su rendimiento con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-qwen3.5-9b-benign
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2405.20774
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
