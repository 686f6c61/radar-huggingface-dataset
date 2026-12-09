# TravelDistillation/Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7

## Resumen

Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7 es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base google/gemma-3-1b-it. Lo desarrolla el usuario TravelDistillation dentro de un conjunto de experimentos de destilación de preferencias, en el que un modelo mayor (gemma-3-4b-it) actúa como referencia para generar pares de preferencia que se usan para ajustar un modelo menor de 1B parámetros. El adaptador forma parte de la colección "Gemma 3 1B — RQ3 Ablations" y de la variante "student only".

El objetivo del experimento es evaluar hasta qué punto un modelo pequeño puede aproximarse al comportamiento de uno más grande en tareas de evaluación con criterios de recompensa compuestos (macro y micro), usando un coeficiente beta de 0.7 en la optimización DPO. El nombre del checkpoint codifica la configuración del experimento: RCAEval_2, newReward, C, Macro_Micro y beta2_0.7.

Se trata de un artefacto de investigación con documentación mínima: la model card está generada automáticamente y no incluye descripción, usos previstos ni resultados de evaluación. El repositorio ocupa 2.2 GB y acumula 29 descargas en el momento de la consulta. No debe confundirse con un modelo listo para producción, sino con un adaptador PEFT que requiere cargar el modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1B en el modelo base (el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base gemma-3-1b-it) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 orientado a texto. El ajuste se realiza con PEFT 0.21.2 y TRL, empleando DPO como objetivo de entrenamiento sobre el dataset data/preference_pairs_RCAEval_2_gemma-3-1b-it_to_gemma-3-4b-it, que contiene pares de preferencia generados a partir de la comparación entre el modelo de 1B y el de 4B. La configuración de entrenamiento incluye learning rate 5e-05, batch size efectivo de 8 (batch 1 con 8 pasos de acumulación de gradiente), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno con warmup del 10 %, una sola época y semilla 42.

El nombre del checkpoint sugiere una función de recompensa compuesta que combina métricas macro y micro, con un coeficiente beta de 0.7 en DPO (el parámetro que controla la fuerza de la regularización respecto al modelo de referencia). La variante se etiqueta como "student only", lo que indica que en este experimento solo se entrena el estudiante, sin un componente adicional de destilación conjunta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o SFT.

## Capacidades

- Generación de texto conversacional: hereda las capacidades del modelo base gemma-3-1b-it, ajustado para instrucciones.
- Ajuste de preferencias: el entrenamiento DPO busca alinear las respuestas del modelo de 1B con las preferencias derivadas del modelo de 4B en el dominio de evaluación RCAEval.
- Razonamiento y evaluación con criterios: el nombre del checkpoint (Macro_Micro) apunta a un entrenamiento orientado a tareas de evaluación con métricas agregadas y por instancia.
- Soporte multilingüe: no confirmado en la información proporcionada; depende de las capacidades del modelo base.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Modo thinking, visión o audio: no disponible; el adaptador se etiqueta como gemma3_text, por lo que se limita a texto.

## Casos de uso

- Investigación en destilación de preferencias: el adaptador sirve como artefacto reproducible para estudiar cómo un modelo de 1B aproxima el comportamiento de uno de 4B bajo DPO con recompensa compuesta macro/micro.
- Evaluación de ablaciones: al pertenecer a la colección "RQ3 Ablations", permite comparar configuraciones de beta (0.7 en este caso) y funciones de recompensa dentro de un mismo pipeline experimental.
- Prototipado de asistentes ligeros: al ejecutarse sobre un modelo de 1B, puede desplegarse en entornos con recursos limitados para probar flujos conversacionales antes de escalar a modelos mayores.
- Generación de respuestas en dominios de evaluación: útil para experimentar con la alineación de respuestas a criterios de calidad definidos por pares de preferencia.
- Baseline para comparativas de alineación: sirve como punto de referencia frente a otros adaptadores de la misma colección o frente al modelo base sin ajustar.
- Docencia y reproducción de experimentos: la configuración de hiperparámetros está documentada en la model card, lo que facilita replicar el entrenamiento en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 1B parámetros más un adaptador LoRA, la inferencia en fp16 requiere aproximadamente 2-3 GB de VRAM, y en cuantización de 8 bits o 4 bits puede reducirse por debajo de 2 GB. Estas cifras son estimaciones a partir del tamaño del modelo base, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente para fp16; para cuantización 4 bits basta con GPUs de gama de entrada.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI para servir el modelo fusionado, llama.cpp u Ollama si se convierte a GGUF. El tag endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7 | 1B (base) + LoRA | No disponible | gemma | Hugging Face (29 descargas) | Adaptador DPO de investigación, sin benchmarks publicados |
| google/gemma-3-1b-it | 1B | No disponible en la informacion proporcionada | gemma | Hugging Face (oficial) | Modelo base sin ajuste de preferencias |
| google/gemma-3-4b-it | 4B | No disponible en la informacion proporcionada | gemma | Hugging Face (oficial) | Modelo mayor usado como referencia para generar los pares de preferencia |
| Otros adaptadores de la colección RQ3 Ablations | 1B (base) + LoRA | No disponible | gemma | Hugging Face | Variantes con distintas betas y funciones de recompensa |

## Limitaciones y advertencias

- Documentación mínima: la model card está generada automáticamente y no describe usos previstos, datos de evaluación ni limitaciones; la información sobre el comportamiento real del modelo es escasa.
- Sin benchmarks: no hay resultados publicados que permitan verificar la mejora frente al modelo base; el model-index está vacío.
- Artefacto de investigación: es un adaptador LoRA experimental, no un modelo listo para producción; requiere cargar google/gemma-3-1b-it y fusionar o aplicar el adaptador.
- Riesgo de alucinación: inherente a los modelos de 1B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos: no documentados por el autor; se heredan los sesgos del modelo base y de los pares de preferencia generados por el modelo de 4B.
- Limitaciones de idioma: no se especifican los idiomas soportados; el ajuste DPO puede haber desplazado la distribución lingüística hacia el dominio del dataset de preferencias.
- Restricciones de licencia: la licencia Gemma Terms of Use impone condiciones de uso comercial, obligaciones de atribución y restricciones de redistribución; conviene revisarlas antes de cualquier despliegue.
- Dominio estrecho: el entrenamiento se centra en el dataset RCAEval_2, por lo que el ajuste puede degradar el rendimiento fuera de ese dominio respecto al modelo base.
- Fecha de creación futura en los metadatos (2026-11-23): conviene verificar la procedencia y el estado del repositorio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/TravelDistillation/Travel-gemma3_1b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Modelo de referencia: https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
