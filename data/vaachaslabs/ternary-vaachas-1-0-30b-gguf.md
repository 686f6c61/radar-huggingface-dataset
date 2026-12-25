# VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF

## Resumen

Ternary Vaachas 1.0 30B es una cuantizacion ternaria del modelo Muse Glimmer 1.5 30B (desarrollado por meta-models), publicada por VaachasLabs en formato GGUF para su uso con llama.cpp. El modelo conserva 27,9B de parametros de lenguaje mas 1,9B de vision, y comprime todos los pesos de atencion y MLP a un formato ternario propietario mientras mantiene la torre de vision en BF16 completo. El resultado pesa 13,1 GB, frente a los aproximadamente 56 GB del donante en BF16, lo que permite servirlo en una sola GPU de consumo NVIDIA (16 GB para texto, 24 GB para multimodal).

La propuesta es relevante porque demuestra que la compresion ternaria agresiva puede aplicarse a un modelo agentico de 30B con perdidas de capacidad muy contenidas: alrededor del 98% de retencion media en una suite amplia de cinco tareas y paridad practica en razonamiento numerico (96,0 frente a 96,5 en GSM8K). Incluye soporte nativo de tool calling, modo de razonamiento con etiquetas think y una arquitectura con ventana de 1M tokens, lo que lo situa en el nicho de agentes locales en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantizacion ternaria propietaria en pesos de atencion y MLP; torre de vision en BF16 |
| Parametros totales | 27.854.794.240 (27,9B de lenguaje + 1,9B de vision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens (arquitectura); recuperacion validada con prueba de needle 2/2 |
| Tipos de cuantizacion | Ternaria propietaria (pesos de atencion y MLP); vision en BF16; distribuido en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Vaachas Open Weights License (licencia "other", archivo LICENSE.md) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 17,0 GB (peso del modelo: 13,1 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo parte de Muse Glimmer 1.5 30B, un donante de 30B disenado para trabajo agentico y de codigo. VaachasLabs aplica una cuantizacion ternaria propietaria a todos los pesos de atencion y MLP, mientras que la torre de vision se mantiene en BF16 exacto respecto al donante. La arquitectura subyacente es un transformer con una ventana de contexto de 1M tokens, capacidad de razonamiento en cadena larga (mas de 1500 tokens coherentes en todos los niveles de esfuerzo low/high/xhigh) y soporte nativo de llamadas a herramientas mediante un canal de tool calling.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el donante o en la cuantizacion. La cuantizacion se evalua mediante comparaciones emparejadas (mismo harness y protocolo) entre el artefacto ternario y el donante BF16, con auditoria de cambios de respuesta (paired-flip) para distinguir ruido de compresion de degradacion real. El runtime de despliegue es un runtime Vaachas multiarquitectura compatible con llama.cpp.

## Capacidades

- Generacion de texto conversacional y razonamiento en cadena larga con modo think (etiquetas think) en niveles low, high y xhigh.
- Tool calling nativo validado de extremo a extremo con BFCL-live (79/100 simple, 65/100 multiple en xhigh, n=100).
- Capacidades agenticas y razonamiento multi-paso orientadas a flujos de agentes.
- Generacion de codigo (LiveCodeBench v6 latest-100: 47,0 de tasa de problemas resueltos).
- Razonamiento matematico y numerico (GSM8K-200: 96,0 exact match).
- Capacidades multimodales de vision con torre en BF16: OCR, conteo y lectura de graficos validados en sondas controladas.
- Recuperacion en contexto largo (prueba de needle retrieval 2/2).
- Capacidad de ejecucion en dispositivo (on-device) en una GPU de consumo.

## Casos de uso

- Agentes locales con tool calling en estacion de trabajo: el modelo puede orquestar llamadas a herramientas en multiples pasos con un canal nativo de function calling y caber en una GPU de 24 GB, lo que permite ejecutar agentes sin depender de la nube.
- Asistente de codigo integrado en IDE o pipeline CI/CD: con 47,0 en LiveCodeBench v6 y soporte de tool calls, puede generar parches, ejecutar comprobaciones y encadenar acciones en flujos automatizados de revision.
- Procesamiento documental multimodal: la torre de vision en BF16 permite OCR y lectura de graficos en local con 24 GB de VRAM, adecuado para digitalizar facturas o informes sin enviar datos a terceros.
- Razonamiento matematico asistido en entornos educativos o financieros: el 96,0 en GSM8K-200 y el modo de razonamiento xhigh permiten resolver problemas numericos paso a paso con trazas verificables.
- Analisis de repositorios o documentacion extensa: la ventana de 1M tokens de arquitectura y la recuperacion en contexto largo permiten cargar grandes volumenes de codigo o texto en una sola sesion.
- Atencion al cliente automatizada multi-turno: la combinacion de contexto largo, tool calling y ejecucion on-device facilita desplegar conversaciones con acceso a sistemas internos en hardware propio.
- Despliegue en entornos con requisitos de privacidad: al pesar 13,1 GB y ejecutarse con llama.cpp en una GPU de consumo, encaja en escenarios donde no se permite salida a servicios externos.

## Benchmarks y rendimiento

Todos los resultados son comparaciones emparejadas con el donante BF16 bajo el mismo harness. Mayor es mejor; en negrita el mejor de la fila.

| Benchmark | Metrica | Vaachas Ternary 30B (13,1 GB) | Donante Muse Glimmer 1.5 BF16 |
|---|---|---:|---:|
| BFCL-live simple n=100 | precision AST estricta | **79,0** | 77,0 |
| BFCL-live multiple n=100 | precision AST estricta | **65,0** | 63,0 |
| LiveCodeBench v6 latest-100 | tasa de problemas resueltos | 47,0 | **48,0** |
| GSM8K-200 | exact match | 96,0 | **96,5** |
| GPQA-Diamond direct-answer | precision, cota inferior | 43,9 | **45,5** |
| MMLU-513 canonical | precision | 87,7 | **89,7** |
| IFEval first-200, xhigh | prompt strict accuracy | 89,0 | **91,5** |
| IFEval first-200, xhigh | instruction strict accuracy | 90,6 | **93,1** |
| Suite gen-MC de cinco tareas | media, n=300/tarea | 83,4 | **84,9** |
| Vision: sondas OCR/conteo/grafico | exact-match | exacto | exacto |
| Needle retrieval | pass | **2/2** | 2/2 |

Notas del autor: las pequenas diferencias positivas en BFCL y negativas en LCB e IFEval se consideran ruido de compresion segun la auditoria de flips; en IFEval se alcanzo el limite de 8192 tokens de finalizacion en 15/200 filas del artefacto frente a 10/200 del donante. El dato de GPQA es de respuesta directa y no es comparable con cifras de leaderboard en modo thinking. La suite gen-MC cubre ARC-Easy, ARC-Challenge, Winogrande, PIQA y TruthfulQA-MC1. No se han publicado resultados de benchmarks en la informacion disponible para la comparativa con modelos de terceros; el autor justifica no mezclar cifras publicas de competidores por usar harness y presupuestos distintos.

## Requisitos de hardware

- VRAM estimada: 16 GB para servicio solo de texto; 24 GB para multimodal (vision). El artefacto pesa 13,1 GB, frente a los ~56 GB del donante BF16.
- GPU recomendadas: una GPU NVIDIA de consumo; 16 GB para texto y 24 GB para multimodal. No se detallan modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, siempre que se disponga de 16 GB (texto) o 24 GB (multimodal).
- Opciones de despliegue: formato GGUF compatible con llama.cpp; runtime Vaachas multiarquitectura; el autor menciona descarga de cache n-gram con `--spec-draft-n-max 3` para decodificacion especulativa en cargas repetitivas.
- Latencia y throughput: la informacion disponible incluye una tabla de velocidad medida con el runtime Vaachas (decode tok/s, prefill tok/s, throughput agregado con concurrencia 8 y valores especulativos en sonda repetitiva), pero los valores numericos por GPU no estan completos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vaachas Ternary 1.0 30B | 27,9B + 1,9B vision | 1M (arquitectura) | Ternario, 13,1 GB GGUF; ~98% retencion frente al donante | Vaachas Open Weights License | Hugging Face, GGUF |
| Muse Glimmer 1.5 30B (donante BF16) | 30B | 1M (arquitectura) | BF16, ~56 GB; referencia de los benchmarks emparejados | no disponible en la informacion | Referenciado como base_model |
| Builds oficiales NVFP4/INT4 del donante | 30B | no disponible | NVFP4 (Blackwell) / INT4 (Apple) | no disponible | No comparables segun el autor (runtimes propietarios) |

El autor declina comparar con otros modelos de terceros porque usan harnesses y presupuestos de generacion distintos a los de la tabla de benchmarks.

## Limitaciones y advertencias

- La mayoria de los benchmarks se ejecutan con un limite fijo de 8192 tokens de finalizacion; en IFEval ese limite se alcanza en 15/200 filas del artefacto frente a 10/200 del donante, lo que penaliza la comparacion.
- Las diferencias en BFCL-live y en LCB/IFEval estan dentro de ruido segun la auditoria de flips (por ejemplo, BFCL-simple 4 aciertos solo del artefacto frente a 2 solo del donante); no deben interpretarse como ganancias o perdidas de capacidad.
- Las pruebas de velocidad especulativa se miden en una sonda altamente repetitiva y no representan la decodificacion general.
- El artefacto es una cuantizacion ternaria propietaria: la fidelidad numerica es limitada y las perdidas de compresion se aprecian en MMLU (-2,0 puntos), IFEval (-2,5 / -2,5) y GPQA-Diamond direct-answer (-1,6).
- No hay informacion sobre sesgos, idiomas soportados ni cobertura completa de benchmarks de vision: solo se validaron sondas controladas de OCR, conteo y lectura de graficos.
- La licencia es "other" (Vaachas Open Weights License): es necesario revisar el LICENSE.md antes de cualquier uso comercial.
- El modelo deriva de un donante; sus condiciones de uso pueden acumularse sobre las restricciones de la licencia base.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad especificas del artefacto ternario; TruthfulQA-MC1 solo se reporta dentro de la suite gen-MC sin desglose.
- La compatibilidad se centra en GGUF y el runtime Vaachas/llama.cpp; no se garantiza funcionamiento en otros runners.

## Enlaces

- [Modelo en Hugging Face: VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF](https://huggingface.co/VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Licencia (LICENSE.md)](https://huggingface.co/VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF/blob/main/LICENSE.md)
- Repositorio VaachasLabs en Hugging Face: https://huggingface.co/VaachasLabs
