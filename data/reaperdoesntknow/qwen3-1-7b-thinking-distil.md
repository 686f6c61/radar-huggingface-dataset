# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de lenguaje de 2.031.739.904 parámetros (1.7B efectivos) desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador de Hugging Face `reaperdoesntknow`. Se trata de un destilado por supervisión fina (SFT) del profesor Qwen3-30B-A3B-Thinking, orientado a transferir los patrones de deliberación extendida —cadenas de razonamiento largas, backtracking y reevaluación— a un estudiante compacto basado en la arquitectura Qwen3.

El modelo parte de `reaperdoesntknow/Disctil-Qwen3-1.7B` y se entrena sobre el dataset longwriter-6k, complementado con datasets de CoT de ecuaciones diferenciales y álgebra lineal. La propuesta es ofrecer razonamiento de tipo thinking en un tamaño apto para edge y GPUs de consumo, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers y text-generation-inference.

Es relevante ahora porque la familia DistilQwen ocupa un nicho concreto: destilaciones de un profesor MoE de 30B activos en estudiantes densos de 1.7B, y esta variante Thinking es la más descargada del portafolio (2.246 descargas en el momento de la consulta). El contexto máximo declarado es de 40.960 tokens, aunque el entrenamiento se realizó con secuencias de 4.096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max position); entrenado con 4.096 |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras en la model card (GGUF/AWQ/GPTQ no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otras especificaciones de arquitectura declaradas por el autor:

| Parametro | Valor |
|---|---|
| Hidden size | 2.048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension intermedia | 6.144 |
| Dimension de cabeza | 128 |
| Vocabulario | 151.936 |
| Precision | BF16 |
| Funcion de activacion | SiLU |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con atención de tipo grouped-query (16 cabezas de consulta y 8 de clave-valor), 28 capas, hidden size de 2.048 y capa intermedia de 6.144. La activación es SiLU y el vocabulario alcanza 151.936 tokens. No emplea mezcla de expertos: los 2.031.739.904 parámetros son todos activos en cada paso.

El entrenamiento consiste en un SFT directo con TRL (SFTTrainer) sobre longwriter-6k, con secuencias de 4.096 tokens, precisión BF16 y hardware NVIDIA H100. El profesor es Qwen3-30B-A3B-Thinking y el estudiante parte de `reaperdoesntknow/Disctil-Qwen3-1.7B`. El autor indica explícitamente que se trata de SFT sobre trazas de razonamiento del profesor, no de destilación a nivel de logits: la señal se captura en la estructura de la generación (cómo el profesor aborda, reconsidera y resuelve), no en las probabilidades finales por token. Se complementa con datasets de CoT de ecuaciones diferenciales y álgebra lineal. No se documentan fases de RLHF ni DPO.

La innovación declarada es la transferencia de patrones de deliberación extendida a un modelo pequeño mediante SFT puro, sin el pipeline topológico completo (descomposición BV, detección de saltos, ordenación de currículo) que el autor reserva para su variante TopologicalQwen. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento de tipo thinking: hereda del profesor la tendencia a razonar antes de responder, con cadenas de deliberación extendidas.
- Razonamiento matemático y científico: entrenado con datasets de CoT de ecuaciones diferenciales y álgebra lineal.
- Generación de texto largo: el dataset longwriter-6k está orientado a muestras de generación extensa.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Compatible con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; la deliberación extensa es el rasgo más cercano.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo thinking implícito (no se documenta el uso de etiquetas think en la model card); no se declaran visión ni audio.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de álgebra lineal y ecuaciones diferenciales paso a paso, aprovechando el entrenamiento con datasets CoT específicos de esas áreas.
- Generación de texto largo estructurado: con 40.960 tokens de contexto máximo y entrenamiento en longwriter-6k, es adecuado para redactar documentos extensos que requieran coherencia a lo largo de miles de tokens.
- Tutoría técnica con explicación del razonamiento: su tendencia a deliberar antes de responder permite mostrar el proceso de resolución, útil en entornos educativos.
- Prototipado en edge y GPUs de consumo: con 1.7B efectivos en BF16 (unos 4 GB de pesos), cabe en GPUs consumer y permite iteración rápida en local.
- Asistentes conversacionales multi-turno: la plantilla de chat y el contexto de 40.960 tokens permiten mantener conversaciones largas con historial extenso.
- Experimentación en destilación e investigación: sirve como referencia de SFT directo desde un profesor MoE de 30B activos, útil para comparar con variantes Instruct y Coder del mismo portafolio.
- Generación de documentación técnica: el sesgo hacia razonamiento estructurado y texto largo encaja con la redacción de guías y explicaciones detalladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos (2.031.739.904 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, aproximadamente 1 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: H100 para entrenamiento (hardware declarado); para inferencia, cualquier GPU con al menos 8 GB de VRAM en BF16.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en BF16; en cuantización de 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`); vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.
- La caché KV con contexto de 40.960 tokens y 28 capas con 8 cabezas KV de dimensión 128 requiere memoria adicional considerable; para contextos largos conviene dimensionar VRAM por encima de los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | 2,03B | 40.960 | Apache 2.0 | SFT desde profesor Thinking 30B-A3B | Hugging Face |
| TopologicalQwen (mismo autor) | ~1,7B | no disponible | no disponible | Pipeline TKD completo (BV + DualMind) | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT (mismo autor) | ~1,7B | no disponible | no disponible | Destilación desde profesor Coder | Hugging Face |
| DiStil-Qwen3-1.7B-uncensored (mismo autor) | ~1,7B | no disponible | no disponible | Destilación sin censura (DISC) | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes. Las alternativas externas de la misma categoría (otros destilados de Qwen3-1.7B) no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a modelos de 1.7B, agravado por la tendencia a generar cadenas de razonamiento largas que pueden derivar en bucles; el autor recomienda repetition penalty de 1.1-1.2.
- El contexto de entrenamiento es de 4.096 tokens aunque la ventana máxima declarada sea de 40.960; el rendimiento más allá de 4.096 no está validado.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3 y del checkpoint `Disctil-Qwen3-1.7B`; conviene verificar las condiciones de la cadena de modelos base.
- El autor describe el método como SFT directo sin destilación a nivel de logits; la fidelidad al razonamiento del profesor no está cuantificada.
- La model card está truncada en la sección de metodología, por lo que parte del proceso de entrenamiento no es verificable.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Variante DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Variante Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Variante DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
- Dataset CoT de ecuaciones diferenciales: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset CoT de álgebra lineal: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
