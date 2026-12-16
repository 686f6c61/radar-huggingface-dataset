# nkntty/meddroid-v9-json-reason-final-lora

## Resumen

`nkntty/meddroid-v9-json-reason-final-lora` es un adaptador LoRA (PEFT) publicado por el usuario nkntty sobre el modelo base `unsloth/medgemma-4b-it-unsloth-bnb-4bit`, una version cuantizada en 4 bits de MedGemma 4B Instruct, el modelo de dominio medico derivado de Gemma. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con el stack Unsloth y TRL, y su nombre sugiere un ajuste orientado a generar razonamiento en formato JSON para tareas medicas.

El repositorio ocupa 0,1 GB, coherente con un adaptador LoRA y no con un modelo completo, y no registra descargas ni likes en el momento de la consulta. La model card esta practicamente vacia: todos los campos relevantes aparecen como "[More Information Needed]", por lo que la mayor parte de las especificaciones, datos de entrenamiento y evaluaciones no estan disponibles.

Su relevancia es limitada y experimental: se trata de un ajuste comunitario sin documentacion tecnica ni validacion publicada, util solo como punto de partida para quien quiera reproducir o inspeccionar un pipeline de fine-tuning medico con salida estructurada en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (MedGemma 4B Instruct, base de Gemma) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB en el repo; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base referenciado esta en 4 bits (bnb-4bit); el adaptador es de precision completa en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (framework PEFT 0.22.0) |
| Modelo base | unsloth/medgemma-4b-it-unsloth-bnb-4bit |
| Metodo de entrenamiento | SFT con Unsloth y TRL |
| Pipeline | text-generation |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre MedGemma 4B Instruct, un modelo de lenguaje de dominio medico construido sobre la familia Gemma de Google. La arquitectura subyacente es un transformer decoder-only de 4.000 millones de parametros en su version instruct, aqui cargada en una variante cuantizada en 4 bits preparada por Unsloth para reducir memoria durante el entrenamiento.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con las librerias Unsloth y TRL, segun las etiquetas del repositorio. El nombre del adaptador ("json-reason-final") sugiere que el objetivo del ajuste es producir respuestas con razonamiento estructurado en JSON, probablemente con etiquetas think, aunque la model card no documenta el dataset, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. No se ha publicado informacion sobre hiperparametros, regimen de precision, duracion del entrenamiento ni innovaciones tecnicas.

## Capacidades

- Generacion de texto conversacional en el dominio medico, heredada del modelo base MedGemma 4B Instruct.
- Generacion de salida estructurada en JSON con razonamiento intermedio, segun indica el nombre del adaptador; no hay documentacion que lo confirme.
- Razonamiento multi-paso potencialmente habilitado por el formato de razonamiento JSON, sin evidencia publicada.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades de vision: no disponibles (MedGemma tiene variantes multimodales, pero esta ficha no documenta si el adaptador las conserva).
- Capacidades de audio: no disponibles.

## Casos de uso

- Extraccion estructurada de informacion clinica: si el adaptador cumple lo que su nombre indica, podria convertir notas medicas en texto libre a JSON con campos como sintomas, diagnostico o medicacion, facilitando su integracion en sistemas de historia clinica electronica.
- Clasificacion de casos medicos con justificacion: el formato JSON con razonamiento permitiria registrar la cadena de decision junto a la etiqueta final, util para auditoria en entornos de investigacion.
- Prototipado de asistentes medicos conversacionales: el modelo base MedGemma 4B Instruct esta disenado para dialogo en dominio sanitario, y el adaptador podria especializarlo en respuestas con esquema fijo para pruebas internas.
- Generacion de datasets sinteticos etiquetados: un modelo que emite JSON de forma consistente sirve para producir corpus de entrenamiento y evaluacion para otros sistemas medicos, siempre con revision humana.
- Investigacion sobre fine-tuning eficiente: el adaptador, de solo 0,1 GB, es un ejemplo reproducible de pipeline Unsloth + TRL + PEFT sobre un modelo cuantizado en 4 bits, util para estudiar tecnicas de SFT de bajo coste.
- Evaluacion de riesgos en IA medica: permite estudiar como un ajuste de dominio y formato puede aumentar o reducir alucinaciones en un modelo de 4B, comparando contra el modelo base sin adaptador.
- Clasificacion de urgencia de consultas: con salida JSON de severidad y motivo, podria integrarse en un triaje preliminar siempre que se valide con datos clinicos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo base esta cuantizado en 4 bits (bnb-4bit) y tiene 4B de parametros, por lo que se puede estimar un consumo en torno a 3-4 GB de VRAM para los pesos, mas el overhead de activaciones y contexto, aunque esta cifra es una estimacion no documentada.
- GPU recomendadas: no disponibles en la informacion del repositorio.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano de 4B en 4 bits, pero no hay confirmacion del autor.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo base de Hugging Face, se cargaria con transformers + peft; no hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nkntty/meddroid-v9-json-reason-final-lora | Adaptador sobre 4B | No disponible | No disponible | Hugging Face, 0 descargas | Model card vacia, sin benchmarks |
| unsloth/medgemma-4b-it-unsloth-bnb-4bit | 4B (4 bits) | No disponible | No disponible | Hugging Face | Modelo base del adaptador, cuantizado para entrenamiento |
| MedGemma 4B Instruct (Google) | 4B | No disponible | No disponible | Hugging Face | Modelo original de dominio medico sobre Gemma |
| Gemma 2 2B Instruct | 2B | No disponible | No disponible | Hugging Face | Alternativa generalista de menor tamano |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de rendimiento que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, evaluacion, hiperparametros ni uso previsto, lo que impide valorar su fiabilidad.
- Riesgo de alucinacion elevado en dominio medico: al ser un ajuste comunitario sin validacion clinica publicada, no debe usarse en decisiones sanitarias reales.
- Sesgos conocidos: no disponibles; al heredar el modelo base MedGemma, arrastra los sesgos de este, pero no se han documentado.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia del adaptador no esta indicada; ademas, el uso queda condicionado por la licencia del modelo base MedGemma, que el autor no reproduce.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion inusual (2026-12-16) y metadatos minimos: conviene verificar la procedencia del repositorio antes de integrarlo en produccion.
- El adaptador requiere cargar el modelo base cuantizado en 4 bits, lo que anade dependencias de bitsandbytes y PEFT 0.22.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-reason-final-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Paper citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML referenciada en la model card: https://mlco2.github.io/impact#compute
