# ZygAI/ZygAI-DS

## Resumen

ZygAI DS v0.1 es un paquete de modelos de lenguaje en miniatura disenado para ejecutarse de forma completamente offline en una Nintendo DS Lite (ARM9 a 67 MHz, 4 MB de RAM, sin unidad de coma flotante), arrancado desde un flashcart tipo R4. Lo desarrolla Manikineko LLC / ZygAI y combina un modelo GRU de caracteres para preguntas y respuestas con varios modelos TinyStories de estilo Llama (transformers) para generar cuentos cortos, ademas de modelos n-gram de caracteres. El repositorio contiene la aplicacion compilada (`.nds`) y los pesos en un formato propio (`.zym`) listos para copiar a una microSD.

El interes tecnico del proyecto reside en la ingenieria de inferencia: todo el calculo es entero (pesos int8 con una escala por fila, activaciones de 16 y 32 bits, tablas de punto fijo para log2/exp2 y sigmoide) porque el ARM9 carece de FPU. Los transformers de cuentos (7 capas y 4096-token BPE en el caso de eeny; 5 capas y 512-token BPE en stories260K) se convirtieron desde sus pesos originales en coma flotante a int8 con perdida minima de calidad. El contexto esta limitado a 512 tokens y el idioma soportado es unicamente el ingles.

Es relevante como demostracion de "IA en el dispositivo" en hardware de 1990-2000: modelos por debajo del millon de parametros que caben en 4 MB de RAM y responden a velocidad de tecleo humano. No es un modelo para producir: es una pieza de retro-computing y homebrew.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de caracteres (512 unidades) y transformers estilo Llama (RMSNorm, RoPE, GQA, SwiGLU); n-gram de caracteres |
| Parametros totales | GRU: 916K; eeny: 999K; stories260K: 260K (aprox.); n-gram: sin parametros neuronales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (tope de contexto en la app) |
| Tipos de cuantizacion | int8 con una escala por fila; activaciones int16/int32; solo enteros |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (stories260K: MIT) |
| Formato de pesos | `.zym` (formato propio); app `.nds`; paquete `.zip` en el repo |

## Arquitectura y entrenamiento

El componente de preguntas y respuestas es una GRU de caracteres de 512 unidades (916K parametros) entrenada sobre unos 400 temas escritos especificamente para el proyecto (el propio bot, la DS, charla informal, chistes y hechos simples). Los modelos de cuentos son transformers de estilo Llama con RMSNorm, RoPE, grouped-query attention y SwiGLU, con tokenizador BPE que tambien se ejecuta en la DS; eeny tiene 7 capas y vocabulario de 4096 tokens, y stories260K tiene 5 capas y vocabulario de 512 tokens. Ambos derivan de TinyStories (`roneneldan/TinyStories`) y de los TinyLlama de Karpathy. Los modelos n-gram de caracteres (orden 24, 6 y 12) completan el conjunto.

La innovacion principal es la implementacion de inferencia enteramente entera para un procesador sin FPU: pesos int8 con escala por fila, tablas de punto fijo para softmax, temperatura y sigmoide, y bucles internos ejecutados desde la ITCM del ARM9. La conversion a int8 conserva la calidad: stories260K pasa de 0.692 a 0.697 bits/token y eeny de 0.700 a 0.716. No se documenta el uso de RLHF ni DPO; el entrenamiento de los modelos de cuentos es el original de sus autores. La temperatura es ajustable entre 0.3 y 2.0.

## Capacidades

- Generacion de texto para preguntas y respuestas sobre un dominio cerrado de unos 400 temas (el bot, la DS, charla, chistes, hechos simples).
- Generacion de cuentos cortos infantiles al estilo TinyStories (continuacion de texto, no instrucciones).
- Modelos n-gram para respuestas pegadas al texto de entrenamiento (orden 24) o remezclas caoticas (orden 6).
- Ejecucion completamente offline en hardware DS, sin conexion de red.
- Interfaz tactil con teclado en pantalla, cambio de modelo con SELECT, control de temperatura con L/R y semilla reproducible con START.
- Benchmark integrado que anade tokens/s a `zygai/bench.txt` con el boton Y.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento. Solo ingles y ASCII plano.

## Casos de uso

