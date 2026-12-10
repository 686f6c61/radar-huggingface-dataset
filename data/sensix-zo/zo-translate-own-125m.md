# sensix-zo/zo-translate-own-125m

## Resumen

zo-translate-own-125m es un modelo de traducción automática de tipo encoder-decoder con forma de mBART, desarrollado por el usuario sensix-zo, orientado a la traducción entre el inglés y 24 lenguas del grupo kuki-chin (también llamadas zo), habladas principalmente en el noreste de la India, Birmania y Bangladés. El modelo se entrenó desde cero, sin partir de ningún modelo preentrenado existente, con un vocabulario BPE a nivel de byte propio de 32.000 piezas construido a partir del corpus del propio proyecto. Cuenta con 124,6 millones de parámetros, lo que lo sitúa en la gama ligera y permite ejecutarlo en CPU sin dificultad.

El problema que aborda es la escasez de recursos para lenguas de bajos recursos: la mayoría de estos idiomas carecen de sistemas de traducción viables, y los modelos multilingües generalistas rinden mal en ellos. El modelo selecciona el idioma de destino mediante una etiqueta de prefijo (por ejemplo, `<2pck>` para paite), sin necesidad de indicar el idioma de origen, que detecta de forma implícita. Su punto fuerte declarado es la traducción inglés-paite, mizo, tedim y hmar, incluyendo pasajes largos; su punto débil es la traducción directa entre dos lenguas zo, las palabras sueltas de diccionario y los idiomas con pocos datos.

