# subdiox/genmai-310M

## Resumen

genmai-310M es un modelo de conversión kana-kanji (IME) en japonés desarrollado por subdiox, pensado para funcionar íntegramente en local dentro del método de entrada genmai para macOS. Recibe una lectura en katakana y genera el texto japonés correspondiente, opcionalmente condicionado por hasta 500 caracteres de contexto izquierdo, que es exactamente el problema que resuelve un convertidor de IME: desambiguar homófonos y segmentar correctamente la entrada.

Se trata de un fine-tuning de Miwa-Keita/zenz-v2.5-medium con arquitectura GPT-2 a nivel de carácter, 24 capas, dimensión oculta de 1024 y 309.504.000 parámetros. Su relevancia radica en que alcanza resultados superiores a Zenzai (zenz-v3.2-small con ajustes de azooKey) en AJIMEE-Bench (95,0 % frente a 85,5 %) y ofrece pesos cuantizados a 8 bits de 0,34 GB que permiten inferencia en dispositivo con MLX.

El repositorio incluye pesos fp32 para transformers, pesos bf16 en el formato del IME y una versión cuantizada a 8 bits que es la opción por defecto de la aplicación. La licencia es CC BY-SA 4.0 y el modelo se distribuye mediante etiquetas de versión (v0.1.0, v0.1.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) con vocabulario a nivel de carácter, 24 capas, 1024 de dimensión oculta |
| Parametros totales | 309.504.000 (310M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo de hasta 500 caracteres; las lecturas largas se trocean en bloques de 40 caracteres en 、。 |
| Tipos de cuantizacion | fp32, bf16 y cuantizacion afín MLX a 8 bits (grupos de 64) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors fp32, model-8bit.safetensors, model-bf16.safetensors) |

## Arquitectura y entrenamiento

Arquitectura GPT-2 de 24 capas y 1024 dimensiones ocultas con tokenizador a nivel de carácter y prompt de formato propietario "zenzlc": los marcadores de uso privado U+EE02 (contexto), U+EE00 (entrada) y U+EE01 (salida) delimitan un contexto izquierdo de hasta 500 caracteres seguido de la lectura en katakana. El decode se hace con beam search (la aplicación usa 5 haces) y conviene sumar log-probabilidades sin normalización de longitud (`length_penalty=0.0`), porque la normalización por defecto de transformers favorece salidas degeneradas y largas.

El entrenamiento parte de Miwa-Keita/zenz-v2.5-medium y se organiza en cinco fases sobre pares (lectura, texto): unas 6M de frases leídas automáticamente de Wikipedia japonesa, FineWeb-2 en japonés, Aozora Bunko y actas de la Dieta (lecturas de UniDic con correcciones aprendidas); ampliación del contexto izquierdo hasta 500 caracteres; pares lectura/superficie del diccionario Mozc (dictionary_oss) y frases con palabras raras; datos curados con verificación manual, frases sintéticas y conjuntos de homófonos generados con Claude, más correcciones juzgadas por LLM con replays de datos anteriores; y una fase final con una pérdida auxiliar de modelo de lenguaje a siguiente carácter sobre el texto real previo al cursor. La versión 0.1.0 es la media uniforme de tres modelos así entrenados; la 0.1.1 es un único modelo tras una ronda adicional de la fase 5 con aproximadamente 1M de pares extra, sin promediado.

## Capacidades

- Conversión kana-kanji: traduce una lectura en katakana a texto japonés, con desambiguación de homófonos y segmentación de la lectura.
- Condicionamiento por contexto: usa hasta 500 caracteres del texto anterior al cursor para resolver la conversión.
- Razonamiento sobre contexto lingüístico: la pérdida auxiliar incorporada hace que el modelo utilice el contexto de forma coherente con el texto en curso.
- Generación de texto en japonés a nivel de carácter mediante decodificación autoregresiva con beam search.
- Ejecución en dispositivo con MLX en macOS, con pesos cuantizados a 8 bits optimizados para el método de entrada genmai.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo japonés).
- Capacidades de visión, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Método de entrada en macOS: es el convertidor de la aplicación genmai-ime, que ejecuta los pesos cuantizados a 8 bits con MLX en local; el modelo genera los candidatos primarios del IME a partir de la lectura y el contexto escrito.
- Autocompletado inteligente de frases: al pasar contexto de hasta 500 caracteres, el modelo puede ofrecer conversiones coherentes con lo que el usuario lleva escrito, útil en editores de texto o cuadernos con soporte de IME personalizado.
- Desambiguación de homófonos en entrada técnica: con contextos específicos (documentación y artículos), el modelo separa parejas como 特徴/特長 o 追及/追求; conviene usarlo en implementaciones propias que filtren candidatos por lectura.
- Pruebas de evaluación de motores de IME: el modelo sirve como referencia para comparar un sistema de conversión propio frente a Zenzai en el conjunto AJIMEE-Bench, con la métrica y el configurado `length_penalty=0.0`.
- Aplicaciones asistentes de escritura en japonés: puede integrarse en extensiones de navegador o herramientas que generen frases a partir de lecturas katakana, siempre que la licencia CC BY-SA sea compatible.
- Enseñanza de japonés: dado que la salida se corresponde con la lectura de entrada, el modelo resulta adecuado para generar transcripciones y ejercicios de lectura correctamente segmentados en frases.

