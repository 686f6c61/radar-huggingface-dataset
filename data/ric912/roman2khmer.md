# ric912/roman2khmer

## Resumen

roman2khmer es un sistema de transliteracion inversa que convierte texto jemer escrito con caracteres latinos (romanizacion informal de chat) a escritura jemer nativa. Lo desarrolla el autor independiente ric912 y se publica como research preview v0.1.0. Resuelve un problema cotidiano: muchos hablantes de jemer escriben en latin sin ortografia fija al conversar, y este sistema reconstruye la palabra jemer correcta eligiendo cada termino en funcion de su contexto.

No es un checkpoint de Transformers ni un modelo de lenguaje generativo al uso, sino un pipeline de tres componentes pequenos ejecutados con NumPy sobre CPU: un encoder-decoder Transformer a nivel de caracter (2,6 M de parametros) que propone hasta 8 grafias por palabra latina, un modelo inverso (jemer a latin) que re-puntua los candidatos mediante un esquema de canal ruidoso, y un modelo de bigramas de palabras jemer que selecciona una candidata por palabra para el mensaje completo mediante programacion dinamica.

Es relevante por su enfoque ligero y desplegable en CPU (unos 300 MB de RAM y menos de un segundo por mensaje), y por documentar con honestidad sus limites: evaluacion sobre mensajes generados por LLM y un unico anotador nativo, sin conjunto de test de chat real multi-escritor. Los ficheros de modelo se liberan bajo CC BY-SA 4.0 y el codigo bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres piezas: Transformer encoder-decoder a nivel de caracter (translit.npz), Transformer inverso jemer-latin (reverse.npz) y modelo de bigramas de palabras jemer (khmer_bigram.npz) |
| Parametros totales | 2,6 M en el modelo de palabras (width 192, 3 + 3 capas, 4 cabezas); el modelo inverso replica la arquitectura; el bigrama es un modelo estadistico, no neuronal |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera por mensaje de chat, tipicamente 2 a 15 palabras) |
| Tipos de cuantizacion | No aplica; pesos en formato npz (NumPy), sin cuantizacion |
| Idiomas soportados | Jemer (km) como salida; entrada en romanizacion latina informal de jemer |
| Licencia | Modelos: CC BY-SA 4.0; codigo (wheel): MIT |
| Formato de pesos | NPZ (NumPy): translit.npz (10 MB), reverse.npz (10 MB), khmer_bigram.npz (7 MB) |

## Arquitectura y entrenamiento

El modelo de palabras es un Transformer encoder-decoder a nivel de caracter entrenado desde cero, con anchura 192, 3 capas de encoder y 3 de decoder, y 4 cabezas de atencion (2,6 M de parametros). Genera hasta 8 grafias candidatas por palabra latina mediante busqueda por haz. El modelo inverso comparte arquitectura y se entrena en la direccion contraria (jemer a latin); su puntuacion se suma a la del candidato con peso 1,0 x log P(latin tecleado | candidato), de modo que las candidatas no respaldadas por las letras introducidas pierden terreno. El tercer componente es un modelo de bigramas de palabras jemer contado sobre texto web, que elige una candidata por palabra para todo el mensaje mediante programacion dinamica y puede fusionar dos palabras latinas vecinas en una sola palabra jemer (por ejemplo, pon man a ប៉ុន្មាន). El jemer ya presente en el mensaje se conserva y se usa como contexto.

Los datos de entrenamiento combinan pares (grafia romanizada, palabra jemer) de los pares publicos de romanizacion Chhunneng (MIT), pares de nombres y prestamos extraidos de Wikipedia en jemer (CC BY-SA 4.0) y de FineWeb-2 (ODC-By 1.0), grafias romanizadas de palabras jemer comunes generadas con Gemini y GPT y filtradas por reglas fijas, y grafias tecleadas y verificadas por el propio autor. Una tarea auxiliar durante el entrenamiento uso el lexico de pronunciacion jemer de Google (CC BY 4.0). El fichero de bigramas contiene estadisticas de palabras y pares de palabras derivadas de FineWeb-2, sin texto. Se excluyeron las grafias generadas solo por Claude y los borradores de LLM sin modelo generador registrado; las grafias que tambien produjeron Gemini o GPT se conservaron, y los mensajes escritos por Claude se usaron para elegir tres ajustes de decodificacion y para evaluar, no para entrenar.

## Capacidades

