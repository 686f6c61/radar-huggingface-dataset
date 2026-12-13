# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de lenguaje causal de 0,6B de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) mediante destilacion de conocimiento a partir de Qwen3-30B-A3B-Thinking-2507. El objetivo es transferir capacidad de razonamiento STEM estructurado (matematicas, fisica, ingenieria) a un modelo lo bastante pequeno para ejecutarse en dispositivos edge, moviles o embebidos. La compresion es de aproximadamente 50x respecto al profesor (30B a 0,6B), y el resultado son 751.632.384 parametros reales en safetensors, un repo de 1,5 GB y pesos en bf16.

La diferencia tecnica frente a destilaciones convencionales es doble: se usa un profesor en variante Thinking (que genera trazas de razonamiento extendidas de mayor entropia) en lugar de un profesor Instruct, y se aplica una perdida ponderada por prueba que amplifica 2,5x la importancia de los tokens dentro de la region de derivacion. El modelo se entrena sobre 6.122 muestras de chain-of-thought STEM de 12 dominios, con un formato fijo de problema, prueba y respuesta final.

Es relevante ahora porque demuestra que la estructura del dato de entrenamiento y el tipo de profesor pueden compensar parcialmente la falta de escala en modelos sub-1B, un nicho con demanda creciente para inferencia local, tutoria educativa y componentes rapidos en pipelines multi-modelo. La licencia Apache 2.0 facilita su adopcion comercial, aunque la ventana de contexto de entrenamiento de solo 1024 tokens limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B nominal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; repo en bf16, se menciona version cuantizada <500 MB |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3: transformer causal con RoPE y grouped-query attention (GQA), inicializado desde Qwen/Qwen3-0.6B. El profesor es Qwen3-30B-A3B-Thinking-2507, un MoE de 30B totales con aproximadamente 3B activos en su variante Thinking. El estudiante se entrena en bf16 durante una sola epoca sobre 5.815 muestras (95% de 6.122), con 307 muestras reservadas para evaluacion, batch efectivo de 8, optimizador AdamW con weight decay 0,01, learning rate de 1,5e-5 a 1e-6 con decaimiento coseno y 30 pasos de warmup, y clipping de gradiente de 1,0.

La innovacion principal esta en la funcion de perdida combinada: 55% de entropia cruzada ponderada por prueba (peso 2,5x sobre tokens de derivacion, con decaimiento lineal hasta 1,5x) y 45% de divergencia KL de destilacion a temperatura T=2,0, escalada por T al cuadrado. El formato de entrenamiento fuerza una estructura de tres bloques (Problem, Proof, Final Answer), de modo que el modelo aprende a producir derivaciones explicitas antes de comprometer una respuesta. La model card menciona ademas un marco teorico propio, Discrepancy Calculus (DISC), con una identidad fundamental de malla que descompone la distribucion del profesor en componentes suaves, de salto y de Cantor; la descripcion queda truncada y no se aportan resultados empiricos que respalden ese marco.

## Capacidades

- Generacion de texto con razonamiento paso a paso en formato Problem/Proof/Final Answer.
- Razonamiento STEM: calculo avanzado, algebra lineal, ecuaciones diferenciales, mecanica clasica y teorica, electromagnetismo, fisica moderna e ingenieria.
- Razonamiento matematico con derivaciones estructuradas (no solo respuesta final).
- Capacidad limitada en biologia molecular y fisiologia, dominios con muy pocas muestras (71 y 114 respectivamente).
- Inferencia en dispositivos edge, moviles y embebidos por su tamano reducido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso extenso: no disponible; la ventana de 1024 tokens y el limite practico de unos 8 pasos de razonamiento lo desaconsejan.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de razonamiento estructurado heredado del profesor Thinking, sin vision ni audio.

## Casos de uso

