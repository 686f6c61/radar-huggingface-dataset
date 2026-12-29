# Sefaria/BERURIA-NER

## Resumen
BERURIA-NER es un modelo de reconocimiento de entidades nombradas (NER) para textos judíos en inglés, desarrollado por Sefaria a partir de BERURIA, un ModernBERT-base con preentrenamiento continuado sobre el corpus en inglés de Sefaria. Resuelve la tarea de localizar y etiquetar cuatro tipos de fragmentos en traducciones inglesas, comentarios y hojas de fuentes: personas (`Person`), lugares (`Place`), términos de Torá (`Term`) y citas o referencias (`Citation`).

El problema que aborda es estructural: el pipeline de enlazado de Sefaria necesitaba detectar menciones de personas, lugares, términos técnicos y referencias textuales en inglés antes de vincularlas a temas o entradas de glosario. Según la model card, el reconocedor anterior de Sefaria obtiene 71,6 de F1 en Person y Citation en pasajes aleatorios, frente a 87,2 de BERURIA-NER, y no etiquetaba lugares ni términos.

El modelo tiene 154.219.785 parámetros, se distribuye como `token-classification` en la librería `transformers` con pesos en safetensors (repo de 1,2 GB) y está pensado para funcionar junto a BERURIA-NEL, el modelo de enlazado entrenado sobre las etiquetas de esta versión. Su etiquetado usa formato BIO con nueve etiquetas (`O`, `B/I` para las cuatro categorías).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (Transformer encoder), con preentrenamiento continuado sobre el corpus en inglés de Sefaria |
| Parametros totales | 154.219.785 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER, etiquetas BIO: O, B-Person, I-Person, B-Place, I-Place, B-Term, I-Term, B-Citation, I-Citation) |
| Modelo base | Sefaria/BERURIA |

## Arquitectura y entrenamiento
La arquitectura es un encoder ModernBERT-base (154,2M de parámetros) con el preentrenamiento continuado sobre el corpus en inglés de Sefaria y un ajuste fino posterior para etiquetado de spans con formato BIO. La model card reporta que el preentrenamiento de dominio aporta mejoras medibles: frente a `answerdotai/ModernBERT-base` ajustado con los mismos ajustes y una versión anterior de los datos, BERURIA obtiene 82,6 frente a 80,7 en el test aleatorio, y 85,7 frente a 82,1 (Person y Citation) y 86,7 frente a 82,7 (Place y Term) en el test gold.

El entrenamiento usó 5.065 pasajes en inglés, todos de Sefaria: aproximadamente el 80 % son pasajes de biblioteca muestreados entre libros y el 20 % son texto en inglés de los propios autores en hojas de fuentes públicas. El etiquetado es mayoritariamente sintético: cada pasaje fue etiquetado de forma independiente por dos LLM (Gemini 3.8 Flash y Claude Sonnet 5.5) bajo las convenciones del autor; Claude Opus 5.5 resolvió las discrepancias y revisó de nuevo los 600 pasajes más difíciles de aprender. Se añadió un conjunto gold de 712 pasajes del conjunto gold del enlazador en inglés de Sefaria (etiquetas humanas de Person y Citation) adaptado a las convenciones actuales con Opus, y unos 2.000 pasajes seleccionados mediante aprendizaje activo en dos rondas, donde el modelo era menos seguro o discrepaba más con el enlazador actual de Sefaria. No se informa de RLHF ni DPO.

## Capacidades
- Reconocimiento de entidades de tipo `Person`, incluidos nombres divinos y epítetos usados como nombre (*Rabbi Akiva*, *Rashi*, *Holy One, blessed be He*).
- Reconocimiento de `Place` (*Jerusalem*, *Babylonia*, *the land of Naftali*).
- Reconocimiento de `Term`: términos de Torá en hebreo, arameo o inglés que un lector podría necesitar glosados (*etrog*, *ritual bath*, *terumah*).
- Reconocimiento de `Citation`: referencias a obras o lugares dentro de una obra (*Mishnah Arakhin 3:4*, *Rif Bava Metzia 12a*, *previous mishna*).
- Etiquetado con fronteras exactas de span en esquema BIO.
- Integración prevista con BERURIA-NEL para el enlazado de entidades a temas o entradas de glosario de Sefaria, con abstención (95 % de precisión en menciones de la biblioteca en held-out, según la model card).
- Utilidades de postprocesado (`postprocess.py`) para unir spans partidos dentro de un mismo nombre y ampliar spans a palabras completas.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso
- Enriquecimiento del corpus de Sefaria: pasar traducciones al inglés y comentarios por el pipeline para extraer menciones de personas, lugares, términos y citas antes de enlazarlas con BERURIA-NEL a temas y glosarios.
- Construcción de índices y buscadores semánticos sobre biblioteca judía: las etiquetas de `Citation` permiten extraer referencias cruzadas de forma estructurada para generar grafos de citas entre tratados, comentarios y hojas de fuentes.
- Glosado automático para lectores: detectar `Term` en un pasaje y ofrecer la entrada de glosario correspondiente, útil en interfaces de lectura con anotaciones emergentes.
- Procesado de hojas de fuentes generadas por usuarios: el modelo se entrenó en parte con texto de hojas públicas, por lo que es adecuado para normalizar y estructurar el contenido creado por la comunidad.
- Verificación de referencias en edición digital: comprobar que las citas de un texto nuevo o digitalizado siguen las convenciones de Sefaria (un localizador por span, rangos en un solo span, paréntesis fuera del span) antes de publicarlas.
- Detección de menciones para desambiguación posterior: extraer candidatos `Person` y `Place` en lotes y enviarlos a un enlazador para la resolución de identidad, con abstención cuando la confianza es baja.
- Evaluación comparativa de pipelines NER en dominio religioso: servir como línea base reproducible para medir el efecto del preentrenamiento de dominio frente a ModernBERT-base genérico en textos de Torá y Talmud en inglés.

