# VeroLM/NoTokenLM-Gen-5.5

## Resumen

NoTokenLM-Gen-5.5 es un modelo de lenguaje base desarrollado por VeroLM que prescinde por completo del tokenizador: trabaja directamente sobre bytes UTF-8, sin vocabulario ni BPE. En lugar de dedicar un pase completo de la red a cada byte, agrupa los bytes en parches de longitud variable (unos 6 bytes de media) y ejecuta el tronco principal una sola vez por parche, lo que reduce de forma notable el coste computacional de la generacion.

Con 168,9 millones de parametros totales (incluida una tabla de hash-embeddings de 19,9 M y un patcher de entropia congelado de 4,5 M), el modelo se entreno sobre aproximadamente 100.000 millones de bytes de texto mayoritariamente en ingles, con mezcla de matematicas, codigo y frances. Su ventana de contexto es de 4096 bytes, que es tambien la ventana usada durante el entrenamiento.

Es relevante ahora porque explora una via alternativa al paradigma tokenizador-modelo dominante: elimina los problemas de cobertura de vocabulario, los artefactos de tokenizacion multilingue y la dependencia de un vocabulario fijo, manteniendo un coste de inferencia contenido gracias al esquema de parcheo por entropia y a un tronco hibrido RWKV-7 con atencion intercalada. Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y codigo de arquitectura propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida jerarquica byte-level: encoder local convolucional + parcheo por entropia + tronco de 20 capas (5 x [RWKV-7, atencion con puerta, RWKV-7, RWKV-7]) + decoder local con atencion de ventana |
| Parametros totales | 168,9 M (incluye tabla de hash-embeddings de 19,9 M y patcher de entropia congelado de 4,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; la model card recomienda ejecutar en float32) |
| Idiomas soportados | Ingles y frances (entrenamiento con mezcla mayoritariamente inglesa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, pesos EMA) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida jerarquica. La entrada son bytes UTF-8 crudos (0..255, con el byte 0 reservado como fin de documento) que pasan por una embedding de byte, una embedding de n-gramas hasheada con ordenes 3-8 (solo contexto pasado) y caracteristicas de coincidencia de sufijo ROSA. Un encoder local (dos convoluciones y atencion de ventana, d = 256) procesa la secuencia de bytes. A continuacion, un patcher de entropia congelado, basado en un pequeno modelo convolucional causal de bytes, marca el inicio de un nuevo parche cuando su entropia supera un umbral calibrado (`theta`, guardado en `config.json`); como las fronteras solo dependen de bytes ya vistos, son reproducibles en generacion. Los parches se agrupan mediante attention pooling y se introducen en un tronco de 20 capas y d = 768 con SwiGLU, compuesto por cinco bloques de [RWKV-7, atencion con puerta sin posicion (NoPE) y QK-norm, RWKV-7, RWKV-7]. El decoder local (cuatro bloques de atencion de ventana, d = 256) produce logits de 256 vias para el siguiente byte.

Entre las innovaciones destacables estan el parcheo por entropia (media de 6 bytes, maximo 16), la mecanica ROSA (un automata de sufijos online que encuentra la coincidencia anterior mas larga del sufijo actual y alimenta el byte siguiente predicho y la longitud de coincidencia al encoder, ademas de un pequeno refuerzo de logit, a modo de mecanismo de copia), las embeddings de n-gramas hasheadas y DeepEmbed (escalado por byte de las activaciones de la FFN local). Solo los parches cerrados pasan del tronco al decoder, lo que abarata la generacion: el estado del tronco se cachea y avanza un paso de parche cada vez que se cierra uno. El entrenamiento uso aproximadamente 100.000 millones de bytes con mezcla de texto en ingles, matematicas, codigo y frances; la model card no detalla si hubo RLHF o DPO, y el modelo se presenta explicitamente como base, no ajustado a instrucciones.

## Capacidades

