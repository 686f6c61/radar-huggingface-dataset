# subdiox/genmai-90M

## Resumen

genmai-90M es un modelo de lenguaje pequeno (90,45 millones de parametros) especializado en conversion kana-kanji para japones, es decir, transformar una lectura en katakana en texto japones con la grafia correcta, condicionado por el contexto previo al cursor. Lo desarrolla el autor subdiox como componente del motor de metodo de entrada (IME) Genmai, y deriva mediante ajuste fino del modelo base zenz-v3.2-small de Miwa-Keita.

Su relevancia radica en que integra en un unico modelo de 90M tres mecanismos propios de un IME moderno: formato de prompt con pistas de nombres propios procedentes del diccionario del usuario, decodificacion restringida por la retícula del diccionario y reranking con un modelo de lenguaje interno (self-LM) que reutiliza los mismos pesos. Todo ello cabe en GPU de consumo y se distribuye tambien como paquete Core ML para ejecucion local en macOS.

La version v1.2.0 mantiene los pesos y el tokenizador de v1.1.0 y anade funciones de pesos compartidos en el paquete Core ML para decodificacion en arbol y verificacion de borradores de diccionario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 12 capas, 768 de dimension oculta |
| Parametros totales | 90.450.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt admite hasta 500 caracteres de contexto izquierdo; el reranking usa 40 caracteres) |
| Tipos de cuantizacion | no disponible (se menciona ejecucion en bf16 y fp16; el modelo base dispone de GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors; paquete Core ML (model-coreml.zip) en las revisiones v1.1.0 y v1.2.0 |

## Arquitectura y entrenamiento

El modelo es un GPT-2 de 12 capas y 768 dimensiones ocultas con vocabulario BPE a nivel de byte de 6.000 tokens, entrenado para generacion condicionada mediante un formato de prompt propio denominado `zenzlc-dict1`. El prompt codifica el contexto izquierdo (hasta los ultimos 500 caracteres), la lectura en katakana, una pista opcional de nombres propios (hasta 64 caracteres, separados por U+EE09) y la salida; cuando la pista esta vacia el prompt es identico byte a byte al formato `zenzlc`, de modo que el modelo funciona tambien en decodificadores que no conocen las pistas.

El ajuste fino parte de zenz-v3.2-small (Apache-2.0) y continua desde genmai-90M v1.0.1. Las lecturas de los pares de entrenamiento generados automaticamente se reetiquetaron con un lector entrenado con LLM en lugar de UniDic. El diccionario se emplea unicamente en inferencia, nunca en entrenamiento, por lo que actualizarlo no exige reentrenar. Ademas, el modelo se entreno con una perdida de modelo de lenguaje de siguiente caracter sobre el contexto izquierdo, lo que permite puntuar la naturalidad de cada candidato con una pasada forward adicional sobre el n-best, sin segundo modelo. La revision `v1.1.0-rc1-fp16safe` se ajusto con una penalizacion de rango de activaciones para limitar las entradas de layer-norm a 200 y los logits de atencion a 101.

## Capacidades

- Conversion kana-kanji: transforma lecturas en katakana en texto japones con la grafia adecuada, condicionada por el contexto izquierdo.
- Uso de pistas de nombres propios procedentes del diccionario del IME, con verificacion contra el contexto para evitar copiar pistas erroneas.
- Decodificacion restringida: los haces pueden limitarse a grafias que la reticula del diccionario puede producir.
- Reranking self-LM: puntuacion de naturalidad de los candidatos reutilizando los mismos pesos.
- Generacion de texto autoregresiva estandar (pipeline `text-generation`).
- Segmentacion de lecturas largas en fragmentos de hasta 40 caracteres cortados en 、。.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Metodo de entrada japones en escritorio: el modelo convierte la lectura katakana del usuario en kanji y kana correctos en tiempo real, con el contexto previo al cursor como condicionante; su tamano de 90M permite inferencia local con baja latencia.
- Integracion en IME con diccionario de usuario: las pistas de nombres propios permiten que nombres propios anadidos al diccionario se conviertan correctamente sin reentrenar, algo critico para direcciones, nombres de empresas y toponimos.
- Conversion en macOS mediante Core ML: el paquete `model-coreml.zip` y las funciones de pesos compartidos de v1.2.0 habilitan decodificacion en arbol y verificacion de borradores de diccionario dentro de la aplicacion Genmai.
- Procesamiento por lotes de textos japoneses con lecturas conocidas: normalizacion de furigana o reconstruccion de texto kanji a partir de lecturas en pipelines de edicion o accesibilidad.
- Reranking de candidatos en sistemas de transcripcion o ASR: el self-LM puede puntuar la naturalidad de las hipotesis generadas por otro modulo reutilizando los mismos pesos.
- Evaluacion y desarrollo de tecnicas de decodificacion restringida: el modelo sirve como banco de pruebas pequeno para experimentar con retículas de diccionario, haces y reranking en hardware modesto.
- Investigacion sobre metodos de entrada: su formato de prompt documentado (`zenzlc-dict1`) y sus revisiones permiten reproducir experimentos de conversion kana-kanji con metricas publicadas.

## Benchmarks y rendimiento

Evaluacion en RTX 3090 en bf16. "v1.0.1" corresponde a busqueda por haces libre con 5 haces; "rc1 system" a `v1.1.0-rc1` con 10 haces, decodificacion restringida por diccionario, pistas de nombres propios y reranking self-LM (peso 0,5, 40 caracteres de contexto). Lenient = juzgado por un LLM aceptando variantes ortograficas; strict = coincidencia exacta tras normalizacion ortografica.

| Conjunto | v1.0.1 | rc1 system |
|---|---|---|
| Texto diverso con contexto largo (2.065; web, Aozora, sintetico), lenient | 88,3 % | 91,5 % |
| AJIMEE-Bench (200), lenient | 91,0 % | 95,0 % |
| Frases cotidianas (101), lenient | 98,0 % | 99,0 % |
| ime_v1 dev (544), lenient | 94,3 % | 94,9 % |
| Frases con homofonos (1.607), precision por palabra | 89,6 % | 90,2 % |
| Nombres propios del diccionario no vistos en entrenamiento (1.200), strict | 31,9 % | 54,3 % |
| Nombres propios, dos conjuntos de plantillas antiguos (220 / 110), strict | 29,1 % / 52,7 % | 58,2 % / 74,5 % |

En el conjunto diverso, el sistema rc1 corrige 91 y rompe 26 salidas top-1 de v1.0.1 (p = 1e-9). La ganancia en texto general proviene del reranking self-LM y la de nombres propios de las pistas y la restriccion. La revision `v1.1.0-rc1-fp16safe` obtiene aproximadamente 2 puntos menos en AJIMEE (strict) y diferencias inferiores a 0,5 puntos en el resto.

## Requisitos de hardware

- Inferencia en bf16 o fp16: el modelo de 90,45M parametros ocupa aproximadamente 180 MB en pesos, por lo que cabe holgadamente en cualquier GPU de consumo; la evaluacion publicada se hizo en una RTX 3090.
- Ejecucion en CPU y GPU integrada: viable por tamano, aunque no se publican cifras de latencia ni throughput.
- Despliegue con Transformers (`AutoModelForCausalLM` y `AutoTokenizer`) segun el ejemplo de la model card; el modelo base dispone de version GGUF, pero no se documenta un GGUF propio de genmai-90M.
- Despliegue en macOS mediante Core ML con el paquete `model-coreml.zip` incluido en las revisiones v1.1.0 y v1.2.0.
- No se publican datos de latencia ni de throughput para vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genmai-90M | 90,45M | no disponible (500 caracteres de contexto en el prompt) | Conversion kana-kanji para IME en japones | cc-by-sa-4.0 | Hugging Face y paquete Core ML |
| zenz-v3.2-small | no disponible | no disponible | Conversion kana-kanji para IME en japones | Apache-2.0 | Hugging Face (GGUF) |
| Otros modelos de IME japones | no disponible | no disponible | Conversion kana-kanji | no disponible | no disponible |

El modelo base zenz-v3.2-small es la referencia directa; genmai-90M anade el formato de prompt con pistas, la decodificacion restringida y el reranking self-LM, a costa de una licencia cc-by-sa-4.0 mas restrictiva.

## Limitaciones y advertencias

- Licencia cc-by-sa-4.0: impone atribucion y compartir igual, lo que condiciona el uso comercial y la distribucion de derivados; el modelo base era Apache-2.0.
- El modelo esta entrenado con pistas que a veces son erroneas (otra palabra con la misma lectura), por lo que verifica la pista contra el contexto en lugar de copiarla; no debe asumirse que una pista se respeta siempre.
- La precision en nombres propios no vistos en entrenamiento es baja en modo strict (54,3 % en el mejor caso), muy por debajo de la de texto general.
- Solo soporta japones; no hay capacidades multilingues documentadas.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento fuera del dominio de conversion kana-kanji.
- La revision `v1.1.0-rc1` presenta valores residuales de hasta ~5.000 en los dos primeros tokens y requiere el reescalado de layer-norm que aplica la conversion Core ML de v1.0.1; para fp16 en GPU se recomienda la variante `fp16safe`.
- El peso del reranking self-LM se eligio en datos de validacion que se solapan con el conjunto diverso de evaluacion, por lo que las cifras de ese conjunto pueden estar ligeramente optimistas.
- El ejemplo de la model card usa `length_penalty=0.0` para ordenar haces por suma de log-probabilidades; otros valores alteran el orden.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subdiox/genmai-90M
- Modelo base zenz-v3.2-small: https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- Release de Genmai 1.2.0: https://github.com/subdiox/genmai-ime/releases/tag/v1.2.0
- Repositorio Genmai IME: https://github.com/subdiox/genmai-ime
