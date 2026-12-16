# verycoololiver/Nanbeige4.3-3B-Korean-LoRA

## Resumen

Nanbeige4.3-3B-Korean-LoRA es un adaptador LoRA de PEFT publicado por el usuario verycoololiver (obstudio.org) sobre el modelo base Nanbeige/Nanbeige4.3-3B. Su objetivo es adaptar el modelo base, originalmente orientado a chino e ingles, para mejorar su rendimiento y su consistencia en coreano, un idioma con menor cobertura en los modelos abiertos de 3.000 millones de parametros.

El adaptador se entrena con tres conjuntos de datos en coreano (MarkrAI/KoCommercial-Dataset, heegyu/open-korean-instructions y coastral/korean-writing-style-instruct) y se distribuye como pesos LoRA en formato safetensors junto con un tokenizador con coreano como idioma por defecto. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo.

Es relevante porque demuestra una via de bajo coste para incorporar coreano a modelos multilingues pequenos sin reentrenar desde cero: con un LoRA de rango 16 y alpha 32 se obtienen mejoras medibles en KMMLU, GSM8K en coreano y tasa de respuesta en coreano puro sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador LoRA ocupa ~0,1 GB; los parametros del base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe un repo GGUF companion (verycoololiver/Nanbeige4.3-3B-Korean-GGUF) |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) de rango r=16 y alpha=32 montado sobre Nanbeige/Nanbeige4.3-3B, un transformer de 3.000 millones de parametros. El adaptador modifica las capas del modelo base para especializarlo en coreano, e incluye un tokenizador con coreano como idioma por defecto. La libreria declarada es peft y el pipeline es text-generation.

El entrenamiento se realizo sobre tres datasets en coreano: MarkrAI/KoCommercial-Dataset, heegyu/open-korean-instructions y coastral/korean-writing-style-instruct. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card reporta una reduccion de la perdida de evaluacion en coreano en datos held-out de 2,2483 a 1,6225.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento y resolucion de problemas matematicos en coreano (evaluado con Korean GSM8K).
- Conocimiento de materias en coreano (evaluado con KMMLU de 6 asignaturas).
- Mejora de la consistencia idiomatica: mayor tasa de respuesta integramente en coreano.
- Estilo de escritura en coreano (entrenado con un dataset de estilo de escritura).
- Compatible con el ecosistema PEFT y con el repo GGUF companion para LM Studio, Ollama y llama.cpp.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Atencion al cliente en coreano: el adaptador mejora la tasa de respuesta en coreano puro (de 48,0% a 52,0%), lo que reduce las respuestas mezcladas con ingles o chino en conversaciones multi-turno con usuarios coreanos.
- Asistente de escritura en coreano: entrenado con coastral/korean-writing-style-instruct, puede emplearse para reescribir o mejorar textos con un estilo de escritura coreano consistente.
- Tutoria educativa en coreano: la mejora en KMMLU de 6 asignaturas (de 36,7% a 46,7%) lo hace util para responder preguntas academicas basicas en coreano.
- Resolucion de problemas matematicos escolares en coreano: la mejora en Korean GSM8K (de 28,0% a 40,0%) permite usarlo como apoyo en ejercicios de aritmetica y problemas verbales.
- Despliegue local en equipos modestos: al ser un LoRA sobre un modelo de 3.000 millones de parametros, puede ejecutarse con cuantizacion GGUF en GPU de consumo mediante llama.cpp, Ollama o LM Studio.
- Prototipado de chatbots multilingues: al soportar coreano, ingles y chino, sirve para aplicaciones que atienden a usuarios de los tres idiomas con un unico modelo pequeno.
- Investigacion sobre adaptacion linguistica de bajo coste: el adaptador es un caso reproducible de especializacion en un idioma con LoRA de rango 16.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador LoRA | Diferencia |
|---|---|---|---|
| KMMLU 6 asignaturas (60 preguntas) | 36,7% | 46,7% | +10,0% |
| Korean GSM8K (25 problemas) | 28,0% | 40,0% | +12,0% |
| Tasa de respuesta en coreano puro | 48,0% | 52,0% | +4,0% |
| Perdida de evaluacion en coreano (held-out) | 2,2483 | 1,6225 | -0,6258 |

Los resultados provienen de la model card del autor. Las muestras son pequenas (60 preguntas en KMMLU y 25 problemas en GSM8K), por lo que las cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo base de 3.000 millones de parametros, la VRAM depende de la cuantizacion empleada; el adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: no disponible. El repo GGUF companion esta pensado para LM Studio, Ollama y llama.cpp, lo que sugiere despliegue en GPU de consumo.
- Cabe en GPU de consumo: no confirmado explicitamente, pero el formato GGUF del repo companion apunta a ese escenario.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), llama.cpp, Ollama y LM Studio mediante el repo GGUF companion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Korean-LoRA | Base 3B + LoRA | No disponible | Apache-2.0 | Especializado en coreano via LoRA |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | No disponible | Apache-2.0 | Modelo base sin adaptacion a coreano |
| verycoololiver/Nanbeige4.3-3B-Korean-GGUF | Base 3B + LoRA | No disponible | Apache-2.0 | Version GGUF del mismo adaptador |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks se basan en muestras muy pequenas (60 preguntas y 25 problemas), por lo que la variabilidad estadistica es alta.
- La tasa de respuesta en coreano puro sigue siendo del 52,0%, de modo que cerca de la mitad de las respuestas pueden mezclar idiomas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a un modelo de 3.000 millones de parametros; no se han publicado evaluaciones especificas.
- No se especifica la longitud de contexto del modelo base ni del adaptador.
- El adaptador requiere cargar el modelo base Nanbeige/Nanbeige4.3-3B; no es un modelo autonomo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento citados.
- No hay informacion sobre el proceso de entrenamiento (tokens, hiperparametros completos, RLHF/DPO).

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA
- Repo GGUF companion: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset MarkrAI/KoCommercial-Dataset: https://huggingface.co/datasets/MarkrAI/KoCommercial-Dataset
- Dataset heegyu/open-korean-instructions: https://huggingface.co/datasets/heegyu/open-korean-instructions
- Dataset coastral/korean-writing-style-instruct: https://huggingface.co/datasets/coastral/korean-writing-style-instruct
- Sitio del autor: https://obstudio.org
