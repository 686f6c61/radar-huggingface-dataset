# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un ajuste fino del modelo base Qwen3-1.7B de Alibaba, desarrollado por reaperdoesntknow (Convergent Intelligence LLC, division de investigacion). El modelo se construye en dos etapas: primero una destilacion de conocimiento desde el profesor Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de chain-of-thought de ambito STEM, y despues un SFT sobre aproximadamente 54.607 pares instruccion-respuesta de inferencia logica formal.

La hipotesis de partida es que un modelo pequeno entrenado con un profesor especializado en codigo adquiere de forma latente patrones de descomposicion secuencial y seguimiento de estado que despues pueden activarse explicitamente mediante SFT sobre logica proposicional. El resultado es un modelo de 2.031.739.904 parametros (1,7B anunciados) orientado a razonamiento STEM, matematicas, fisica, ingenieria, codigo y logica, con licencia Apache 2.0 y pesos en safetensors.

Su relevancia practica radica en el formato: al ser un modelo de ~2B con licencia permisiva y pesos compatibles con transformers y text-generation-inference, puede desplegarse en hardware de consumo o en el borde, y funciona como alternativa ligera para tareas de derivacion y razonamiento estructurado donde no es viable servir un modelo de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM (transformer decoder-only con RoPE y GQA) |
| Parametros totales | 2.031.739.904 (~2B; 1,7B anunciados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer causal decoder-only con positional encoding rotatorio (RoPE) y Grouped Query Attention (GQA). Sobre esa base se aplico un pipeline de dos etapas documentado en la model card.

La etapa 1 es una destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct, variante MoE especializada en codigo del arquitectura de 30B. Se usaron 6.122 muestras CoT STEM de 12 dominios publicadas por 0xZee (fisica 2.254, algebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matematicas 576, ingenieria 574, mecanica clasica 343, mecanica teorica 307, calculo avanzado 268, fisica moderna 177, fisiologia 114 y biologia molecular 71). La funcion de perdida combina Proof-Weighted Cross-Entropy (55% del peso, con ponderacion 2,5x a 1,5x sobre tokens de derivacion) y divergencia KL de destilacion (45%, temperatura T=2.0 escalada por T²). Hiperparametros: 1 epoca, 5.815 muestras de entrenamiento, batch efectivo 8, learning rate de 1,5e-5 a 1e-6 con decaimiento coseno y precision bf16.

La etapa 2 es un SFT sobre KonstantinDob/logic_inference_dataset, reproducido del paper LogicInference de Santiago Ontañón (Google Research), usando solo el split IID con formato LOGICINFERENCEe: 5.491 problemas unicos extendidos a unos 54.607 pares instruccion-respuesta con logica proposicional, entailment logico e inferencia formal. Hiperparametros: 1 epoca, batch efectivo 8, learning rate 5e-6 (inferior al de la etapa 1 para preservar el backbone), gradient checkpointing activado y precision bf16. El formato de entrenamiento de la etapa 1 usa las secciones "Problem", "Proof" y "Final Answer"; el de la etapa 2 usa "### Instruction" y "### Response".

## Capacidades

- Generacion de texto y razonamiento paso a paso en formato chain-of-thought con derivacion explicita y respuesta final separada.
- Razonamiento matematico y STEM: algebra lineal, calculo avanzado, ecuaciones diferenciales, fisica clasica y moderna, mecanica teorica, electromagnetismo e ingenieria.
- Biologia y fisiologia a nivel de problemas de razonamiento cuantitativo (moleculas, procesos fisiologicos).
- Logica proposicional formal: entailment logico, reglas de inferencia explicitas, premisas-conclusion y seguimiento de estado en inferencias encadenadas.
- Capacidad de codigo derivada del profesor Coder, orientada a descomposicion secuencial y razonamiento composicional mas que a generacion de codigo de produccion.
- Conversacion multiturno basica (etiqueta "conversational" en el Hub).
- Despliegue en el borde y en entornos con recursos limitados (etiqueta "edge"), con compatibilidad con text-generation-inference y endpoints.

## Casos de uso

- Correccion de derivaciones matematicas en plataformas educativas: el modelo produce una derivacion paso a paso con seccion "Proof" y "Final Answer", lo que permite comparar con la solucion del estudiante y localizar el error en la cadena. Su tamano de 2B permite ejecutarlo por estudiante en servidores economicos.
- Generacion de explicaciones para problemas de fisica e ingenieria en asistentes eduativos: los 12 dominios STEM del entrenamiento (la fisica concentra 2.254 muestras, el mayor bloque) cubren calculo, mecanica, electromagnetismo y dinamica de forma directa.
- Resolucion de problemas de logica proposicional en herramientas de verificacion: el SFT sobre 54.607 pares del dataset LogicInference lo orienta a formalizar premisas, aplicar reglas y concluir; util en generacion de ejercicios y revision de argumentos.
- Motor de razonamiento en agentes ligeros con descomposicion de tareas: la destilacion desde un profesor Coder transfiere patrones de descomposicion y seguimiento de estado que sirven como paso previo a la ejecucion de acciones.
- Asistente de soporte tecnico con analisis causa-raiz: para preguntas de tipo "por que falla este calculo o sistema", el modelo produce una cadena de inferencia estructurada y explicita.
- Prototipado rapido de pipelines de evaluacion de razonamiento: por su licencia Apache 2.0, los pesos se pueden ajustar de nuevo sin restricciones, lo que permite construir baselines de investigacion con un coste de inferencia minimo.
- Clasificacion o extraccion con justificacion: para tareas que exigen separar conclusion y justificacion, el formato de respuesta entrenado hace que la salida sea facilmente parseable.
- Pruebas de destilacion para investigacion: el pipeline reproducible (perdida ponderada mas KL a T=2.0) sirve como referencia de experimentos para comparar profesores Coder frente a profesores Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16 o fp16: aproximadamente 4,1 GB solo para pesos (el repositorio ocupa 4,1 GB en el Hub); con cache KV y overhead de ejecucion se situa en torno a 5-6 GB para contextos cortos (el contexto de entrenamiento es de 1024 tokens).
- En cuantizacion de 8 bits, el peso baja a unos 2 GB; en 4 bits, a unos 1,1-1,2 GB, aunque el autor no publica ficheros cuantizados y habria que generarlos.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4080 y RTX 4090 con holgura en bf16. En tarjetas de 8 GB (RTX 3070, RTX 4060) es viable en bf16 con contexto corto o en 8 bits.
- GPU de centro de datos: A100 40/80 GB, H100 y L40S quedan muy sobredimensionadas para 2B; son utiles solo en despliegues con alto batching.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (etiqueta "text-generation-inference" en el Hub) y endpoints compatibles. No se documentan instrucciones para llama.cpp u Ollama porque no hay GGUF publicado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | ~2,03B | 1024 (entrenamiento) | Apache 2.0 | safetensors | Destilado desde Qwen3-Coder-30B-A3B-Instruct y SFT sobre logica; solo ingles |
| Qwen/Qwen3-1.7B (base) | ~2B (1,7B anunciados) | no disponible en la informacion | Apache 2.0 | safetensors | Modelo generalista del que deriva; incluye etiquetas think |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | MoE de 30B, 3B activos | no disponible en la informacion | Apache 2.0 | safetensors | Profesor de la etapa 1; mucho mayor y mas caro de servir |
| KonstantinDob/logic_inference_dataset (datos) | No es un modelo | No aplica | No disponible | No aplica | Referencia de dominio para la etapa 2, no comparable en parametros |

## Limitaciones y advertencias

- Ventana de contexto de 1024 tokens en entrenamiento: insuficiente para conversaciones largas, documentos extensos o cadenas de razonamiento muy profundas. Aunque la arquitectura base pueda soportar mas, el modelo no fue ajustado para ello.
- Solo ingles: la model card declara unicamente "en". El castellano no esta soportado de forma verificada y cualquier uso en espanol debe evaluarse antes de produccion.
- Riesgo de alucinacion: como modelo de ~2B entrenado con SFT sobre cadenas de razonamiento, puede producir derivaciones formalmente plausibles con pasos incorrectos. En logica proposicional conviene validar la conclusion con un verificador automatico.
- La destilacion se hizo a partir de un profesor especializado en codigo; el rendimiento en generacion de codigo de produccion no esta documentado y no debe asumirse.
- No hay benchmarks publicados que permitan cuantificar el estado del modelo frente a Qwen3-1.7B base en MMLU, GSM8K o HumanEval; cualquier afirmacion comparativa carece de respaldo.
- La model card parece truncada en la seccion de uso (el ejemplo de codigo queda cortado), por lo que no se dispone de parametros recomendados de generacion (temperatura, top-p, max_new_tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; conviene revisar las licencias de los datasets de 0xZee y KonstantinDob para usos derivados, ya que la informacion proporcionada no detalla sus condiciones.
- Al ser un modelo pequeno, puede memorizar parcialmente los datasets de entrenamiento; existe riesgo de sobreajuste al dominio STEM y a la logica formal, con degradacion fuera de esas tareas.
- El formato de respuesta depende de plantillas ("### Instruction"/"### Response" o "Problem"/"Proof"/"Final Answer"); fuera de esas plantillas la calidad puede caer de forma notable.

## Enlaces

- https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- https://huggingface.co/Qwen/Qwen3-1.7B
- https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- https://openreview.net/pdf?id=HAGeIS_Lcg9
- https://huggingface.co/0xZee
- https://convergentintel.com