La relevancia actual reside en que ofrece una base abierta y ajustable para lenguas prácticamente desatendidas por la industria, publicada el 30 de noviembre de 2026. Es la primera entrega de traducción propia del proyecto y se plantea explícitamente como punto de partida para ajuste fino, no como un producto final. El modelo se distribuye con licencia libre para uso y ajuste, aunque con advertencias sobre los derechos del texto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con forma de mBART (seq2seq) |
| Parametros totales | 124.641.536 (124,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada en entrenamiento; salida recomendada de hasta 200 tokens nuevos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés y 24 lenguas kuki-chin/zo: pck, lus, cnh, ctd, tcz, hmr, smt, vap, cfm, zom, gnb, csy, bgr, cnk, hlt, mrh, zyp, lmk, dao, cnw, czt, biu, kmm, aim |
| Licencia | other, con nombre `free-to-use-and-fine-tune` (uso y ajuste libres; sin texto legal formal adjunto) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de arquitectura análoga a mBART, con 124,6 millones de parámetros y un tokenizador BPE a nivel de byte de 32.000 piezas entrenado específicamente para este proyecto. No deriva de ningún modelo preexistente: se entrenó desde cero. El mecanismo de control de idioma consiste en un prefijo de destino (`<2xx>`) delante del texto de origen; el modelo infiere el idioma de origen sin etiqueta explícita. La generación recomendada emplea búsqueda por haces con 4 haces, `no_repeat_ngram_size=4` y `max_new_tokens` en torno a 200.

El corpus de entrenamiento comprende aproximadamente 4,3 millones de pares de frases y entradas léxicas entre las 24 lenguas y el inglés, construido por el autor a partir de fuentes públicas y propias: traducciones de la Biblia, noticias y artículos con versión inglesa, texto web, diccionarios y listas de palabras, libros escolares y frases cotidianas revisadas manualmente. El paite representa más de la mitad de los datos; para thadou, hmar, zou, vaiphei, simte y tedim la mayoría de pares reales son versículos bíblicos. El conjunto de entrenamiento no es público. El checkpoint publicado corresponde al guardado final (paso 120.330) de la ejecución `zo-translate-own-125m-full`. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Traducción automática texto a texto entre inglés y 24 lenguas kuki-chin, con selección del idioma de destino mediante etiqueta de prefijo.
- Detección implícita del idioma de origen, sin etiqueta de origen.
- Buen rendimiento declarado en inglés a y desde paite, mizo, tedim y hmar, incluidos pasajes largos.
- Traducción de frases cotidianas, versículos bíblicos y texto narrativo sencillo.
- Generación condicionada por prefijo de idioma, con soporte de búsqueda por haces y control de repetición.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No dispone de visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al conjunto de lenguas listado; sin capacidades generales fuera de la traducción.

## Casos de uso

- Traducción de contenido religioso y comunitario: el modelo traduce versículos y pasajes bíblicos entre inglés y lenguas como mizo, tedim o hmar, ámbito donde la mayoría de pares de entrenamiento son versículos, lo que lo hace adecuado para digitalizar y difundir textos eclesiales.
- Localización de material educativo: traducción de frases y párrafos de libros escolares y materiales didácticos del inglés a paite u otras lenguas con datos suficientes, útil para organizaciones que producen recursos en lenguas minoritarias.
- Atención ciudadana y servicios públicos: traducción de avisos, formularios y comunicaciones administrativas breves del inglés a lenguas zo, dividiendo el texto en frases por debajo de 256 tokens.
- Punto de partida para ajuste fino: investigadores que necesiten un modelo base para una lengua zo concreta pueden partir de este checkpoint y continuar el entrenamiento con datos propios, dado que la licencia permite el ajuste.
- Traducción inversa de testimonios y entrevistas: conversión al inglés de relatos orales transcritos en paite, mizo o tedim para su análisis o publicación.
- Preservación lingüística: generación de pares de frases inglés-lengua zo para ampliar corpus y diccionarios de lenguas con pocos recursos, siempre con revisión humana.
- Prototipado en entornos sin GPU: al ser un modelo de 124,6 M de parámetros, puede ejecutarse en CPU para pruebas y demostraciones de traducción en aplicaciones locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente ejemplos cualitativos de salida (por ejemplo, "Good morning, how are you?" traducido al paite como "Zingkalpha, nang bangchi na hia?") y una evaluación cualitativa por idioma según la cantidad de datos, sin métricas numéricas como BLEU, chrF, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (124,6 M de parámetros, aproximadamente 0,5 GB de pesos); menos aún si se convierte a fp16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo es viable en GTX 1650, RTX 3050 o superiores, así como en A100 o H100 para despliegues por lotes.
- Cabe holgadamente en GPU de consumo e incluso en CPU: los ejemplos de la model card se ejecutaron en la CPU de un Mac.
- Opciones de despliegue: transformers con `AutoModelForSeq2SeqLM` (versión 5.22 o superior recomendada, ya que versiones 4.x pueden no cargar el tokenizador); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; con 4 haces y salidas de hasta 200 tokens, se espera una latencia baja en CPU y muy baja en GPU, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zo-translate-own-125m | 124,6 M | 256 tokens de entrada | Inglés + 24 lenguas zo | free-to-use-and-fine-tune | Hugging Face, transformers |
| mBART-50 (Meta) | ~610 M | 1024 tokens | 50 idiomas, sin lenguas zo específicas | MIT | Hugging Face, transformers |
| NLLB-200-distilled-600M (Meta) | ~600 M | 512 tokens | 200 idiomas, cobertura escasa de lenguas zo | CC-BY-NC 4.0 | Hugging Face, transformers |

La comparación se basa en características publicadas de los modelos alternativos; no se dispone de datos de rendimiento comparativo en las lenguas zo para establecer diferencias cuantitativas. Frente a mBART-50 y NLLB-200, este modelo es mucho más pequeño y está especializado en un grupo lingüístico concreto, mientras que los generalistas ofrecen mayor cobertura pero menor profundidad en estas lenguas.

## Limitaciones y advertencias

- Traducción directa entre dos lenguas zo prácticamente inútil; el modelo está pensado para pares con el inglés.
- Rendimiento débil o inutilizable en las lenguas marcadas como "Little" (bawm, khumi, matu, mara, zyphe, lamkang, daai, ngawn, zotung, biate, kom, aimol), con entre 0 y unos pocos cientos de pares reales.
- Mal rendimiento en palabras sueltas de diccionario y en texto técnico.
- Riesgo de repetición de una misma palabra en salidas largas, observado en thadou, tedim y hmar; se recomienda mantener `no_repeat_ngram_size=4`.
- Entradas superiores a 256 tokens no vistas en entrenamiento; es necesario dividir textos largos en frases o párrafos breves.
- Riesgo de alucinación y de traducciones plausibles pero incorrectas, especialmente en lenguas con pocos datos.
- Sesgos derivados del corpus: fuerte peso del paite y de textos bíblicos, lo que puede desviar el registro y el vocabulario hacia ámbitos religiosos.
- Restricciones de licencia: aunque el uso y el ajuste son libres, parte del texto de entrenamiento (libros escolares de Bharatavani, Gobierno de la India) es solo para uso educativo y de investigación no comercial, y noticias, blogs y escrituras pertenecen a sus editores; conviene valorarlo antes de construir un producto comercial.
- Sin texto legal formal adjunto a la licencia, lo que dificulta la seguridad jurídica en producción.
- Requiere transformers 5.22 o superior para cargar el tokenizador correctamente.
- El conjunto de entrenamiento no es público, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensix-zo/zo-translate-own-125m
