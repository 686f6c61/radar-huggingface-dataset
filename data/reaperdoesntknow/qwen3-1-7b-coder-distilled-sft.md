# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un ajuste fino del modelo base Qwen/Qwen3-1.7B desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un modelo causal de generacion de texto de aproximadamente 2.031.739.904 parametros (1.7B nominales) orientado a razonamiento STEM, matemáticas, fisica, ingenieria y logica formal, con soporte adicional de codigo heredado del modelo base.

El entrenamiento se estructuro en dos fases: primero una destilacion de conocimiento (knowledge distillation) desde el profesor Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de chain-of-thought STEM repartidas en 12 dominios, y despues un SFT sobre 54.607 pares instruction-response de inferencia logica procedentes del dataset KonstantinDob/logic_inference_dataset. La hipotesis del autor es que las pautas de descomposicion secuencial absorbidas del profesor Coder constituyen una base latente que el SFT logico activa de forma explicita.

Su relevancia actual radica en que ofrece un modelo compacto (apto para edge y GPUs de consumo) con licencia Apache 2.0 y pesos en safetensors, disenado para tareas de derivacion paso a paso y logica proposicional, donde los modelos de 2B suelen fallar por falta de estructura de razonamiento. Cuenta con 2.615 descargas en el Hub y fue actualizado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 2.031.739.904 (~2B; 1.7B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento; contexto nativo del base Qwen3-1.7B no especificado en la model card |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors de Qwen3 es compatible con las cuantizaciones estandar del ecosistema (GGUF, AWQ, GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4.1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3 con RoPE y attention de query agrupada (GQA). Se construyo sobre Qwen/Qwen3-1.7B en dos etapas.

La etapa 1 (destilacion del profesor Coder) utilizo Qwen3-Coder-30B-A3B-Instruct como profesor, con temperatura T=2.0 y perdida combinada: 55% de cross-entropy ponderada por prueba (peso 2.5 -> 1.5 sobre tokens de derivacion) y 45% de KL divergence escalada por T². El conjunto de datos consta de 6.122 muestras de CoT STEM de 0xZee en 12 dominios (Fisica 2.254, Algebra Lineal 667, Ecuaciones Diferenciales 636, Electromagnetismo 580, Matematicas 576, Ingenieria 574, Mecanica Clasica 343, Mecanica Teorica 307, Calculo Avanzado 268, Fisica Moderna 177, Fisiologia 114, Biologia Molecular 71). Hiperparametros: 1 epoca, 5.815 muestras de entrenamiento, batch efectivo 8, learning rate 1.5e-5 -> 1e-6 con decaimiento coseno, bf16.

La etapa 2 (SFT de inferencia logica) reentreno el modelo destilado sobre KonstantinDob/logic_inference_dataset, reproduccion del dataset del paper LogicInference (Santiago Ontanon, Google Research, split IID, formato LOGICINFERENCEe): 5.491 problemas unicos de inferencia expandidos a unos 54.607 pares instruction-response sobre logica proposicional, entailment logico e inferencia formal. Hiperparametros: 1 epoca, batch efectivo 8, learning rate 5e-6 (inferior al de la etapa 1 para preservar el backbone), gradient checkpointing activado, bf16. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante chain-of-thought, con formato de derivacion ("Problem / Proof / Final Answer") y etiquetas think heredadas de Qwen3.
- Razonamiento matematico y cientifico en dominios STEM: fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, calculo avanzado, fisica moderna, mecanica clasica y teorica, ingenieria.
- Inferencia logica formal: logica proposicional, entailment y reglas de inferencia con premisas explicitas.
- Generacion de codigo (heredada del profesor Coder durante la destilacion; no se indica evaluacion especifica).
- Conversacion multturno en ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-step con herramientas en la informacion proporcionada.
- Capacidad destacada: mantener estructura de solucion secuencial y mostrar el desarrollo intermedio antes de la respuesta final.

## Casos de uso

- Tutorizacion automatica de matematicas y fisica: el modelo muestra derivaciones explicitas ("Proof" y "Final Answer") gracias al entrenamiento con 6.122 muestras de CoT STEM, adecuado para explicar pasos a estudiantes en un entorno educativo en ingles.
- Generacion de ejercicios y soluciones con cadena de razonamiento en algebra lineal o ecuaciones diferenciales, aprovechando el formato estructurado de la etapa 1.
- Verificacion de inferencias logicas en sistemas expertos y puzzles formales: el SFT con ~54.607 pares de logica proposicional le permite evaluar silogismos, entailment y conclusiones a partir de premisas.
- Aplicaciones edge o on-device en ingles: con ~2B parametros y pesos safetensors, puede ejecutarse con cuantizacion en GPU de consumo o CPU para asistentes locales de resolucion de problemas STEM.
- Prototipado de pipelines de razonamiento compactos dentro del ecosistema transformers/TGI: el modelo dispone de tags text-generation-inference y endpoints_compatible, lo que facilita su despliegue como endpoint serve de pruebas.
- Generacion asistida de codigo de apoyo en problemas de ingenieria, aprovechando la destilacion desde un profesor especializado en codigo (Qwen3-Coder-30B-A3B-Instruct), sin evidencia de benchmark propio.
- Investigacion sobre destilacion y activacion de capacidades latentes: el caso de estudio (Coder teacher + SFT logico) sirve para reproducir experimentos de destilacion con KL ponderada por proof tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: alrededor de 4 GB en bf16/fp16 (2.03B parametros a 2 bytes/parametro mas overhead) y aproximadamente 1,2-1,5 GB con cuantizacion de 4 bits; el repo ocupa 4.1 GB por incluir pesos en safetensors.
- GPU recomendadas: apto para GPUs de consumo como RTX 4090, RTX 4080 y RTX 3090 con amplio margen; tambien A100, H100 y L40S para despliegues profesionales; cabe en GPUs de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) en bf16.
- Cabe en GPU de consumo: si, incluso en GPUs de 8 GB en fp16 y en GPUs de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tags del Hub), endpoints compatibles; por tratarse de pesos safetensors de Qwen3, deberia poder convertirse a GGUF para llama.cpp/Ollama, aunque la model card no lo documenta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | 2.03B (1.7B nominales) | 1024 en entrenamiento | Sin benchmarks publicados | Apache 2.0 | Hugging Face, safetensors |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en esta ficha | Sin datos en la informacion disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B MoE (A3B) | no disponible en esta ficha | Sin datos en la informacion disponible | Apache 2.0 (segun Hugging Face) | Hugging Face |
| No disponible | - | - | - | - | - |

