# nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2 Lite es una cuantizacion GGUF de precision mixta de 29,40 GB del modelo NemoChonk Nano 95B-A7B Preview de Mistral AI, publicada por Nived Rajendran (nivhypyr). Se trata de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) con 95.000 millones de parametros totales y 7.000 millones activos por token, orientado a generacion de texto conversacional y tareas de codigo, razonamiento y contexto muy largo.

La ficha del autor destaca dos aspectos diferenciales: una ventana de contexto nominal de 1,05M tokens (el limite arquitectonico real es de 1.048.576 posiciones) y la inclusion de una cabeza de prediccion multi-token (MTP) de 1,13 GB que permite decodificacion especulativa. El paquete completo pesa 29,40 GB, una reduccion significativa frente a la version Contour C2 Regular de 38,80 GB, y esta pensado para ejecutarse en hardware de Apple Silicon de 64 GB, donde el autor reporta menos de 30 GB de memoria de proceso maxima.

La relevancia actual de esta publicacion radica en que demuestra que una cuantizacion agresiva de un MoE de 95B puede mantener un rendimiento competitivo en benchmarks de codigo (154 de 164 en HumanEval+) y de contexto largo, con un throughput de 76,37 tokens/s en M5 Max, lo que abre la puerta a ejecutar modelos de esta escala en portatiles de gama alta sin GPU dedicada de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en la familia Mistral/NemoChonk; incluye cabeza MTP de prediccion multi-token |
| Parametros totales | 95B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | 7B (segun el identificador del modelo base; recuento no verificado) |
| Longitud de contexto | 1.048.576 posiciones (limite arquitectonico; la ficha del autor cita ~1,05M) |
| Tipos de cuantizacion | GGUF de precision mixta (mixed-precision); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es NemoChonk Nano 95B-A7B Preview, un MoE de la familia Mistral 5 con 95B parametros totales y 7B activos. Esta cuantizacion GGUF de precision mixta conserva la cabeza de prediccion multi-token (MTP) de 1,13 GB, que actua como mecanismo de decodificacion especulativa para acelerar la generacion. La ficha del autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO al modelo base.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion de precision mixta que reduce el peso a 29,40 GB frente a los 38,80 GB de la version C2 Regular, manteniendo la cabeza MTP integrada. No se dispone de informacion sobre los detalles del proceso de cuantizacion (metodo, bit-widths por capa, calibration set).

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto de hasta 1.048.576 posiciones.
- Razonamiento de contexto largo: el autor reporta una prueba sintetica con 1.044.464 tokens de entrada en la que el modelo acerto 3 de 3 hechos y 3 de 3 calculos (tiempo de lectura del prompt: 50,5 minutos).
- Generacion de codigo: 154 de 164 tareas superadas en el conjunto completo de HumanEval+.
- Construccion de agentes y herramientas: en la demo "Small Hours", el modelo escribio un juego web completo en OpenCode offline a partir de especificaciones y tests ocultos, consumiendo hasta 260.221 tokens de contexto en 53 minutos; tambien genero un planificador de rutas funcional que redujo una ruta de 24 paradas de 1.400 a 430.
- Razonamiento matematico y de conocimiento: resultados parciales de subsets en GPQA Diamond, GSM8K e IFEval (valores concretos en la seccion de benchmarks).
- Decodificacion especulativa mediante la cabeza MTP integrada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion sobre repositorios extensos: con 1.048.576 tokens de contexto, el modelo puede cargar ficheros, tests y documentacion de un proyecto completo y generar codigo coherente con el conjunto, como demuestra la demo de OpenCode en la que resolvio especificaciones con tests ocultos.
- Generacion de aplicaciones web a partir de especificaciones: el caso "Small Hours" muestra la construccion de un juego completo con reglas, interfaz y pruebas en una sola sesion de agente, adecuado para prototipado rapido offline en portatil.
- Analisis de documentos tecnicos muy largos: la prueba sintetica con mas de un millon de tokens confirma la capacidad de recuperar hechos concretos y realizar calculos sobre entradas de ese tamano.
- Optimizacion de rutas y problemas combinatorios: el planificador de rutas generado por el modelo redujo una ruta de 24 paradas de 1.400 a 430 unidades, util para prototipar herramientas de logistica.
- Evaluacion y benchmarking local en Apple Silicon: al caber en 64 GB de memoria unificada con menos de 30 GB de proceso, sirve para entornos de investigacion sin GPU dedicada, con throughput de 76,2 tokens/s.
- Automatizacion de tareas de agente multi-paso: la combinacion de contexto largo y generacion de codigo permite flujos de agente que editan ficheros, ejecutan tests y reparan errores en iteraciones sucesivas.
- Atencion al cliente o asistencia tecnica conversacional: la etiqueta "conversational" y el pipeline text-generation lo habilitan para dialogos multi-turno, aunque sin datos de idiomas ni de tool calling confirmados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---:|---|
| HumanEval+ (conjunto completo) | 154 de 164 tareas | Superado |
| GPQA Diamond | no disponible (solo subsets) | El autor indica cobertura parcial |
| GSM8K | no disponible (solo subsets) | El autor indica cobertura parcial |
| IFEval | no disponible (solo subsets) | El autor indica cobertura parcial |
| Contexto sintetico | 1.044.464 tokens de entrada; 3/3 hechos y 3/3 calculos | Lectura del prompt: 50,5 minutos |
| Throughput (M5 Max 64 GB, 4K, 3 pruebas) | 76,37 tokens/s con MTP off; media 76,2 tokens/s | Memoria de proceso maxima < 30 GB |
| Demo agente "Small Hours" | 53 minutos, hasta 260.221 tokens de contexto | Construccion completa en OpenCode offline |

