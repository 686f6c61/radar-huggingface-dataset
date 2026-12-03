# temp-anon/conlid-sinhala-script-lid-target-only

## Resumen

ConLID Sinhala-script LID (target-only) es un modelo de identificacion de idioma (LID, language identification) derivado de `epfl-nlp/ConLID` mediante ajuste fino supervisado. Lo publica el autor anonimo `temp-anon` como parte de un trabajo sobre identificacion de lenguas escritas en alfabeto sinhala. Su proposito concreto es resolver un problema que el modelo base no cubre: separar sinhala, pali y sanscrito cuando los tres aparecen escritos en escritura sinhala (`sin_Sinh`, `pli_Sinh`, `san_Sinh`), casos que el ConLID original etiqueta indiscriminadamente como sinhala.

El modelo es un clasificador de texto con 287.224.629 parametros (aproximadamente 287 M), pesos en safetensors y libreria PyTorch, empaquetado en un repositorio de 1,1 GB. Mantiene la arquitectura y el tokenizador del modelo base y solo modifica la cabeza de clasificacion y el ajuste de pesos para las tres etiquetas objetivo, anadiendo las que faltaban en el vocabulario de salida original. El regimen de entrenamiento es "target-only": solo se usan datos de sinhala, pali y sanscrito, sin reentrenamiento sobre el resto de idiomas.

Su relevancia es practica: el sinhala, el pali y el sanscrito comparten alfabeto y, en corpus religiosos y literarios, aparecen mezclados con frecuencia. Un LID generico los confunde. Este checkpoint ofrece una precision del 99,02 % en el conjunto de test objetivo (18.982 filas) y un macro-F1 de 0,9842 para las tres clases objetivo, manteniendo un rendimiento razonable en las ocho etiquetas de replay (macro-F1 0,9527 en FLORES+ hybrid). Es, por tanto, una pieza de preprocesamiento para pipelines de corpus multilingues, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para clasificacion de texto (derivada de epfl-nlp/ConLID) |
| Parametros totales | 287.224.629 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de |
| Licencia | other (hereda la del modelo base epfl-nlp/ConLID) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo parte de la revision `bb370277ea6ebb4f801868db5a4d3dbb3f2e7fd6` de `epfl-nlp/ConLID` y aplica un ajuste fino de adaptacion "target-only" con semilla 42. La busqueda de hiperparametros se hizo sobre una rejilla de learning rate [0,02; 0,05; 0,2], seleccionando 0,2 y 3 epocas de un maximo de 3. El criterio de seleccion fue maximizar la metrica `macro_target3` en validacion, con valor 0,9814; en caso de empate se conserva el primer resultado encontrado (menor learning rate y epoca mas temprana). El conjunto de entrenamiento tiene 151.979 filas y el de validacion 18.999. El registro completo de la rejilla esta en `training/selection_log.csv` del repositorio.

La innovacion tecnica no esta en la arquitectura sino en la estrategia de datos y etiquetas: el modelo conserva las etiquetas de salida originales del ConLID y anade las que faltaban para representar las tres variedades en escritura sinhala. El ajuste se limita a datos objetivo, lo que evita degradar el comportamiento sobre el resto de idiomas, y se evalua con conjuntos "hybrid" en los que las filas en escritura sinhala de cada benchmark se sustituyen por el split de test objetivo, mientras el resto de etiquetas se puntua con las filas propias de cada benchmark. Las predicciones no estan restringidas al conjunto de etiquetas esperado. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del corpus ni el uso de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Identificacion de idioma a nivel de fragmento de texto, con salida de etiqueta y confianza por prediccion.
- Distincion fina entre sinhala, pali y sanscrito cuando los tres estan escritos en escritura sinhala.
- Replay de ocho etiquetas adicionales: `san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn` y `deu_Latn`.
- Normalizacion de entrada integrada en el pipeline de inferencia: NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ y colapso de espacios en blanco.
- Clasificacion multietiqueta restringida por vocabulario, con probabilidades por clase.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente; es exclusivamente un clasificador.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Curaduria de corpus religiosos y literarios: separar pasajes en pali y sanscrito transcritos en escritura sinhala dentro de colecciones de textos budistas, usando la etiqueta y la confianza devueltas para enrutar cada fragmento a su subcorpus.
- Preprocesamiento para entrenamiento de modelos multilingues: etiquetar grandes volumenes de texto antes de construir mezclas de datos, de modo que el sinhala, el pali y el sanscrito no se agrupen bajo una sola etiqueta y se puedan ponderar por separado.
- Filtrado de calidad en pipelines de datos web: detectar fragmentos mal etiquetados o mezclados en repositorios de documentos y descartar o reclasificar los que el LID generico confunde.
- Analisis linguistico y dialectologico: cuantificar la proporcion de pali y sanscrito en escritura sinhala en un corpus determinado, con intervalos de confianza bootstrap ya calculados por el autor para las metricas de referencia.
- Indexacion y busqueda multilingue: asignar metadatos de idioma a documentos para que un motor de busqueda o un sistema de recuperacion filtre por lengua con precision en el caso sinhala-pali-sanscrito.
- Enrutamiento en sistemas de traduccion o TTS: decidir que modelo de traduccion o de sintesis aplicar a un texto antes de procesarlo, evitando enviar pali o sanscrito a un modelo entrenado solo para sinhala.
- Auditoria de datasets publicos: reproducir las evaluaciones hybrid descritas (FLORES+, CommonLID, WiLI-2018) para comprobar la calidad de las etiquetas de idioma de un corpus propio.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las etiquetas evaluadas son las tres objetivo (`sin_Sinh`, `pli_Sinh`, `san_Sinh`) y ocho de replay (`san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn`). Los valores son estimaciones puntuales con intervalos de confianza bootstrap al 95 %.

