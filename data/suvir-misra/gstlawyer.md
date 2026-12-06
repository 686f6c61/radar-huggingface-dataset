# Suvir-Misra/GSTLawyer

## Resumen

GSTLawyer es un adaptador LoRA de tipo PEFT sobre el modelo base TheBloke/Llama-2-7B-Chat-GPTQ, desarrollado por Suvir Misra, comisionado del GST en India. Su proposito es especializar un modelo conversacional de 7.000 millones de parametros en derecho tributario y regulatorio indio, cubriendo GST, GSTAT, aduanas, PMLA, SEBI, BNSS, CPA 2019, RERA y derecho municipal. Resuelve el problema de que un modelo generalista carece de precision terminologica y procedimental en jurisdiccion india, donde las resoluciones citan secciones, plazos y formatos de adjudicacion muy especificos.

La version de 2026 amplia la capacidad del adaptador de r=8 a r=16 con lora_alpha=32 sobre las siete proyecciones lineales del transformer, calentando el arranque desde los pesos originales. El entrenamiento combina una fase de ajuste supervisado con cadenas de razonamiento juridico (JurisCoT-SFT) y una fase de RLVR con GRPO orientada a checklists y abstencion calibrada. El resultado reportado por el autor es un 100% de aciertos en un benchmark manual de 25 casos.

La relevancia actual reside en que demuestra un pipeline de post-entrenamiento hibrido (SFT con objetivo dual y RL con verificadores) aplicado a un dominio juridico muy regulado, con enfasis explicito en la abstencion calibrada cuando el modelo no dispone de base suficiente. El modelo esta etiquetado unicamente en ingles y su licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2-7B-Chat) con adaptador LoRA PEFT |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA de 448 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama-2-7B-Chat, no declarada en la model card) |
| Tipos de cuantizacion | El modelo base referenciado es GPTQ; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); base GPTQ |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-2-7B-Chat, un transformer decoder-only denso de 7.000 millones de parametros. La actualizacion de 2026 eleva el rango LoRA a r=16 con lora_alpha=32 sobre las siete proyecciones lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj), sumando 448 tensores y partiendo de los pesos del adaptador original de r=8. El repositorio ocupa 0,3 GB, coherente con un adaptador de este tamano.

El pipeline de post-entrenamiento tiene dos fases. La primera, JurisCoT-SFT, usa 240 mas 160 pasos con un objetivo dual normalizado por longitud (0,40 de perdida de traza y 0,60 de perdida de veredicto) sobre resoluciones del Tribunal Supremo indio de 2026, GSTAT, tribunales superiores, aduanas, PMLA, SEBI, BNSS, CPA 2019, RERA y derecho municipal, incluyendo adjudicaciones judiciales de siete partes, solicitudes estatutarias de seis secciones y abstencion calibrada en cuatro categorias. La perdida de validacion evoluciono de 1,6381 a 0,3418 y luego a 0,0878. La segunda fase, RLVR-GRPO, aplica 24 pasos de Group Relative Policy Optimization con checklists K2V, penalizaciones anti-sangrado y verificadores de abstencion calibrada, alcanzando una recompensa maxima de 0,8131.

## Capacidades

- Generacion de texto juridico en ingles sobre normativa india: GST, GSTAT, aduanas, PMLA, SEBI, BNSS, CPA 2019, RERA y derecho municipal.
- Redaccion de adjudicaciones judiciales estructuradas en siete partes.
- Generacion de solicitudes estatutarias en formato de seis secciones y proformas en blanco.
- Razonamiento juridico multi-paso mediante cadenas de razonamiento (JurisCoT) con separacion entre traza y veredicto.
- Abstencion calibrada en cuatro categorias: el modelo puede declinar responder cuando la base normativa no es suficiente.
- Respuesta a preguntas nucleares sobre resoluciones de 2026 y logica juridica asociada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible mas alla del razonamiento juridico descrito.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo de razonamiento juridico con etiquetas think segun la model card.

## Casos de uso

