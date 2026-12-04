# Pratham804/v32-sft-merged

## Resumen

v32-sft-merged es un ajuste fino supervisado (SFT) del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario Pratham804 (Pratham Agrawal). Su proposito es muy concreto: limpiar transcripciones de dictado, anadiendo puntuacion, corrigiendo gramatica, insertando saltos de parrafo y estructura de listas, y eliminando muletillas, arranques falsos y frases repetidas, sin reformular ni elevar el registro del texto original. No es un modelo de proposito general, sino un "pulidor" de dictado especializado.

Tecnicamente es un modelo de 421,6 millones de parametros (algo mas que los 350 M nominales del base, por la fusion de embeddings entrenables del adaptador LoRA) derivado de la arquitectura LFM2 de Liquid AI. El ajuste se realizo con LoRA de rango 128 e embeddings entrenables durante una epoca sobre 8.270 pares equilibrados en ocho niveles de dificultad. El checkpoint publicado es la fusion completa (merged) de esos pesos, en formato safetensors y con la libreria PEFT como referencia.

Su relevancia es acotada pero clara: demuestra que un modelo de menos de 500 M de parametros puede resolver con alta fiabilidad (96,6 % de aprobados en el banco de pruebas del autor) una tarea de postprocesado de voz a texto, lo que lo hace candidato a ejecutarse en local o en el borde. No obstante, el propio autor advierte que las metricas provienen de un evaluador casero y de un banco de pruebas de tamano reducido, por lo que deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (modelo base LiquidAI/LFM2.5-350M); ajuste fino con LoRA fusionado |
| Parametros totales | 421.592.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria PEFT, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de la familia LFM2 de Liquid AI. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 128, incluyendo embeddings entrenables, durante una sola epoca sobre 8.270 pares de entrenamiento equilibrados en ocho niveles (tiers) de dificultad. El resultado se fusiono en un checkpoint completo, que es el que se publica. El repositorio ocupa 1,7 GB, coherente con un modelo de ~420 M de parametros en precision de 16 bits junto con los artefactos de PEFT.

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La innovacion principal no es arquitectonica sino de especializacion: el entrenamiento esta disenado para preservar la fidelidad del texto (prohibir reformulaciones y sustituciones de vocabulario) mientras se normaliza la forma. El autor indica que la inferencia debe hacerse con un unico mensaje de sistema y un unico turno de usuario, sin ejemplos few-shot, y que el mensaje de sistema debe prohibir explicitamente la reformulacion y la sustitucion de vocabulario.

## Capacidades

- Limpieza de transcripciones de dictado: puntuacion, mayusculas, gramatica y separacion en parrafos.
- Eliminacion de muletillas, arranques falsos y frases repetidas.
- Estructuracion en listas (listificacion), aunque el propio autor senala que esta capacidad no esta medida de forma fiable.
- Preservacion de fidelidad: no reformula ni eleva el registro del texto de entrada.
- Manejo de entradas de distinta longitud: el banco de pruebas incluye dictados de hasta 345 palabras (p50 de 55, p90 de 145).
- Comportamiento tipo "noop": devuelve el texto sin cambios cuando ya esta correcto (8/8 en el nivel correspondiente del banco).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Postprocesado de dictado en aplicaciones de notas de voz: el modelo recibe la transcripcion cruda de un ASR y devuelve texto puntuado y estructurado, manteniendo las palabras originales del usuario.
- Integracion en pipelines de voz a texto para profesionales (medicos, abogados, periodistas): tras el reconocimiento automatico, el pulidor normaliza el texto antes de archivarlo, con la ventaja de ejecutarse en local por su reducido tamano.
- Correccion de correos y mensajes dictados: convierte un flujo de palabras sin puntuar en parrafos legibles sin cambiar el tono ni el vocabulario del autor.
- Preprocesado de datasets de transcripcion: limpieza por lotes de transcripciones antes de usarlas para anotacion o entrenamiento, aprovechando el nivel "noop" para no alterar textos ya correctos.
- Asistentes de accesibilidad: ayuda a personas que dictan en lugar de teclear, produciendo texto publicable sin reescritura semantica.
- Herramientas de edicion integradas en el navegador o en el escritorio: con ~420 M de parametros, el modelo puede desplegarse en equipos de consumo y ofrecer latencia baja para limpiar cada dictado en el momento.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del evaluador propio del autor (V32, ocho ejes), recalculado sobre las salidas en crudo. No son comparables con benchmarks estandar como MMLU o HumanEval, que no se han publicado.

| Metrica | Resultado |
|---|---|
| Aprobados en el banco V32 | 86/89 (96,6 %) |
| Puntuacion compuesta | 0,994 |
| Media macro por nivel | 0,86 |
| Nivel long | 16/16 |
| Nivel noop | 8/8 |
| Nivel correction | 12/12 |
| Nivel very_long | 12/12 |
| Nivel repetition | 14/14 |
| Nivel medium | 13/14 |
| Nivel fidelity | 11/12 |
| Nivel structure | 0/1 (muestra demasiado pequena para medir) |

El banco de pruebas son dictados reales reservados, disjuntos de la fuente de entrenamiento, con p50 de 55 palabras, p90 de 145 y maximo de 345. El autor compara con una version anterior (V30: 54/60 sobre un banco mas facil, p90 de 94 palabras) y advierte que las suites no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,9 GB solo para pesos (421,6 M de parametros); en fp32, unos 1,7 GB. Con overhead de runtime, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien tarjetas de 4-8 GB. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas recientes, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (metodo indicado por el autor); llama.cpp u Ollama requeririan conversion a GGUF, que no se publica en el repo; vLLM y TGI son viables si se sirve el checkpoint en safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pratham804/v32-sft-merged | 421,6 M | no disponible | Pulido de dictado especializado | lfm-open-license-v1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M | ~350 M | no disponible | Modelo base de proposito general | lfm-open-license-v1.0 | Hugging Face |
| Modelos de correccion gramatical tipo GECToR/T5-small | 60-250 M | variable | Correccion gramatical | variable (a menudo MIT/Apache) | Hugging Face |

La comparacion con alternativas genericas de correccion gramatical es solo orientativa: no se dispone de datos de rendimiento comparables entre ellas y este modelo, ya que las metricas del autor usan un evaluador propio. Frente al modelo base LFM2.5-350M, la diferencia es la especializacion en la tarea de pulido y la restriccion explicita de no reformular.

## Limitaciones y advertencias

- El nivel de estructura y listas solo cuenta con un elemento en el banco de pruebas; la listificacion no esta medida de forma fiable.
- Los fallos residuales documentados son deriva en la banda de longitud y una division de parrafo omitida.
- Las metricas (96,6 %, compuesta 0,994) provienen de un evaluador casero y un banco de pruebas reducido; no equivalen a benchmarks estandar y deben interpretarse con cautela.
- No se declaran los idiomas soportados; el entrenamiento parece orientado al ingles, por lo que el rendimiento en castellano es desconocido.
- No se documenta la longitud de contexto; entradas muy largas pueden degradarse.
- Riesgo de alucinacion o de alterar el texto pese a la instruccion de no reformular, especialmente en entradas atipicas o fuera de distribucion.
- La licencia lfm-open-license-v1.0 impone condiciones especificas para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- El modelo no esta avalado por Liquid AI y es una modificacion de un tercero; no hay garantias de soporte ni mantenimiento.
- No se publican pesos en GGUF ni cuantizaciones, lo que limita el despliegue en herramientas como Ollama sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Pratham804/v32-sft-merged
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/liquidai/LFM2.5-350M/raw/main/LICENSE
