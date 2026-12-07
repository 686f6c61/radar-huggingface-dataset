# Voltline/vimeml-zh-v2

## Resumen

VimeML Chinese v2 es una familia de modelos decoder-only de tipo GPT diminuto desarrollada por Voltline para su uso como motor de entrada de texto en chino simplificado mediante pinyin. El modelo resuelve tres tareas dentro de un mismo artefacto: la generación de frases completas a partir de teclas pinyin (pinyin completo, iniciales o mezcla), la reordenación contextual de candidatos de un motor de entrada basado en librime con rime-ice, y la predicción de frases tras el cursor. La familia se distribuye en tres variantes de 20M, 200M y 800M parámetros, todas compartiendo el mismo tokenizador SentencePiece de 12.288 piezas, el mismo formato de prompt y el mismo esquema de decodificación.

La variante de 20M está optimizada para su despliegue en iPhone mediante Core ML en INT8 con caché KV por lotes, mientras que las variantes de 200M y 800M se orientan a escritorio con PyTorch en FP32. No se trata de una integración de `AutoModel` de Transformers ni de un modelo de instrucciones o chat: la tokenización, el diccionario de lecturas, la búsqueda por haces y el rescoring se ejecutan fuera de la red, y el código fuente completo se incluye en el repositorio, sin necesidad de `trust_remote_code`.

