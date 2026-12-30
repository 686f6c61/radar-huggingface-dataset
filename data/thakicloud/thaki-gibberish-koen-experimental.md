# ThakiCloud/Thaki-Gibberish-KoEn-Experimental

## Resumen

Thaki-Gibberish-KoEn-Experimental es un clasificador binario de texto (`clean` / `gibberish`) para coreano, ingles y texto mixto coreano-ingles, desarrollado por ThakiCloud como candidato para un escaner de tipo Gibberish al estilo de LLM Guard. Detecta cadenas sin sentido (machaqueo de teclado, silabas o letras aleatorias, ensalada de palabras, palabras barajadas y repeticiones) y deja pasar prosa normal, chat corto y codigo. Se construye mediante un ajuste completo (fine-tune) del encoder jhu-clsp/mmBERT-small, con 140.642.306 parametros y una ventana de decision fija de 256 tokens.

Su relevancia es metodologica mas que operativa: el propio autor lo publica como resultado de investigacion bajo estado experimental, con veredicto de release NO_GO, seleccion de desarrollo FAIL (15 de 16 puertas superadas) y reverificacion posterior INCONCLUSIVE. El checkpoint se distribuye para inspeccion y reproduccion, no para uso como guardrail en produccion. La licencia es mixta: pesos y config bajo CC BY-SA 4.0 y codigo envoltorio bajo MIT; el tokenizador no se incluye en el repositorio y debe cargarse desde jhu-clsp/mmBERT-small en una revision fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (truncado fijo en la regla de decision) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, fp32 segun la receta de entrenamiento) |
| Idiomas soportados | Coreano (ko), ingles (en) y texto mixto ko-en |
| Licencia | cc-by-sa-4.0-weights-mit-code (pesos y config CC BY-SA 4.0; codigo MIT; tokenizador bajo los terminos de jhu-clsp/mmBERT-small) |
| Formato de pesos | safetensors (0,6 GB de repositorio; sin tokenizador incluido) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small en la revision `abc32620dd4f6ab06f5fbe905dc25f310618e09f` (MIT) y aplica un ajuste completo (full fine-tune) en fp32 durante 3 epocas, tamano de lote 32, longitud maxima 128, tasa de aprendizaje 5e-5, ponderacion de clases por raiz cuadrada y semilla 0. El checkpoint se eligio sobre un split de desarrollo independiente denominado "tune". La cabeza de clasificacion produce dos clases (`clean`, `gibberish`) y la probabilidad usada para decidir es `softmax(logits)[gibberish]` sobre el texto bruto truncado a 256 tokens.

El conjunto de entrenamiento tiene 145.532 ejemplos (46.498 limpios y 99.034 de gibberish). El texto limpio proviene de comentarios y resenas reales en coreano e ingles (KOTE, NSMC, GoEmotions, DynaSent), frases y titulos de Wikipedia, frases de Tatoeba, titulares de KLUE-YNAT, lineas de codigo fuente de paquetes Python con licencias permisivas, una pequena proporcion de frases cortas generadas por un modelo propio y composiciones de las fuentes anteriores. Los ejemplos de gibberish se generaron con generadores de ruido basados en reglas a partir del mismo texto limpio; no se emplearon datos de AI-Hub ni API de pago. La regla de decision usa tres umbrales por cubeta (en, ko, mixed) calculados como percentil 99,5 de las puntuaciones de calibracion sobre texto limpio y congelados antes de abrir ningun dato de evaluacion.

## Capacidades

- Clasificacion binaria de texto (`clean` / `gibberish`) para coreano, ingles y texto mixto.
- Deteccion de gibberish por nonsense: machaqueo de teclado, silabas o letras aleatorias, ensalada de palabras, palabras barajadas y repeticiones.
- Enrutado por cubetas de idioma segun el recuento de Hangul y letras latinas (regla explicita de proporciones sobre h + l).
- Umbrales calibrados por cubeta: en 0,9949368248449096; ko 0,9967497597203979; mixed 0,9918839941488037.
- Puntuacion individual y por lotes; el autor indica que las puntuaciones en modo individual y por lotes coinciden salvo redondeo en coma flotante.
- No dispone de tool calling, modo thinking, vision, audio ni capacidades generativas: es un clasificador de secuencia.
- No funciona el widget de inferencia alojado en el Hub porque el tokenizador no esta incluido en el repositorio.

## Casos de uso

- Filtrado previo de entradas en formularios y comentarios: puntuar cada texto con el umbral de su cubeta y descartar o marcar como revision manual las cadenas sin sentido antes de almacenarlas.
- Moderacion de comentarios en plataformas coreanas: usar la cubeta ko para separar spam de ruido tipografico de comentarios reales cortos, con los 256 tokens de ventana suficientes para comentarios y titulares.
- Deteccion de prompts basura en pipelines de IA: como etapa previa a un modelo generativo, evitar gastar inferencia en entradas que son machaqueo de teclado o ensalada de palabras.
- Monitorizacion de datos de entrenamiento: pasar el corpus por el clasificador para localizar registros corruptos o ruido de scraping, por ejemplo lineas barajadas o repeticiones.
- Experimentacion academica en deteccion de gibberish multilingue: replicar la evaluacion de 16 puertas con el checkpoint y el perfil de calibracion congelado, y comparar con el modelo original de LLM Guard (`madhurjindal/autonlp-Gibberish-Detector-492513457`) y con `flowxai/gibberish`.
- Analisis de trazas de chat para calidad de datos: detectar turnos degradados por repeticion o desplazamiento de palabras en texto mixto ko-en y descartarlos en procesos de limpieza.

## Benchmarks y rendimiento

Evaluacion sobre el hold-out de desarrollo (11.474 textos; mismas familias de fuentes que el entrenamiento, sin reutilizar para umbrales):