- Demostracion educativa de inferencia en hardware limitado: usar la DS Lite para mostrar en clase como un modelo int8 de menos de un millon de parametros cabe en 4 MB de RAM y responde a velocidad de tecleo.
- Proyecto de homebrew y retro-computing: integrar el `.nds` en una coleccion de flashcart R4 como ejemplo de aplicacion de IA en consola, con el paquete de 3.4 MB listo para copiar.
- Generador de cuentos infantiles offline: los modelos eeny y stories260K continuan historias a partir de "Once upon a time", utiles como juguete educativo sin pantalla conectada.
- Prueba de concepto de cuantizacion int8: comparar la perplejidad en bits/token de las versiones int8 frente a los pesos float originales (0.697 vs 0.692 en stories260K) para validar tecnicas de cuantizacion.
- Banco de pruebas de tokenizadores BPE en dispositivos sin FPU: verificar que un tokenizador de 4096 tokens funciona en el ARM9 a 67 MHz.
- Demostracion de Q&A de dominio cerrado: evaluar el comportamiento de una GRU de 916K parametros en preguntas entrenadas (92% de acierto inicial), reformuladas (29%) y con erratas (47%).
- Base para experimentos de n-gram en consola: usar `ngram-sharp` y `ngram-wild` para estudiar la diferencia entre respuestas fieles y remezclas caoticas sin coste de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos publicados son metricas internas del autor:

| Metrica | Valor |
|---|---|
| GRU: acierto en preguntas entrenadas | 92% |
| GRU: acierto en preguntas reformuladas no vistas | 29% |
| GRU: acierto en preguntas con erratas | 47% |
| stories260K int8: bits/token | 0.697 (float original: 0.692) |
| eeny int8: bits/token | 0.716 (float original: 0.700) |
| Velocidad GRU en DS Lite (est.) | aprox. 12 caracteres/s |
| Velocidad eeny en DS Lite (est.) | aprox. 31 caracteres/s |
| Velocidad stories260K en DS Lite (est.) | aprox. 43 caracteres/s |
| Velocidad n-gram | instantanea (limitada por el efecto de tecleo a 180 caracteres/s) |

## Requisitos de hardware

- VRAM: no aplica; se ejecuta en la RAM de la DS (4 MB) con modelos de 220 KB a 1.6 MB.
- Hardware objetivo: Nintendo DS Lite (ARM9 a 67 MHz, sin FPU) con flashcart tipo R4 y microSD; probado en R4i Gold Pro con R4iMenu 4.3.
- Emulador: melonDS 1.1, probado con todos los modelos.
- No probado en otros flashcarts, DSi ni 3DS; al ser un programa en modo DS, deberia funcionar en modo DS de esas consolas.
- Opciones de despliegue: copiar `ZygAI-DS.nds` y la carpeta `zygai/` en la raiz de la microSD; el menu del flashcart debe parchear el driver DLDI (o hacerlo manualmente con `dlditool`). Sin SD, la app usa un n-gram de orden 12 integrado de 220 KB.
- Latencia y throughput: ver tabla de benchmarks; los modelos de cuentos se ralentizan hasta aproximadamente la mitad cerca de 400 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia |
|---|---|---|---|---|
| ZygAI DS (GRU) | 916K | 512 tokens | Nintendo DS (4 MB RAM) | Apache-2.0 |
| ZygAI DS (eeny) | 999K | 512 tokens | Nintendo DS (4 MB RAM) | Apache-2.0 |
| stories260K (Karpathy) | 260K aprox. | 512 tokens | CPU/GPU convencional | MIT |
| eeny-tinystories-999k (sprapp) | 999K | no disponible | CPU/GPU convencional | Apache-2.0 |

La comparativa se limita a los modelos base del propio proyecto; no hay datos de benchmarks comparables con modelos de mayor escala en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles; la pantalla de la DS muestra ASCII plano, por lo que comillas tipograficas y guiones aparecen como equivalentes ASCII.
- La GRU responde con fluidez pero inventa hechos fuera de su dominio de unos 400 temas: menos de un millon de parametros aprende el estilo, no los hechos.
- Los modelos de cuentos no responden preguntas ni siguen instrucciones; solo continuan texto al estilo TinyStories.
- Contexto limitado a 512 tokens y velocidad de generacion baja (12-43 caracteres/s), con ralentizacion a medida que crece la historia.
- Riesgo alto de alucinacion en cualquier consulta fuera del dominio entrenado.
- No hay datos publicados sobre sesgos; al entrenarse con TinyStories y un conjunto propio de temas, cabe esperar sesgos del corpus original.
- Requiere parcheo DLDI del `.nds` si el menu del flashcart no lo hace automaticamente; sin SD solo funciona el n-gram integrado.
- No probado en otros flashcarts, DSi ni 3DS.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos del proyecto, pero stories260K es MIT y los modelos base conservan sus propias licencias.

## Enlaces

- Hugging Face: https://huggingface.co/ZygAI/ZygAI-DS
- Paquete para microSD: https://huggingface.co/ZygAI/ZygAI-DS/resolve/main/ZygAI-DS-sdcard.zip
- Modelo base eeny: https://huggingface.co/sprapp/eeny-tinystories-999k
- Modelo base tinyllamas: https://huggingface.co/karpathy/tinyllamas
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset glm5.2-general-distill: https://huggingface.co/datasets/AdvancedDataIntelligence/glm5.2-general-distill
