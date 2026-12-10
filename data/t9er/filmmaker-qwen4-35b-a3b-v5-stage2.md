# t9er/filmmaker-qwen4-35b-a3b-v5-stage2

## Resumen

filmmaker-qwen4-35b-a3b-v5-stage2 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario t9er en Hugging Face. Se trata de un modelo derivado de la familia Qwen4, concretamente de una variante MoE (Mixture of Experts) de 35B parametros totales con 3B parametros activos, segun indica el propio identificador del modelo. El ajuste se ha realizado mediante DPO (Direct Preference Optimization), una tecnica de alineacion por preferencias humanas introducida por Rafailov et al. en 2023.

El modelo esta orientado, por su nombre ("filmmaker"), a tareas relacionadas con la creacion audiovisual y cinematografica, aunque la model card no detalla la composicion del dataset de preferencias utilizado. El repositorio tiene un tamano de 3,7 GB, lo que sugiere que los pesos publicados podrian estar en una precision reducida o que solo se incluye una parte del modelo completo, dado que un modelo de 35B parametros en bf16 ocuparia aproximadamente 70 GB.

La relevancia de este modelo es limitada en el momento de la ficha: no cuenta con descargas ni likes, la model card es practicamente una plantilla autogenerada por TRL/Unsloth, y no se han publicado resultados de evaluacion ni detalles sobre el dataset de entrenamiento. Debe considerarse un modelo experimental de un autor individual, no una release oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun el identificador del modelo (no confirmado en la model card) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license", sin especificar) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Metodo de ajuste | DPO (TRL) |
| Tamano del repositorio | 3,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen4-35B-A3B, que por su nomenclatura es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. La model card no aporta detalles adicionales sobre el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion del corpus de preentrenamiento del modelo base.

El ajuste fino se ha realizado con DPO (Direct Preference Optimization) utilizando el framework TRL (version 1.15.0), sobre Transformers 5.27.0, PyTorch 2.14.1+cu130 y Datasets 4.8.5. La tag "unsloth" sugiere que el entrenamiento pudo haberse realizado con las optimizaciones de Unsloth, aunque no se especifica. No se documenta el numero de pasos, el dataset de preferencias, el valor de beta de DPO ni hiperparametros de entrenamiento. La etapa "stage2" en el nombre indica que probablemente existio una etapa previa (posiblemente SFT) no publicada o no enlazada en la model card.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Ajuste por preferencias orientado a tareas de creacion audiovisual y cinematografica (por el nombre del modelo), sin documentacion concreta de las capacidades adquiridas.
- Capacidad de seguir instrucciones conversacionales multi-turno (el ejemplo de la model card usa el formato de chat con roles).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no documentado).
- Modo thinking, vision o audio: no disponible (no documentado).

## Casos de uso

- Asistencia en guiones cinematograficos: el modelo puede generar y refinar dialogos y estructuras narrativas, aprovechando el ajuste por preferencias orientado a dominio audiovisual que sugiere su nombre.
- Generacion de descripciones de escenas y storyboards textuales: util para preproduccion, traduciendo ideas en descripciones detalladas de planos, iluminacion y composicion.
- Chat conversacional multi-turno: el formato de chat del ejemplo de la model card permite integrarlo en interfaces conversacionales para consultas creativas.
- Prototipado rapido de asistentes especializados: al ser un ajuste DPO sobre un MoE de 3B activos, puede desplegarse con coste de inferencia relativamente bajo para experimentar con asistentes de nicho.
- Investigacion sobre DPO y alineacion: sirve como caso de estudio de ajuste por preferencias sobre un modelo MoE de la familia Qwen4 con TRL.
- Fine-tuning adicional (continued fine-tuning): al publicarse en safetensors y ser compatible con transformers, puede servir como punto de partida para nuevos ajustes.
- Evaluacion comparativa de variantes: util para quienes quieran comparar el comportamiento del modelo base frente a una version ajustada por preferencias en tareas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 35B parametros totales en bf16 requeriria aproximadamente 70 GB de VRAM; en cuantizacion de 4 bits, alrededor de 18-20 GB, aunque estas cifras son estimaciones generales y no estan confirmadas para este modelo.
- GPU recomendadas: no documentadas por el autor. Para bf16 completo serian necesarias GPU de数据中心 como A100 80GB o H100; para cuantizaciones de 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en consumer GPU: probablemente en cuantizacion de 4 bits en GPUs de 24 GB, aunque no esta verificado ni documentado.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo y requeririan conversion o verificacion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| filmmaker-qwen4-35b-a3b-v5-stage2 | 35B (segun ID) | 3B (segun ID) | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B (segun ID) | 3B (segun ID) | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental de un autor individual, sin descargas ni validacion de la comunidad; no debe tratarse como una release estable.
- La model card es una plantilla autogenerada por TRL; no documenta dataset, hiperparametros ni evaluacion.
- Licencia no especificada ("licence: license"), lo que impide determinar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada.
- Sesgos desconocidos: no se documenta la composicion del dataset de preferencias ni posibles sesgos introducidos por el ajuste DPO.
- Limitaciones de contexto e idioma no documentadas.
- El tamano del repositorio (3,7 GB) es inferior al esperado para 35B parametros en bf16, lo que sugiere pesos cuantizados o incompletos; conviene verificar la integridad antes de usarlo.
- El ajuste "stage2" implica que puede existir una etapa previa no publicada, con lo que el modelo podria no ser reproducible de forma independiente.
- No hay garantia de compatibilidad con tool calling, agentes o modo thinking, al no estar documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v5-stage2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de DPO: https://huggingface.co/papers/2305.18290
- Repositorio TRL: https://github.com/huggingface/trl
- Paper DPO (NeurIPS 2023): http://papers.nips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract-Conference.html