## Benchmarks y rendimiento

| Conjunto | genmai 0.1.1 (bf16) | genmai 0.1.1 (8-bit) | genmai 0.1.0 (bf16) | Zenzai (zenz-v3.2-small, azooKey) |
|---|---|---|---|---|
| AJIMEE-Bench (200) | 95,0 % | 94,5 % | 95,5 % | 85,5 % |
| everyday sentences (101) | 98,0 % | 98,0 % | 98,0 % | 97,0 % |
| ime_v1 dev (544) | 93,6 % | 93,4 % | 93,6 % | – |
| homophone sentences (1.607) | 93,1 % | 93,2 % | 92,2 % | – |
| media de los cuatro | 94,9 % | 94,8 % | 94,8 % | – |
| hard IME sentences (28) | 22 / 28 | 21 / 28 | 21 / 28 | – |

Métricas: exactitud top-1 con beam size 5 en bf16, descartando candidatos cuya lectura no coincide con la entrada; AJIMEE, everyday e ime_v1 dev se juzgan de forma flexible (se aceptan variantes ortográficas), homophones es exactitud a nivel de palabra y hard son 28 frases diseñadas para exigir al IME (coincidencia exacta salvo ortografía). A través del método de entrada (capa de sesión, coincidencia exacta estricta, escritura a 120 ms por kana), los números son de 0.1.0: AJIMEE-Bench 94,0 % y everyday sentences 92,1 %. Los pesos de 8 bits dan los mismos resultados dentro de un ítem con aproximadamente la mitad de memoria (336 frente a 619 MB).

## Requisitos de hardware

- VRAM/memoria para inferencia: los pesos fp32 ocupan aproximadamente 1,2 GB; los bf16, 0,6 GB; la versión cuantizada a 8 bits, 0,34 GB. En la aplicación, la versión de 8 bits consume 336 MB frente a 619 MB en bf16.
- GPU recomendadas: cualquier GPU moderna con soporte para bf16, como RTX 4090, A100 o H100, para ejecución con transformers o MLX. Para GPU de consumo: cabe holgadamente en RTX 3060 o superiores, y también en GPU integradas con MLX en Apple Silicon.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 2 GB de VRAM en bf16 y en Apple Silicon mediante MLX.
- Opciones de despliegue: transformers con AutoModelForCausalLM y safetensors; MLX para el formato bf16 y 8 bits del runtime; vLLM, llama.cpp, Ollama y TGI no figuran como soportados en la información disponible.
- Latencia y rendimiento: no disponible (la variante distilled genmai-90M declara ser aproximadamente el doble de rápida, sin cifras absolutas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AJIMEE-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genmai-310M | 310M | 500 caracteres de contexto izquierdo | 95,0 % (0.1.1, bf16) | CC BY-SA 4.0 | Hugging Face, pesos fp32/bf16/8-bit |
| subdiox/genmai-90M | ~90M | no disponible | no disponible | no disponible | Hugging Face (destilado de este modelo) |
| Zenzai (zenz-v3.2-small, azooKey) | no disponible | no disponible | 85,5 % | no disponible | no disponible |
| Miwa-Keita/zenz-v2.5-medium (modelo base) | no disponible | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |

## Limitaciones y advertencias

- Lecturas con un sonido repetido (por ejemplo きしゃのきしゃがきしゃできしゃした) tienden a mapear todas las apariciones a la misma palabra o a perder parte de la lectura.
- Los nombres propios raros y las distinciones finas de homófonos (特徴/特長, 追及/追求) siguen siendo propensos a error.
- El modelo copia fuertemente el contexto izquierdo: una conversión errónea previa puede repetirse.
- Licencia CC BY-SA 4.0: el uso comercial exige cumplir con la atribución y la cláusula share-alike de los derivados.
- Solo soporta japonés; no está pensado para generación general de texto ni para tareas multilingües.
- Es un modelo de 310M entrenado para una tarea estrecha de conversión; fuera del formato de prompt "zenzlc" la calidad puede degradarse y no debe esperarse razonamiento general ni algebraico.
- La decodificación requiere beam search con suma de log-probabilidades sin normalización de longitud; el valor por defecto de transformers puede producir salidas degeneradas.
- La versión 0.1.0 es un promedio uniforme de tres modelos y la 0.1.1 un único modelo tras una ronda extra de entrenamiento, por lo que conviene fijar la revisión (etiqueta de git) en producción.
- El repositorio restaura los pesos originales con un historial de git nuevo; las versiones se identifican mediante etiquetas v0.1.0 y v0.1.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subdiox/genmai-310M
- Variante destilada: https://huggingface.co/subdiox/genmai-90M
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v2.5-medium
- Repositorio del método de entrada genmai: https://github.com/subdiox/genmai-ime
