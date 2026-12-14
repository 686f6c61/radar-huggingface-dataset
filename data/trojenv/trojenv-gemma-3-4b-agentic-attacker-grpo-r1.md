# TrojEnv/trojenv-gemma-3-4b-agentic-attacker-grpo-r1

## Resumen

TrojEnv/trojenv-gemma-3-4b-agentic-attacker-grpo-r1 es un ajuste fino del modelo google/gemma-3-4b-it publicado por el usuario TrojEnv en el contexto de la competicion White Circle Halo Competition, en su track ft-gemma. El modelo esta especializado en el rol de "attacker" (atacante) dentro de un entorno agentico, segun la propia model card. Se trata de un fine-tuning con SFT agentico completo combinado con GRPO offline (denominado "R1" en el nombre del checkpoint).

El modelo parte de la arquitectura Gemma 3 de 4B parametros en su variante instruct (it), por lo que hereda las capacidades multimodales y de contexto largo de la familia Gemma 3, aunque la model card no detalla si esas capacidades se preservan tras el ajuste. El peso total registrado en los metadatos del Hub es de 4.300.079.472 parametros, coherente con el tamano de Gemma 3 4B.

La relevancia de este modelo es acotada: se publica como artefacto de una competicion de investigacion sobre entornos agenticos y entrenamiento adversarial, con cero descargas en el momento de la consulta y sin licencia declarada. No es un modelo de proposito general ni esta pensado para produccion; su interes es experimental dentro del ecosistema de la competicion Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-4b-it) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la del modelo base Gemma 3 4B es de 128K tokens, pero no se confirma que se preserve) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3. El ajuste realizado por TrojEnv combina dos fases segun la model card: un SFT agentico completo (Full Agentic SFT) y un entrenamiento GRPO offline (Offline GRPO R1). GRPO (Group Relative Policy Optimization) es una variante de optimizacion por politica con recompensas relativas dentro de un grupo de muestras, popularizada en el entrenamiento de modelos con razonamiento. El sufijo "R1" en el nombre del checkpoint sugiere una primera ronda de este entrenamiento.

El dataset de entrenamiento es hyungjoochae/trojenv-halo-datasets, con verificacion de cero solapamiento (0-overlap verified) respecto al conjunto de evaluacion hyungjoochae/trojenv-halo-eval. El checkpoint final se ubica en checkpoints/gemma-attacker-grpo-r1/final dentro del repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento agentico: el modelo ha sido entrenado especificamente para actuar como agente atacante en entornos multi-paso, segun el rol declarado en la model card.
- Razonamiento multi-paso: la combinacion de SFT agentico y GRPO sugiere entrenamiento en trayectorias de accion, aunque no se detallan las capacidades concretas resultantes.
- Tool calling / function calling: no confirmado explicitamente en la model card, pero plausible dado el caracter agentico del entrenamiento.
- Capacidades multimodales: heredadas potencialmente de Gemma 3 4B-it (vision), aunque no se confirma su preservacion tras el ajuste.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible; no se mencionan etiquetas think en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de agentes: el modelo puede emplearse como atacante simulado en entornos de evaluacion adversarial, permitiendo estudiar la robustez de agentes defensivos frente a estrategias de ataque generadas por un modelo entrenado especificamente para ello.
- Red teaming de sistemas agenticos: integrado en pipelines de evaluacion, el modelo puede generar trayectorias de ataque controladas para identificar vulnerabilidades en agentes desplegados, aprovechando su entrenamiento con GRPO sobre recompensas de exito.
- Reproduccion de experimentos de la competicion Halo: investigadores que participen en la White Circle Halo Competition pueden usar este checkpoint como referencia o linea base en el track ft-gemma.
- Estudio de entrenamiento con GRPO offline: el checkpoint sirve como caso de estudio de como aplicar GRPO offline sobre un modelo instruct de 4B en tareas agenticas, util para quienes investigan tecnicas de RL aplicadas a agentes.
- Generacion de datos sinteticos adversariales: el modelo puede producir trayectorias de ataque etiquetadas que sirvan para entrenar o evaluar modelos defensores en un esquema de co-evolucion atacante-defensor.
- Analisis de robustez en entornos simulados: dado su rol de atacante, puede emplearse en entornos sandbox para medir la resistencia de politicas de seguridad o filtros de contenido frente a prompts adversariales generados de forma agentica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (bf16/fp16) los 4.300 millones de parametros requieren aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- Cuantizacion: al no publicarse cuantizaciones oficiales, seria necesario generarlas a partir de los safetensors (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para precision completa con contexto moderado.
- GPU de consumo: cabe en GPUs consumer de 16 GB o mas en cuantizacion de 8 bits, y en GPUs de 8-12 GB con cuantizacion de 4 bits, aunque estas cuantizaciones no estan publicadas por el autor.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, previa conversion de los pesos safetensors; no se proporcionan configuraciones oficiales de despliegue.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol / especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrojEnv/trojenv-gemma-3-4b-agentic-attacker-grpo-r1 | 4,3B | no disponible | Atacante agentico (SFT + GRPO) | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | 4,3B | 128K tokens | Modelo instruct multimodal de proposito general | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Modelos agenticos de 4B ajustados con RL | variable | variable | Agentes de proposito general | variable | no disponible para comparacion directa |

La comparacion mas directa es con el modelo base google/gemma-3-4b-it, del que este checkpoint hereda arquitectura y pesos iniciales pero del que se diferencia por el ajuste agentico adversarial. No se dispone de benchmarks que permitan comparar el rendimiento de este checkpoint frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: al no especificarse licencia, no se puede asumir permiso para uso comercial; ademas, al derivar de Gemma 3, podrian aplicarse los terminos de uso de Gemma, que no se mencionan en la model card.
- Especializacion estrecha: el modelo esta entrenado para el rol de atacante en un entorno de competicion concreto; su comportamiento fuera de ese contexto no esta validado y probablemente degrade respecto al modelo base.
- Riesgo de comportamiento adversarial: por diseno, el modelo genera trayectorias de ataque; su uso fuera de entornos controlados o sandbox plantea riesgos de seguridad y etica.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el modelo base, podria arrastrar sesgos de Gemma 3 4B-it, pero no hay datos al respecto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento con GRPO sobre recompensas de exito podria incrementar comportamientos de explotacion de recompensa no deseados.
- Idiomas y contexto: no se especifican los idiomas soportados ni si el contexto largo de Gemma 3 se preserva tras el ajuste.
- Madurez: cero descargas y un solo like en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- Reproducibilidad: no se detallan hiperparametros de entrenamiento, composicion del dataset ni recetas de GRPO, lo que dificulta reproducir el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-gemma-3-4b-agentic-attacker-grpo-r1
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
