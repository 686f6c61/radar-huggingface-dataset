# optimainetwork/OptimAI-Image-Edge

## Resumen

OptimAI Image Edge es un modelo de generacion de imagenes texto-a-imagen (text-to-image) disenado para ejecutarse integramente en el dispositivo del usuario, ya sea en el navegador mediante WebGPU o en CPU con ONNX Runtime. Lo desarrolla OptimAI como parte de su familia OptimAI Edge, de modelos pequenos orientados a creadores, y parte del modelo abierto MiniT2I-B-16-MF-compact de lox9973 junto con el codificador de texto intfloat/multilingual-e5-small. El objetivo es ofrecer generacion de imagenes de 512 x 512 en cuatro pasos sin servidor, sin salida de datos del dispositivo y con un peso total de unos 209 MB en un unico grafo ONNX.

La version actualizada el 28 de diciembre de 2026 amplia el soporte de idiomas de solo ingles a 17 lenguas (entre ellas espanol, portugues, frances, aleman, italiano, ruso, arabe, hindi, tailandes, japones, coreano y chino simplificado y tradicional) sin pasar por un traductor intermedio: el modelo lee la peticion tal cual se escribe. Ademas reduce el tamano de 316 MB a 209 MB y el consumo de memoria de aproximadamente 1,3 GB a unos 0,8 GB. La licencia MIT y el formato ONNX con cuantizacion de 4 bits en el generador y 8 bits en el codificador lo hacen adecuado para aplicaciones web y de escritorio que necesitan privacidad y funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de difusion texto-a-imagen (4 pasos) con codificador de texto derivado de multilingual-e5-small |
| Parametros totales | no disponible (repo de 0,5 GB; fichero principal de 209 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 257 tokens de entrada (`input_ids` de forma 1 x 257) |
| Tipos de cuantizacion | Generador en 4 bits; codificador en 8 bits; operaciones `MatMulNBits` sin descomprimir pesos |
| Idiomas soportados | 17: ingles, vietnamita, espanol, portugues, frances, aleman, italiano, indonesio, turco, ruso, arabe, hindi, tailandes, japones, coreano y chino (simplificado y tradicional) |
| Licencia | MIT |
| Formato de pesos | ONNX (`minit2i.onnx` + `minit2i.onnx.data`) para WebGPU y CPU; tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un fine-tune de MiniT2I-B-16-MF-compact (lox9973) combinado con el codificador de texto intfloat/multilingual-e5-small, como indica la relacion `base_model_relation: finetune` en la tarjeta del autor. La inferencia se organiza como un unico grafo ONNX de cuatro pasos de generacion entre ruido gaussiano y una imagen RGB de 512 x 512, con entradas `input_ids` (int64, forma 1 x 257), `attention_mask` (int64, forma 1 x 257) y `noise` (float32, forma 1 x 3 x 512 x 512) y salida `image` (float32, forma 1 x 3 x 512 x 512 con valores en [-1, 1]).

La cuantizacion es mixta: el bloque generador se almacena en 4 bits y el codificador de texto en 8 bits, y la GPU ejecuta las multiplicaciones directamente sobre los pesos cuantizados mediante `MatMulNBits`, sin descomprimirlos previamente. El runtime incluye dos scripts, `lend.js` y `words.js`, que gestionan la carga por franjas de pesos, la liberacion de búferes y la tokenizacion a partir de `tokenizer.json`. No se indica en la informacion disponible el número de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes de 512 x 512 en cuatro pasos a partir de texto en 17 idiomas, sin traductor intermedio.
- Ejecucion en el navegador con WebGPU mediante `onnxruntime-web` 1.31 o superior, en un worker de tipo `module`.
- Ejecucion en CPU con ONNX Runtime (Python) usando el mismo grafo.
- Funcionamiento completamente offline y con las peticiones retenidas en el dispositivo del usuario.
- Estilos variados: acuarela, carteles planos e ilustraciones 3D, segun la tarjeta del autor.
- Soporte de seed reproducible (`seed` en la API `Painter`) para controlar la variabilidad de la generacion.
- Funcionamiento en entorno de navegador y de escritorio sin servidor.
- No se documenta tool calling, agentes, modo razonamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de imagenes offline en aplicaciones de escritorio: el usuario escribe una frase en cualquiera de los 17 idiomas y obtiene un PNG de 512 x 512 en unos 1,5 segundos en un Apple M1 Pro bajo Chrome, sin llamada a servidor.
- Aplicaciones web con privacidad estricta: al ejecutarse con WebGPU en un worker del navegador y consumir unos 0,8 GB de memoria, los prompts nunca abandonan el dispositivo, lo que encaja con productos sanitarios, financieros o infantiles.
- Prototipado rapido de ideas visuales: la latencia de 1,5 segundos por imagen y el batching por seed permiten explorar variantes de composicion para mood boards y presentaciones sin coste de API.
- Generacion de texturas e ilustraciones para contenido editorial: la cuantizacion de 4 bits produce un fichero de 209 MB descargable una sola vez por el cliente y explotable en catalogos de fotos de producto, comida o paisajes.
- Pruebas automaticas de calidad en CI: el modelo se puede invocar con `example.py` en un servidor con CPU (unos 6 segundos por imagen) para generar fixtures visuales o validar regresiones con seeds fijos.
- Internacionalizacion de prompts: el codificador multilingue e5-small permite que una misma aplicacion acepte peticiones en hindi, arabe o chino sin mantener un pipeline de traduccion intermedio.

## Benchmarks y rendimiento

Los datos publicados por el autor son medidas automaticas, no un estudio con personas:

| Metrica | Resultado |
|---|---|
| HPS v2.1 (ingles, 343 prompts no vistos, mismo ruido) | Preferencia por la version nueva en 82 de 100 |
| SigLIP 2 (ingles, 343 prompts) | 53 de 100 frente al modelo base (aprox. empate) |
| HPS v2.1 en 43 peticiones cotidianas cortas | 65 de 100 |
| SigLIP 2 en 43 peticiones cotidianas cortas | 49 de 100 |
| SigLIP 2 en 16 idiomas (100 prompts por idioma) | 99 de media; minimo 97 en hindi |
| Evaluacion por Gemma 4 31B sobre 1600 imagenes | Cumple lo pedido en 64 de 100; minimo 56 (hindi), maximo 70 (chino) |
| SigLIP 2 (nuevo codificador vs. anterior, prompts en ingles) | 47 a 48 de 100 (empate) |
| Comparativa ciega humana (32 pares, mitad en vietnamita) | Sin diferencia en 24 pares |
| Velocidad en Chrome sobre Apple M1 Pro | 2,5 s de carga inicial + 1,5 s por imagen |
| Velocidad en CPU (servidor grande) | Aprox. 6 s por imagen |

No se han publicado resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de generacion de imagenes.

## Requisitos de hardware

- VRAM/RAM estimada: unos 0,8 GB de memoria en el navegador (medidos por el propio sistema en un Apple M1 Pro), frente a los 1,3 GB de la version anterior.
- Tamano del modelo en disco: 209 MB (repositorio de 0,5 GB por los ficheros auxiliares y muestras).
- GPU recomendadas: cualquier GPU con soporte WebGPU reciente, como Apple M1 Pro (verificado por el autor); no se indican datos especificos para A100, H100 o RTX 4090.
- Ejecucion en CPU: viable, aproximadamente 6 segundos por imagen en un servidor grande y bastante mas lenta en un portatil.
- Opciones de despliegue: ONNX Runtime >= 1.32 en Python, `onnxruntime-web` >= 1.31 con WebGPU en el navegador, y scripts `lend.js` y `words.js` para la carga diferida.
- Latencia y throughput: 1,5 segundos por imagen en WebGPU sobre Apple M1 Pro tras 2,5 segundos de carga inicial. No se publican numeros de throughput en GPU de centro de datos.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|
| OptimAI Image Edge | Difusion 4 pasos, ONNX, WebGPU | 257 tokens, 17 idiomas | MIT | 209 MB; 1,5 s/imagen en M1 Pro |
| MiniT2I-B-16-MF-compact (lox9973) | Difusion, base del modelo | no disponible | no disponible | Modelo de partida del fine-tune |
| Stable Diffusion XL / Turbo | Difusion grande | Prompt texto | CreativeML / otras | Requiere GPU con VRAM alta; no cabe en navegador |
| Flux.1-schnell | Difusion rectificada | Prompt texto | Apache 2.0 (segun variante) | Mucho mayor tamano, no pensado para edge |

No se dispone en la informacion proporcionada de una comparativa oficial del autor frente a estos modelos; los numeros de la tabla de benchmarks se refieren unicamente a la version nueva frente a la antigua del propio OptimAI Image Edge.

## Limitaciones y advertencias

- El modelo no supera a su base en seguimiento de prompt en ingles segun SigLIP 2 (53 de 100), por lo que la alineacion fiel al texto es limitada.
- La evaluacion automatica con Gemma 4 31B encuentra lo pedido en el 64 % de los casos; el autor indica explicitamente que esas medidas no equivalen a un estudio con personas.
- La cuantizacion a 4 bits del generador y a 8 bits del codificador puede introducir artefactos frente a los pesos en precision completa; no se publican metricas detalladas de fidelidad visual.
- El contexto de entrada esta limitado a 257 tokens (`input_ids`), lo que restringe prompts largos y descripciones detalladas.
- Los sesgos demograficos y culturales no se han caracterizado en la informacion disponible.
- Licencia MIT sin restricciones conocidas para uso comercial, pero el modelo hereda las condiciones de sus bases (`MiniT2I-B-16-MF-compact` e `intfloat/multilingual-e5-small`), que no se detallan en la ficha.
- Requiere navegadores con WebGPU para el modo mas rapido; en entornos sin WebGPU la latencia en CPU puede ser de segundos por imagen, lo que puede resultar lento en produccion interactiva.
- La interfaz ha cambiado respecto a la version anterior: `input_ids` y `attention_mask` pasan a 257 posiciones con 1 en los huecos, y `tokenizer.json` sustituye a `vocab.json`, lo que obliga a migrar el codigo cliente.

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Image-Edge
- Web de OptimAI: https://optimai.studio
- Modelo base MiniT2I: https://huggingface.co/lox9973/MiniT2I-B-16-MF-compact
- Codificador intfloat/multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Paquete onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Revision anterior (ingles, 316 MB): `98fea21bbf217cbce2343764816ee0adb14c1c31`