El autor indica que los resultados de GPQA Diamond, GSM8K e IFEval cubren subsets y no publica valores agregados en la informacion disponible. No hay comparaciones numericas con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero GGUF pesa 29,40 GB (incluye la cabeza MTP de 1,13 GB). El autor reporta menos de 30 GB de memoria de proceso maxima en tres pruebas de 4K sobre un M5 Max de 64 GB.
- GPU recomendadas: Apple Silicon con 64 GB de memoria unificada (M5 Max, segun las pruebas del autor); para inferencia en GPU discreta se requiere al menos ~30 GB de VRAM, aunque no se proporcionan datos de rendimiento.
- GPU consumer: cabe en tarjetas con 32 GB o mas de VRAM; no disponible el rendimiento medido en RTX 4090 u otras consumer.
- Opciones de despliegue: llama.cpp (formato GGUF, etiqueta "llama.cpp"), compatible con endpoints. Otros motores (vLLM, Ollama, TGI) no confirmados.
- Latencia y throughput: 76,37 tokens/s en M5 Max 64 GB con MTP off (media de tres pruebas de 4K); 50,5 minutos para leer un prompt de 1.044.464 tokens. No se reporta velocidad con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contour C2 Lite 95B-A7B | 95B totales / 7B activos | 1.048.576 | 154/164 HumanEval+; 76,37 tok/s en M5 Max | mistral-5-ecosystem-open-weight-license | GGUF, 29,40 GB |
| Contour C2 Regular 95B-A7B | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | GGUF, 38,80 GB |
| Contour C1 95B-A7B | 95B totales / 7B activos | no disponible | no disponible | no disponible | GGUF |
| NemoChonk Nano 95B-A7B Preview (base) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Pesos originales de Mistral AI |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada. Las entradas de la tabla se basan unicamente en lo indicado en la ficha y en los enlaces del autor.

## Limitaciones y advertencias

- Los datos de GPQA Diamond, GSM8K e IFEval provienen de subsets, no de evaluaciones completas; no deben extrapolarse como rendimiento global.
- La prueba de contexto mas largo es sintetica y unica (1.044.464 tokens); el propio autor indica que las pruebas de recuperacion mas amplias se limitaron a 32K.
- La prueba de contexto muy largo exigio 50,5 minutos solo para leer el prompt, lo que limita su uso interactivo.
- En la demo de agente "Small Hours", dos comprobaciones de reglas nunca se superaron, uno de seis prompts no devolvio pagina y la maquina de adivinar el futuro fallo tras tres intentos.
- Los recuentos de parametros no estan verificados por el autor de esta ficha; no se debe inferir VRAM a partir de ellos.
- La licencia es "mistral-5-ecosystem-open-weight-license" (etiqueta "other"); no se detallan en la informacion disponible las restricciones de uso comercial, cita ni distribucion, por lo que debe revisarse el fichero LICENSE.md antes de uso en produccion.
- No hay informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion medido en el modelo.
- No hay informacion sobre idiomas soportados; las capacidades multilingues no estan confirmadas.
- No se confirma soporte de tool calling ni function calling, relevante para pipelines de agentes en produccion.
- La cuantizacion de precision mixta puede introducir degradacion no cuantificada en tareas distintas de las evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Descarga directa del GGUF: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/resolve/main/Contour-C2-Lite-95B-A7B-MTP.gguf?download=true
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Contour C2 Regular: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Contour C1: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Especificaciones: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/blob/main/LITE_SPECS_MODEL_CARD.md
- Resultados: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/tree/main/results
- Videos de demos: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/VIDEOS.md
- Perfil del autor: https://huggingface.co/nivhypyr