- Transliteracion inversa de romanizacion informal de jemer a escritura jemer, con desambiguacion por contexto de palabra y de frase.
- Generacion de multiples candidatas de grafia por palabra con puntuaciones (metodo `candidates`).
- Re-puntuacion por canal ruidoso mediante el modelo inverso (jemer a latin), activable o desactivable con el parametro `gamma`.
- Seleccion global de candidatas por mensaje mediante bigramas de palabras y programacion dinamica.
- Fusion de dos palabras latinas vecinas en una sola palabra jemer cuando corresponde.
- Conservacion del jemer nativo presente en el mensaje y uso como contexto.
- Cache de palabras repetidas para acelerar la conversion.
- Ejecucion en CPU con NumPy, sin GPU ni framework de deep learning.
- No soporta tool calling, function calling, agentes, vision ni audio; no es un modelo de chat generativo.

## Casos de uso

- Normalizacion de mensajes de chat para moderacion y analisis: el sistema convierte romanizacion latina a jemer nativo antes de aplicar clasificadores o busquedas, con un coste de CPU bajo y sin GPU.
- Procesamiento previo en pipelines de NLP jemer: restaurar la escritura nativa de textos informales para alimentar tokenizadores, modelos de sentimiento o sistemas de busqueda que esperan jemer en script nativo.
- Herramientas de accesibilidad y teclado: ofrecer conversion automatica mientras el usuario escribe en latin, mostrando candidatas por palabra para que el hablante elija la grafia correcta.
- Limpieza de corpus para investigacion linguistica: reconstruir grafias jemer de transcripciones romanizadas y estudiar variacion ortografica, dado que el sistema expone candidatas con puntuaciones.
- Sistemas de mensajeria y foros locales: integrar la conversion en el cliente o en el backend para mostrar mensajes en jemer nativo a lectores que prefieren el script, manteniendo la entrada en latin.
- Prototipado rapido en entornos sin GPU: al ejecutarse con NumPy en CPU y ocupar unos 300 MB de RAM, permite desplegar la conversion en servidores modestos o en portatiles para pruebas de concepto.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---|
| Tasa de error de caracter (CER) en 450 mensajes de chat escritos por LLM (espacios eliminados; referencias tambien de LLM, sin revisar; conjunto de desarrollo, cifra optimista) | 8,95% |
| Mensajes exactos, mismo conjunto | 36,9% |
| Test de palabras nuevas: 148 palabras menos comunes tecleadas por un anotador nativo (179 grafias), cada una convertida aislada; media sobre palabras de la proporcion de grafias escritas exactamente | 58,2% |
| Recheck activado frente a desactivado, modelo de palabras anterior, 165 mensajes puntuados una vez antes de cualquier decision de release | CER 10,56% a 9,37%; preferencia ciega 17 a 7 (5 empates, 11 ambos malos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a este tipo de sistema.

## Requisitos de hardware

- RAM estimada para inferencia: unos 300 MB al cargar el convertidor; los ficheros de modelo suman unos 27 MB en disco.
- GPU: no necesaria; el sistema se ejecuta con NumPy en CPU.
- Cabe en cualquier equipo de consumo; medido en un portatil con Intel i7-8750H.
- Despliegue: paquete Python `roman2khmer` (wheel incluido en el repositorio) mas NumPy; no usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,9 s por mensaje de chat (2 a 15 palabras) con todas las palabras nuevas; 0,4 s sin el recheck; las palabras repetidas se cachean.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de transliteracion inversa jemer-latin ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Un unico anotador: todos los juicios humanos y las palabras de test tecleadas provienen de un solo hablante nativo.
- Sin conjunto de test de chat real: los resultados de mensajes usan mensajes y referencias generados por LLM.
- Persisten errores de contexto, por ejemplo ព្រុស "ladrar" frente a la mas comun ព្រោះ "porque"; abreviaturas de chat que representan palabras o nombres completos (fb, BKK); las palabras en ingles no siempre se escriben en jemer (ok).
- Pueden aparecer no-palabras: alrededor del 2% de las palabras de salida en los mensajes de desarrollo quedan fuera de la lista de palabras jemer y del vocabulario de pares de palabras (estar fuera de una lista no prueba que una palabra sea incorrecta).
- El match exacto infravalora grafias aceptables.
- Licencia CC BY-SA 4.0 en los ficheros de modelo: al compartirlos o adaptarlos hay que dar atribucion (repositorio y NOTICE.md), indicar cambios y compartir adaptaciones bajo la misma licencia; cubre solo los derechos del autor, las fuentes originales mantienen sus propios terminos.
- Es un research preview v0.1.0; no se ha validado en produccion con multiples escritores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ric912/roman2khmer
- Informe tecnico: technical-report.pdf (incluido en el repositorio)
- Avisos de fuentes y licencias: NOTICE.md (incluido en el repositorio)
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
