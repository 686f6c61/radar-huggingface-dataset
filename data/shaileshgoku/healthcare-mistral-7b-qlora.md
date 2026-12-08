# SHAILESHGOKU/healthcare-mistral-7b-qlora

## Resumen

healthcare-mistral-7b-qlora es un adaptador LoRA (PEFT) publicado por el usuario SHAILESHGOKU sobre el modelo base mistralai/Mistral-7B-Instruct-v0.3. El repositorio contiene unicamente los pesos del adaptador (0,2 GB en safetensors), no el modelo completo, y esta etiquetado como un ajuste fino supervisado (SFT) orientado al dominio sanitario, segun se deduce del identificador del repositorio. La model card no aporta informacion sustantiva: es la plantilla por defecto de Hugging Face con todos los campos marcados como "More Information Needed".

El modelo hereda la arquitectura transformer decoder-only de Mistral-7B-Instruct-v0.3, con 7.248 millones de parametros en el modelo base y una ventana de contexto de 32.768 tokens. El adaptador se entrena con QLoRA, lo que implica que el modelo base se cuantiza a 4 bits durante el entrenamiento y los pesos del adaptador se almacenan en precision reducida. El pipeline declarado es text-generation y la licencia es Apache 2.0.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino con 52 descargas, sin documentacion tecnica, sin datos de entrenamiento publicados y sin evaluacion. Resulta util unicamente como ejemplo de adaptador LoRA sobre Mistral para dominio sanitario, pero no debe considerarse un modelo listo para produccion sin una validacion exhaustiva por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral-7B-Instruct-v0.3) + adaptador LoRA |
| Parametros totales | 7.248 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA (4 bits) durante el entrenamiento; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only con atencion de ventana deslizante (sliding window attention), RoPE y SwiGLU, disenado para generacion de texto e instrucciones. El adaptador LoRA introduce matrices de bajo rango en las capas del modelo base, lo que permite ajustar el modelo con un coste de memoria muy reducido. El entrenamiento se realizo con QLoRA, es decir, el modelo base se cuantiza a 4 bits y solo se actualizan los parametros del adaptador, segun indican las etiquetas del repositorio (lora, sft, peft, trl).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el uso de RLHF/DPO ni los hiperparametros concretos (rango LoRA, alpha, dropout, learning rate, numero de epocas). La model card no documenta ningun detalle del procedimiento. La unica referencia tecnica es la version de PEFT (0.21.2) y el enlace al paper de Lacoste et al. (2019) sobre impacto ambiental, que aparece en la plantilla por defecto y no aporta informacion sobre este modelo.

## Capacidades

- Generacion de texto conversacional en el dominio sanitario, presumiblemente orientada a preguntas y respuestas medicas, aunque no hay evidencia documentada.
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base Mistral-7B-Instruct-v0.3.
- Soporte de tool calling y function calling: no confirmado en el adaptador; el modelo base lo soporta parcialmente.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: no documentadas; el modelo base soporta principalmente ingles, con soporte limitado de otros idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes de triaje sanitario: el adaptador puede emplearse para generar respuestas iniciales a consultas de pacientes en un entorno controlado, gracias a la ventana de 32.768 tokens del modelo base que permite incluir historiales clinicos extensos en el prompt.
- Generacion de resumenes de informes medicos: el modelo puede condensar documentos clinicos largos en un parrafo estructurado, aprovechando el contexto extendido, aunque requiere validacion humana obligatoria.
- Extraccion de entidades clinicas en pipelines de procesamiento de lenguaje natural: el adaptador podria integrarse en un sistema de extraccion de sintomas, medicamentos y diagnosticos a partir de notas clinicas, siempre que se valide su precision con un conjunto de test etiquetado.
- Educacion sanitaria para pacientes: generacion de explicaciones divulgativas sobre enfermedades y tratamientos, con un filtro de seguridad y derivacion a profesionales en casos graves.
- Chatbot de soporte para personal sanitario: respuestas a preguntas frecuentes sobre protocolos, guias clinicas o codificacion, integrado en una intranet hospitalaria.
- Investigacion academica sobre ajuste fino en dominio sanitario: el adaptador sirve como punto de partida para experimentos de QLoRA con Mistral-7B, replicando el pipeline con datasets propios y comparando resultados.
- Generacion de borradores de notas clinicas: el modelo puede redactar borradores a partir de una lista de observaciones, que el facultativo revisa y firma, reduciendo el tiempo de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Mistral-7B-Instruct-v0.3. En precision bf16, aproximadamente 14-15 GB de VRAM; en cuantizacion 4 bits (GPTQ/AWQ), aproximadamente 4-5 GB; en 8 bits, aproximadamente 8 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S, RTX 4090 (24 GB) para bf16; RTX 3090, RTX 4080, RTX 4070 Ti para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4 bits o 8 bits; en RTX 3060 12 GB solo con cuantizacion 4 bits y contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere convertir el adaptador a GGUF), Ollama (mediante conversion), transformers + PEFT para cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles para este adaptador; el modelo base Mistral-7B-Instruct-v0.3 ofrece decenas de tokens por segundo en A100 y decenas en RTX 4090 con cuantizacion, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| healthcare-mistral-7b-qlora (este) | 7.248 M (base) + adaptador | 32.768 | Apache 2.0 | Hugging Face, 52 descargas | Sin documentacion ni evaluacion |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.248 M | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, evaluado y documentado |
| Adaptadores LoRA sanitarios publicos (p. ej., sobre Llama-3-8B) | 8.000 M (base) | 8.192 | variable (Llama 3) | Hugging Face | Requieren validacion, documentacion variable |
| BioMistral-7B | 7.248 M | 32.768 | Apache 2.0 | Hugging Face | Ajuste continuo sobre Mistral en dominio biomedico, con paper y evaluacion |

La comparativa es limitada porque no existen datos publicados de rendimiento para este adaptador. BioMistral-7B es la alternativa mas cercana en dominio y tamano, con documentacion y evaluacion publicadas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los hiperparametros ni el procedimiento, lo que impide auditar el ajuste fino y evaluar sesgos.
- No se han publicado evaluaciones de calidad, seguridad ni sesgos; el uso en produccion sanitaria sin validacion externa es desaconsejable.
- Riesgo elevado de alucinacion en contenido medico: el modelo puede generar afirmaciones clinicas plausibles pero incorrectas.
- Sesgos potenciales heredados del modelo base y del dataset de ajuste, no caracterizados.
- El adaptador no incluye el modelo base; es necesario descargar Mistral-7B-Instruct-v0.3 por separado y cargar el adaptador con PEFT.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base ni la normativa aplicable en materia de datos sanitarios (RGPD, AI Act).
- No apto para diagnostico, prescripcion ni decision clinica automatica sin supervision de un profesional sanitario.
- Idiomas soportados no confirmados; el modelo base esta orientado principalmente al ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SHAILESHGOKU/healthcare-mistral-7b-qlora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Paper de PEFT/LoRA: https://arxiv.org/abs/2106.09685
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de impacto ambiental citado en la plantilla: https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
