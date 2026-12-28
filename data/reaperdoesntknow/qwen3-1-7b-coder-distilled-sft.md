# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen
Qwen3-1.7B-Coder-Distilled-SFT es un modelo de lenguaje causal de unos 2.031 millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) a partir de Qwen/Qwen3-1.7B. El modelo se construye en dos etapas: primero una destilacion de conocimiento (knowledge distillation) desde un profesor MoE de 30B con 3B activos, Qwen3-Coder-30B-A3B-Instruct, que proporciona una "columna vertebral" de razonamiento estructurado; despues un ajuste supervisado (SFT) sobre aproximadamente 54.600 pares de instruccion-respuesta de inferencia logica formal.

La hipotesis del autor es que la destilacion desde un profesor especializado en codigo transfiere patrones de descomposicion secuencial, seguimiento de estado y razonamiento composicional, que el SFT posterior sobre logica proposicional hace explicitos. El resultado es un modelo pequeno orientado a derivaciones STEM (matematicas, fisica, ingenieria, biologia) y a inferencia logica formal, con licencia Apache 2.0 y pesos en safetensors, pensado para despliegue en el borde (edge) o en hardware modesto.

Su relevancia actual radica en que ejemplifica una via de bajo coste para obtener capacidades de razonamiento en modelos de ~2B: destilar el "como razona" del profesor y no solo el "que sabe", y luego anclar esa estructura con un corpus formal de logica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (RoPE, GQA) |
| Parametros totales | 2.031.739.904 (~2B; "1.7B" en el nombre del modelo base) |
| Parametros activos | no disponible (el modelo es denso; no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en bf16; al ser arquitectura Qwen3 es compatible con cuantizacion estandar, pero no hay validacion publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 4,1 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso derivado de Qwen3-1.7B, con normalizacion RMSNorm, RoPE y atencion por consultas agrupadas (GQA), tal como indica la model card. El entrenamiento se estructura en dos fases secuenciales.

**Etapa 1: destilacion de conocimiento desde un profesor Coder.** El profesor es Qwen3-Coder-30B-A3B-Instruct, variante especializada en codigo de la arquitectura MoE de 30B con 3B activos. Los datos son 6.122 muestras STEM con cadena de pensamiento (chain-of-thought) de 12 dominios (0xZee): fisica (2.254), algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matematicas (576), ingenieria (574), mecanica clasica (343), mecanica teorica (307), calculo avanzado (268), fisica moderna (177), fisiologia (114) y biologia molecular (71). Se usaron 5.815 muestras efectivas, 1 epoca, batch efectivo de 8, tasa de aprendizaje 1,5e-5 a 1e-6 con decaimiento coseno, temperatura 2,0 y precision bf16. La funcion de perdida combina un 55% de cross-entropy ponderada por prueba (peso 2,5x a 1,5x sobre tokens de derivacion) y un 45% de divergencia KL de destilacion escalada por T². El formato de entrenamiento son tres bloques: problema, prueba y respuesta final.

**Etapa 2: SFT de inferencia logica.** Se parte del modelo destilado y se ajusta sobre KonstantinDob/logic_inference_dataset, con ~54.607 pares derivados de 5.491 problemas unicos de inferencia; el dataset esta reproducido del articulo LogicInference (Santiago Ontañon, Google Research) y cubre logica proposicional, implicacion logica y reglas de inferencia formales, con la variante LOGICINFERENCEe (inferencia primero, respuesta al final) y split IID. Se entrena 1 epoca, batch efectivo de 8, tasa 5e-6 (inferior a la de la etapa 1 para preservar la columna vertebral), gradient checkpointing activado y bf16. El formato son bloques "Instruction" y "Response".

## Capacidades
- Generacion de texto con razonamiento paso a paso en formato de cadena de pensamiento (chain-of-thought).
- Matemáticas, calculo avanzado, algebra lineal, ecuaciones diferenciales y mecanica clasica/teorica.
- Fisica: electromagnetismo, fisica moderna y mecanica teorica.
- Ingenieria, fisiologia y biologia molecular a nivel introductorio (segun los dominios del corpus de destilacion).
- Inferencia logica formal: logica proposicional, implicacion logica y aplicacion de reglas de inferencia con respuesta final al cierre.
- Capacidades de codigo heredadas del profesor Coder, no documentadas como objetivo especifico en la model card.
- Conversacion multi-turno de base (etiqueta "conversational" en el Hub), aunque el entrenamiento es mayoritariamente de un solo turno.
- Soporte de tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de agentes y razonamiento multi-paso autonomo: no disponible como capacidad verificada; el modelo produce cadenas de razonamiento internas, no bucles de herramientas.
- Multilingue: solo ingles; el modelo base Qwen3 soporta mas idiomas, pero no hay evidencia de preservacion tras el SFT.
- Modo thinking con etiquetas think: no documentado de forma especifica en la model card proporcionada; el modelo emite cadenas de pensamiento en texto plano.

## Casos de uso
- Tutoria academica de derivaciones paso a paso: el modelo esta entrenado especificamente para recibir un problema y producir una derivacion rigurosa con respuesta final, lo que permite usarlo como asistente de resolucion en asignaturas de fisica, calculo o algebra en ingles.
- Generacion y verificacion de pruebas formales sencillas: el SFT sobre logica proposicional con reglas de inferencia explicitas lo hace adecuado para ejercicios de logica, deteccion de falacias proposicionales o conversion de premisas a conclusiones, dentro de ventanas cortas (1024 tokens).
- Sistemas de refuerzo educativo en el borde (edge): con ~2B de parametros y licencia Apache 2.0, puede ejecutarse localmente en portatiles o dispositivos con GPU de consumo para generar explicaciones off-line sin enviar datos a la nube.
- Preprocesado de ejercicios STEM en pipelines de datos: el modelo puede anotar problemas de fisica o matematicas con derivaciones etiquetadas, aprovechando su formato de salida consistente (problema / prueba / respuesta final) para construir datasets de entrenamiento adicionales.
- Prototipado rapido de asistentes de estudio: al caber en una GPU de consumo con cuantizacion adecuada, sirve para iterar en prompts y formatos de explicacion antes de escalar a modelos mayores.
- Investigacion sobre destilacion de razonamiento: el par modelo-profesor (Qwen3-Coder-30B-A3B como docente, este 1.7B-SFT como estudiante) permite reproducir y comparar experimentos de transferencia de estructura de razonamiento sin gran presupuesto de computo.
- Base para fine-tuning posterior en dominios concretos en ingles, cuando el contexto requerido no supere 1024 tokens y se necesite un punto de partida con razonamiento ya alineado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el pipeline de entrenamiento y la hipotesis, pero no incluye tablas de MMLU, HumanEval, GSM8K, GPQA ni evaluaciones propias de la inferencia logica.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos completos en bf16 suman ~4,06 GB (2,03B parametros), por lo que se necesita alrededor de 5-6 GB de VRAM en bf16 incluyendo cache KV y overhead; en cuantizacion de 4 bits la huella rondaria 1,5-2 GB, aunque no hay cuantizaciones oficiales publicadas para este repositorio.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o similares para despliegue en servidor; en GPU de consumo una RTX 4080 o 4090 en bf16 es suficiente y deja margen, y una RTX 3060/4060 (8-12 GB) puede albergar los pesos en bf16 con overhead ajustado.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en bf16 con cuantizacion ligera; con cuantizacion a 4 bits cabria en tarjetas de 4-6 GB.
- Opciones de despliegue: transformers (libreria declarada); Compatible con text-generation-inference y endpoints compatibles (etiquetas en el Hub); vLLM y llama.cpp son compatibles con arquitecturas Qwen3, pero no hay conversiones GGUF publicadas en el repo.
- Latencia y throughput: no disponibles. El contexto de entrenamiento es de 1024 tokens, lo que limita el rendimiento efectivo en prompts largos aunque la arquitectura base admita mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT (este) | 2,03B (denso) | 1024 enrollamiento | Razonamiento STEM + logica proposicional | Apache 2.0 | Hugging Face, 2.837 descargas, 1 like |
| Qwen/Qwen3-1.7B (base) | ~2B (denso) | mayor que 1024 (contexto nativo de Qwen3, no detallado aqui) | Modelo generalista con modos thinking/no-thinking | Apache 2.0 (el base) | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B totales, 3B activos | no disponible | Codigo y agentes | Apache 2.0 (el base) | Hugging Face |
| 0xZee/... datasets y modelos derivados | N/A | N/A | Datos STEM CoT | no especificada | Hugging Face |

Frente al Qwen3-1.7B base, este modelo gana estructura explicita de derivacion e inferencia logica pero reduce la longitud de contexto util a 1024 tokens en el formato de entrenamiento. Frente al profesor Coder de 30B, usa ~15x menos parametros pero no se han publicado comparaciones cuantitativas de calidad. No hay benchmark publico que lo situe frente a otros modelos 2B como Gemma 3 1B/4B, Llama 3.2 1B o Phi-3 mini en la informacion disponible.

## Limitaciones y advertencias
- Riesgo de alucinacion alto en preguntas abiertas o fuera del dominio STEM/logica; el formato de derivacion puede producir razonamientos plausibles pero incorrectos.
- Contexto efectivo de 1024 tokens en entrenamiento: prompts o conversaciones multi-turno largos pueden degradar la calidad; no use este modelo para tareas que requieran documentos extensos.
- Solo inglés declarado como idioma; el rendimiento en castellano o en otros idiomas del base Qwen3 no esta validado tras el SFT.
- El modelo esta altamente especializado tras el SFT; en tareas generales (redaccion, codigo de produccion, agentes) puede ser inferior a modelos 2B generalistas.
- Sesgos: el corpus proviene de conjuntos sinteticos de CoT (0xZee) y de un dataset reproducido de un paper de logica; pueden heredarse sesgos de esas fuentes, aunque no se documentan analisis especificos.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, conviene revisar las licencias de los datasets de entrenamiento enlazados (en la informacion proporcionada no se detallan).
- Es un checkpoint con 1 like y 2.837 descargas en el Hub, actualizado por ultima vez el 27 de diciembre de 2026: no hay evidencia extensa de validacion independiente.
- El tamano del repo es de 4,1 GB frente a los ~4,06 GB esperados para bf16; puede contener optimizador o estado de checkpoint adicional que conviene revisar antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Articulo LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- Perfil del autor de datos 0xZee: https://huggingface.co/0xZee
- Organizacion: https://convergentintel.com
