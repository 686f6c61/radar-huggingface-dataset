# Raven-Lab/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de traduccion especializado desarrollado por Raven-Lab (con model card heredada del repositorio original de Sankar-2910) que convierte jerga y abreviaturas de la generacion Z en ingles estandar. Se trata de un transformer decoder-only de estilo Llama con tan solo 29.653.568 parametros, 7 capas y una ventana de contexto de 384 tokens, disenado para inferencia local en dispositivos con recursos muy limitados.

El modelo resuelve un problema muy concreto: interpretar expresiones informales de internet (abreviaturas como "WYD", "tbh" u "omw", y slang contextual) y reescribirlas en ingles conversacional claro preservando el significado, la emocion y la actitud original. No es un asistente generalista ni pretende serlo; la propia model card lo define explicitamente como "un traductor especializado, no un asistente de proposito general".

Su relevancia actual radica en su huella minima (repositorio de 0,1 GB, unos 30 millones de parametros) y su licencia Apache 2.0, que permite integrarlo en aplicaciones moviles o edge sin coste de licencia. La version v3 se publica sobre la base de la v2, que introdujo una etapa de fine-tuning continuado con mejoras notables en un benchmark artesanal (del 80,2% al 92,4% en categorias puntuadas), aunque con resultados practicamente identicos en el benchmark de dataset held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Especificaciones adicionales de arquitectura segun la model card: 7 capas, hidden size de 448, 7 cabezas de atencion, 7 cabezas KV, intermediate size de 1.792, vocabulario de 8.000 tokens, tokenizer BPE a nivel de byte personalizado, y embeddings de entrada y cabeza de salida no compartidos (`tie_word_embeddings=False`).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama, extremadamente compacto: 7 capas con hidden size de 448 y 7 cabezas de atencion (una sola cabeza KV por capa, ya que cabezas y cabezas KV coinciden en numero). Emplea un tokenizer BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens, optimizado presumiblemente para el dominio del slang. Los pesos de embedding de entrada y de la cabeza de salida estan desacoplados.

El entrenamiento parte de un ajuste fino sobre el dataset `Sankar-2910/genz-to-english`. La version v2 introdujo una etapa de fine-tuning continuado orientada a mejorar abreviaturas comunes y slang contextual; la validacion de esa etapa muestra una reduccion notable en la perdida del conjunto curado (de 1,3334 a 0,2168) y una mejora mas moderada en el conjunto general (de 0,5268 a 0,5241), con una perdida combinada que baja de 0,9301 a 0,3704. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. La model card no menciona innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de abreviaturas de internet comunes (WYD, tbh, omw, ty, np) a ingles estandar.
- Reescritura de mensajes informales en ingles conversacional claro, preservando significado, emocion y actitud.
- Interpretacion de expresiones de la generacion Z y respuesta a preguntas sobre su significado.
- Procesamiento de parrafos cortos y mensajes de redes sociales (hasta 384 tokens de contexto).
- Traduccion de un solo turno (single-turn); no esta disenado para conversacion multi-turno.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Monolingue: unicamente ingles.

## Casos de uso

- Moderacion de contenido en foros y redes sociales: el modelo puede normalizar mensajes con jerga a ingles estandar antes de pasarlos a un clasificador de toxicidad o a un sistema de revision, gracias a su baja latencia (4,7 ms por prompt en lotes de 32).
- Accesibilidad e internacionalizacion: integrado como preprocesador en un pipeline de traduccion, convierte el slang en ingles claro antes de enviarlo a un motor de traduccion a otros idiomas, reduciendo errores por terminos informales.
- Atencion al cliente en canales sociales: normaliza los mensajes informales de usuarios jovenes para que un agente o un sistema de tickets los entienda, sin necesidad de un LLM grande.
- Analitica de sentimiento y opinion: al eliminar el slang y preservar la polaridad (categoria "Polarity" con 90% de acierto en el benchmark artesanal), mejora la precision de modelos de analisis de sentimiento aplicados a texto de redes sociales.
- Aplicaciones moviles y edge: con unos 30 millones de parametros y un repositorio de 0,1 GB, cabe en telefonos de gama media; la demo de la v2 reporta menos de 50 ms de latencia en un dispositivo con 4 GB de RAM ejecutando otras apps en segundo plano.
- Herramientas educativas o de soporte para padres y docentes: permite consultar el significado de expresiones que no se comprenden, mediante preguntas directas del tipo "que significa X".
- Prototipado e investigacion en modelos compactos: sirve como banco de pruebas para experimentos de ajuste fino en dominios muy especializados con recursos minimos.