- Generacion de texto por continuacion (modelo base, no instruction-tuned): completa textos a partir de un prefijo.
- Procesamiento byte-level sin tokenizador: acepta cualquier secuencia UTF-8, lo que evita problemas de vocabulario y permite manejar texto arbitrario a nivel de byte.
- Generacion con muestreo configurable: temperatura, top-k, top-p, modo greedy y semilla fija.
- Parada por fin de documento mediante el byte 0 (`stop_at_eod`).
- Capacidades multilingues limitadas a ingles y frances.
- Cierta competencia en matematicas y codigo por la composicion del dataset de entrenamiento (no cuantificada en la model card).
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.
- No soporta razonamiento multi-paso orientado a agentes de forma nativa, al ser un modelo base.

## Casos de uso

- Investigacion sobre modelos sin tokenizador: sirve como banco de pruebas para estudiar parcheo por entropia, embeddings de n-gramas y mecanismos de copia tipo ROSA frente a arquitecturas con BPE.
- Generacion de texto creativo y continuacion de relatos: el modelo produce texto narrativo coherente a corto plazo, como muestran los ejemplos de la model card, adecuado para prototipos de escritura asistida.
- Procesamiento de texto multilingue ingles-frances: al operar sobre bytes, maneja directamente cadenas en ambos idiomas sin depender de un vocabulario compartido, util en pipelines que mezclan idiomas.
- Experimentos de compresion y modelado de bytes: su naturaleza byte-level permite usarlo en tareas de prediccion de siguiente byte, deteccion de patrones locales y estudio de entropia del texto.
- Educacion y divulgacion: la simplicidad conceptual (bytes de entrada, bytes de salida) y su tamano reducido lo hacen apropiado para demostraciones didacticas sobre modelos de lenguaje y arquitecturas hibridas.
- Base para fine-tuning en dominios concretos: al ser un modelo base Apache-2.0 de 169 M de parametros, puede ajustarse para tareas especificas de continuacion de texto en ingles o frances con recursos modestos.
- Prototipado en entornos con GPU de consumo: su tamano permite experimentar localmente con generacion de texto sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card remite a una seccion de evaluacion, pero en la informacion proporcionada no se incluyen resultados numericos de benchmarks (MMLU, HumanEval, GSM8K u otros).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 0,7 GB; la model card recomienda ejecutar en float32, por lo que se necesita algo mas de 1 GB de VRAM contando estados intermedios y cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: la model card solo documenta el uso via `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es safetensors en fp32, no GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el esquema de parcheo reduce el numero de pases del tronco, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria (modelos byte-level sin tokenizador o modelos base de ~170 M de parametros). Se indica a continuacion lo que se conoce de este modelo frente a la categoria generica, sin cifras de terceros:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| NoTokenLM-Gen-5.5 | 168,9 M | 4096 bytes | Byte-level sin tokenizador, tronco hibrido RWKV-7 | Apache-2.0 |
| Alternativas byte-level comparables | no disponible | no disponible | no disponible | no disponible |
| Modelos base ~170 M con tokenizador | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no sigue ordenes ni mantiene dialogos de forma fiable; solo continua texto.
- Ventana de contexto de 4096 bytes, considerablemente menor que la de modelos con tokenizador de tamano similar, lo que limita tareas que requieren contexto largo.
- Cobertura linguistica restringida a ingles y frances; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion y de incoherencia a partir de cierta longitud: los ejemplos de la model card muestran derivas factuales y repeticiones (por ejemplo, frases repetidas en la muestra de relato).
- Al generar por bytes, es posible que la generacion termine cortando un caracter multibyte; la model card recomienda decodificar con `errors="replace"`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de arquitectura incluido en el repositorio; conviene revisarlo antes de usarlo en produccion.
- No se documentan sesgos especificos, pero al entrenarse con una mezcla mayoritariamente inglesa puede heredar sesgos de esas fuentes.
- No hay datos publicos de benchmarks que permitan validar su calidad frente a alternativas.
- Licencia Apache-2.0: permite uso comercial, pero no se ofrece garantia alguna ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5
- Checkpoint intermedio de pre-entrenamiento: https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5-Preview
- Notebook de playground (referenciado en la model card): `notebook.ipynb` dentro del repositorio del modelo
- Imagen de portada: https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5/resolve/main/5-5.png