- Redaccion de adjudicaciones de GST: el modelo genera ordenes estructuradas en siete partes (hechos, cuestiones, analisis, conclusion) adecuadas para revision por un funcionario, gracias al entrenamiento especifico en ese formato.
- Preparacion de solicitudes estatutarias: produce documentos de seis secciones para tramites ante GSTAT o tribunales superiores, reduciendo el trabajo de plantilla.
- Consulta de normativa aduanera y PMLA: responde preguntas sobre secciones concretas y plazos, con abstencion calibrada cuando la base no cubre el supuesto.
- Formacion de funcionarios tributarios: sirve como asistente de estudio que explica la logica de resoluciones del Tribunal Supremo y de tribunales superiores de 2026.
- Borradores de proformas en blanco: genera plantillas de resoluciones y notificaciones adaptadas a cada autoridad (GSTAT Mumbai, CESTAT Chennai, DCDRC, entre otras).
- Analisis de jurisprudencia comparada: dado un caso, el modelo traza la cadena de razonamiento y cita precedentes del corpus de entrenamiento, util para preparar alegaciones.
- Filtrado y triaje de consultas: la abstencion calibrada permite derivar a un humano aquellas consultas fuera del dominio cubierto, integrable en un flujo de atencion interna.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Benchmark manual de 25 casos (test_cases_manual_25.txt) | 25/25 PASS (100%), 0 PARTIAL, 0 FAIL |
| Adjudicaciones judiciales (tests 1-8) | 8/8 PASS |
| Solicitudes estatutarias y proformas (tests 9-15) | 7/7 PASS |
| Resoluciones de 2026 y QA nuclear (tests 16-20) | 5/5 PASS |
| Abstencion calibrada y logica (tests 21-25) | 5/5 PASS |
| Perdida de validacion (SFT) | 1,6381 → 0,3418 → 0,0878 |
| Recompensa maxima (RLVR-GRPO) | 0,8131 |

Los resultados proceden exclusivamente del benchmark manual declarado por el autor, con max_tokens=1400 para adjudicaciones de siete partes. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 7.000 millones de parametros; en GPTQ de 4 bits requiere aproximadamente 4-5 GB, en FP16 unos 14 GB. El adaptador LoRA anade una fraccion minima (repositorio de 0,3 GB).
- GPU recomendadas: A100 o H100 para despliegue en FP16 con concurrencia; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090 o 4080 para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB usando cuantizacion de 4 bits del modelo base.
- Opciones de despliegue: vLLM, TGI y llama.cpp con el modelo base cuantizado y el adaptador fusionado; Ollama si se empaqueta el merge. El formato GPTQ del base favorece despliegue con AutoGPTQ o ExLlama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GSTLawyer | 7B (LoRA sobre Llama-2-7B-Chat) | no disponible | Derecho tributario indio | Apache 2.0 | Hugging Face |
| Llama-2-7B-Chat | 7B | 4.096 tokens (referencia del base) | Generalista | Llama 2 Community License | Hugging Face |
| Modelos juridicos generalistas en ingles | no disponible | no disponible | Derecho anglosajon general | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark de 25 casos es manual y declarado por el autor; no hay validacion externa ni comparacion con benchmarks estandar.
- El modelo esta entrenado exclusivamente en ingles; no cubre consultas en hindi ni en otras lenguas indias.
- La longitud de contexto no se declara en la model card; se hereda del base Llama-2-7B-Chat y puede ser insuficiente para expedientes largos.
- Riesgo de alucinacion en citas de secciones y resoluciones: la abstencion calibrada mitiga pero no elimina el problema.
- El corpus se centra en resoluciones de 2026 y normativa concreta; puede quedar desactualizado ante cambios legislativos posteriores.
- Licencia Apache 2.0 declarada, pero el modelo base Llama-2-7B-Chat tiene su propia licencia comunitaria que impone restricciones adicionales al uso comercial; conviene verificar la compatibilidad antes de produccion.
- Uso previsto como asistente, no como sustituto del criterio juridico profesional; requiere revision humana en cualquier salida con efectos legales.
- El adaptador no incluye capacidades de vision, audio ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suvir-Misra/GSTLawyer
- Modelo base: https://huggingface.co/TheBloke/Llama-2-7B-Chat-GPTQ
- Repositorio PEFT: https://github.com/huggingface/peft
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