- Tutoria educativa en STEM: el modelo puede generar derivaciones paso a paso de problemas de calculo, algebra lineal o mecanica, adecuado para entornos de aprendizaje donde se necesita mostrar el procedimiento y no solo la respuesta, y donde el coste de inferencia debe ser minimo.
- Inferencia en dispositivos edge y moviles: con pesos por debajo de 500 MB en cuantizacion, cabe en telefonos, Raspberry Pi o microcontroladores de gama alta, permitiendo asistencia matematica offline sin conexion.
- Componente rapido en pipelines multi-modelo: puede actuar como primer razonador o generador de borradores de derivacion que un modelo mayor revisa despues, aprovechando su baja latencia para filtrar o preprocesar problemas.
- Generacion de borradores de prueba en entornos academicos: util para que estudiantes o investigadores obtengan un esqueleto de derivacion que luego verifican manualmente, dado que el modelo produce estructura Proof/Final Answer de forma consistente.
- IoT y sistemas embebidos con requisitos de privacidad: al ejecutarse localmente sin llamadas a API, permite procesar problemas tecnicos en entornos con datos sensibles o sin conectividad.
- Preprocesamiento de problemas tecnicos en documentacion: puede transformar enunciados en derivaciones estructuradas para alimentar bases de conocimiento o sistemas de retrieval en dominios de ingenieria y fisica.
- Filtrado y clasificacion de problemas STEM: por su entrenamiento en formato fijo, puede usarse para normalizar y estructurar enunciados antes de pasarlos a un modelo mayor en un pipeline de dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, GSM8K, HumanEval ni evaluaciones comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5 GB para pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 0,8 GB; en 4 bits, por debajo de 0,5 GB segun la propia model card.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, e incluso GPUs integradas o Apple Silicon con memoria unificada.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, y tambien en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (referencia oficial), llama.cpp, Ollama, vLLM y TGI son viables por el formato safetensors y la compatibilidad con text-generation-inference declarada en los tags. Las herramientas que requieren conversion a GGUF necesitarian generar el archivo previamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, se espera latencia de decenas de milisegundos por token en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B | 0,6B | 1024 (entrenamiento) | Apache 2.0 | Destilado de Qwen3-30B-A3B-Thinking, especializado en STEM |
| Qwen/Qwen3-0.6B (base) | 0,6B | 32.768 (nativo Qwen3) | Apache 2.0 | Modelo generalista, sin especializacion STEM ni destilacion |
| Qwen3-1.7B | 1,7B | 32.768 (nativo Qwen3) | Apache 2.0 | Mayor capacidad general, mas VRAM, sin foco STEM especifico |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Alternativa pequena generalista, sin destilacion STEM |

La comparativa es aproximada: no hay datos de benchmarks publicados para este modelo que permitan contrastar rendimiento real frente a las alternativas. La principal desventaja frente a los modelos base de Qwen3 es la ventana de contexto, reducida a 1024 tokens durante el entrenamiento, mientras que el Qwen3-0.6B original soporta contextos mucho mayores.

## Limitaciones y advertencias

- Capacidad limitada por el tamano: 0,6B es una restriccion dura; el modelo falla en pruebas de mas de aproximadamente 8 pasos de razonamiento, problemas con multiples variables o dominios poco representados.
- Riesgo de alucinacion en pasos intermedios: puede generar derivaciones plausibles pero incorrectas; la model card recomienda verificacion manual siempre.
- Ventana de contexto de solo 1024 tokens en entrenamiento, insuficiente para razonamiento de contexto largo, documentos extensos o conversaciones multi-turno prolongadas.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Dominios desbalanceados: biologia molecular (71 muestras) y fisiologia (114) estan muy poco representados frente a fisica (2.254), lo que degrada el rendimiento en esas areas.
- No apto para verificacion formal de pruebas, analisis de seguridad critica, consejo medico o legal.
- Sin datos de benchmarks publicados: no es posible evaluar su rendimiento real frente a alternativas sin pruebas propias.
- La seccion sobre Discrepancy Calculus esta truncada en la model card y no aporta evidencia empirica; tratarla como material teorico no verificado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones independientes hace recomendable validar el modelo en el dominio concreto antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autor del dataset: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
