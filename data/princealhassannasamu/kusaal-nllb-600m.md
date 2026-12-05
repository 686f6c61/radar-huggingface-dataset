# PrinceAlhassanNasamu/kusaal-nllb-600M

## Resumen

Kusaal-nllb-600M es un modelo de traducción automática neuronal especializado en el par de idiomas kusaal (kus) e inglés (en), desarrollado por Prince Nasamu Alhassan en el marco de GhanaNLP y la Universidad de Ghana (Legon). Se trata de un ajuste fino del modelo multilingüe facebook/nllb-200-distilled-600M, al que se le ha añadido un token nuevo para el kusaal (kus_Latn, id 256204), idioma de baja recursos hablado en Ghana y Burkina Faso. El modelo traduce en ambas direcciones con un único conjunto de pesos.

No es un modelo de lenguaje general: no sigue instrucciones, no responde preguntas ni mantiene conversaciones. Su único propósito es la traducción de frases entre kusaal y inglés. Con 615 millones de parámetros, arquitectura encoder-decoder de tipo M2M-100 y una ventana de 192 tokens por frase, está pensado para integrarse en pipelines de traducción de contenidos, digitalización de textos y herramientas de preservación lingüística.

Su relevancia actual radica en que cubre un idioma con escasísimos recursos digitales y lo hace con resultados medibles (BLEU 47,73 en kus→eng sobre el benchmark de Wikipedia propio) y una licencia CC BY-NC 4.0 que restringe el uso comercial. La model card ha sido corregida en noviembre de 2026 para subsanar errores de versiones anteriores sobre datos de entrenamiento y cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M-100, NLLB-200 distilled) |
| Parametros totales | 615.072.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens por frase (entrada y salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | kusaal (kus) e inglés (en) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (repo de 9,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de facebook/nllb-200-distilled-600M, un transformer encoder-decoder de la familia M2M-100 con 615 millones de parámetros. Se añadió un único token nuevo, kus_Latn (id 256204), para representar el kusaal como idioma de origen y destino. El entrenamiento se realizó en dos fases documentadas: en junio de 2026 se ajustó sobre el corpus paralelo kusaal-english-parallel-corpus (34.568 pares, de los cuales 27.724 en el split de entrenamiento y 1.979 retro-traducidos por máquina; el 62,7 % del corpus es texto bíblico). En agosto de 2026 se continuó el ajuste durante 4.000 pasos adicionales sobre 86.683 ejemplos: 12.159 pares de Wikipedia en ambas direcciones (24.318), las 27.724 filas de junio en ambas direcciones (55.448) y un pool de retro-traducción de 6.917 frases solo eng→kus.

Los hiperparámetros de la segunda fase fueron: learning rate 3e-5 con decaimiento lineal, 250 pasos de warm-up, batch efectivo de 32, longitud máxima de 192, optimizador Adafactor, precisión fp16 y selección del mejor checkpoint por pérdida de validación. El entrenamiento se ejecutó en una única GPU Kaggle T4 durante 139,7 minutos. Los datos de Wikipedia provienen de 13.659 pares de frases extraídos de Wikipedia en kusaal e inglés (CC BY-SA 4.0), de los cuales 1.000 se congelaron como benchmark de test y 500 como validación. La afirmación de versiones anteriores sobre un "embedding sembrado con dagbani" se declara no verificada en la model card actual.

## Capacidades

- Traducción de frases kusaal→inglés e inglés→kusaal en un único modelo.
- Manejo de la ortografía Agolle de Ghana con caracteres especiales ɛ, ɔ, ʋ y ŋ.
- Normalización de apóstrofos: la model card indica plegar ꞌ (U+A78C), ’ y ʼ al apóstrofo recto ' (U+0027) antes de la inferencia.
- Traducción de frases de hasta 192 tokens; el texto largo debe dividirse en frases.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta modo thinking, visión, audio ni otras modalidades.
- No es un modelo conversacional ni sigue instrucciones.
- Capacidad multilingüe limitada estrictamente a kus y en.

## Casos de uso

- Digitalización y traducción de textos bíblicos y religiosos: el corpus de entrenamiento es mayoritariamente bíblico (62,7 %), por lo que el modelo rinde especialmente bien en este dominio; se usaría para generar versiones en inglés de textos kusaal ya digitalizados, con revisión humana.
- Traducción de artículos de Wikipedia en kusaal al inglés: el benchmark propio de Wikipedia muestra BLEU 47,73 en kus→eng, lo que lo hace adecuado para pre-traducir borradores de artículos y facilitar su revisión por editores.
- Preservación y documentación lingüística: traducción asistida de corpus orales transcritos y materiales etnográficos para investigadores, con la advertencia de que el rendimiento cae drásticamente en dominios no vistos (BLEU 5,59 en el conjunto multi-dominio).
- Localización de cadenas de interfaz (UI) y contenidos web: útil para pre-traducir menús, avisos y textos cortos del inglés al kusaal, siempre con revisión nativa dado el bajo BLEU en dominios cotidianos (14,85 eng→kus en frases de GhanaNLP).
- Traducción de nombres y números: el conjunto específico de números y nombres derivados de Wikipedia alcanza BLEU 43,49 en kus→eng, por lo que puede emplearse en tareas de extracción y normalización de entidades.
- Herramientas educativas para hablantes de kusaal: apoyo a la enseñanza del inglés mediante traducción de frases sueltas, integrado en aplicaciones de aprendizaje de idiomas con revisión humana.
- Investigación en traducción de bajos recursos: como baseline reproducible para experimentos de aumentación de datos, retro-traducción y evaluación de modelos multilingües en idiomas africanos.

## Benchmarks y rendimiento

Resultados publicados en la model card (beam 4, n = 1.000 frases por celda, sacreBLEU por defecto y chrF++ con word_order=2):

| Conjunto de test | Dirección | Antes del ajuste de agosto | Pesos actuales |
|---|---|---|---|
| Kusaal Wikipedia Benchmark | kus→eng | 42,17 / 59,92 | 47,73 / 64,09 |
| Kusaal Wikipedia Benchmark | eng→kus | 19,43 / 43,58 | 32,26 / 54,09 |
| Test original (muestra de 1.000 de 1.956 filas) | kus→eng | 31,12 / 49,78 | 30,59 / 50,11 |
| Test original (muestra de 1.000 de 1.956 filas) | eng→kus | 19,96 / 42,32 | 20,21 / 42,96 |

Reevaluación independiente de noviembre de 2026 (mismos pesos, beam 4):

| Conjunto de test | n | kus→eng BLEU / chrF++ | eng→kus BLEU / chrF++ |
|---|---|---|---|
| Wikipedia benchmark | 1.000 | 47,77 / 64,10 | 31,60 / 53,99 |
| Test interno completo (test.csv) | 1.956 | 32,00 / 50,08 | 20,06 / 42,75 |
| Frases cotidianas de GhanaNLP | 600 | 22,18 / 42,42 | 14,85 / 37,60 |
| Multi-dominio (proverbios, diccionario, gramática, UI, canciones) | 600 | 5,59 / 20,70 | 3,57 / 18,75 |
| Números y nombres (derivados de Wikipedia) | 398 | 43,49 / 61,72 | 27,81 / 49,71 |

Los resultados muestran una fuerte dependencia del dominio: el rendimiento es alto en textos de Wikipedia y bíblicos, y muy bajo en dominios cotidianos, proverbios y ortografías mixtas Ghana/Burkina. Las cifras antiguas de BLEU 27,57 / 13,72 publicadas en versiones previas no son comparables (se calcularon con otra configuración de decodificación sobre 200 filas de validación).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,3 GB para los pesos (615 M de parámetros), más overhead de activaciones y memoria del tokenizer; en la práctica cabe en GPUs consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una Kaggle T4. Para producción con lotes grandes se recomienda A100, H100 o L4.
- Cabe en GPU consumer: sí, en RTX 3050, RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), vLLM, TGI y endpoints compatibles (el repo está marcado como endpoints_compatible). No se documentan pesos GGUF ni soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento de 4.000 pasos en una T4 tomó 139,7 minutos, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusaal-nllb-600M | 615 M | 192 tokens | kus, en | CC BY-NC 4.0 | Hugging Face |
| facebook/nllb-200-distilled-600M (base) | 615 M | 512 tokens (NLLB estándar) | 200 idiomas, sin kus nativo | CC BY-NC 4.0 | Hugging Face |
| tekyerema-nllb600m-v1 (modelo hermano del mismo autor) | ~615 M | no disponible | kus, en | no disponible | Hugging Face |

El modelo base no incluye kusaal de forma nativa, por lo que no es una alternativa directa sin ajuste. El modelo hermano tekyerema-nllb600m-v1 registra los códigos de idioma como tokens especiales, de modo que la API estándar src_lang funciona sin el preprocesado manual que exige kusaal-nllb-600M. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en producto o servicio de pago requiere autorización del autor.
- El modelo no es conversacional ni sigue instrucciones; usarlo como modelo de lenguaje general produce resultados incorrectos.
- Fallo silencioso con transformers 5.x: asignar tokenizer.src_lang = "kus_Latn" no lanza error pero codifica la entrada con el prefijo eng_Latn, degradando la traducción sin aviso. Es obligatorio construir el prefijo de idioma manualmente.
- Rendimiento muy bajo en dominios no vistos: BLEU 5,59 en kus→eng y 3,57 en eng→kus en el conjunto multi-dominio (proverbios, diccionario, UI, canciones).
- Sesgo de dominio: el 62,7 % del corpus de entrenamiento es texto bíblico, lo que puede sobrerrepresentar vocabulario y estilo religiosos.
- Limitación de longitud: solo frases de hasta 192 tokens; el texto largo debe dividirse, lo que puede romper la coherencia entre frases.
- Sensibilidad a la ortografía: requiere ortografía Agolle con ɛ, ɔ, ʋ, ŋ y apóstrofo recto; variantes ortográficas de Burkina o caracteres alternativos degradan la calidad.
- Riesgo de alucinación en traducción: como todo modelo generativo, puede producir traducciones fluidas pero incorrectas, especialmente en frases ambiguas o fuera de dominio.
- Datos de entrenamiento con retro-traducción automática (1.979 pares en junio y un pool de 6.917 frases en agosto), lo que puede introducir errores sistemáticos.
- La model card advierte de que afirmaciones de versiones anteriores (embedding sembrado con dagbani, datos y cómputo de entrenamiento) eran incorrectas o no verificadas; conviene citar solo la versión corregida de noviembre de 2026.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en entornos sin transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrinceAlhassanNasamu/kusaal-nllb-600M
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- Modelo hermano: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-nllb600m-v1
- Dataset corpus paralelo: https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-english-parallel-corpus
- Dataset benchmark de Wikipedia: https://huggingface.co/datasets/PrinceAlhassanNasamu/kusaal-wikipedia-benchmark
- Repositorio de minería de datos: https://github.com/NasamuAlhassan/kusaal-mt
- GhanaNLP: https://ghananlp.org
