# simonlesaumon/ai-text-detector-v1-report

## Resumen

`simonlesaumon/ai-text-detector-v1-report` es un repositorio de Hugging Face que contiene un informe tecnico (v0.1, diciembre de 2026) sobre un detector de texto generado por IA, no un modelo con pesos publicados. El autor, Yoann (@simonlesaumon), describe un clasificador a nivel de documento basado en DeBERTa-v3-large entrenado con unos 14.000 documentos en ingles y frances procedentes de ocho fuentes publicas, siguiendo la receta de detectores supervisados fuertes como Pangram y DAMAGE: cada documento humano recibe un "espejo" de IA sobre el mismo tema, longitud y dominio, y se aplican reescritores publicos a ambos lados para evitar que el modelo aprenda senales espurias.

El resultado principal es un AUROC de 99,45 y un 95,0 % de TPR a 1 % de FPR en un conjunto de test en distribucion de 1.886 documentos, frente a unos 74 de AUROC de lineas base zero-shot (Binoculars, Fast-DetectGPT, modelos observadores pequenos). Una ronda de mineria de negativos duros sobre 37.891 documentos humanos no vistos redujo la tasa de falsos positivos en un conjunto fresco de 10.500 documentos humanos del 2,96 % al 0,72 %, con un TPR en espejos de IA que paso del 97,8 % al 96,9 %.

La relevancia del trabajo es metodologica: demuestra que la receta de espejos emparejados, perturbaciones simetricas y mineria de negativos duros se puede reproducir a escala minima con unos 7 dolares de GPU alquilada, y documenta con honestidad donde falla (texto de IA reescrito por un humanizador publico: 81-86 % de TPR a 1 % de FPR, y 68-75 % cuando el generador tambien es no visto). No hay pesos, tokenizador ni pipeline publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador DeBERTa-v3-large a nivel de documento (encoder transformer) |
| Parametros totales | no disponible (DeBERTa-v3-large, tamano no detallado en el informe) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | en, fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el repositorio solo contiene el informe; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El detector es un clasificador DeBERTa-v3-large que opera a nivel de documento. Los datos humanos provienen de RAID (lado humano, split de entrenamiento), MAGE (lado humano), HC3 (respuestas humanas), el volcado de Wikipedia de marzo de 2022 (secciones de entrada, en ingles y frances), resenas de Yelp, resenas de cine de Allocine (frances) y ensayos de estudiantes de ingles como segunda lengua (ESL). Cuando hay fechas disponibles, el texto humano se restringe a escritura anterior a 2022 para limitar la contaminacion con texto de IA. El conjunto principal de entrenamiento ronda los 14.000 documentos.

Cada documento humano seleccionado recibe un espejo de IA: un texto generado sobre el mismo tema, idioma, dominio y longitud similar, de modo que el clasificador no pueda separar clases por tema y tenga que aprender el estilo de escritura. Los modelos instruct reciben un prompt de escritura construido a partir del tema, el dominio y la longitud objetivo; los modelos base continuan una cabecera de dominio mas las primeras palabras del documento humano, y solo se conserva la continuacion. Los generadores usados en entrenamiento, validacion y test son Qwen3-8B (instruct, con modo thinking desactivado), Qwen3-8B-Base y SmolLM3-3B (instruct); Mistral-NeMo-12B-Instruct se reserva solo para test como generador no visto. La generacion se hizo con vLLM y los textos pasan un filtro de calidad (longitud minima, rechazos, repeticion).

Para evitar que el modelo aprenda que "reescrito = IA", todas las transformaciones se aplican tanto a texto de IA como a texto humano, y el texto humano reescrito mantiene la etiqueta de humano (regla DAMAGE). Se usan ocho perturbaciones a nivel de caracter del conjunto de ataques de RAID (homoglifos, espacios de ancho cero, espacios extra, cambios de mayusculas, faltas de ortografia, eliminacion de articulos, intercambio de numeros e insercion de parrafos) y dos reescritores neuronales publicos: un parafraseador T5 en ingles (Ateeqq/Text-Rewriter-Paraphraser) y el humanizador HIP, un LoRA sobre Qwen3-4B-Base. Cada reescritor se aplica al 25 % de los documentos de IA y al 15 % de los documentos humanos. Los splits se asignan mediante un hash con semilla del grupo de cada documento (entrenamiento, validacion, test y reserva).