| Conjunto de evaluacion | n | Accuracy | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Target test (sinhala/pali/sanscrito) | 18.982 | 0,9902 [0,9888; 0,9916] | 0,9842 [0,9815; 0,9868] | 0,9842 [0,9815; 0,9868] | n/a |
| FLORES+ hybrid | 27.078 | 0,9723 [0,9704; 0,9742] | 0,9613 [0,9588; 0,9641] | 0,9842 [0,9814; 0,9867] | 0,9527 [0,9492; 0,9564] |
| CommonLID hybrid | 89.874 | 0,7809 [0,7782; 0,7837] | 0,9275 [0,9249; 0,9298] | 0,9801 [0,9774; 0,9829] | 0,9078 [0,9045; 0,9105] |
| WiLI-2018 hybrid | 22.469 | 0,9853 [0,9837; 0,9868] | 0,9751 [0,9715; 0,9785] | 0,9839 [0,9813; 0,9865] | 0,9713 [0,9661; 0,9760] |

La caida de accuracy en CommonLID hybrid (0,7809) frente al resto de conjuntos se explica por el desequilibrio de clases de ese benchmark y no por un fallo en las tres etiquetas objetivo, que se mantienen por encima de 0,98 de macro-F1. No se han publicado comparaciones directas con otros modelos LID en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,1-1,2 GB solo para pesos, mas memoria de activaciones y tokenizador; en la practica conviene reservar 2-3 GB.
- En fp16 o bf16 los pesos ocupan unos 575 MB; con cuantizacion int8 se reduciria a unos 290 MB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Cabe en consumer GPU como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter (A100, H100) cuando se procesan lotes grandes.
- Es viable en CPU para inferencia por lotes pequenos, dado el tamano de 287 M de parametros.
- Opciones de despliegue: el autor proporciona un cargador propio (`lidpipe.models.load`) dentro del repositorio de codigo; al ser un modelo PyTorch estandar tambien puede servirse con TorchServe, FastAPI o un pipeline de Hugging Face `text-classification`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| temp-anon/conlid-sinhala-script-lid-target-only | 287 M | no disponible | LID con separacion sinhala/pali/sanscrito en escritura sinhala | other | Hugging Face |
| epfl-nlp/ConLID (modelo base) | no disponible en la informacion | no disponible | LID multilingue general; etiqueta las tres variedades como sinhala | other | Hugging Face |
| CLD3 (Google) | no disponible | no disponible | LID clasico basado en n-gramas | licencia de Google | Libreria open source |
| fastText lid.176 | no disponible | no disponible | LID con embeddings de subpalabras | MIT | Repositorio de fastText |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; el autor solo publica resultados del propio checkpoint frente a su modelo base en los conjuntos hybrid descritos.

## Limitaciones y advertencias

- Es un clasificador de idioma, no un modelo generativo: no produce texto, no razona y no ejecuta herramientas.
- El ajuste es target-only, por lo que la mejora se concentra en las tres etiquetas objetivo; el rendimiento en las ocho etiquetas de replay depende del modelo base y puede degradarse en dominios alejados de los benchmarks evaluados.
- El accuracy en CommonLID hybrid cae a 0,7809, lo que indica sensibilidad al desequilibrio de clases y a la composicion del corpus; conviene validar sobre datos propios antes de desplegar.
- La licencia es `other` y hereda la del modelo base `epfl-nlp/ConLID`; es imprescindible revisar los terminos de esa licencia antes de cualquier uso comercial.
- El autor es anonimo y el modelo se publico en 2026 con solo 25 descargas y 1 like; no hay garantia de mantenimiento ni de soporte.
- No se documentan sesgos especificos, pero al entrenarse solo con datos de las tres variedades puede presentar sesgo hacia las clases objetivo en textos ambiguos o muy cortos.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de clasificacion erronea con alta confianza en fragmentos breves o con mezcla de escrituras.
- La normalizacion de entrada es obligatoria (NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios); omitirla puede alterar las predicciones.
- No se documentan la longitud de contexto ni el comportamiento con secuencias largas; el uso previsto es a nivel de fragmento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/conlid-sinhala-script-lid-target-only
- Modelo base: https://huggingface.co/epfl-nlp/ConLID
- Codigo del proyecto: https://anonymous.4open.science/r/Sinhala-LangID/
- Cita del trabajo: "A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit", autor anonimo, 2026 (BibTeX incluido en la model card).
