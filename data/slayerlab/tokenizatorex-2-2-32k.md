# SlayerLab/tokenizatorex-2.2-32k

## Resumen

TOKENIZATOREX 2.2-32k es un tokenizador especializado en polaco, desarrollado por SlayerLab, diseñado específicamente para modelos de lenguaje pequeños (en torno a 150M de parámetros, como Ogonek-150M) que deben ejecutarse en dispositivos con recursos limitados como teléfonos o navegadores. No es un modelo de lenguaje completo, sino el componente de tokenización (vocabulario y reglas de segmentación) que se distribuye como un fichero `tokenizer.json` compatible con la librería `tokenizers` de Hugging Face.

El tokenizador emplea un vocabulario de 32 000 tokens y el algoritmo SuperBPE en dos etapas: BPE convencional dentro de pre-tokens y una segunda etapa que fusiona a través de espacios (hasta 4 palabras). Incorpora tratamiento específico de cifras (agrupación de tres en tres desde la derecha), fechas en formato ISO y polaco, y normalización NFC con conversión de espacios Unicode a espacio simple. La versión 2.2.1 incluye correcciones tras un ejercicio de red team: codificación lineal de secuencias largas de dígitos y tratamiento uniforme de espacios Unicode.

La relevancia de esta ficha radica en que se trata de infraestructura de tokenización, no de un modelo generativo: no produce texto ni razona. Su interés está en la optimización del presupuesto de embeddings para modelos pequeños en polaco, con métricas de compresión (bytes por token) y velocidad de codificación en CPU medidas por el propio autor. La licencia es Apache 2.0 y el repositorio tiene un tamaño de 0.0 GB, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE en dos etapas (BPE intra-pre-token + fusion a traves de espacios) |
| Parametros totales | No aplica (no es un modelo de lenguaje); el embedding asociado a d=768 seria de 24,58 M de parametros |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica (fichero `tokenizer.json`, no hay pesos que cuantizar) |
| Idiomas soportados | Polaco (pl) e ingles (en); el rendimiento en ingles es claramente inferior |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`); sin safetensors ni GGUF |

Otros datos tecnicos: tamano de vocabulario 32 000 tokens; token especial unico `<|endoftext|>` (ID 31999); sin tokens UNK, PAD, BOS ni EOS; compresion medida de 5,0041 bytes/token en el corpus BZP; porcentaje de tokens muertos del 11,93 % en los corpus de evaluacion; velocidad de codificacion en CPU de 1,761 MB/s sobre BZP.

## Arquitectura y entrenamiento

El tokenizador sigue el algoritmo SuperBPE, identico en estructura a la version V0 de la familia. La primera etapa aplica BPE convencional dentro de los pre-tokens; la segunda etapa realiza fusiones a traves de espacios, con un maximo de 4 palabras por superword y excluyendo digitos de los superwords (salvo los tokens de fecha anadidos en 2.2.1). El numero exacto de merges y alias se documenta en el `manifest.json` incluido en el paquete; los alias no generan nuevos IDs.

La normalizacion aplicada es NFC mas la conversion de caracteres de categoria Zs distintos de U+0020 (NBSP, thin space, narrow NBSP, etc.) a espacio simple; no se aplica NFKC, no se componen ligaduras y no se modifica el uso de mayusculas. El tabulador, el salto de linea y los caracteres de ancho cero se conservan. Las cifras se agrupan de tres en tres desde la derecha mediante 2210 merges forzados (00-99, 000-999 y variantes con espacio), con la misma regla en entrenamiento, codificador Python y Hugging Face. Desde 2.2.1 las secuencias de digitos se cortan primero en bloques de hasta 30 cifras y los grupos se calculan dentro del bloque, lo que convierte la codificacion en lineal (100 000 cifras en aproximadamente 0,08 s frente a 14 s antes). Las fechas en formato `2024-01-19` y `19.01.2024` cuestan 4 tokens gracias a los tokens adicionales `-XX`, `XX.` y `␣XX.`.

El entrenamiento del vocabulario se realizo sobre el dataset `SlayerLab/hplt-v3-pl-cleaned`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del corpus ni procesos de RLHF o DPO, que no aplican a un tokenizador. La innovacion tecnica destacable es la codificacion lineal de secuencias largas de digitos y el tratamiento uniforme de espacios Unicode introducidos en la revision 2.2.1.

## Capacidades

- Segmentacion de texto polaco en tokens con compresion de 5,0041 bytes/token en el corpus BZP (800 anuncios, 17,53 MB).
- Segmentacion de texto en ingles, con compresion de 2,7182 bytes/token, claramente inferior a la de tokenizadores globales.
- Segmentacion de codigo fuente (ficheros `.py` del repositorio), con 1,7711 bytes/token.
- Codificacion de cantidades monetarias en 6 tokens para `1 234 567,89 zł`.
- Codificacion de identificadores fiscales polacos: NIP en 4 tokens (`5261040828`) y REGON de 9 cifras en 3 tokens (`351555980`).
- Codificacion de fechas ISO y polacas en 4 tokens.
- Codificacion byte-level sin token UNK: cualquier texto puede codificarse.
- Codificacion lineal de secuencias largas de digitos (100 000 cifras en aproximadamente 0,08 s).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, por tratarse de un tokenizador y no de un modelo generativo.

## Casos de uso

- Entrenamiento de modelos pequenos en polaco: el tokenizador esta calibrado para Ogonek-150M con d=768, donde el embedding ocupa 24,58 M de parametros (16,4 % del presupuesto del modelo con embeddings atados); se usaria como primer componente del pipeline de preentrenamiento.
- Modelos en dispositivo (telefono o navegador): al reducir el vocabulario a 32 000 tokens, el embedding cabe en presupuestos de memoria muy ajustados, lo que permite ejecutar modelos de 150M o menos en hardware de consumo.
- Procesamiento de documentos administrativos y juridicos polacos: la compresion de 4,1454 bytes/token en el corpus de derecho (dziennik_ustaw) lo hace adecuado para indexar y procesar boletines oficiales.
- Extraccion de datos estructurados en facturas y formularios: la codificacion de importes, NIP y REGON en pocos tokens reduce la longitud de secuencia en tareas de extraccion de entidades sobre documentos contables polacos.
- Normalizacion y tokenizacion de textos con espacios Unicode: la conversion de NBSP y thin space a espacio simple resulta util en pipelines que ingieren texto copiado de PDF o web.
- Preprocesamiento de corpus mixtos polaco-ingles: aunque el rendimiento en ingles es debil, permite un unico vocabulario para corpus bilingues con predominio del polaco.
- Tokenizacion de codigo en herramientas de analisis estatico para proyectos polacos: la compresion de 1,7711 bytes/token en ficheros `.py` es suficiente para tareas auxiliares, no para modelos de codigo exigentes.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del propio autor con el script `tkx_v22/pomiar.py` (encode de Hugging Face, `add_special_tokens=False`), realizadas el 11 y 12 de diciembre de 2026 en CPU Intel64. No son benchmarks de calidad de modelo, sino metricas de compresion y velocidad del tokenizador.

| Tokenizer | Vocabulario | BZP | PL general | Derecho | EN | Codigo | Emb. d=768 | Importe/NIP/REGON | CPU MB/s |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| TOKENIZATOREX 2.2-32k | 32 000 | 5,0041 | 4,5112 | 4,1454 | 2,7182 | 1,7711 | 24,58 M | 6/4/3 | 1,761 |
| TOKENIZATOREX 2.2-24k | 24 000 | 4,6851 | 4,3007 | No disponible | No disponible | No disponible | 18,43 M | No disponible | No disponible |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tokenizador se ejecuta en CPU y su huella en memoria es la del vocabulario (32 000 entradas) y las estructuras de merge, muy inferior a 1 GB.
- GPU recomendadas: no aplica; el autor lo posiciona explicitamente para CPU, telefono y navegador.
- Cabe en cualquier GPU de consumo y en CPU sin requisitos especiales; la velocidad medida es de 1,761 MB/s en un Intel64 de portatil.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (verificado con `tokenizers` 0.23.3 y Python 3.12); integrable en pipelines que usen `transformers`, pero no es compatible con vLLM, llama.cpp, Ollama ni TGI como artefacto independiente, ya que estos esperan pesos de modelo.
- Latencia y throughput: 1,761 MB/s de codificacion sobre BZP en CPU; la codificacion de secuencias de hasta 30 cifras es lineal, y 100 000 cifras se procesan en aproximadamente 0,08 s.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | BZP (bytes/token) | PL general | Embedding d=768 | Licencia |
|---|---:|---:|---:|---:|---|
| TOKENIZATOREX 2.2-32k | 32 000 | 5,0041 | 4,5112 | 24,58 M | Apache 2.0 |
| TOKENIZATOREX 2.2-24k | 24 000 | 4,6851 | 4,3007 | 18,43 M | Apache 2.0 |
| TOKENIZATOREX 2.2-16k | 16 000 | 4,2983 | No disponible | 12,29 M | Apache 2.0 |

La comparacion con tokenizadores globales (por ejemplo, los de Llama o Mistral) no esta disponible en la informacion proporcionada; el autor solo aporta la comparacion interna entre los tres tamanos de la familia y la referencia a V0-32k (5,3488 bytes/token en BZP), frente a la cual 2.2 paga un 6,89 % mas de tokens.

## Limitaciones y advertencias

- El vocabulario esta disenado para polaco: el ingles y el codigo se codifican con una compresion claramente peor (2,7182 y 1,7711 bytes/token) que los tokenizadores globales.
- No se debe sustituir el vocabulario de un modelo ya entrenado sin reentrenar el embedding; el modelo dejaria de entender los tokens.
- Los resultados de calidad de modelo de la version 2.1 (BPB de Ogonek) no son aplicables a 2.2, que es un tokenizador distinto.
- El texto en forma NFD se devuelve en NFC tras la decodificacion, y los espacios Unicode (NBSP, thin space, etc.) se devuelven como espacios simples; la decodificacion no es byte a byte en todos los casos (711/800 exactos tras normalizar espacios, 800/800 modulo NFC y espacios Zs).
- El 11,93 % de los tokens estan muertos en los corpus de evaluacion, lo que reduce la eficiencia efectiva del vocabulario.
- Solo hay un token especial (`<|endoftext|>`); no incluye PAD, BOS ni EOS, por lo que hay que anadirlos y ampliar el embedding si el pipeline los requiere.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026; no hay validacion independiente de las metricas declaradas por el autor.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni auditorias externas del vocabulario.
- No es un modelo generativo: no produce texto, no razona y no soporta agentes ni tool calling; cualquier expectativa en ese sentido es un error de categoria.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- Repositorio de codigo y script de medicion (`tkx_v22/pomiar.py`): no disponible como enlace publico en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