La relevancia del modelo reside en su enfoque de eficiencia extrema para una tarea de nicho: un transformer causal de 9 capas y 384 dimensiones con contexto de 128 tokens que, mediante destilación desde un modelo de 200M y post-entrenamiento coloquial, es capaz de rescoring y predicción contextual dentro de un teclado móvil. El repositorio ocupa 4,0 GB e incluye pesos, paquetes Core ML, diccionario de lecturas, código fuente congelado y manifiestos de procedencia con hashes SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), d_model 384, 9 capas, 6 cabezas, SwiGLU 960, RMSNorm, posiciones aprendidas, embeddings atados |
| Parametros totales | 20.036.736 (20M); 193.625.088 (200M); 776.524.928 (800M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (variante 20M); no disponible para 200M y 800M en la informacion proporcionada |
| Tipos de cuantizacion | INT8 block32 para Core ML (20M); FP32 para PyTorch (20M, 200M, 800M) |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | GPL-3.0-or-later, con excepcion para App Store |
| Formato de pesos | PyTorch state_dict (`weights.pt`/`model.pt`), Core ML `.mlpackage` (multifuncion y sin estado), SentencePiece `tokenizer.model` |

## Arquitectura y entrenamiento

La variante de 20M es un transformer decoder-only con 9 capas, 6 cabezas de atencion, dimension de modelo 384, FFN SwiGLU de 960, normalizacion RMSNorm, posiciones aprendidas y embeddings atados, con una ventana de contexto de 128 tokens. El tokenizador es SentencePiece unigram con 12.288 piezas (SHA256 `68bd37c4…7e5a`), con ids especiales pad 0, unk 1, bos 2, eos 3 y los ids de tarea CTX 4, READ 5 y OUT 6. El prompt de generacion sigue el formato `[BOS, CTX] + contexto + [READ] + teclas + [OUT]`, donde el contexto es el texto a la izquierda del cursor (maximo 64 caracteres) y las teclas se codifican como una unica pieza de texto.

El entrenamiento se realizo en cuatro etapas encadenadas, cada una partiendo del checkpoint final de la anterior. Primero, preentrenamiento de lenguaje sobre FineWeb2 `cmn_Hani` y LCCC con 844.730 actualizaciones (heredado de vimeml-tiny-zh-v1). Despues, tareas de pinyin (`s1-task` y `r2-cont`, 60.000 actualizaciones), donde el modelo aprende a escribir una frase a partir de sus teclas usando pares de texto web con lecturas generadas automaticamente, tecleadas como pinyin completo, abreviatura mixta, solo iniciales o con errores de teclado. A continuacion, destilacion a nivel de token desde un modelo de 200M con el mismo tokenizador (`kd-cont`, 30.000 actualizaciones), entrenado conjuntamente en modelado de lenguaje y pinyin para recuperar la capacidad de lenguaje que el entrenamiento de pinyin habia debilitado. Finalmente, post-entrenamiento coloquial (`colloq-c40`, 30.000 actualizaciones, mismo profesor), donde 208 de cada 512 ventanas de entrenamiento provienen de texto coloquial (parrafos tipo chat y hablado de FineWeb2, y turnos de dialogo de Douban, MMChat y Tieba), filtrados por reglas y por cribado de calidad con un LLM, con solapamiento eliminado respecto al benchmark coloquial. La decodificacion usa busqueda por haces de 16 por posicion de tecla, con restriccion de que una hipotesis solo puede anadir un caracter cuya lectura o inicial coincida con las siguientes teclas, y competicion solo entre hipotesis que han consumido el mismo numero de teclas.

## Capacidades

- Generacion de frases completas a partir de teclas pinyin, admitiendo pinyin completo, iniciales o mezcla de ambos, condicionada al texto previo al cursor.
- Reordenacion contextual (reranking) de candidatos de un motor de entrada basado en librime con rime-ice.
- Prediccion de frases despues del cursor.
- Modelado de lenguaje causal para rescoring de candidatos propios.
- Manejo de errores de tecleo en la entrada (el entrenamiento incluye teclas con errores de teclado).
- Soporte de contexto de hasta 64 caracteres a la izquierda del cursor dentro de la ventana de 128 tokens.
- Despliegue en iPhone mediante Core ML INT8 con cache KV por lotes y busqueda por haces.
- No es un modelo de instrucciones ni de chat; no soporta tool calling ni function calling.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al chino simplificado.

## Casos de uso

- Teclado pinyin en iPhone: la variante de 20M en Core ML INT8 se integra en el cliente Vime para generar frases completas a partir de las teclas pulsadas, con busqueda por haces de 16 hipotesis por posicion y contexto del texto previo al cursor.
- Reordenacion de candidatos en escritorio: las variantes de 200M y 800M en PyTorch se usan para reordenar los candidatos que produce librime con rime-ice, mejorando la primera opcion mostrada al usuario en funcion del contexto.
- Prediccion de siguiente frase: el modelo predice continuaciones tras el cursor, util para acelerar la escritura en parrafos largos o en respuestas de chat.
- Entrada con abreviaturas e iniciales: el modelo acepta solo iniciales (`zh`, `ch`, `sh` cuentan como iniciales) o mezcla con pinyin completo, adecuado para usuarios que teclean de forma abreviada.
- Tolerancia a errores de tecleo: al haberse entrenado con teclas que incluyen errores de teclado, puede generar frases plausibles aunque el usuario cometa fallos al pulsar.
- Escritura coloquial en conversaciones: el post-entrenamiento coloquial con turnos de Douban, MMChat y Tieba lo hace adecuado para teclados usados en apps de mensajeria y foros.
- Despliegue en dispositivos con recursos limitados: la variante de 20M con 20 millones de parametros y contexto de 128 tokens cabe en moviles y permite inferencia local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `evaluation/summary.json` con resultados agregados de test, alineacion y latencia para la variante de 20M, y resultados agregados de test para 200M y 800M, pero los valores numericos no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la variante de 20M en FP32 ocupa aproximadamente 80 MB de pesos, y en INT8 block32 aproximadamente 20 MB, mas cache KV.
- GPU recomendadas: no disponible; el despliegue objetivo es iPhone (Core ML) para 20M y escritorio (PyTorch) para 200M y 800M.
- Cabe en GPU consumer: si, las tres variantes por tamano (20M, 200M y 800M), aunque no se especifican requisitos concretos.
- Opciones de despliegue: Core ML (`.mlpackage` multifuncion con funciones `logits`, `scored`, `score` y `prefix`, y paquete sin estado) para iOS 18; PyTorch con el codigo incluido en `source/` y el script `infer.py` (`--model 20m`, `200m` o `800m`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; existen resultados de latencia agregados en `20m/evaluation/summary.json` pero sin cifras detalladas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VimeML Chinese v2 20M | 20.036.736 | 128 tokens | Pinyin a frase, reranking, prediccion | GPL-3.0-or-later con excepcion App Store | Hugging Face, Core ML y PyTorch |
| VimeML Chinese v2 200M | 193.625.088 | no disponible | Pinyin a frase, reranking, prediccion | GPL-3.0-or-later con excepcion App Store | Hugging Face, PyTorch |
| VimeML Chinese v2 800M | 776.524.928 | no disponible | Pinyin a frase, reranking, prediccion | GPL-3.0-or-later con excepcion App Store | Hugging Face, PyTorch |
| vimeml-tiny-zh-v1 | no disponible | no disponible | Solo reranking y prediccion | no disponible | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en chino simplificado y en la tarea de entrada pinyin; no es un modelo generalista ni de instrucciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Contexto limitado a 128 tokens y a 64 caracteres de contexto previo al cursor, lo que restringe la coherencia en textos largos.
- Riesgo de alucinacion en la generacion de frases, mitigado parcialmente por la restriccion de lecturas en la busqueda por haces, pero no eliminado.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft para uso comercial; existe una excepcion especifica para App Store que debe revisarse antes de distribuir en otras plataformas.
- El checkpoint de entrenamiento no se incluye; solo se distribuyen los pesos FP32 de inferencia, sin estado del optimizador.
- La tokenizacion, el diccionario de lecturas, la busqueda por haces y el rescoring se ejecutan fuera de la red, por lo que la integracion requiere el codigo de `source/` y el diccionario `readings/vime_pinyin.dict.yaml`.
- No es una integracion de `AutoModel` de Transformers y no usa `trust_remote_code`; los pipelines estandar de Hugging Face no funcionaran directamente.
- El sesgo del modelo refleja el de los corpus de entrenamiento (FineWeb2, LCCC, Douban, MMChat, Tieba), sin evaluaciones de sesgo publicadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Voltline/vimeml-zh-v2
- Modelo predecesor: https://huggingface.co/Voltline/vimeml-tiny-zh-v1
