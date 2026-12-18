# suzinkrbyk/gemma-3-270m-sz-gunluk-karsilastirma

## Resumen

`gemma-3-270m-sz-gunluk-karsilastirma` es un experimento de investigacion publicado por el usuario suzinkrbyk sobre el modelo base google/gemma-3-270m. El autor amplia el vocabulario del tokenizer de Gemma con palabras frecuentes del turco coloquial (extraidas de foros, Ekşi Sözlük, YouTube y Twitter) y entrena unicamente las filas de embedding de los tokens nuevos, manteniendo congelado el resto de la red. El objetivo es medir si el modelo aprende a usar realmente esos tokens nuevos y que efectos secundarios tiene sobre el resto de idiomas y sobre el codigo.

El repositorio contiene tres variantes del experimento (5, 20 y 50 palabras anadidas, con 11, 52 y 136 tokens nuevos respectivamente), cada una en su propia carpeta junto con su tokenizer, mas un fichero `sonuclar.json` con todas las mediciones. Se trata de un trabajo de caracter academico y exploratorio: el propio autor indica que no se ha realizado SFT y que cada configuracion se ejecuto una sola vez con una unica semilla.

Su relevancia es metodologica: documenta de forma cuantitativa el compromiso entre la adopcion de tokens nuevos (que sube hasta el 76-85 % al escribir esas palabras) y la degradacion de otros dominios (hasta un 7,1 % de aumento de BPC en ingles con 50 palabras), lo que resulta util para cualquiera que plantee extensiones de vocabulario en modelos multilingues pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-270m); no se detalla en la model card |
| Parametros totales | 270 millones (modelo base); no se indica el recuento tras la extension de vocabulario |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | Turco (tr); el modelo base de Gemma 3 es multilingue, pero la model card solo declara turco |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Modelo base | google/gemma-3-270m |
| Variantes incluidas | 5-kelime, 20-kelime, 50-kelime (11, 52 y 136 tokens nuevos) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base google/gemma-3-270m, un transformer decoder-only de 270 millones de parametros. El autor no modifica la arquitectura: lo que hace es extender el vocabulario del tokenizer anadiendo reglas de merge al final de las de Gemma, de modo que los IDs de los tokens especiales no cambian y la decodificacion a texto es reversible sin perdidas. Las palabras se seleccionan con un criterio de frecuencia (al menos 5 fuentes y 3 de los 4 generos del corpus), una regla de raiz-sufijo (si el sufijo ya existe en Gemma se descarta) y un ranking por ahorro de piezas. Se anaden tanto la forma en minuscula como la forma con mayuscula inicial, y tambien los fragmentos intermedios necesarios para componer esas palabras.

El entrenamiento es deliberadamente minimo: se inicializan los vectores de los tokens nuevos con la media de los embeddings de los fragmentos antiguos que Gemma usaba para partir esas palabras (FVT, *frozen vocabulary training*), se congela todo el modelo salvo las filas correspondientes a los tokens nuevos y se ejecutan 2.000 pasos con learning rate 5e-3. La mitad de los lotes contiene textos con tokens nuevos y la otra mitad no. Los embeddings de los tokens originales no se modifican en ningun momento.

## Capacidades

- Generacion de texto autoregresiva en turco coloquial, con uso espontaneo de los tokens nuevos anadidos al vocabulario.
- Capacidad de continuacion de texto a partir de un prefijo (la evaluacion del autor se basa en continuar 200 textos de test y 8 frases escritas a mano).
- Uso de los tokens nuevos en contexto correcto en la mayoria de los casos observados (hasta 12 de 16 apariciones con el token nuevo en la variante de 50 palabras).
- Capacidad multilingue residual heredada de Gemma 3, aunque degradada de forma medible en ingles y codigo.
- No dispone de SFT ni de ajuste por instrucciones: no hay modo de chat ni soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre extension de vocabulario: el repositorio sirve como referencia reproducible para medir cuantos tokens nuevos conviene anadir y con que ajuste de entrenamiento, comparando las tres variantes (5, 20 y 50 palabras) con sus curvas de adopcion y de degradacion.
- Analisis de corpus en turco coloquial: los tokenizers incluidos en cada carpeta pueden usarse para tokenizar texto de foros y redes sociales con mayor compresion que el tokenizer original de Gemma.
- Experimentos de tokenizacion comparativa: el fichero `sonuclar.json` y las tres carpetas permiten reproducir el calculo de tasa de seleccion de token nuevo, sobreuso y aumento de BPC en ingles y codigo.
- Prototipado de modelos turcos de bajo coste: con 270 millones de parametros el modelo cabe en GPU de consumo, por lo que es util para validar pipelines de preentrenamiento o de extension de vocabulario antes de escalar a modelos mayores.
- Evaluacion de riesgos de deriva multilingue: sirve para cuantificar cuanto se degrada el ingles y el codigo al anadir tokens de otro idioma, un dato relevante para equipos que planteen adaptaciones linguisticas en produccion.
- Docencia y divulgacion tecnica: el diseno del experimento (inicializacion por media de fragmentos, congelacion del resto del modelo, medicion de sobreuso) es un ejemplo didactico de como aislar el efecto de una modificacion del vocabulario.
- Generacion de texto en turco informal para pruebas de calidad: las continuaciones obtenidas en las 8 frases de control muestran que el modelo produce turco coloquial coherente a nivel de frase, aunque no es apto para produccion sin SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica en su lugar metricas propias del experimento de extension de vocabulario:

| Metrica | 5 palabras | 20 palabras | 50 palabras |
|---|---:|---:|---:|
| Tokens nuevos anadidos | 11 | 52 | 136 |
| Uso del token nuevo al escribir esas palabras | 85 % | 76 % | 80 % |
| Veces que el modelo uso los tokens nuevos | 33 | 108 | 260 |
| Veces que aparecen en el texto real | 27 | 60 | 128 |
| Aciertos en la posicion esperada | 18 / 109 (17 %) | 28 / 252 (11 %) | 38 / 498 (8 %) |
| Degradacion en ingles (aumento de BPC) | 1,4 % | 2,0 % | 7,1 % |
| Degradacion en codigo (aumento de BPC) | 0,2 % | 1,9 % | 2,5 % |

Control manual sobre 8 frases en turco coloquial:

| Modelo | Palabras escritas | Con token nuevo | Con fragmentos antiguos (fallos) |
|---|---:|---:|---:|
| 5 palabras | 1 | 1 | 0 |
| 20 palabras | 6 | 4 | 2 |
| 50 palabras | 16 | 12 | 4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 270 millones de parametros, el peso en bf16 ronda los 0,54 GB y en cuantizacion de 4 bits alrededor de 0,15 GB, pero estos calculos no aparecen en la model card.
- GPU recomendadas: no disponible. Por tamano, el modelo es ejecutable en GPU de consumo, aunque el autor no publica requisitos ni pruebas de despliegue.
- Cabe en GPU de consumo: si, por el orden de magnitud de los 270 millones de parametros; no se especifican modelos concretos.
- Opciones de despliegue: no se documentan en la model card. Los pesos estan en safetensors, por lo que serian compatibles con frameworks estandar de inferencia, pero no hay instrucciones ni configuraciones publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-270m-sz-gunluk-karsilastirma | 270 M (base) | No disponible | Metricas propias de extension de vocabulario; sin benchmarks estandar | gemma | Hugging Face, 0 descargas, 0 likes |
| google/gemma-3-270m | 270 M | No disponible en esta ficha | Modelo base oficial; sin datos en la informacion proporcionada | gemma | Hugging Face (modelo oficial de Google) |
| suzinkrbyk/gemma-3-270m-sz-gunluk-20tok | 270 M (base) | No disponible | Version previa del mismo experimento; el autor indica que usaba los tokens nuevos solo en el 29 % de los casos | gemma | Hugging Face |
| suzinkrbyk/sz-turkce-bpe-128k | No aplica (tokenizer) | No aplica | Tokenizer BPE turco de 128k entradas usado como fuente de las palabras | No disponible | Hugging Face |

## Limitaciones y advertencias

- Cada configuracion (5, 20 y 50 palabras) se ejecuto una sola vez y con una unica semilla, por lo que las diferencias entre variantes no tienen validacion estadistica.
- El modelo sobreusa los tokens nuevos a medida que crece el vocabulario: con 50 palabras los emplea aproximadamente el doble de veces que en el texto real (por ejemplo, "yazılım" 47 veces).
- Algunos fragmentos intermedios anadidos se usan de forma autonoma (por ejemplo `sıf` en la variante de 50 palabras).
- La degradacion en ingles crece con el numero de palabras anadidas, hasta un 7,1 % de aumento de BPC con 50 palabras; la degradacion en codigo llega al 2,5 %.
- No se ha realizado SFT: el modelo no sigue instrucciones y no es adecuado como asistente conversacional en produccion.
- La tasa de acierto en la posicion esperada es baja (17 %, 11 % y 8 % segun la variante), lo que indica que el uso de los tokens nuevos es frecuente pero no siempre en el lugar correcto.
- La evaluacion manual se limita a 8 frases, por lo que es solo una comprobacion cualitativa.
- La licencia es la Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que establece dicho acuerdo; conviene revisarlas antes de cualquier uso productivo.
- El repositorio tiene 0 descargas y 0 likes, y no incluye pipeline declarado ni documentacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suzinkrbyk/gemma-3-270m-sz-gunluk-karsilastirma
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Experimento previo del autor: https://huggingface.co/suzinkrbyk/gemma-3-270m-sz-gunluk-20tok
- Tokenizer turco BPE 128k del autor: https://huggingface.co/suzinkrbyk/sz-turkce-bpe-128k
- Repositorio GitHub: no disponible
- Paper: no disponible
- Demo: no disponible
