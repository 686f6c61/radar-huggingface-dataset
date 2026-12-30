# SomeSong/genix-1.1-math

## Resumen

Genix-1.1-math es un adaptador LoRA de especializacion matematica publicado por el usuario SomeSong sobre el modelo base google/gemma-3-4b-it. No se trata de un modelo entrenado desde cero: los pesos completos de Gemma 3 de 4.000 millones de parametros se heredan de Google y el adaptador anade unas 29,8 millones de proyecciones entrenables de atencion y MLP. El repositorio se publica con la libreria PEFT y licencia Gemma.

La especializacion se construyo con 11.497 pares de instrucciones de matematica (555 en indonesio y 10.942 en ingles) repartidos en tres niveles de dificultad —facil, medio y dificil— que cubren desde aritmetica y ecuaciones lineales hasta derivadas parciales, eigenvalues, EDO, series de Taylor, combinatoria y ecuaciones diofanticas. La salida se fuerza a un razonamiento paso a paso que termina en una respuesta dentro de etiquetas de caja (`\boxed{}`), una convencion propia de evaluacion de matematicas.

Es relevante ahora porque ejemplifica el patron actual de especializacion barata sobre modelos abiertos: un adaptador pequeno, entrenado en una unica Tesla T4 de 15,64 GB en Google Colab, que reutiliza la base de Gemma 3 y su ventana de contexto en lugar de financiar un preentrenamiento completo. La model card advierte explicitamente de que no es un modelo de 5B o de un billon de tokens desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3 transactional) como modelo base, con adaptador LoRA (PEFT) sobre proyecciones de atencion y MLP |
| Parametros totales | No disponible de forma explicita en la model card; el modelo base google/gemma-3-4b-it indica 4B en su denominacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento LoRA se realizo con secuencia de 1024 tokens |
| Tipos de cuantizacion | No disponible (el autor solo documenta inferencia en bf16) |
| Idiomas soportados | Indonesio e ingles (corpus de entrenamiento: 555 pares en indonesio, 10.942 en ingles) |
| Licencia | Gemma |
| Formato de pesos | Adaptador PEFT (LoRA) sobre el modelo base en safetensors de Hugging Face; el autor no documenta GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango r=16, alpha=32 y dropout 0,05 aplicado sobre 238 proyecciones de atencion y MLP de language modeling del modelo base google/gemma-3-4b-it en bf16, lo que da unos 29,8 millones de parametros entrenables. El entrenamiento se ejecuto en una NVIDIA Tesla T4 de 15,64 GB a traves de la CLI de Google Colab, con pico de VRAM de aproximadamente 10,3 GB, longitud de secuencia 1024, gradient checkpointing, optimizador AdamW, learning rate coseno de 1,5e-4, 240 pasos y acumulacion de gradiente de 8. El formato de chat sigue los turnos de Gemma 3 con un prompt de sistema de "experto en matematicas" que exige razonamiento paso a paso y una respuesta final en `\boxed{}`.

