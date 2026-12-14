# TigreGotico/opus-mt-pt-mwl

## Resumen

opus-mt-pt-mwl es un modelo de traducción automática neuronal desarrollado por TigreGotico que traduce de portugués europeo (`pt`) a mirandés (`mwl`), una lengua romance minoritaria hablada en el noreste de Portugal. Se trata de un fine-tuning de Helsinki-NLP/opus-mt-itc-itc, un modelo Marian de aproximadamente 62,9 millones de parámetros, adaptado específicamente al par portugués-mirandés mediante un conjunto de datos paralelos construidos por el propio autor.

El modelo resulta relevante porque el mirandés cuenta con muy pocos recursos digitales y prácticamente no existen sistemas de traducción específicos para este par lingüístico. La propuesta combina pares nativos retro-traducidos con un preentrenamiento sobre casi un millón de pares sintéticos generados por un traductor basado en reglas, lo que permite obtener mejoras medibles frente al modelo base y frente al traductor de reglas en los conjuntos de evaluación disponibles.

Al ser un modelo Marian de tamaño compacto (62,9 M de parámetros), está pensado para despliegue ligero en CPU o GPU de gama baja, con una ventana de contexto propia de los modelos Marian (habitualmente limitada a secuencias cortas) y soporte para los dos idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 62.887.107 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo Marian; la model card no declara un valor explícito) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | portugués europeo (`pt`), mirandés (`mwl`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian del checkpoint base Helsinki-NLP/opus-mt-itc-itc, un transformer encoder-decoder de aproximadamente 62,9 millones de parámetros orientado a traducción automática. La adaptación al par portugués-mirandés se realizó mediante fine-tuning supervisado con los datos del dataset TigreGotico/mwl-text.

El entrenamiento se estructuró en dos fases. Primero, el modelo se preentrena durante 2 épocas sobre 986.878 pares sintéticos: el lado portugués proviene de frases de TigreGotico/portuguese_diacritized_text y el lado mirandés es la salida del traductor basado en reglas pt2mirandese 0.3.5a2. Después, se ajusta sobre pares nativos: 56.589 pares de frases mirandeses nativas (blogs, textos de Sendim, Wikisource, cuentos) traducidas al portugués con claude-haiku-5-5, más 5.006 pares literarios alineados de Wikisource. Se aplicó un filtro de solapamiento con el conjunto de test (coincidencia normalizada o de 6-gramas de palabras) que eliminó 828 pares de `native_backtranslated.tsv` y 535 de `wikisource_literary_v2.tsv`, incluidos los 500 ejemplos de test. El 2 % aleatorio de los pares nativos se reservó como conjunto de desarrollo para early stopping.

Los hiperparámetros de entrenamiento fueron: learning rate 5e-5, batch efectivo 32, precisión fp16, hasta 10 épocas sobre los pares nativos con early stopping (paciencia 2) y beam 5 en inferencia. La ortografía mirandesa sigue la Convención Ortográfica de 1999. La model card indica además que no se empleó texto de la Wikipedia en mirandés porque un hablante nativo lo describió como traducción automática de baja calidad.

## Capacidades

- Traducción automática de portugués europeo a mirandés, con el prefijo `>>mwl<<` antepuesto a la frase origen.
- Generación de texto en mirandés estándar conforme a la Convención Ortográfica de 1999.
- Traducción de frases y párrafos cortos (limitación típica de los modelos Marian, no cuantificada en la model card).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte multimodal (visión, audio) ni capacidades de código o matemáticas.
- Modelo unidireccional: para la dirección inversa existe un modelo separado, TigreGotico/opus-mt-mwl-pt.

## Casos de uso

- Traducción de contenidos culturales y literarios al mirandés: el modelo se entrenó con textos de Wikisource y cuentos, por lo que es adecuado para digitalizar o traducir material divulgativo y literario hacia esta lengua minoritaria.
- Localización de interfaces y documentación para comunidades mirandófonas: al ser un modelo compacto (62,9 M de parámetros) puede desplegarse en servidores modestos para traducir cadenas cortas de aplicaciones o sitios web.
- Apoyo a la enseñanza del mirandés: el modelo puede servir como herramienta de consulta para estudiantes y docentes que necesiten traducciones rápidas de frases del portugués, con la advertencia de que la salida debe revisarse.
- Preservación lingüística y creación de recursos: el modelo puede generar borradores de traducción que después se validan con hablantes nativos, acelerando la producción de corpus paralelos.
- Traducción de materiales administrativos o divulgativos de ámbito local: para textos institucionales de la región de Miranda do Douro, el modelo ofrece una primera versión que reduce el trabajo manual.
- Integración en pipelines de procesamiento de texto: al ser un modelo Marian estándar, se integra con la librería `transformers` (MarianMTModel y MarianTokenizer) y puede encadenarse con otros procesos de NLP.
- Sistemas de accesibilidad o subtitulado: para contenidos breves en portugués destinados a audiencias mirandófonas, el modelo puede generar subtítulos o transcripciones preliminares.

## Benchmarks y rendimiento

La model card reporta evaluaciones con chrF e intervalos de confianza bootstrap al 95 % (sacrebleu, 1.000 muestras). Los resultados se comparan con el traductor basado en reglas pt2mirandese 0.2.5a2 y con el modelo base:

| Conjunto de test | Pares | Fuente | pt2mirandese 0.2.5a2 (reglas) | Modelo base | Este modelo |
|---|---:|---|---:|---:|---:|
| Frases de Sendim | 86 | Traducciones de un autor nativo | 72.4 [69.0, 76.0] | 63.8 | 74.7 [70.8, 78.9] |
| Vocabulario de Sendim | 254 | Glosario del mismo curso | 62.4 | 48.2 | 64.1 [58.8, 69.1] |
| Tatoeba | 35 | Humano | 62.7 | 54.4 | 61.9 [54.6, 75.6] |

La model card advierte de que la puntuación de la muestra de Wikisource (89.2) no es una prueba justa porque otras líneas de las mismas obras están en los datos de entrenamiento. También señala que los conjuntos de test son pequeños y que las diferencias inferiores a unos 5 puntos de chrF quedan dentro de los intervalos.

Se probaron configuraciones alternativas sin ganancia significativa: sin preentrenamiento (74.7, 59.5 y 60.7 chrF), con una etapa de Wikipedia en mirandés (74.8, 60.2 y 61.5) y con reranking mediante un modelo de lenguaje de 3-gramas (sin mejoras significativas). El repositorio contiene `scores.json` con chrF, BLEU y exact match, así como los ficheros `hyps/` con las salidas del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 62,9 millones de parámetros en fp16, el peso ocupa aproximadamente 126 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM disponibles.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU con latencias aceptables para frases cortas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: la model card muestra uso con `transformers` (MarianMTModel, MarianTokenizer). No se documentan explícitamente otras opciones como vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Marian estándar puede exportarse a otros formatos con herramientas de conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TigreGotico/opus-mt-pt-mwl | 62,9 M | pt → mwl | no disponible | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-itc-itc (modelo base) | ~64 M | lenguas itálicas (itc) | no disponible | Apache-2.0 | Hugging Face |
| TigreGotico/opus-mt-mwl-pt | no disponible | mwl → pt | no disponible | no disponible | Hugging Face |
| pt2mirandese 0.2.5a2 (traductor basado en reglas) | no aplica | pt → mwl | no aplica | no disponible | Referenciado en la model card |

El modelo base obtiene chrF de 63.8, 48.2 y 54.4 en los tres conjuntos de test, mientras que este modelo alcanza 74.7, 64.1 y 61.9 respectivamente, lo que supone mejoras de entre 7,5 y 15,9 puntos en los conjuntos de Sendim y una mejora menor en Tatoeba. Frente al traductor de reglas, el modelo supera en los dos conjuntos de Sendim y queda ligeramente por debajo en Tatoeba (61.9 frente a 62.7, dentro de los intervalos de confianza).

## Limitaciones y advertencias

- El lado portugués de la mayoría de los pares de entrenamiento es generado por máquina, por lo que entradas en portugués con un estilo alejado de ese registro pueden producir traducciones peores.
- Los conjuntos de test son pequeños (86, 254 y 35 pares) y las diferencias inferiores a unos 5 puntos de chrF están dentro de los intervalos de confianza, por lo que las comparaciones finas deben tomarse con cautela.
- El mirandés tiene variantes regionales (central, raiano, sendinés); el modelo escribe en el estándar de la Convención Ortográfica de 1999 y puede no reflejar variantes locales.
- Riesgo de alucinación y de errores de traducción en frases largas o fuera de dominio, propio de un modelo Marian de tamaño reducido.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento tienen licencias mixtas según la model card del dataset `mwl-text`, lo que debe revisarse antes de un uso comercial.
- No se documenta el uso de texto de la Wikipedia en mirandés por su baja calidad, lo que limita la cobertura de vocabulario técnico o enciclopédico.
- El modelo es unidireccional (pt → mwl); para la dirección inversa debe usarse TigreGotico/opus-mt-mwl-pt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/opus-mt-pt-mwl
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-itc-itc
- Modelo en dirección inversa: https://huggingface.co/TigreGotico/opus-mt-mwl-pt
- Dataset de entrenamiento: https://huggingface.co/datasets/TigreGotico/mwl-text
- Dataset de texto portugués con diacríticos: TigreGotico/portuguese_diacritized_text (referenciado en la model card)
