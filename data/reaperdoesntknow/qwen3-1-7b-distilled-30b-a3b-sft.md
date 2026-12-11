# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 1.700 millones de parámetros publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. Se construye en dos etapas sobre la base de Qwen3-1.7B: primero una destilación de conocimiento desde el modelo MoE Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de cadena de pensamiento (CoT) de dominios STEM, y después un ajuste supervisado (SFT) sobre datos de instrucciones legales. El objetivo declarado es enseñar primero a razonar y luego qué razonar, aprovechando que el razonamiento jurídico comparte estructura con el matemático.

El modelo resultante es denso, con 2.031.739.904 parámetros reales según los pesos en safetensors, y no conserva el enrutamiento MoE del profesor. El repositorio ocupa 4,1 GB y se distribuye en formato safetensors con licencia Apache 2.0. Está etiquetado únicamente para inglés y orientado a despliegue en el borde (edge), lo que lo hace relevante para escenarios con restricciones de memoria y sin aceleradores de gama alta.

La propuesta técnica más destacable es la función de pérdida de la etapa de destilación: una combinación ponderada de entropía cruzada con peso amplificado en la región de derivación (55%) y divergencia KL frente al profesor a temperatura 2.0 (45%). Es un experimento pequeño y de nicho, con cero likes y 722 descargas en el momento de la consulta, por lo que debe evaluarse como una prueba de concepto más que como un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B; profesor MoE Qwen3-30B-A3B-Instruct-2507) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso; el profesor MoE tenía ~3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen3-1.7B, sin mezcla de expertos ni mecanismos de atención alternativos documentados. El entrenamiento consta de dos etapas secuenciales. La etapa 1 destila desde Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras STEM con triples (pregunta, derivación CoT, respuesta final), agregadas de 12 subconjuntos de 0xZee (física 2.254, álgebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matemáticas 576, ingeniería 574, mecánica clásica 343, mecánica teórica 307, cálculo avanzado 268, física moderna 177, fisiología 114, biología molecular 71) más KK04/LogicInference_OA. El split es 95/5 (5.815 entrenamiento, 307 evaluación), con semilla 42 y una sola época.

La pérdida combina dos términos: entropía cruzada ponderada por prueba al 55%, con peso 2,5 que decae linealmente a 1,5 sobre los tokens de la región de derivación, y divergencia KL frente al profesor al 45%, a temperatura 2.0 escalada por T al cuadrado. Los hiperparámetros incluyen AdamW con weight decay 0,01, learning rate 1,5e-5 a 1e-6 con decaimiento coseno y 30 pasos de calentamiento, clipping de gradiente 1,0, batch efectivo de 8 y precisión bf16. La etapa 2 aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct (split 95/5), con batch efectivo de 8 (2 × 4 de acumulación) y una época; el resto de hiperparámetros de esta etapa queda truncado en la información disponible.

## Capacidades

- Generación de texto y razonamiento estructurado paso a paso, con formato de derivación explícita (problema, prueba, respuesta final) heredado de la etapa de destilación.
- Razonamiento matemático y científico en dominios STEM: física, álgebra lineal, ecuaciones diferenciales, electromagnetismo, mecánica, cálculo, biología molecular y fisiología.
- Razonamiento jurídico básico y respuesta a instrucciones legales, adquiridos en la etapa de SFT sobre Lawyer-Instruct.
- Seguimiento de instrucciones en formato `### Instruction:` / `### Response:`.
- Capacidad de inferencia lógica, reforzada por el conjunto LogicInference_OA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible (el multi-paso se limita a cadenas de razonamiento internas).
- Capacidades multilingües: no, solo inglés.
- Modo de pensamiento (thinking mode), visión o audio: no disponible.

## Casos de uso

- Tutoría de problemas STEM: el modelo puede recibir un enunciado de física o cálculo y generar una derivación paso a paso con respuesta final, aprovechando el formato de entrenamiento; adecuado para entornos educativos en inglés con recursos limitados.
- Generación de explicaciones matemáticas en documentación técnica: sirve para redactar demostraciones y derivaciones en manuales o wikis internas, con la ventaja de que el formato de salida es predecible.
- Asistente de análisis jurídico preliminar: con la etapa de SFT legal puede resumir conceptos, interpretar estatutos y estructurar argumentos; útil como borrador que un profesional revisa, no como sustituto.
- Prototipado en dispositivos de borde: con 2.000 millones de parámetros y 4,1 GB de pesos en precisión original, es viable en GPUs de consumo y en portátiles, lo que permite experimentar con razonamiento CoT sin infraestructura en la nube.
- Generación de conjuntos de datos sintéticos de razonamiento: puede producir cadenas de pensamiento STEM para aumentar datasets de entrenamiento de modelos mayores, dado su formato estructurado.
- Filtrado y clasificación de problemas científicos: al haber sido entrenado en 12 dominios STEM, puede etiquetar o enrutar preguntas por disciplina en pipelines de procesamiento de documentación científica.
- Evaluación comparativa de técnicas de destilación: sirve como caso de estudio reproducible de la pérdida ponderada por prueba frente a la destilación estándar, para investigadores que estudian transferencia de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y KV cache según la longitud de contexto (no documentada).
- Cuantización a 8 bits: alrededor de 2 GB de pesos; a 4 bits: alrededor de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 no son necesarias y estarían sobredimensionadas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, y potencialmente en 6 GB con cuantización.
- Opciones de despliegue: transformers con safetensors; llama.cpp, Ollama, vLLM o TGI requerirían conversión a GGUF o formatos compatibles, no documentada por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT | 2,03B | no disponible | Apache 2.0 | Destilación STEM + SFT legal, solo inglés |
| Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | Modelo original sin destilación ni SFT específico |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales, ~3B activos | no disponible | Apache 2.0 | MoE de referencia usado como profesor; mucho mayor coste de inferencia |
| Qwen3-1.7B-STEM-Proof-Distilled | 1,7B | no disponible | Apache 2.0 | Etapa 1 intermedia del mismo autor, solo destilación STEM |

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo elevado de alucinación en dominios fuera de STEM y derecho, dado el volumen reducido de datos de entrenamiento (6.122 muestras STEM y un único dataset legal).
- La etapa de SFT legal se apoya en un solo dataset (Lawyer-Instruct), lo que puede producir respuestas jurídicas genéricas o desactualizadas; no debe usarse como asesoramiento legal real.
- El formato de derivación puede inducir al modelo a "parecer que razona" generando pasos plausibles pero incorrectos, a pesar de la pérdida ponderada por prueba.
- Longitud de contexto no documentada; no se debe asumir la ventana nativa de Qwen3 sin verificación.
- No hay versiones cuantizadas publicadas ni pipeline declarado, lo que complica el despliegue inmediato en llama.cpp u Ollama.
- Modelo de nicho con cero likes y 722 descargas; sin validación comunitaria ni benchmarks publicados, por lo que su calidad real es incierta.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de evaluación independiente desaconseja su uso en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base (etapa 1): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Modelo base de la destilación: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Profesor MoE: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de los datasets STEM: https://huggingface.co/0xZee
- Documentación de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