## Benchmarks y rendimiento
Evaluación con F1 de span de fronteras y etiquetas exactas; cada conjunto de test está excluido del entrenamiento.

| Conjunto de test | Person | Place | Term | Citation | All |
|---|---|---|---|---|---|
| 300 pasajes aleatorios de biblioteca y hojas (etiquetas de LLM) | 87,9 | 87,8 | 81,9 | 85,3 | 85,3 |
| 171 pasajes del gold set del enlazador, Person y Citation (etiquetas humanas revisadas) | 84,8 |  |  | 88,6 | 86,6 |
| Mismos pasajes, Place y Term (etiquetas de LLM revisadas) |  | 89,6 | 86,0 |  | 87,0 |

Comparación reportada en la model card:

| Modelo | Person y Citation (pasajes aleatorios) | Person y Citation (gold) | Place y Term (gold) |
|---|---|---|---|
| BERURIA-NER (datos actuales) | 87,2 | 85,7 | 86,7 |
| BERURIA-NER (versión anterior de datos) | 82,6 | no disponible | no disponible |
| `answerdotai/ModernBERT-base` ajustado con los mismos ajustes | 80,7 | 82,1 | 82,7 |
| Reconocedor actual del enlazador de Sefaria | 71,6 | no disponible | no etiqueta |

## Requisitos de hardware
- VRAM estimada: no publicada por el autor. Con 154,2M de parámetros en fp32, los pesos ocupan unos 0,62 GB; en fp16/bf16, unos 0,31 GB. A ello hay que sumar activaciones y memoria del tokenizador, por lo que una estimación conservadora es de 1-2 GB de VRAM para inferencia por lotes pequeños en fp16/bf16.
- GPU recomendadas: al tratarse de un encoder de 154M, cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090), en GPU de servidor (A100, H100) y en CPU para cargas moderadas. La model card no recomienda GPU específicas.
- Cabe en GPU consumer: sí, en todas las gamas actuales; el modelo ocupa menos de 1,2 GB en disco tal como se publica.
- Opciones de despliegue: el ejemplo oficial usa `transformers.pipeline("token-classification", ...)` con `aggregation_strategy="simple"`. El autor no documenta configuraciones para vLLM, TGI, llama.cpp ni Ollama, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Incluye `postprocess.py` para unir spans partidos y ampliar a palabras completas, paso recomendado para el pipeline de Sefaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERURIA-NER (este modelo) | 154.219.785 | no disponible | NER en inglés sobre textos judíos: Person, Place, Term, Citation | no disponible | Hugging Face, safetensors |
| Sefaria/BERURIA | no disponible | no disponible | Base ModernBERT con preentrenamiento continuado en el corpus inglés de Sefaria | no disponible | Hugging Face |
| Sefaria/BERURIA-NEL | no disponible | no disponible | Enlazado de entidades a temas/glosarios de Sefaria (95 % precisión en held-out) | no disponible | Hugging Face |
| `answerdotai/ModernBERT-base` ajustado al dominio | modelo base ModernBERT-base | no disponible | Línea base genérica para la misma tarea | no disponible | Hugging Face |

La comparación operativa directa es con el reconocedor actual del enlazador de Sefaria (71,6 de F1 en Person y Citation frente a 87,2) y con el modelo base sin preentrenamiento de dominio (80,7 frente a 82,6 en el test aleatorio).

## Limitaciones y advertencias
- Solo inglés. La model card indica que para hebreo hay que usar los modelos basados en BEREL.
- Las etiquetas de entrenamiento y del test aleatorio provienen mayoritariamente de LLM, no de anotadores humanos; donde los dos etiquetadores discreparon, la etiqueta es menos fiable.
- `Term` es la etiqueta más difícil y subjetiva: concentra casi la mitad de los errores, con F1 de 81,9 en el test aleatorio y 86,0 en el gold de Place y Term.
- El modelo detecta spans pero no identifica a qué persona, lugar o término se refiere cada uno; para eso debe combinarse con BERURIA-NEL.
- BERURIA-NEL se entrenó sobre las etiquetas de la revisión `65aa977acb` de este modelo; reentrenar BERURIA-NER puede desplazar la precisión de BERURIA-NEL.
- Riesgo de alucinación no aplicable como generador de texto, pero sí de etiquetado incorrecto de fronteras de span y de split de spans (para eso existe `postprocess.py`).
- La licencia no está indicada en la información disponible; no hay confirmación de permisos de uso comercial.
- El modelo puede dividir spans dentro de un mismo nombre en casos raros (*Mishnah* + *Berurah (442:45*, *Kirjath || Arba*), lo que requiere postprocesado antes de usarlo en producción.
- No hay datos publicados de longitud de contexto efectiva ni de cuantizaciones; cualquier plan de despliegue debe validarse empíricamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sefaria/BERURIA-NER
- Modelo base BERURIA: https://huggingface.co/Sefaria/BERURIA
- Modelo de enlazado BERURIA-NEL: https://huggingface.co/Sefaria/BERURIA-NEL
- Sefaria (biblioteca): https://www.sefaria.org/
- Sefaria Tanakh: https://www.sefaria.org/texts/Tanakh
- Sefaria en hebreo: https://kehot.sefaria.org/
- Traducciones al inglés de Sefaria: https://www.sefaria.org.il/translations/en?set-language-cookie
- Creación de hojas de fuentes en Sefaria: https://voices.sefaria.org/getstarted/
