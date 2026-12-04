# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de lenguaje causal de 0,6 mil millones de parametros publicado por el usuario reaperdoesntknow bajo la division de investigacion de Convergent Intelligence LLC. Se trata de un destilado por conocimiento (knowledge distillation) del modelo profesor Qwen3-30B-A3B-Thinking-2507 sobre el alumno Qwen/Qwen3-0.6B, entrenado con 6.122 muestras de chain-of-thought de dominios STEM. La propuesta central es comprimir 50 veces el tamano del profesor manteniendo la estructura de razonamiento deliberativo, no solo las respuestas finales.

El modelo emplea una funcion de perdida combinada: entropia cruzada ponderada por region de prueba (55%) y divergencia KL frente al profesor a temperatura 2.0 (45%). La innovacion declarada es el "proof weighting", que amplifica la perdida (2.5x con decaimiento a 1.5x) en los tokens de derivacion, penalizando mas los errores de razonamiento que los de formato. El resultado es un modelo pequeno orientado a inferencia en el borde, tutoria educativa y borradores de demostraciones matematicas.

La relevancia actual radica en su tamano reducido (751,6 millones de parametros reales en safetensors, repositorio de 1,5 GB) y su licencia Apache 2.0, que permite uso comercial. No obstante, la ventana de contexto de entrenamiento es de solo 1.024 tokens y el modelo esta pensado exclusivamente para ingles, lo que limita su aplicabilidad en produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B nominales) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona versiones cuantizadas por debajo de 500 MB |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3, un transformer causal con positional encoding rotatorio (RoPE) y grouped-query attention (GQA), en configuracion densa de 0,6B parametros. El entrenamiento se realizo en una sola epoca sobre 5.815 muestras (95% de las 6.122 totales), reservando 307 para evaluacion. Se uso AdamW con weight decay 0,01, learning rate de 1,5e-5 a 1e-6 con schedule coseno y 30 pasos de warmup, batch efectivo de 8, gradient clipping de 1,0 y precision bf16.

La perdida combina dos terminos: entropia cruzada ponderada por proof weighting (55%) y divergencia KL frente al profesor Qwen3-30B-A3B-Thinking-2507 a temperatura 2,0 escalada por T² (45%). El dataset procede de 12 dominios STEM del usuario 0xZee, con predominio de fisica (2.254 muestras), algebra lineal (667), ecuaciones diferenciales (636) y electromagnetismo (580). El formato de entrenamiento fuerza una estructura fija con secciones "Problem:", "Proof:" y "Final Answer:", lo que condiciona fuertemente el estilo de generacion. La model card menciona ademas un marco teorico denominado Discrepancy Calculus (DISC) como fundamento de la cadena de destilacion, aunque el texto esta truncado y no se detalla su implementacion practica.

## Capacidades

- Generacion de texto en ingles con foco en razonamiento STEM estructurado.
- Razonamiento matematico y fisico con derivaciones paso a paso en formato "Proof:" / "Final Answer:".
- Resolucion de problemas de algebra lineal, calculo, ecuaciones diferenciales, mecanica clasica y electromagnetismo.
- Razonamiento tipo chain-of-thought heredado del profesor Thinking, con trazas de deliberacion mas ricas que las de un profesor Instruct.
- Soporte limitado de dominios de biologia (fisiologia y biologia molecular), con solo 114 y 71 muestras respectivamente.
- Capacidad conversacional basica (tag "conversational"), aunque no se documentan plantillas de chat especificas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni modo thinking explicito con etiquetas think.
- No dispone de vision ni audio.

## Casos de uso

- Tutoria educativa en STEM: el modelo puede generar derivaciones paso a paso de problemas de calculo o fisica en ingles, adecuado para entornos de aprendizaje donde se requiere explicar el procedimiento y no solo la respuesta.
- Inferencia en dispositivos de borde: con menos de 500 MB en cuantizacion, encaja en moviles, Raspberry Pi o hardware embebido para asistentes matematicos offline.
- Borrador de demostraciones en pipelines de investigacion: util como primer paso rapido que genera una derivacion que un modelo mayor o un humano revisa despues.
- Componente "reasoner" en pipelines multi-modelo: sirve como etapa rapida de razonamiento previo a un modelo mayor que valida o refina la respuesta.
- Generacion de problemas resueltos para datasets sinteticos: puede producir pares problema-derivacion en dominios bien representados (fisica, algebra lineal) para aumentar corpus de entrenamiento.
- Asistente de estudio en IoT o entornos con recursos limitados: integrable en aplicaciones de repaso de mecanica clasica o electromagnetismo con latencia baja.
- Filtrado o clasificacion de problemas STEM: aunque no es su funcion principal, su formato fijo permite extraer respuestas finales de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, GSM8K, HumanEval ni evaluaciones cuantitativas del modelo alumno frente al profesor o a alternativas.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 4 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 800 MB; en 4 bits, por debajo de 500 MB segun el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; tambien funciona en CPU.
- Cabe en GPU consumer y en hardware de borde: si, es uno de sus objetivos declarados.
- Opciones de despliegue: transformers (documentado), text-generation-inference (tag), llama.cpp y Ollama si se generan pesos GGUF (no se proporcionan en el repositorio), vLLM para servir en GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano sugiere decodificacion muy rapida incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B | 0,6B | 1.024 | en | Apache 2.0 | Destilado STEM con proof weighting |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | multilingue segun Qwen3 | Apache 2.0 | Modelo base sin destilar; capacidades generalistas |
| Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales, 3B activos | contexto largo (no detallado aqui) | multilingue | Apache 2.0 | Profesor MoE de razonamiento; 50x mayor |
| Destilados pequenos tipo DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | multilingue | licencia del modelo base | Alternativa de razonamiento destilado de mayor tamano |

La comparativa cuantitativa de rendimiento no esta disponible porque el autor no publica benchmarks. Frente al modelo base Qwen3-0.6B, este destilado sacrifica generalidad y multilingueismo a cambio de especializacion en derivaciones STEM en ingles con formato fijo.

## Limitaciones y advertencias

- Capacidad limitada por el tamano: el autor reconoce que el modelo falla en demostraciones de mas de aproximadamente 8 pasos de razonamiento y en problemas multivariable complejos.
- Riesgo alto de pasos intermedios plausibles pero incorrectos; el autor recomienda verificar siempre.
- Contexto de solo 1.024 tokens, insuficiente para razonamiento de contexto largo o documentos extensos.
- Solo ingles; no soporta castellano ni otros idiomas de forma fiable.
- Dominios infrarrepresentados (biologia molecular con 71 muestras, fisiologia con 114) con rendimiento previsiblemente pobre.
- No apto para verificacion formal de demostraciones, analisis de seguridad critica, consejo medico ni asesoramiento legal, segun el propio autor.
- Formato de prompt rigido: el rendimiento depende de respetar la estructura "Problem:" / "Proof:" / "Final Answer:".
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud del contenido recae en el integrador.
- La model card contiene referencias a un marco teorico (Discrepancy Calculus) truncado y sin validacion externa; tratar como material promocional del autor.
- El identificador del modelo en la model card (`Qwen3-0.6B-STEM-Proof-Distilled-Thinking`) difiere del ID del repositorio de Hugging Face, lo que puede causar errores al cargar el modelo con `from_pretrained`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autor de los datasets: https://huggingface.co/0xZee
- Sitio de Convergent Intelligence LLC: https://convergentintel.com