## Benchmarks y rendimiento

Benchmark artesanal (tasa de aprobacion por categoria, v1 frente a v2):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Desbordamiento | 1 | 100% | 100% |
| Parrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservacion de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Slang | 34 | 91% | 88% |
| **Total categorias puntuadas** | — | **80,2%** | **92,4%** |

Benchmark sobre dataset held-out:

| Metrica | v1 | v2 |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Slang residual en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia (batch de 32) | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el fine-tuning de la v2:

| Metrica de validacion | Antes | Checkpoint seleccionado |
|---|---:|---:|
| Perdida de validacion general | 0,5268 | 0,5241 |
| Perdida de validacion curada | 1,3334 | 0,2168 |
| Perdida de validacion combinada | 0,9301 | 0,3704 |

La propia model card advierte de que el benchmark artesanal mide reglas de evaluacion por categoria y no debe interpretarse como una precision universal de traduccion; ademas, el exact match es estricto y una traduccion valida puede marcarse como incorrecta si difiere en redaccion de la referencia. El conjunto de validacion curado contenia solo 82 ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 120 MB de pesos); en fp16 rondaria los 60 MB. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU sin problema. Una RTX 4090 o A100 estarian enormemente infrautilizadas.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una GPU integrada; tambien en telefonos moviles.
- Opciones de despliegue: transformers (libreria oficial), text-generation-inference (tag `text-generation-inference` presente) y endpoints compatibles. No se documentan variantes GGUF para llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 4,7 ms por prompt con batch de 32 segun el benchmark held-out; la demo movil de la v2 reporta menos de 50 ms de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 | Traduccion de slang Gen Z a ingles | Apache 2.0 | Hugging Face |
| Modelos de traduccion genericos (p. ej. Helsinki-NLP opus-mt-en-*) | 70-300 M | 512-1024 | Traduccion entre idiomas estandar | MIT / CC-BY | Hugging Face |
| LLM generalistas pequenos (p. ej. TinyLlama, Qwen2.5-0.5B) | 0,5-1,1 B | 2.048-32.768 | Proposito general, incluida reescritura | Apache 2.0 | Hugging Face |

No se dispone de comparaciones directas publicadas con modelos especializados en traduccion de slang. Frente a un LLM generalista pequeno, GenZ Translator v3 ofrece una huella 15-30 veces menor y una latencia muy inferior, a costa de una ventana de contexto de solo 384 tokens y de carecer de capacidades generales. Frente a los modelos opus-mt de traduccion, esta especializado en un unico par (slang Gen Z a ingles estandar) en lugar de pares de idiomas.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (384 tokens): no admite conversaciones largas ni documentos extensos.
- Solo procesa ingles; el texto con mezcla de idiomas esta explicitamente entre sus limitaciones conocidas.
- Dificultades documentadas con ortografias inusuales, caracteres repetidos, URLs y preservacion de todos los detalles del texto de entrada.
- El exact match en el dataset held-out es bajo (14,5%), lo que indica que la redaccion de salida varia considerablemente respecto a las referencias; el token F1 (0,699) sugiere solapamiento lexical razonable pero no garantiza correccion semantica.
- Resultados del benchmark artesanal poco fiables como metrica universal: algunas categorias tienen muy pocos ejemplos (1, 5, 7, 8, 10, 11) y el conjunto curado de validacion solo contenia 82 ejemplos.
- Riesgo de alucinacion en preguntas de significado sobre slang poco comun o regional, o que haya evolucionado tras el entrenamiento.
- No es un asistente general: no debe usarse para conversacion, codigo, matematicas ni recuperacion de conocimiento.
- No se documentan sesgos especificos, pero al entrenarse sobre jerga de internet puede heredar sesgos presentes en ese tipo de texto.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con la obligacion habitual de conservar el aviso de licencia y de atribucion.
- La model card del repositorio `Raven-Lab/genz-translator-v3` referencia el repositorio `Sankar-2910/genz-translator` y la demo de la v2; conviene verificar que los pesos publicados bajo el ID de Raven-Lab corresponden efectivamente a la version descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raven-Lab/genz-translator-v3
- Repositorio referenciado en la model card: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arxiv:2302.13971): https://arxiv.org/abs/2302.13971
