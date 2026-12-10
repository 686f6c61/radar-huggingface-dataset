# Shelter/UI-testjev

## Resumen

UI-TestJev es un adaptador LoRA publicado por el usuario Shelter sobre el modelo multimodal DiffusionGemma-26B-A4B-it de Google. Su funcion es especializar un modelo image-text-to-text en la verificacion automatica de interfaces de usuario: compara capturas de pantalla aprobadas contra capturas actuales, detecta defectos visuales concretos (texto cortado, contenido ausente, contraste bajo, oclusion, imagenes distorsionadas, controles de tamano insuficiente) y devuelve una decision estructurada —pasa, desconocido o una categoria de fallo— consumible por pipelines de testing.

El adaptador se distribuye como pesos PEFT en safetensors (0,2 GB de repositorio), con vision en BF16 y pesos de expertos congelados en INT8, y emplea inferencia de decision en un solo paso. El autor reporta mejoras notables sobre el modelo base sin adaptador: +41,70 puntos de macro-F1 en comprobaciones locales y +19,98 puntos en regresion de pantalla completa, con una latencia mediana registrada de 1,36 s en una RTX PRO 6000 Blackwell Server Edition.

Es relevante porque aborda una tarea de QA visual con un modelo abierto y licencia Apache 2.0, en un momento en que los pipelines de CI/CD necesitan verificaciones de accesibilidad y regresion visual automatizadas con coste controlado. No obstante, los resultados son de desarrollo, el conjunto de test no es un holdout virgen y la tasa de falsos positivos aumenta de forma significativa respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiffusionGemma-26B-A4B-it (modelo base multimodal image-text-to-text; detalles internos del base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B-A4B (26B totales, 4B activos segun nomenclatura, no confirmado en la informacion) |
| Parametros activos | No disponible (el nombre del base sugiere 4B activos, sin confirmacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Vision en BF16; pesos de expertos congelados en INT8; adaptador LoRA en safetensors (tamano del repo 0,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

UI-TestJev es un adaptador LoRA (PEFT) acoplado a DiffusionGemma-26B-A4B-it. El pipeline declarado es image-text-to-text y el autor describe inferencia de decision en un solo paso, con vision en BF16 y expertos congelados en INT8. La model card no detalla la arquitectura interna del modelo base (atencion, difusion o mezcla de expertos), por lo que ese dato no esta disponible en la informacion proporcionada.

El entrenamiento usa el dataset Shelter/UI-testjev-data, con 1.590 decisiones de entrenamiento, 846 de validacion y 1.941 de test de desarrollo, mas 311 pares externos Scry. Los datos se construyen como pares defecto/cambio inocuo: mediciones del navegador verifican el requisito y las capturas aportan la evidencia visual. El entrenamiento emplea 50 paginas de cuatro familias de plantillas (Start Bootstrap, Flat UI, Material Dashboard y HTML5 UP); la validacion usa Bulma Templates y el test de desarrollo AdminLTE. Se realizo una auditoria de 6.536 imagenes, se eliminaron 120 filas duplicadas y se excluyeron 21 pares de recorte ambiguos; ninguna imagen ni hash de entrada publica cruza entre particiones. No se mencionan RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Comprobacion de requisitos de UI locales: deteccion de texto cortado, contenido ausente, contraste bajo, oclusion, imagenes distorsionadas y controles de tamano insuficiente.
- Regresion visual de pantalla completa: comparacion de capturas aprobadas y actuales para identificar defectos introducidos.
- Verificacion de navegacion por teclado: evaluacion de alcanzabilidad a partir de una traza de navegacion con Tab.
- Salida estructurada de decision: pasa, desconocido o categoria de fallo concreta.
- Procesamiento multimodal imagen-texto con preguntas locales (objetivo de referencia y recortes de detalle) y preguntas de pantalla completa sin pista de localizacion.
- Capacidad conversacional segun tags del repositorio.
- Soporte de tool calling, agentes multi-paso, vision adicional, audio o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Regresion visual en CI/CD: integrar el adaptador como paso de validacion que compara la captura de la build con la captura aprobada y devuelve una categoria de fallo, permitiendo bloquear el merge ante defectos de layout.
- Auditoria de accesibilidad automatizada: detectar contraste bajo y controles de tamano insuficiente en capturas de pagina, complementando analisis estaticos de HTML y CSS.
- Verificacion de navegacion por teclado: procesar trazas de Tab y determinar si los elementos interactivos son alcanzables, util para cumplir requisitos de accesibilidad antes de release.
- Monitorizacion de UI en produccion: ejecutar comprobaciones periodicas sobre capturas de entornos desplegados para detectar degradaciones visuales introducidas por cambios de contenido o de terceros.
- QA de plantillas y sistemas de diseno: validar que las variantes de una plantilla (por ejemplo, familias tipo Bootstrap o Material) mantienen los requisitos visuales tras actualizaciones de tema.
- Triaje de incidencias visuales: clasificar automaticamente reportes con captura en categorias de defecto para enrutarlos al equipo correspondiente y reducir la revision manual.
- Evaluacion de cambios de contenido: distinguir cambios inocuos de defectos reales en paginas con contenido dinamico, usando el par defecto/cambio inocuo con el que se entreno.

## Benchmarks y rendimiento

Resultados de test de desarrollo reportados por el autor (1.941 decisiones: 1.127 locales, 787 de pantalla completa y 27 de teclado). El modelo base se evalua sin adaptador, con el mismo setup INT8/BF16, prompts y decodificacion en un paso.

| Medida | Base DiffusionGemma | UI-TestJev | GPT-6 Luna Instant |
|---|---:|---:|---:|
| Comprobaciones locales, macro-F1 | 31,32% | 73,02% | 71,18% |
| Regresion pantalla completa, macro-F1 | 20,55% | 40,53% | 50,80% |
| Puntuacion ponderada de tarea | 31,71% | 59,47% | 63,50% |
| Latencia mediana registrada | — | 1,36 s (referencia local) | 1,97 s (HTTPS) |
| Coste estimado por 1.941 decisiones | — | 0,26 USD | 0,77–1,61 USD |

Detalle de deteccion y falsas alarmas:

| Metrica | Base | UI-TestJev | Luna |
|---|---:|---:|---:|
| Precision de defectos (local) | 92,31% | 83,21% | 84,90% |
| Recall de defectos (local) | 21,31% | 80,99% | 76,91% |
| Tasa de falsa alarma (local) | 1,77% | 16,31% | 13,65% |
| Exactitud exacta (local) | 53,06% | 82,34% | 79,86% |
| Respuestas marcadas desconocidas (local) | 17,30% | 0,00% | 2,84% |
| Precision de defectos (pantalla completa) | 95,08% | 92,59% | 95,90% |
| Recall de defectos (pantalla completa) | 14,76% | 38,17% | 59,54% |
| Tasa de falsa alarma (pantalla completa) | 0,76% | 3,05% | 2,54% |
| Exactitud exacta (pantalla completa) | 53,37% | 63,15% | 70,01% |

En recuento absoluto, en comprobaciones locales el adaptador detecta 456/563 defectos frente a 120/563 del base, con falsas alarmas de 92/564 frente a 10/564. En pantalla completa la deteccion sube de 58/393 a 150/393 y las falsas alarmas de 3/394 a 12/394. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0,2 GB, pero requiere cargar el modelo base DiffusionGemma-26B-A4B-it con vision en BF16 y expertos en INT8; el consumo total depende del base y no se detalla.
- GPU de referencia del autor: RTX PRO 6000 Blackwell Server Edition, con latencia mediana de 1,36 s por decision.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del base (26B) es previsible requerir GPUs de datacenter, sin confirmacion.
- Viabilidad en GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras consumer.
- Despliegue: la model card menciona inferencia personalizada (custom-inference) y uso mediante PEFT; no se citan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se reporta latencia mediana de 1,36 s en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 local | Macro-F1 pantalla completa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UI-TestJev | LoRA sobre 26B-A4B | No disponible | 73,02% | 40,53% | Apache 2.0 | Hugging Face (adaptador) |
| DiffusionGemma-26B-A4B-it (base) | 26B-A4B | No disponible | 31,32% | 20,55% | No disponible en la informacion | Hugging Face (Google) |
| GPT-6 Luna Instant | No disponible | No disponible | 71,18% | 50,80% | Propietaria | API (Codex HTTPS) |

No se dispone de datos de otros adaptadores o modelos abiertos especializados en QA visual de UI en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados son de test de desarrollo, no de un holdout final virgen: la familia AdminLTE se inspecciono durante reparaciones previas del dataset.
- La tasa de falsa alarma aumenta con el fine-tuning: de 1,77% a 16,31% en comprobaciones locales y de 0,76% a 3,05% en pantalla completa, lo que puede generar ruido en pipelines automatizados.
- El recall en regresion de pantalla completa sigue siendo bajo (38,17%), muy por debajo de Luna (59,54%); el adaptador es mas fiable en comprobaciones locales.
- Solo se declara ingles; no hay soporte multilingue verificado.
- La comparacion con GPT-6 Luna usa reasoning off y su propio procesamiento de imagenes y decodificacion autorregresiva, por lo que no es una comparacion totalmente controlada.
- El coste de 0,26 USD por 1.941 decisiones es una estimacion basada en la tarifa anunciada de djev, no una cotizacion de hosting del adaptador.
- La evaluacion base vs. adaptador mide la ganancia de adaptacion, no el efecto de INT8 frente a BF16.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada; la tarea esta acotada a decisiones estructuradas, lo que reduce pero no elimina el riesgo de clasificaciones erroneas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base DiffusionGemma puede tener condiciones propias no detalladas aqui; conviene revisar su licencia antes de produccion.
- El repositorio tiene solo 20 descargas y 1 like, por lo que la validacion externa de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shelter/UI-testjev
- Dataset: https://huggingface.co/datasets/Shelter/UI-testjev-data
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Formato de entrada (referenciado en la model card): INPUT_FORMAT.md dentro del repositorio del modelo
- Informe tecnico: seccion "Technical report" de la model card en Hugging Face
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados disponibles corresponden a la pelicula "Shelter" (2026) y a definiciones del termino, sin relacion con este adaptador.
