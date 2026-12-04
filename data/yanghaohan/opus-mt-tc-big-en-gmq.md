# yanghaohan/opus-mt-tc-big-en-gmq

## Resumen

opus-mt-tc-big-en-gmq es un modelo de traduccion automatica neuronal que traduce del ingles a las lenguas nordicas occidentales (danes, feroes, islandes, noruego en sus variantes Bokmal y Nynorsk, y sueco). El modelo original fue desarrollado por el proyecto OPUS-MT de la Universidad de Helsinki dentro de la familia de modelos tc-big, basados en la arquitectura Marian (transformer encoder-decoder). Esta ficha concreta corresponde a una conversion a ONNX realizada por el usuario yanghaohan para su uso con Transformers.js, con versiones cuantizadas anadidas.

La relevancia de esta publicacion radica en que permite ejecutar traduccion de alta calidad entre ingles y lenguas nordicas directamente en el navegador o en Node.js mediante Transformers.js, sin necesidad de infraestructura de servidor. El repositorio incluye multiples variantes de cuantizacion (desde q8 de 293 MB hasta fp32 de 1.162 MB), lo que facilita el despliegue en entornos con recursos limitados.

Se trata de una conversion no oficial: los pesos proceden del modelo Helsinki-NLP/opus-mt-tc-big-en-gmq, y el autor solo ha exportado los pesos a ONNX, ha anadido versiones cuantizadas y ha generado un tokenizer.json a partir de los ficheros SentencePiece originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, q8, int8, uint8, q4, q4f16, bnb4 |
| Idiomas soportados | en (origen); da, fo, is, nb, nn, no, sv (destino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (safetensors no incluido en esta conversion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica. La variante tc-big indica un tamano mayor dentro de la familia OPUS-MT, orientada a pares de idiomas con recursos limitados o familias linguisticas completas. El modelo original fue entrenado por el proyecto OPUS-MT de la Universidad de Helsinki, aunque los detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de tecnicas como RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es la conversion a ONNX con soporte para Transformers.js, que incluye la generacion de un tokenizer.json compatible a partir de los ficheros SentencePiece originales. Ademas, se han anadido versiones cuantizadas (q8, q4, q4f16, bnb4, int8, uint8) que reducen el tamano del modelo hasta los 293 MB en el caso de q8, facilitando su ejecucion en navegador mediante WASM o WebGPU.

## Capacidades

- Traduccion de texto del ingles a danes, feroes, islandes, noruego (Bokmal y Nynorsk) y sueco.
- Seleccion del idioma de destino mediante tokens de prefijo (`>>dan<<`, `>>fao<<`, `>>isl<<`, `>>nno<<`, `>>nob<<`, `>>swe<<`).
- Ejecucion en navegador y en Node.js mediante Transformers.js.
- Soporte de cuantizacion para reducir requisitos de memoria y almacenamiento.
- Compatibilidad con WebGPU y WASM en navegadores de escritorio (probado en Chrome 158).
- No incluye soporte de tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Traduccion de contenido web en tiempo real: integrado en una extension de navegador o en una aplicacion web, el modelo puede traducir articulos o fragmentos de texto del ingles a sueco o danes sin enviar datos a un servidor externo, gracias a la variante q8 de 293 MB ejecutable en WASM.
- Localizacion de interfaces de usuario: un equipo de producto puede usar la variante fp16 o q8 para traducir cadenas de texto de una aplicacion del ingles a noruego Bokmal o sueco dentro de un pipeline de CI/CD, generando ficheros de localizacion automaticamente.
- Traduccion de documentacion tecnica para lenguas nordicas: el modelo permite traducir manuales o guias del ingles a islandes o feroes, idiomas con menos recursos y menor cobertura en herramientas comerciales, usando la variante fp32 para maxima calidad.
- Procesamiento por lotes en Node.js: un servicio backend puede cargar la variante q4f16 (328 MB) y traducir grandes volumenes de texto del ingles a danes o noruego Nynorsk, con un consumo de memoria reducido en comparacion con fp32.
- Prototipado rapido de aplicaciones multilingues: desarrolladores que necesiten validar una idea de producto para el mercado nordico pueden integrar el modelo en una demo web con Transformers.js en minutos, sin configurar servidores de inferencia.
- Traduccion asistida en editores de texto: la variante q8 puede incrustarse en un plugin de editor para traducir selecciones de texto del ingles a sueco o danes bajo demanda, con latencia baja en WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion ONNX. La model card indica explicitamente que la calidad de traduccion no ha sido evaluada para esta conversion y remite a la model card original de Helsinki-NLP/opus-mt-tc-big-en-gmq para los benchmarks de los pesos originales.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 293 MB (q8) y 1.162 MB (fp32) de almacenamiento; el consumo en memoria durante la inferencia es similar o ligeramente superior al tamano del fichero.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU mediante WASM. Para WebGPU se ha probado en Chrome 158 de escritorio con q4 y fp16.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador con WASM, Node.js en CPU).
- Opciones de despliegue: Transformers.js (Node.js y navegador), con soporte de WASM y WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion ONNX.
- Latencia y throughput: no disponibles. Las pruebas realizadas son smoke tests con frases cortas y no se han medido metricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destino | Licencia | Formato |
|---|---|---|---|---|---|
| yanghaohan/opus-mt-tc-big-en-gmq (esta ficha) | no disponible | no disponible | da, fo, is, nb, nn, no, sv | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-tc-big-en-gmq (original) | no disponible | no disponible | da, fo, is, nb, nn, no, sv | CC BY 4.0 | safetensors/PyTorch |
| yanghaohan/opus-mt-tc-big-gmq-en (direccion inversa) | no disponible | no disponible | en (desde lenguas nordicas) | CC BY 4.0 | ONNX |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La salida puede diferir del modelo original: este ultimo usa busqueda por haces con 4 beams por defecto, mientras que las pruebas de esta conversion usaron decodificacion greedy. Las variantes cuantizadas pueden diferir aun mas.
- La variante bnb4 no produjo feroes en una frase de prueba, por lo que se desaconseja su uso para ese idioma.
- El tokenizer generado coincidio con el tokenizer original de Python en las entradas comparadas, pero no se verifico de forma exhaustiva.
- Transformers.js puede emitir una advertencia de que MarianTokenizer no esta completamente soportado.
- La calidad de traduccion varia segun el idioma; no se ha evaluado para esta conversion.
- El token `>>nor<<` mencionado en la model card original no esta en el vocabulario; deben usarse `>>nob<<` o `>>nno<<`.
- Es una conversion no oficial, no publicada por Helsinki-NLP.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero requiere citar adecuadamente el modelo original y esta conversion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son inherentes a los modelos de traduccion neuronal entrenados con datos de OPUS.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/yanghaohan/opus-mt-tc-big-en-gmq
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-gmq
- Direccion inversa (gmq-en): https://huggingface.co/yanghaohan/opus-mt-tc-big-gmq-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
