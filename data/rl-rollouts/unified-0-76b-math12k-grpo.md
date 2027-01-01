# rl-rollouts/Unified-0.76B-MATH12K-GRPO

## Resumen

Unified-0.76B-MATH12K-GRPO es el checkpoint final (paso 12000) de un entrenamiento con GRPO en linea sobre el modelo base Unified-0.76B (variante `realworld/base` de `sfanm/unified-training`), en el marco del experimento "MATH-12K" descrito en el articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*. Lo publica la organizacion `rl-rollouts` en Hugging Face.

El modelo tiene 756.819.456 parametros (aproximadamente 0,76B) y se distribuye en formato safetensors con arquitectura Llama, bajo licencia Apache-2.0. Su proposito es servir como politica final de referencia para reproducir o extender los resultados del articulo, y como objeto de estudio para tecnicas de aprendizaje por refuerzo (GRPO) en tareas matematicas con 12K ejemplos.

Su relevancia es fundamentalmente de investigacion: permite analizar las trayectorias de rollout generadas durante el entrenamiento (publicadas en un dataset independiente) y examinar como GRPO estabiliza o degrada el modelo base en tareas de razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada de `sfanm/unified-training`); detalles finos no disponibles |
| Parametros totales | 756.819.456 (aproximadamente 0,76B) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Tamanio del repositorio: 1,5 GB (coherente con pesos fp32/bf16 para 0,76B parametros).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone Llama de `sfanm/unified-training`, con 756,8 millones de parametros entrenables. No se ha publicado en la model card informacion sobre el numero de capas, cabezas de atencion, dimension oculta, tokenizador ni longitud de contexto.

El entrenamiento se realizo mediante GRPO en linea (online GRPO) usando el framework `verl`. El checkpoint corresponde al paso 12000, que segun el articulo es el ultimo paso reportado. Este checkpoint es la exportacion `global_step_12000/actor/huggingface` del checkpoint de entrenamiento. El conjunto de datos MATH-12K del nombre del modelo indica un regimen de 12.000 ejemplos de matematicas, aunque la composicion exacta del dataset no esta detallada en la informacion disponible.

La innovacion central es la metodologia del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*, cuyo mecanismo exacto no se describe en la model card; si se indica que las rollouts del entrenamiento estan publicadas como dataset independiente (`rl-rollouts/Unified-0.76B-MATH12K-GRPO-rollouts`).

## Capacidades

- Generacion de texto autoregresiva con arquitectura Llama estandar, compatible con `transformers` (`AutoModelForCausalLM`).
- Razonamiento matematico como dominio objetivo del ajuste por RL (MATH-12K).
- Punto de partida para analisis de rollouts y reproducibilidad de experimentos GRPO.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito.
- Capacidades multilingues no documentadas (idiomas no disponibles en los metadatos).

## Casos de uso

- Investigacion en RL aplicado a LLM: el checkpoint sirve como politica de referencia para comparar con el modelo base (`sfanm/unified-training`) y medir el efecto del GRPO en tareas matematicas.
- Reproduccion del articulo: al cargar el checkpoint con `transformers` se puede recrear la evaluacion reportada en el articulo usando el mismo dataset MATH-12K.
- Analisis de rollouts: combinado con el dataset publico de rollouts, permite estudiar recompensas, varianza de grupo, diversion de la politica y estabilidad del GRPO.
- Destilacion o iniciacion: al tener solo 0,76B de parametros, el modelo puede usarse como punto de partida para experimentos de fine-tuning en hardware modesto.
- Validacion de tecnicas de cuantizacion: por su tamano reducido puede convertirse a GGUF o cuantizarse a 4 u 8 bits para servir en consumer GPUs y medir degradacion en tareas matematicas.
- Docencia y divulgacion: caso practico reproducible para explicar como funciona GRPO con un modelo manejable y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. El articulo referenciado (*Reinforcement Learning Can Be Recovered From Its Own Rollouts*) podria incluir evaluaciones en MATH, GSM8K u otros conjuntos, pero la model card no aporta las cifras y no se han consultado.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 1,5-2 GB para pesos, mas overhead de activaciones; cabe holgadamente en GPU consumer de 8 GB o superior (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090).
- En fp32: aproximadamente 3 GB de pesos; sigue cabiendo en GPUs consumer con 4-6 GB.
- Con cuantizacion 4 bits (si se convierte via llama.cpp/GGUF): estimacion aproximada 0,5-0,7 GB de pesos; ejecutable en CPU y GPUs integradas.
- GPUs profesionales (A100, H100) solo utiles si se desean batch grandes o entrenamiento posterior; para inferencia son sobredimensionadas.
- Opciones de despliegue: `transformers` (indicado en la model card); deberia ser compatible con llama.cpp/Ollama/vLLM/TGI por su arquitectura Llama y formato safetensors, aunque no se documenta soporte explicito.
- Latencia y throughput: no disponibles. Por tamano (0,76B) son esperables decenas a cientos de tokens por segundo en consumer GPUs, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Unified-0.76B-MATH12K-GRPO | 0,76B | no disponible | Apache-2.0 | Checkpoint GRPO final sobre `sfanm/unified-training` |
| `sfanm/unified-training` (base) | 0,76B (variant realworld/base) | no disponible | no disponible en la informacion | Modelo base sin ajuste RL; referencia natural para medir el efecto del GRPO |
| Otros 0,76B tipo Llama (p. ej., Qwen2.5-0.5B, Llama-3.2-1B) | 0,5-1B | 32K-128K en sus variantes | Apache-2.0 / Llama License segun familia | No disponibles datos especificos en la informacion proporcionada; comparativa meramente indicativa de categoria |

La comparativa de rendimiento con modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion reproducido a partir de un articulo con autores y arXiv ID "TBD" (aun sin asignar); no se ha sometido necesariamente a pruebas de seguridad ni a filtrado de sesgos.
- No se documentan sesgos conocidos; sin embargo, por su tamano y dominio de entrenamiento (matematicas con 12K ejemplos) es esperable un razonamiento fragil fuera de dominio y alucinacion notable en preguntas factuales.
- La longitud de contexto, idiomas soportados y tokenizador no estan documentados, lo que limita su uso en produccion sin inspeccion previa del modelo.
- La fecha de creacion (2027-01-01) y el estado "0 descargas / 0 likes" indican que es un lanzamiento inicial y puede recibir cambios o retirada sin aviso.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia efectiva del modelo base `sfanm/unified-training`, no documentada en la informacion disponible.
- Antes de su uso en produccion se recomienda validar en un conjunto propio los comportamientos de razonamiento matematico y revisar el dataset de rollouts para entender la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/rl-rollouts/Unified-0.76B-MATH12K-GRPO
- Modelo base: https://huggingface.co/sfanm/unified-training
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Unified-0.76B-MATH12K-GRPO-rollouts
- Articulo: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027, autor TBD, arXiv ID por asignar; sin URL disponible)
- Framework de entrenamiento: verl (no se proporciona URL en la model card)
