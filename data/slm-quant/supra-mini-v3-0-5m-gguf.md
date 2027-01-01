# SLM-Quant/Supra-Mini-v3-0.5M-GGUF

## Resumen

Supra-Mini-v3-0.5M-GGUF es la version cuantizada en formato GGUF del modelo SupraLabs/Supra-Mini-v3-0.5M, publicada por el usuario SLM-Quant. Se trata de un modelo de lenguaje de escala reducida, con 467.648 parametros registrados en los metadatos del Hub (etiquetado como "0.5M" en el nombre), pensado para ejecutarse en entornos con recursos muy limitados mediante llama.cpp y sus derivados.

La relevancia de esta ficha radica en su caracter de ejemplo extremo de cuantizacion: los ficheros GGUF ocupan entre 551 KB y 617 KB, lo que permite desplegar el modelo en practicamente cualquier dispositivo, incluidos microcontroladores o entornos embebidos, con un coste de memoria minimo. Es, por tanto, una pieza util para experimentar con pipelines de cuantizacion (Q4_K_M, Q5_K_M, Q8_0) y con el formato GGUF a escala minima.

La informacion disponible es escasa: no se publican datos de arquitectura detallada, tokens de entrenamiento, ventana de contexto ni resultados de benchmarks. Todo lo que se indica a continuacion procede de los metadatos del Hub y de la model card del repositorio cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: SupraLabs/Supra-Mini-v3-0.5M) |
| Parametros totales | 467.648 (segun metadatos del Hub); etiquetado como 0.5M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M y Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros de 551,16 KB, 562,16 KB y 617,16 KB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base SupraLabs/Supra-Mini-v3-0.5M en la informacion proporcionada: no se especifica si es un transformer denso, un modelo recurrentes o una variante hibrida, ni el numero de capas, dimensiones de atencion o cabezas. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica concreta corresponde al proceso de cuantizacion. Los tres ficheros GGUF emplean una mezcla de tipos de tensor: el Q4_K_M contiene 11 tensores en F32, 5 en Q8_0 y 31 en Q5_0; el Q5_K_M contiene 11 en F32, 5 en Q8_0 y 31 en Q5_1; y el Q8_0 contiene 11 en F32 y 36 en Q8_0. La model card advierte de que la conversion del tokenizer se realizo con el pre-tokenizer `gpt-2` de llama.cpp mediante una copia parcheada del conversor, y que los IDs de token coincidieron con Hugging Face en las entradas de prueba, aunque eso no constituye una garantia para cualquier entrada posible.

## Capacidades

- Generacion de texto: el modelo es un modelo de lenguaje, aunque no se documentan capacidades concretas ni calidad esperada.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` aparece en los metadatos del Hub.

## Casos de uso

- Pruebas de pipelines de cuantizacion: el modelo permite validar de extremo a extremo el flujo de conversion a GGUF (Q4_K_M, Q5_K_M, Q8_0) con ficheros de menos de 1 MB, lo que facilita iterar rapido en herramientas como llama.cpp sin consumir recursos.
- Educacion y formacion: sirve para explicar a alumnos como se estructura un fichero GGUF, que son los tipos de tensor Q4_K_M o Q8_0 y como se mapean los tensores de un modelo de Hugging Face al formato de llama.cpp.
- Inferencia en dispositivos embebidos: con 551 KB en Q4_K_M, el modelo cabe en microcontroladores con memoria Flash y RAM suficientes, lo que permite experimentar con generacion de texto en hardware muy restringido.
- Pruebas de integracion de llama.cpp y Ollama: al ser un GGUF pequeno, es util como caso de prueba para verificar que una build de llama.cpp, Ollama o servidores compatibles carga y ejecuta correctamente modelos GGUF.
- Validacion de tokenizers: la model card documenta el uso del pre-tokenizer `gpt-2` con un conversor parcheado; el modelo puede emplearse para comprobar la consistencia de IDs de token entre Hugging Face y llama.cpp en entornos de desarrollo.
- Experimentos de investigacion sobre modelos de escala minima: permite estudiar el comportamiento de modelos de menos de un millon de parametros en tareas de generacion, como referencia de linea base en estudios sobre escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en cualquiera de las tres cuantizaciones (551 KB en Q4_K_M, 562 KB en Q5_K_M y 617 KB en Q8_0), mas la memoria de contexto y de runtime de llama.cpp.
- GPU recomendadas: no se requiere GPU; el modelo cabe en CPU y en dispositivos embebidos.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque su uso en GPU no aporta ventaja frente a CPU dado el tamano.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, servidores compatibles con endpoints); no se documenta soporte en vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra-Mini-v3-0.5M-GGUF (este) | 467.648 | no disponible | GGUF (Q4_K_M, Q5_K_M, Q8_0) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| SupraLabs/Supra-Mini-v3-0.5M | 0.5M (segun nombre) | no disponible | pesos originales en Hugging Face | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada; la unica alternativa identificable es el modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta nada sobre sesgos del modelo base.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el campo de idiomas del Hub esta vacio.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (SupraLabs/Supra-Mini-v3-0.5M), no disponible en la informacion proporcionada.
- Caveat del tokenizer: la model card advierte de que la conversion del tokenizer se hizo con un pre-tokenizer `gpt-2` y una copia parcheada del conversor, y que la coincidencia de IDs de token solo se comprobo en las entradas de prueba; no hay garantia para todas las entradas.
- Fiabilidad de los metadatos: el modelo registra 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2027-01-01), por lo que no hay evidencia de uso en produccion.
- Escala: con 467.648 parametros, la calidad de generacion es previsiblemente muy limitada; no debe emplearse en tareas de produccion que requieran razonamiento o precision.

## Enlaces

- Hugging Face (repositorio cuantizado): https://huggingface.co/SLM-Quant/Supra-Mini-v3-0.5M-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-Mini-v3-0.5M