El corpus de SFT se organizo en tres niveles: facil (4.407 pares: aritmetica, fracciones, porcentajes, ecuaciones lineales, geometria basica, medias y problemas de palabras, con fuentes como GSM8K, MATH nivel 1-2 y un generador verificado con SymPy); medio (3.345 pares: cuadraticas, sistemas 2x2, derivadas, integrales definidas, series, logaritmos, probabilidad y determinantes, con fuentes como MATH nivel 3, MetaMathQA, Paul's Online Math Notes y el generador SymPy); y dificil (3.745 pares: derivadas parciales, eigenvalues, EDO, series de Taylor, aritmetica modular, combinatoria y ecuaciones diofanticas, con fuentes como MATH nivel 4-5, NuminaMath-CoT, MML Book, NIST DLMF y el generador SymPy). Ademas se incorporaron 306 documentos de explicacion de formulas extraidos de 19 repositorios de GitHub y 20 sitios web de formulas, con trazabilidad de `source_url` y licencia por registro. Los problemas generados con SymPy se verificaron simbolicamente mediante sustitucion o simplificacion antes de incluirlos. Las licencias presentes en el corpus son MIT, Apache-2.0, BSD-3-Clause, CC BY-SA 4.0, CC0-1.0, dominio publico y sitios educativos o de referencia. Se reservaron 510 pares como conjunto de evaluacion. No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con la respuesta final cerrada en etiquetas de caja `\boxed{}`.
- Resolucion de problemas de aritmetica, fracciones, porcentajes, ecuaciones lineales y cuadraticas, sistemas 2x2, derivadas, integrales definidas, series, logaritmos, probabilidad y determinantes.
- Temas de nivel avanzado: derivadas parciales, eigenvalues, ecuaciones diferenciales ordinarias, series de Taylor, aritmetica modular, combinatoria y ecuaciones diofanticas.
- Capacidad multilingue limitada al indonesio y el ingles, con fuerte desequilibrio hacia el ingles (95,2 por ciento de los pares).
- Hereda la interfaz multimodal de Gemma 3 4B IT, aunque el adaptador solo se entreno sobre tareas matematicas de texto.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- No se documenta modo de razonamiento explicito con etiquetas think ni capacidad de audio.

## Casos de uso

- Tutoria matematica en indonesio e ingles: el modelo genera soluciones paso a paso con respuesta final en `\boxed{}`, adecuado para generar ejercicios resueltos y comprobar la respuesta de forma automatica con un parser de caja.
- Generacion de datos sinteticos de matematicas: sirve para crear pares pregunta-respuesta en niveles facil, medio y dificil a bajo coste, reutilizando el esquema de entrenamiento del autor para ampliar corpus posteriores.
- Correccion automatizada de respuestas cortas: la convencion `\boxed{}` simplifica la extraccion y comparacion exacta de resultados simbolicos o numericos en pipelines de evaluacion.
- Refuerzo de calculo en aplicaciones educativas: el modelo cubre desde aritmetica basica hasta ecuaciones diferenciales, por lo que un unico checkpoint sirve para distintos niveles escolares y universitarios.
- Generacion de explicaciones de formulas: puede redactar explicaciones a partir de problemas del corpus, reproduciendo el estilo de los 306 documentos de referencia recopilados.
- Prototipos de investigacion sobre especializacion LoRA: su configuracion (r=16, alpha=32, 238 proyecciones, T4 de 15 GB) sirve como plantilla reproducible de bajo coste para fine-tuning sobre Gemma 3 4B IT.
- Evaluacion comparativa de razonamiento matematico: al tener 510 pares reservados por nivel, resulta util como banco de pruebas de exact-match por dificultad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `eval/eval_report.json` para la precision exact-match del conjunto reservado por nivel (facil, medio y dificil), pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- El adaptador LoRA es pequeno (repositorio de 0,0 GB segun Hugging Face) pero requiere cargar siempre el modelo base google/gemma-3-4b-it completo en bf16.
- En bf16, con 4B de parametros, la inferencia necesita del orden de 8 a 10 GB de VRAM solo para pesos, sin contar cache KV; el autor registra un pico de 10,3 GB durante el entrenamiento con gradient checkpointing y secuencia de 1024.
- El autor valido el entrenamiento en NVIDIA Tesla T4 de 15,64 GB; es esperable que quepa en tarjetas de consumo de 16 GB o mas (por ejemplo una RTX 4080 o 4090), aunque no se han publicado mediciones de latencia ni de throughput.
- Para inferencia en tarjetas mas pequenas seria necesario cuantizar la base, alternativa no documentada por el autor; tampoco se ofrece un GGUF listo para llama.cpp u Ollama.
- Opciones de despliegue: carga estandar con Transformers y PEFT siguiendo el ejemplo de la model card; el uso con vLLM, TGI o servidores multimodales no esta documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SomeSong/genix-1.1-math | Base 4B + LoRA de ~29,8M entrenables | No disponible | Sin cifras publicadas; evaluacion exact-match por tiers en `eval_report.json` | Gemma | Adaptador PEFT en Hugging Face; requiere aceptar la licencia gated de Gemma 3 |
| google/gemma-3-4b-it | 4B | No disponible en la informacion | Modelo base generalista; es el punto de partida del adaptador | Gemma | Modelo gated en Hugging Face |
| SomeSong/genix-1-looped | Qwen2.5-0.5B | No disponible | Especialista en Three.js, no en matematicas; referencia interna de la saga Genix | No disponible | No disponible en la informacion |
| MetaMathQA y otros SFT de matematicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No disponemos de datos de benchmarks que permitan comparar rendimiento numerico del adaptador frente a alternativas; la comparacion debe limitarse a parametros, contexto y licencia.

## Limitaciones y advertencias

- Dependencia obligatoria del modelo base: google/gemma-3-4b-it es un modelo gated y el usuario debe aceptar la licencia Gemma y autenticarse antes de cargar los pesos.
- Licencia Gemma: las restricciones de uso comercial no son las de una licencia permisiva estandar y deben revisarse antes de un despliegue en produccion.
- La evaluacion mediante exact-match sobre `\boxed{}` favorece respuestas simbolicas o numericas cortas; las explicaciones largas de demostraciones no se califican automaticamente y pueden ocultar errores de razonamiento.
- La model card afirma que los pares vistos durante esta ejecucion son un subconjunto del corpus completo de 11.497 pares, de modo que el entrenamiento continua pendiente y la precision puede mejorar.
- La cobertura en indonesio es marginal (555 pares frente a 10.942 en ingles), por lo que el rendimiento en ese idioma sera previsiblemente inferior y no esta cuantificado.
- Riesgo de alucinacion en pasos intermedios de problemas de nivel dificil: no consta verificacion automatica de las cadenas de razonamiento generadas en inferencia, solo de los problemas de entrenamiento generados con SymPy.
- El modelo base es multimodal, pero no hay evidencia de que el adaptador conserve capacidades de vision tras el fine-tuning.
- No se documentan sesgos especificos, pero el desequilibrio de idiomas y de fuentes (mayoria de sitios tecnicos en ingles) induce sesgo hacia convenciones anglosajonas de notacion.
- No hay datos de latencia, throughput ni cuantizacion, lo que dificulta la planificacion de despliegues con restricciones de memoria o de tiempo de respuesta.
- Repositorio recien creado (30 de diciembre de 2026), con 0 descargas y 0 likes: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SomeSong/genix-1.1-math
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Sodio anterior de la linea Genix: https://huggingface.co/SomeSong/genix-1-looped
- Manifest de fuentes y dataset: `SOURCES_AND_DATASET.md` (referenciado en la model card, https://huggingface.co/SomeSong/genix-1.1-math/blob/main/SOURCES_AND_DATASET.md)
- Informe de evaluacion: `eval/eval_report.json` (referenciado en la model card, https://huggingface.co/SomeSong/genix-1.1-math/blob/main/eval/eval_report.json)