| Medida | KO | EN | Mixto / codigo |
|---|---|---|---|
| AUROC (limpio frente a gibberish) | 0,994 | 0,999 | 0,998 |
| FPR, cota superior CP al 95 % (puerta <= 0,01) | 0,0084 | 0,0054 | 0,0133 (falla: 2 de 541 textos limpios marcados) |
| Recall medio por tipo de ruido (tipo mas bajo) | 0,931 (barajado de palabras 0,727) | 0,988 (barajado de palabras 0,966) | No disponible |

Resultado agregado: 15 de 16 puertas superadas y veredicto DEV_SELECTION_FAIL por la puerta de FPR en mixto/codigo. Con las mismas puertas, el modelo de gibberish original de LLM Guard supera 5 de 16 (AUROC KO 0,633; EN 0,933; mixto 0,508) y el mejor modelo publico alternativo encontrado (`flowxai/gibberish`, sin soporte declarado de coreano) supera 4 de 16. Ningun modelo, incluido este, pasa las 16. La reverificacion posterior sobre datos nuevos quedo en INCONCLUSIVE y el propietario mantuvo FAIL y RELEASE_HOLD; el coste en CPU figura como COST_BLOCKED, sin medir en un benchmark aislado.

## Requisitos de hardware

- Se ejecuta en CPU: el autor lo probo con Python 3.11, torch 2.9.0 (CPU), transformers 5.14.1 y tokenizers 0.22.2, con el tokenizador fijado en la revision `abc32620dd4f6ab06f5fbe905dc25f310618e09f` de jhu-clsp/mmBERT-small.
- VRAM estimada: no disponible por cuantizacion; con ~140,6 M de parametros en fp32 los pesos ocupan aproximadamente 0,56 GB, y con cuantizacion de 8 bits serian del orden de 0,14 GB (estimacion propia, no publicada).
- GPU recomendadas: no disponible; el autor no indica perfil de GPU ni benchmark de latencia o throughput.
- Cabe en cualquier GPU de consumo por tamano, si bien no hay pruebas publicadas de despliegue en GPUs concretas.
- Opciones de despliegue: la carga documentada es via `huggingface_hub.snapshot_download` y el envoltorio propio `thaki_gibberish.ThakiGibberish`; no hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI. El widget de inferencia alojado no funciona al faltar el tokenizador en el repo.
- El config se guardo con transformers 5.14.1 y no se probo compatibilidad con transformers 4.x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puertas superadas (mismo conjunto de 16) | AUROC KO / EN / mixto | Licencia | Estado |
|---|---|---|---|---|---|---|
| Thaki-Gibberish-KoEn-Experimental | 140,6 M | 256 tokens | 15 de 16 | 0,994 / 0,999 / 0,998 | CC BY-SA 4.0 (pesos) + MIT (codigo) | Experimental, NO_GO |
| madhurjindal/autonlp-Gibberish-Detector-492513457 (LLM Guard) | No disponible | No disponible | 5 de 16 | 0,633 / 0,933 / 0,508 | No disponible | Publicado |
| flowxai/gibberish (sin soporte de coreano) | No disponible | No disponible | 4 de 16 | No disponible | No disponible | Publicado |

## Limitaciones y advertencias

- Estado experimental: el release esta marcado como NO_GO, la seleccion de desarrollo como FAIL (15 de 16 puertas) y la reverificacion sobre datos nuevos como INCONCLUSIVE; el propietario mantuvo RELEASE_HOLD. No debe usarse como guardrail en produccion.
- Tasa de falsos positivos en texto mixto o codigo por encima de la puerta: 2 de 541 textos limpios marcados, con cota superior CP al 95 % de 0,0133 frente al limite de 0,01.
- Recall bajo en el tipo de ruido "barajado de palabras": 0,727 en coreano y 0,966 en ingles.
- El tokenizador no esta en el repositorio: debe cargarse desde jhu-clsp/mmBERT-small con su revision fijada y bajo sus propios terminos, lo que complica la distribucion y rompe el widget alojado.
- Compatibilidad de librerias no verificada: config guardado con transformers 5.14.1, sin probar en 4.x.
- Coste en CPU sin medir (COST_BLOCKED), por lo que no hay datos publicados de latencia o throughput.
- Vision fija de 256 tokens: los textos mas largos se truncan en la decision.
- Sesgos desconocidos: no se publica analisis de sesgos; el conjunto de entrenamiento depende de fuentes concretas (KOTE, NSMC, GoEmotions, DynaSent, Wikipedia, Tatoeba, KLUE-YNAT, codigo Python) y de generadores de ruido propios, lo que puede limitar la generalizacion a dominios o registros no representados.
- Restricciones de licencia: CC BY-SA 4.0 sobre pesos y config implica obligaciones de atribucion y comparticion bajo la misma licencia; el codigo es MIT.
- Riesgo de alucinacion no aplica directamente por ser clasificador, pero si existe riesgo de etiquetado erroneo en ambas direcciones (falsos positivos sobre texto limpio corto y falsos negativos sobre ruido sutil).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Gibberish-KoEn-Experimental
- Modelo base (tokenizador y pesos de referencia): https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo original de LLM Guard para comparacion: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Alternativa publica sin coreano: https://huggingface.co/flowxai/gibberish
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Thaki-Gibberish-KoEn-Experimental/blob/main/MODEL_CARD.ko.md
- Licencia del repositorio: https://huggingface.co/ThakiCloud/Thaki-Gibberish-KoEn-Experimental/blob/main/LICENSE.md
- Avisos y procedencia de datos: https://huggingface.co/ThakiCloud/Thaki-Gibberish-KoEn-Experimental/blob/main/NOTICE.md
