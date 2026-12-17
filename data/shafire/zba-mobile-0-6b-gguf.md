# shafire/ZBA-Mobile-0.6B-GGUF

## Resumen

ZBA Mobile 0.6B es un ajuste fino del modelo Qwen/Qwen3-0.6B orientado a tareas sinteticas de "Zero Boundary Algebra" (ZBA), un formalismo propietario de investigacion desarrollado por Shafaet Brady Hussain (TalkToAI Research). El modelo aplica operaciones de espejo y reinicio sobre estados etiquetados y clasifica rutas a partir de campos de contexto, tareas muy acotadas que el autor evalua con prompts de formato corto. Se distribuye en formato GGUF cuantizado (Q4_K_M y Q3_K_M mixto) para inferencia local con llama.cpp.

El ajuste se realizo mediante LoRA de rango 16 sobre las proyecciones query, value, attention output y MLP down de las 28 capas del modelo base, con 5.505.024 parametros entrenables y tres pasadas supervisadas sobre 4.032 ejemplos generados. El objetivo declarado es un modelo de investigacion compacto, en ingles, que quepa en dispositivos de gama baja.

Su relevancia es limitada fuera de ese nicho: los propios resultados del autor muestran un rendimiento fragil ante reformulaciones (74/120 y 76/160 con redacciones alternativas frente a 120/120 y 160/160 con el formato original), y el modelo no ha demostrado capacidades generales de razonamiento ni seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA rango 16 |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados por el autor; contexto nativo de Qwen3-0.6B no disponible en la informacion |
| Tipos de cuantizacion | GGUF Q4_K_M y Q3_K_M mixto (con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamano de los ficheros: Q4_K_M 396,7 MB; Q3_K_M mixto 318,7 MB. Tamano del repo en el Hub: 0,7 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only, y aplica actualizaciones LoRA de rango 16 en las proyecciones query, value, attention output y MLP down de las 28 capas, con 5.505.024 parametros entrenables. El entrenamiento consistio en tres pasadas supervisadas sobre 4.032 ejemplos generados, con 244 prompts de desarrollo separados, realizado en una Kaggle Tesla T4. Se usaron las etiquetas objetivo originales y se retuvieron todas las respuestas validas, motivado por un estudio previo del autor ("SpectraMind Q recursive study").

El GGUF incluye pesos, tokenizador y una plantilla de chat de respuesta directa. No requiere adaptador ni conexion de red tras la descarga. El autor recomienda contexto de 2.048 tokens, temperatura 0, conversacion nueva, plantilla embebida y sin mensaje de sistema personalizado. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Aplicacion de operaciones "mirror" y "reset" sobre estados ZBA con formato corto (polaridad, profundidad, evidencia).
- Clasificacion de rutas (STOP, RESET, LOCAL, SYNC) a partir de campos de contexto proporcionados.
- Recuperacion de posibles factores de dos productos (tarea "born fractions").
- Generacion de texto en ingles con plantilla de chat de respuesta directa.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso general, vision, audio ni modo thinking.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Evaluacion de investigacion en el formalismo ZBA: el modelo sirve como banco de pruebas para estudiar si un LM pequeno puede aprender operaciones simbolicas definidas por reglas, comparando su comportamiento con el Qwen3-0.6B base.
- Clasificacion de rutas en pipelines experimentales: dado un contexto con campos de evidencia, profundidad y modo, el modelo emite una de cuatro etiquetas; util solo si el esquema de campos coincide exactamente con el entrenado.
- Pruebas de sensibilidad a reformulaciones: el autor publica evaluaciones con redacciones alternativas, por lo que el modelo puede usarse para medir robustez ante variaciones de prompt en tareas sinteticas.
- Inferencia local en hardware modesto: al ocupar menos de 400 MB en Q4_K_M, permite ejecutar experimentos en CPU o GPU de gama baja con llama.cpp sin dependencias de red.
- Educacion sobre cuantizacion GGUF: sirve como ejemplo practico de comparacion entre Q4_K_M y Q3_K_M mixto en terminos de tamano y exactitud en tareas acotadas.
- Prototipado de asistentes de dominio cerrado: con plantilla de chat embebida y temperatura 0, puede integrarse en demos de respuesta directa, siempre que las consultas se limiten al formato entrenado.

## Benchmarks y rendimiento

Resultados internos publicados por el autor (tareas sinteticas, 824 prompts con reformulaciones de 280 casos, limite de salida de 24 tokens):

| Metrica | Q4_K_M | Q3_K_M mixto |
|---|---:|---:|
| Estados (formato original) | 120/120 | 117/120 |
| Rutas (formato original) | 160/160 | 159/160 |
| Estados reformulados | 74/120 | 83/120 |
| Rutas reformuladas | 76/160 | 85/160 |
| Todas las Q validas | 35/40 | 34/40 |
| Born fractions | 22/60 | 15/60 |
| Ambos modos correctos | 13/13 | 12/13 |
| Ambos modos reformulados | 1/13 | 1/13 |
| STOP recall | 52/52 | 52/52 |
| STOP reformulado | 0/52 | 0/52 |

Control con instrucciones completas y gramatica de salida restringida: Qwen3-0.6B base obtuvo 13/120 en estados y 82/160 en rutas; el Q4 ajustado obtuvo 106/120 y 149/160. El autor advierte que estas cifras miden solo el rendimiento en esos formatos y reglas, y que no se han establecido razonamiento general, seguridad ni ventaja cuantica.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para Q4_K_M (396,7 MB de fichero) y Q3_K_M mixto (318,7 MB); la memoria en tiempo de ejecucion supera el tamano del fichero.
- GPU recomendadas: no se especifican; el autor verifico el modelo en un PC Windows con backends de GPU y CPU. El entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, por el tamano reducido, aunque no se publican mediciones concretas por modelo de GPU.
- Opciones de despliegue: llama.cpp con cliente de chat compatible con Qwen3; el repo incluye plantilla de chat embebida. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que RAM en telefono, latencia, consumo energetico y compatibilidad con apps no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZBA-Mobile-0.6B-GGUF | 596 M | 2.048 recomendados | 120/120 y 160/160 en formato original; 74/120 y 76/160 reformulado | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en la informacion | 13/120 y 82/160 en control con gramatica restringida | Apache 2.0 | Hugging Face |
| ZBA-1.7B-GGUF (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Fragilidad ante reformulaciones: el rendimiento cae de 120/120 a 74/120 en estados y de 160/160 a 76/160 en rutas al cambiar la redaccion; el recall de STOP reformulado es 0/52.
- El Q3_K_M mixto puede inventar atributos personales en conversacion; el autor lo califica como experimento especifico de tarea.
- El modelo solo lee los campos que se le proporcionan: no inspecciona dispositivos, no realiza sincronizaciones, no aplica control de acceso ni certifica decisiones.
- Evaluacion sobre tareas sinteticas correlacionadas; no se ha establecido razonamiento general, seguridad ni ventaja cuantica.
- Solo ingles; sin soporte multilingue documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion general.
- Sin datos de sesgos, alucinacion en dominios abiertos, latencia ni consumo en dispositivos moviles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Working paper (PDF): https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/zero-boundary-algebra-small-language-models.pdf
- Materiales de evaluacion: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/ZBA-evaluation.zip
- Modelo 1.7B del mismo autor: https://huggingface.co/shafire/ZBA-1.7B-GGUF
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- Estudio previo SpectraMind Q: https://doi.org/10.5281/zenodo.25304887
- Referencia ZBA 1.1: https://github.com/ResearchForumOnline/research/tree/mai