Los dos modelos comparables relevantes son el base (Qwen3-1.7B) y el profesor (Qwen3-Coder-30B-A3B-Instruct). La diferencia clave es que el ajuste fino anade SFT de logica y destilacion STEM, pero no se han medido ganancias frente al base. No hay datos de otros ajustes finos de 2B de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo ingles ("en"); no hay soporte documentado de castellano ni de otros idiomas.
- Contexto corto de entrenamiento (1024 tokens): las derivaciones largas pueden truncarse o degradarse; el contexto nativo del base no se documenta en la ficha.
- Riesgo de alucinacion: como cualquier modelo de 2B ajustado, puede inventar pasos de derivacion o conclusiones logicas plausibles pero incorrectas, sin garantia formal de validez.
- Sesgos y calidad del dataset: los datos de 0xZee y el dataset de inferencia logica (reproduccion del paper LogicInference, split IID) determinan el dominio; puede tener dificultades en problemas fuera de esos dominios o de logica no proposicional.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar la procedencia de los datasets de 0xZee y de KonstantinDob/logic_inference_dataset antes de produccion.
- No se han publicado benchmarks ni evaluaciones independientes; no hay evidencia cuantitativa de que el ajuste mejore al base en codigo, matematicas o logica.
- Capacidades no documentadas: no hay soporte confirmado de tool calling, agentes, vision, audio ni multilingue.
- Fecha de creacion por confirmar: el tag de creacion en el Hub es del 25 de marzo de 2026 y la ultima actualizacion del 30 de diciembre de 2026; algunos datos de la model card (por ejemplo, el numero exacto de muestras de entrenamiento) deben tratarse como informados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor Qwen3-Coder-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference (Ontanon, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Perfil del proveedor de los datasets STEM (0xZee): https://huggingface.co/0xZee
- Sitio de Convergent Intelligence LLC: https://convergentintel.com
