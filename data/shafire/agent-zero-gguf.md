# shafire/Agent-Zero-GGUF

## Resumen

Agent Zero es un fine-tune completo (full fine-tune, sin LoRA) del checkpoint base Qwen3.5-9B-Base, desarrollado por Shafaet Brady Hussain dentro del proyecto TalkToAI. El modelo entrena una persona de agente ("Zero") orientada a razonamiento probabilistico, generacion de codigo, planificacion multi-turno, resolucion de problemas y asistencia a la investigacion, manteniendo un tono de voz concreto definido por el autor.

El entrenamiento se realizo sobre 2.345 ejemplos auditados (de 2.455 generados, 95,5% de tasa de aprobacion), divididos en 2.110 de entrenamiento y 235 de validacion, durante 2 epocas en formato Instruct ChatML. La relevancia actual del modelo es limitada: el repositorio contiene unicamente la model card y los pesos GGUF estan en conversion (el tamano del repo es de 0,0 GB), no se ha ejecutado ninguna evaluacion de benchmarks y las descargas y likes son cero en el momento de la consulta.

Se trata, por tanto, de un experimento de investigacion sobre entrenamiento de personas con auditoria de calidad, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B-Base; detalles no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q8_0 (en conversion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (en conversion; safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un checkpoint preentrenado sin RLHF ni post-entrenamiento previo segun el autor. Sobre esa base se realizo un full fine-tune (LoRA desactivado) durante 2 epocas en formato Instruct ChatML, ejecutado en la plataforma SFT Studio (job ft-c8de3a1f-4e9c, finalizado el 22 de diciembre de 2026 a las 18:40:52 GMT).

El dataset arranco como una semilla de 49 ejemplos en 14 categorias del repositorio publico del personaje y se amplio mediante el generador por lotes de SFT Studio hasta 2.455 ejemplos, cubriendo razonamiento, codigo, planificacion, troubleshooting, investigacion y conjuntos mixtos. Una auditoria de calidad orientada a persona filtro los datos y dejo 2.345 ejemplos validos (95,5%). El autor documenta como hallazgo metodologico que el mismo tipo de datos de persona obtiene 52% de aprobacion con una auditoria generica, 76% con la auditoria de prompt correcta y 95,5% con la auditoria consciente de persona. No se aplico RLHF ni DPO; no se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con la voz de persona "Zero".
- Razonamiento probabilistico y chain-of-thought (el autor menciona etiquetas think en el modelo base, no verificadas en esta ficha).
- Asistencia de programacion y resolucion de errores de compilacion o build.
- Planificacion multi-turno y descomposicion de tareas.
- Troubleshooting y asistencia a la investigacion.
- Respuestas cortas y directas a preguntas concretas.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: declarado como intencion de diseno, sin evaluacion publicada.
- Capacidades multilingues: solo ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente local de programacion: el modelo puede ayudar a depurar errores de build o explicar fragmentos de codigo en un flujo de trabajo de desarrollo, siempre que se cargue el GGUF Q4_K_M en llama.cpp con la plantilla ChatML Instruct.
- Razonamiento probabilistico en consultas tecnicas: adecuado para explicar conceptos de probabilidad o estadistica en respuestas cortas, aprovechando el entrenamiento especifico en ese dominio.
- Planificacion de tareas multi-turno: util como asistente conversacional de planificacion en entornos de investigacion donde se requiere mantener el rol de agente a lo largo de varios turnos.
- Troubleshooting de infraestructura o sistemas: el modelo ha sido entrenado en categorias de diagnostico, por lo que puede usarse como primer nivel de triaje en entornos de laboratorio o desarrollo interno.
- Prototipado de personajes y agentes conversacionales: sirve como referencia para investigadores que quieran estudiar como se comporta una persona entrenada con auditoria de calidad frente a una auditoria generica.
- Evaluacion de metodologias de fine-tuning: el modelo y su paper asociado permiten reproducir el pipeline de generacion de datos y auditoria de persona para comparar tasas de aprobacion.
- Inferencia offline en GPU de consumo: el autor indica que Q4_K_M esta dimensionado para GPUs de 6 GB, lo que lo hace apto para entornos sin conexion y sin dependencia de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion de benchmarks y que no se hace ninguna afirmacion de capacidad; existe un protocolo de smoke-test (identidad, razonamiento y codigo, incluidos elementos de validacion retenidos) especificado en el paper de investigacion, pendiente de publicacion.

## Requisitos de hardware

- VRAM estimada: no disponible oficialmente; el autor indica que Q4_K_M esta dimensionado para una GPU de 6 GB, lo que sugiere un requisito aproximado de 5-6 GB para ese cuantizado.
- GPU recomendadas: no especificadas por el autor; por tamano (9B) y cuantizacion Q4_K_M, encaja en GPUs de consumo con 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, segun la indicacion del autor para Q4_K_M; los cuantizados Q3_K_M, Q5_K_M y Q8_0 requieren menos y mas VRAM respectivamente, aunque no se publican cifras.
- Opciones de despliegue: llama.cpp (mencionado explicitamente por el autor con plantilla de chat embebida); vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Zero (shafire) | 9B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en conversion; repo 0,0 GB |
| Qwen3.5-9B-Base | 9B | No disponible | No disponible en esta ficha | No disponible | Disponible en Hugging Face |
| AI Person Agent Zero (shafire) | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face (modelo companero) |
| SpectraMind-Q-Muse-Glimmer-1.5-30B (shafire) | 30B | No disponible | No disponible | No disponible | Disponible en Hugging Face |

La comparativa se limita a modelos del mismo autor y al checkpoint base, ya que no se dispone de datos de rendimiento de Agent Zero ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos GGUF no estan disponibles: el repositorio tiene 0,0 GB y el autor indica que los cuantizados estan en conversion. No es posible ejecutar el modelo en el momento de la consulta.
- No se ha ejecutado ninguna evaluacion de benchmarks; no hay evidencia publicada de rendimiento ni de calidad de las respuestas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion: inherente a un modelo de 9B sin evaluacion de fidelidad; el entrenamiento con persona puede reforzar respuestas con estilo pero no necesariamente mayor precision factual.
- Sesgos: no disponibles; no se documenta analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B-Base tiene su propia licencia que debe verificarse antes de produccion.
- Sin soporte confirmado de tool calling ni de razonamiento multi-paso verificado; las capacidades de agente son una intencion de diseno, no un hecho evaluado.
- El modelo se entreno sobre un dataset pequeno (2.110 ejemplos de entrenamiento), lo que limita la generalizacion fuera de las categorias cubiertas.
- La model card menciona etiquetas think del modelo base; no se ha verificado su comportamiento en este fine-tune.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/Agent-Zero-GGUF
- Paper de investigacion (en el repo): https://huggingface.co/shafire/Agent-Zero-GGUF/blob/main/Agent-Zero-Research-Paper.md
- TalkToAI Research: https://talktoai.org/research/
- Modelo companero AI Person Agent Zero: https://huggingface.co/shafire/AI-Person-Agent-Zero-GGUF
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Plataforma de entrenamiento SFT Studio: https://sftstudio.pro
- Proyecto TalkToAI: https://talktoai.org
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- Modelo relacionado SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF
