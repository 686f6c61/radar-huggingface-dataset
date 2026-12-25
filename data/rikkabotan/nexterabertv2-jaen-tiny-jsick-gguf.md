# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jsick-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick, un encoder de clasificacion de secuencias (sequence-classification) afinado sobre textos en japones e ingles, publicado por el investigador independiente RikkaBotan. El modelo resuelve tareas de clasificacion de texto y puntuacion de similitud semantica de pares de frases, ambito tipico del conjunto de datos JSICK (Japanese-Spanish/Japanese-English semantic inference combinado), y se distribuye en seis niveles de cuantizacion que van de F32 (204,6 MiB) a Q4_K_M (43,1 MiB).

La particularidad tecnica mas relevante es que los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura NexteraBERTv2 no esta soportada por llama.cpp: se ejecuta con el runtime C++ propio del proyecto NexteraBERTv2.cpp, Bien en CPU, con kernel int8 para los tipos cuantizados y sin necesidad de PyTorch. Cada archivo es autocontenido (pesos, hiperparametros, tokenizer y cabeza de clasificacion) y el autor reporta que, frente al modelo en fp32, Q8_0 se mantiene dentro de 0,4 puntos y Q4_K_M dentro de 1,3 puntos de acuerdo, con una aceleracion de 2,3x a 5,0x en CPU respecto a PyTorch fp32.

El modelo resulta relevante ahora por su enfoque alternativo a la cuantizacion orientada a decoders: cuantiza solo pesos bidimensionales de capas lineales y la matriz de embeddings, mantiene normas, convulciones y sesgos en float32, y ofrece una via de despliegue sin dependencias de PyTorch para clasificacion ja-en de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (family NexteraBERTv2), con cabeza de clasificacion de secuencias incluida en el archivo |
| Parametros totales | no disponible (no se indican; el archivo F32 pesa 204,6 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml, cuantizacion tipo llama.cpp, runtime propio NexteraBERTv2.cpp) |
| Pipeline | text-classification |
| Tamano del repositorio | 0,5 GB |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-24 |
| Descargas / likes | 213 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer (familia NexteraBERTv2) especializado en clasificacion de secuencias, derivado por cuantizacion de RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick. La cuantizacion actua solo sobre los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float32. Los tipos K exigen filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas proximo, siguiendo la regla de llama.cpp.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO en el modelo base. El sufijo "jsick" y la etiqueta de pipeline text-classification apuntan a un ajuste fino sobre pares de frases para tareas de inferencia semantica, pero la ficha no detalla el procedimiento de entrenamiento. La innovacion destacable de esta version es el runtime: los archivos son autocontenidos y se ejecutan con el C++ de NexteraBERTv2.cpp (binario `nexterabertv2-cli` o binding de Python) sobre CPU, con kernel int8 para los tipos cuantizados y sin PyTorch; el runtime ademas cuantiza las activaciones de los tipos cuantizados a 8 bits.

## Capacidades

- Clasificacion de texto y de pares de frases (sequence classification) en japones e ingles.
- Puntuacion de similitud semantica y soporte a tareas de inferencia natural del estilo JSICK (solo se infiere del nombre y del pipeline; no se detalla en la ficha).
- Inferencia en CPU con runtime C++ sin dependencias de PyTorch.
- Carga de los ficheros en PyTorch de forma des-cuantizada mediante `python/nexterabert_v2_gguf.py` (menor tamano en disco, no mas rapido).
- No dispone de generacion de texto libre, tool calling, function calling, modo agente ni capacidades multimodales: es un encoder de clasificacion.

## Casos de uso

- Clasificacion de pares de frases japones-ingles: puntuar relacion semantica entre dos oraciones (equivalencia, implicacion, contradiccion) en un servicio de busqueda o filtrado, empleando la cabeza de clasificacion incluida en el GGUF.
- Deduplicacion de contenidos bilingues: comparar titulares o descripciones en ja y en con la salida del encoder para detectar duplicados en un pipeline de ingestacion de datos.
- ClasificACION de sentimiento o intencion en soporte al cliente: afinar o usar la cabeza de secuencia sobre mensajes en japones e ingles para enrutar tickets, sirviendose de la ejecucion en CPU sin GPU.
- Servicio ligero en produccion: desplegar el modelo Q4_K_M (43,1 MiB) en un contenedor CPU con `nexterabertv2-cli` o el binding de Python para clasificar lotes de textos, sin instalar PyTorch.
- Validacion de calidad de traducciones: usar las puntuaciones del modelo como senal de alineacion entre frases ja-en en una tuberia de revision automatica.
- Investigacion de similitud semantica: comparar los distintos niveles de cuantizacion con el original fp32 (con 500 ejemplos de validacion y la metrica de acuerdo reportada) para estudiar el impacto de la cuantizacion en encoders de clasificacion.
- Filtrado de contenido en tiempo real en dispositivos de baja capacidad: los ficheros de 43 a 59 MiB permiten la clasificacion en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La ficha incluye unicamente la taba de acuerdo frente al modelo fp32, que compara la de-cuantizacion de cada fichero:

| Fichero | Tamano | Tipo | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---|---:|---:|
| F32 | 204,6 MiB | sin cuantizar | 100,00 | 1,0000 |
| F16 | 105,6 MiB | media precision | 100,00 | 1,0000 |
| Q8_0 | 59,2 MiB | 8 bits | 99,60 | 0,9999 |
| Q6_K | 59,2 MiB | 6 bits | 99,60 | 0,9999 |
| Q5_K_M | 45,8 MiB | 5 bits, proyecciones de salida a 6 bits | 99,40 | 0,9991 |
| Q4_K_M | 43,1 MiB | 4 bits, proyecciones de salida a 6 bits | 98,40 | 0,9973 |

En latencia, el autor reporta que Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 (2,0x a 3,5x con lote de 8), medido en un Core Ultra 7 265K con 18 hilos sobre encoders en ingles de tamano extratiny, small y base. Todos los tipos cuantizados comparten el kernel int8 y corren a la misma velocidad; el tipo solo cambia el tamano y la exactitud.

## Requisitos de hardware

- VRAM estimada: no disponible (el runtime oficial es de CPU); en el caso de ejecutar la carga en PyTorch de-cuantizada, el fichero Q4_K_M ocupa 43,1 MiB en disco y la memoria residente dependera del modelo base, no detallada.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU y no se documentan requisitos de GPU.
- Cabe en consumer GPU: si, dado el tamano de los ficheros (43 a 204,6 MiB) es en la practica despreciable, aunque el runtime C++ no usa GPU segun la informacion disponible.
- Opciones de despliegue: `nexterabertv2-cli` (runtime C++ de NexteraBERTv2.cpp) o su binding de Python; carga PyTorch de-cuantizada con `python/nexterabert_v2_gguf.py`. No es compatible con `llama-server` ni `llama-embedding` de llama.cpp, porque llama.cpp no conoce esta arquitectura.
- Latencia y throughput: 2,3x a 5,0x mas rapido que PyTorch fp32 en CPU para Q4_K_M (Core Ultra 7 265K, 18 hilos); no hay cifras absolutas de latencia ni throughput publicadas en la ficha.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de clasificacion ja-en comparables ni sus datos de parametros, contexto, licencia o resultados.

## Limitaciones y advertencias

- No es compatible con llama.cpp: los archivos GGUF no se cargan en `llama-server` ni `llama-embedding` pese a usar el contenedor y los formatos de cuantizacion de ggml; hay que usar NexteraBERTv2.cpp.
- El runtime C++ cuantiza las activaciones de los tipos cuantizados a 8 bits, lo que introduce una diferencia adicional frente a fp32 (reportada: hasta 0,4 puntos en Q8_0 y hasta 1,3 en Q4_K_M).
- La licencia cc-by-sa-4.0 es copyleft y exige compartir bajo la misma licencia las adaptaciones derivadas; para uso comercial debe revisarse la compatibilidad con los terminos de ShareAlike.
- Los idiomas soportados son solo japones e ingles; no se documenta multilingueidad adicional.
- No se informan datos sobre sesgos, riesgo de alucinacion, longitud de contexto ni comportamiento fuera de dominio del ajuste fino (jsick); al ser un encoder de clasificacion, no genera texto y no debe usarse como generador.
- El modelo base y su ficha no se detallan en la informacion proporcionada; deben consultarse los terminos y limitaciones de RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick.
- No se publican benchmarks de tareas estandar de clasificacion, por lo que la calidad del ajuste fino no puede contrastarse con cifras externas.

## Enlaces

- [Hugging Face: RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick-gguf](https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick-gguf)
- [Modelo base: RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick](https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick)
- [Repositorio NexteraBERTv2.cpp](https://github.com/Rikka-Botan/NexteraBERTv2.cpp)
- [Grafico de latencia del runtime C++ y PyTorch](https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png)
- [X (Twitter) del autor](https://twitter.com/peony__snow)
- [Logo de RikkaBotan](https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png)