## Capacidades

- Deteccion de texto generado por IA a nivel de documento, con un AUROC de 99,45 y 95,0 % de TPR a 1 % de FPR en el conjunto de test en distribucion de 1.886 documentos.
- Robustez frente a perturbaciones a nivel de caracter del conjunto de ataques de RAID (homoglifos, espacios de ancho cero, cambios de mayusculas, faltas de ortografia, etc.).
- Deteccion de texto de IA reescrito por humanizadores publicos, con 81-86 % de TPR a 1 % de FPR cuando el reescritor es visto, y 68-75 % cuando el generador tambien es no visto.
- Reduccion de falsos positivos mediante mineria de negativos duros con espejos: 0,72 % de FPR sobre 10.500 documentos humanos frescos tras una ronda de mineria.
- Cobertura multilingue limitada a ingles y frances.
- Deteccion de texto de modelos base, no solo de modelos instruct, gracias a la inclusion de continuaciones de Qwen3-8B-Base en el entrenamiento.
- No soporta tool calling, agentes, vision, audio ni modo thinking: es un clasificador binario de documento, no un modelo generativo.

## Casos de uso

- Moderacion de contenido en plataformas academicas: el detector puede marcar ensayos y trabajos de estudiantes con un 95,0 % de TPR a 1 % de FPR en distribucion, y su entrenamiento incluye ensayos ESL para reducir falsos positivos sobre escritura de no nativos.
- Revision editorial y control de calidad en medios: con cobertura de resenas (Yelp, Allocine) y articulos enciclopedicos (Wikipedia), el modelo es adecuado para revisar textos de esos dominios con una tasa de falsos positivos del 0,72 % tras mineria de negativos duros.
- Deteccion en foros y Q&A: el entrenamiento con respuestas humanas de HC3 y de MAGE (CMV, ELI5) permite aplicar el clasificador a hilos de preguntas y respuestas en ingles.
- Analisis forense de contenido reescrito: el modelo mantiene un 81-86 % de TPR a 1 % de FPR frente a parafraseadores T5 y al humanizador HIP, lo que lo hace util para auditar texto que ha pasado por herramientas de "humanizacion".
- Investigacion reproducible sobre deteccion: el informe documenta la receta completa (espejos, perturbaciones simetricas, mineria de negativos duros) con un coste de unos 7 dolares de GPU, lo que sirve de base para replicar el metodo en otros dominios o idiomas.
- Filtrado de datos de entrenamiento: el clasificador puede usarse para retirar texto generado por IA de corpus destinados a entrenar otros modelos, especialmente en dominios de resenas, enciclopedias y Q&A en ingles y frances.
- Evaluacion comparativa de humanizadores: al medir TPR a 1 % de FPR sobre texto reescrito, permite cuantificar que reescritores publicos son mas eficaces evadiendo detectores supervisados.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| AUROC | 99,45 | Test en distribucion, 1.886 documentos |
| TPR a 1 % FPR | 95,0 % | Test en distribucion |
| AUROC (lineas base zero-shot) | ~74 | Binoculars, Fast-DetectGPT, modelos observadores pequenos |
| FPR sobre humanos frescos (antes de mineria) | 2,96 % | 10.500 documentos humanos nunca usados |
| FPR sobre humanos frescos (tras mineria) | 0,72 % | 10.500 documentos humanos nunca usados |
| TPR en espejos de IA (antes de mineria) | 97,8 % | Espejos emparejados |
| TPR en espejos de IA (tras mineria) | 96,9 % | Espejos emparejados |
| AUROC (antes / despues de mineria) | 99,70 / 99,79 | Espejos emparejados |
| TPR a 1 % FPR con humanizador publico visto | 81-86 % | Reescritor visto en entrenamiento |
| TPR a 1 % FPR con humanizador y generador no vistos | 68-75 % | Condicion mas debil |

