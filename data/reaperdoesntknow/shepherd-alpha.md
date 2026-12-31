# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un ajuste fino (SFT) de Qwen/Qwen3-1.7B orientado a razonamiento tactico y analisis de escenarios militares defensivos. Lo desarrolla Convergent Intelligence LLC (Research Division) y se publica en Hugging Face bajo el identificador reaperdoesntknow/Shepherd-Alpha con licencia apache-2.0. Su propuesta central no es el tamano (1.720.040.448 parametros), sino el metodo de entrenamiento: BiCell Depth Dispersal, que particiona las 28 capas del transformer en dos zonas (0-13 y 14-27) y las entrena de forma asimetrica antes de integrarlas.

El modelo resuelve una tarea concreta: dado un escenario tactico, devuelve un analisis estructurado con dos perspectivas, razonamiento de ataque (como lo explotaria un adversario) y razonamiento de defensa (como contrarrestarlo, mitigarlo y sobrevivir). El autor lo presenta como el primer modelo de razonamiento de defensa publicado en Hugging Face, una afirmacion de marketing no verificada en la informacion disponible.

Es relevante ahora por dos motivos: por un lado, es un caso de estudio sobre metodologias de SFT que priorizan estructura frente a escala; por otro, muestra un dominio sensible (defensa) donde la evaluacion rigurosa de sesgos, alucinaciones y uso dual es imprescindible antes de cualquier despliegue. El dataset de entrenamiento es pequeno (150 escenarios), lo que limita la profundidad tactica real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas con atencion completa |
| Parametros totales | 1.720.040.448 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; el repo pesa 3,5 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer de 28 capas con atencion completa. Sobre esa base se aplica BiCell Depth Dispersal, un esquema de congelacion de capas en tres fases: en la fase 1 se congelan las capas superiores (14-27) y se entrena solo la zona inferior (0-13); en la fase 2 se congela la zona inferior y se entrena la superior; en la fase 3 se entrenan todas las capas conjuntamente. Los tres pases de retropropagacion acumulan gradientes antes de un unico paso del optimizador, de modo que cada zona de profundidad desarrolla especializacion independiente antes de la integracion.

Los hiperparametros publicados son: 3 epocas, batch size 2, learning rate 2e-5 con AdamW y weight decay 0,01, precision bfloat16 y entrenamiento sobre NVIDIA A100. El conjunto de datos es ZennyKenny/tactical-military-reasoning-v.1.0 (licencia MIT), formado por 150 escenarios tacticos con cadenas de razonamiento de ataque y defensa. El calculo de la perdida se aplica solo sobre los tokens del asistente (razonamiento), no sobre los prompts del escenario. El autor informa de un hallazgo empirico: durante la adaptacion al dominio, las capas inferiores producen aproximadamente 1,7 veces la magnitud de gradiente de las superiores, lo que sugiere que cuello de botella en SFT de dominio esta en las capas de representacion mas que en las de razonamiento.

## Capacidades

- Generacion de texto y analisis estructurado de escenarios tacticos con salida en dos perspectivas (ataque y defensa).
- Razonamiento encadenado de dominio militar y defensivo, aprendido mediante SFT sobre cadenas de pensamiento del dataset.
- Comprension y generacion en ingles; no se declara soporte multilingue.
- Conversacion multi-turno mediante plantilla de chat de Qwen3 (apply_chat_template).
- Compatibilidad con Text Generation Inference y endpoints compatibles, segun las etiquetas del Hub.
- Capacidad de razonamiento general heredada del modelo base Qwen3-1.7B, aunque no se documenta ni evalua en la model card.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Formacion y simulacion academica en estudios de defensa: el modelo genera analisis dual de escenarios hipoteticos, util en aulas o ejercicios de mesa donde se necesita contraste ataque/defensa rapidamente.
- Redaccion de matrices de riesgo y contramedidas: a partir de un escenario en texto, produce borradores listos para revision humana sobre vulnerabilidades y mitigaciones.
- Apoyo a analisis de inteligencia documental: puede resumir y estructurar informes de situacion no clasificados, siempre con supervision experta.
- Prototipado de investigacion sobre metodologias de SFT: BiCell Depth Dispersal se puede reproducir o comparar con ajuste fino estandar sobre el mismo dataset y base Qwen3-1.7B.
- Generacion de datos sinteticos de entrenamiento: el modelo puede ampliar escenarios y razonamientos para alimentar futuros datasets, con filtrado humano posterior.
- Demos y educacion sobre IA de dominio sensible: sirve como ejemplo visible de riesgos de uso dual, sesgos y necesidad de evaluacion antes de produccion.
- Integracion en pipelines de TGI para pruebas internas de razonamiento estructurado, con validacion de formato y revision obligatoria de salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: los 1.720.040.448 parametros ocupan aproximadamente 3,4 GB solo en pesos; con activaciones y KV cache, se recomienda una GPU con 8 GB o mas de VRAM.
- GPUs recomendadas: NVIDIA A100 (fue el hardware de entrenamiento), H100, L40S o RTX 4090 para inferencia comoda en precision completa.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con 8 GB o mas en bfloat16; en GPUs con 6-8 GB sera necesario cuantizar a 8 o 4 bits (GGUF/llama.cpp, bitsandbytes), aunque el autor no publica pesos GGUF.
- Opciones de despliegue: transformers (flujo documentado en la model card), Text Generation Inference (etiqueta text-generation-inference y endpoints_compatible), llama.cpp u Ollama si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda usar enable_thinking=False en configuracion de generacion para evitar que el patron de pensamiento del modelo base interfiera con el formato de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1.720.040.448 | no disponible | SFT tactico dual sobre Qwen3-1.7B | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.720.040.448 | no disponible | Razonamiento y chat general | apache-2.0 | Hugging Face |
| Modelos de seguridad/defensa comparables en tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay resultados de benchmarks que permitan comparar rendimiento con alternativas. Cualquier modelo publico de razonamiento tactico de dominio defensivo de tamano similar no se identifica en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version alfa de investigacion; el propio autor indica que no es un sistema de produccion.
- El dataset de entrenamiento tiene solo 150 escenarios, lo que da formato y base de dominio, pero profundidad tactica limitada.
- Riesgo de alucinacion relevante en un dominio sensible: las salidas pueden ser plausibles pero incorrectas y nunca deben usarse sin revision humana experta.
- El patron de generacion de etiquetas think de Qwen3 puede imponerse al formato estructurado deseado; se recomienda enable_thinking=False.
- Solo ingles; calidad fuera del dominio tactico no evaluada.
- Sesgos: el dataset y el dominio implican una vision militar concreta y potencial sesgo cultural o doctrinal; no se documentan evaluaciones de sesgo.
- Uso dual: aunque el autor aclara que el modelo solo analiza y razona, los contenidos de defensa y ataque requieren cumplimiento normativo y controles de exportacion o uso responsable en cada jurisdiccion.
- Licencia apache-2.0 permite uso comercial segun sus terminos, pero la licencia del dataset (MIT) y las politicas de la plataforma deben verificarse antes de derivados.
- Repo de 3,5 GB para pesos de 1,7 B en bfloat16; la diferencia puede incluir artefactos de entrenamiento no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion: https://convergentintel.com
- Paper relacionado (Structure Over Scale): https://doi.org/10.57967/hf/5165
- Paper relacionado (DualMind Methodology): https://doi.org/10.57967/hf/5184
- Paper relacionado (Discrepancy Calculus): https://doi.org/10.57967/hf/5194