El informe cita como referencia el 98,3 % de TPR a 5 % de FPR en texto academico humanizado reportado por DAMAGE, frente al 28,2 % de Binoculars. El autor advierte que sus cifras provienen de conjuntos de test pequenos, una sola semilla de entrenamiento y un conjunto estrecho de generadores y reescritores, y que no son comparables con leaderboards oficiales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el informe. Al tratarse de un DeBERTa-v3-large (encoder de unos cientos de millones de parametros), la inferencia cabria en GPUs de consumo, pero el dato no esta publicado.
- GPU recomendadas: no disponible. El entrenamiento completo se realizo con unos 7 dolares de GPU alquilada, lo que sugiere GPUs de gama media o superior, sin detallar el modelo.
- Cabe en GPU de consumo: no disponible como dato explicito; no se publican pesos para probarlo.
- Opciones de despliegue: no disponible. El informe menciona vLLM para la generacion de los datos sinteticos, no para el clasificador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simonlesaumon/ai-text-detector-v1-report | no disponible (DeBERTa-v3-large) | no disponible | 99,45 AUROC; 95,0 % TPR a 1 % FPR (test en distribucion) | cc-by-4.0 | Solo informe; sin pesos |
| Pangram (tecnica de referencia) | no disponible | no disponible | no disponible en el informe | no disponible | no disponible |
| DAMAGE | no disponible | no disponible | 98,3 % TPR a 5 % FPR en texto academico humanizado | no disponible | no disponible |
| Binoculars (zero-shot) | no disponible | no disponible | ~74 AUROC en las pruebas del autor; 28,2 % TPR a 5 % FPR segun DAMAGE | no disponible | no disponible |
| Fast-DetectGPT (zero-shot) | no disponible | no disponible | ~74 AUROC en las pruebas del autor | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican pesos, tokenizador ni pipeline: el repositorio contiene unicamente el informe tecnico, por lo que no es desplegable tal cual.
- Los resultados provienen de conjuntos de test pequenos (1.886 documentos en distribucion), una sola semilla de entrenamiento y un conjunto estrecho de generadores (Qwen3-8B, Qwen3-8B-Base, SmolLM3-3B) y reescritores; no son comparables con leaderboards oficiales.
- No se ha evaluado ningun humanizador no visto en entrenamiento; la condicion mas debil (humanizador y generador no vistos) baja al 68-75 % de TPR a 1 % de FPR.
- Cobertura de idiomas limitada a ingles y frances; no hay datos sobre otros idiomas.
- Riesgo de falsos positivos sobre escritura humana, especialmente ESL y de estudiantes; la mineria de negativos duros reduce el FPR al 0,72 %, pero sobre un conjunto concreto de 10.500 documentos.
- La licencia cc-by-4.0 permite uso comercial del contenido del informe, pero al no haber pesos no hay terminos de uso del modelo.
- El autor declara explicitamente que el proyecto construye solo un detector: no se entrena, ajusta ni optimiza ningun humanizador contra el detector.
- Los datos de entrenamiento no se redistribuyen; cada fuente mantiene su propia licencia.
- El informe esta marcado como v0.1 y "early trial results", con fecha de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simonlesaumon/ai-text-detector-v1-report
- Perfil del autor: https://huggingface.co/simonlesaumon
- Pangram technical report: https://arxiv.org/abs/2402.14873
- DAMAGE: https://arxiv.org/abs/2501.03437
- Base Models Look Human To AI Detectors: https://arxiv.org/abs/2605.19516
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- Dataset Yelp reviews: https://huggingface.co/datasets/Yelp/yelp_review_full
- Dataset Wikipedia: https://huggingface.co/datasets/legacy-datasets/wikipedia
- Dataset English Language Learning essays: https://huggingface.co/datasets/tasksource/english-grading
- Dataset Allocine: https://huggingface.co/datasets/tblard/allocine
- Reescritor T5: https://huggingface.co/Ateeqq/Text-Rewriter-Paraphraser
- Referencias arXiv adicionales citadas en las etiquetas: 2509.18880, 2401.12070, 2310.05130, 2306.04723, 2603.04828, 2508.13152, 2611.00359, 2503.00258, 2610.00883, 2405.07940, 2305.13242, 2610.06778
