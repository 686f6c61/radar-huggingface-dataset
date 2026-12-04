# yuh2/hymt1.5-1.8b-truyen-zh-vi-ONNX

## Resumen

hymt1.5-1.8b-truyen-zh-vi-ONNX es un modelo de traduccion automatica chino-vietnamita especializado en novelas web, publicado por el usuario yuh2 en Hugging Face. Se trata de un fine-tuning del modelo Hunyuan v1 dense de 1.800 millones de parametros, exportado a formato ONNX para su ejecucion en navegador mediante WebGPU a traves de la libreria `@huggingface/transformers`. El repositorio ocupa 1,4 GB, lo que es coherente con una cuantizacion del modelo base para inferencia ligera.

El modelo resuelve un nicho muy concreto: la traduccion de novelas web chinas al vietnamita, un dominio con vocabulario, estructuras narrativas y convenciones estilisticas propias que difieren del lenguaje general. Al estar empaquetado para transformers.js, el objetivo declarado es la ejecucion cliente-side sin servidor, lo que permite desplegar traduccion directamente en el navegador del usuario.

La relevancia de esta ficha es limitada pero ilustrativa: muestra la tendencia de exportar modelos especializados a ONNX/WebGPU para aplicaciones web sin backend, y documenta un caso de fine-tuning sobre la arquitectura Hunyuan dense. No obstante, la informacion publicada por el autor es minima (la model card apenas ocupa tres lineas), no hay benchmarks ni datos de entrenamiento declarados, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan v1 dense (transformer decoder-only) |
| Parametros totales | 1.800 millones (1.8B) |
| Parametros activos | no aplica (modelo dense) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportado a ONNX; el repo pesa 1,4 GB) |
| Idiomas soportados | chino (zh), vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Hunyuan v1 dense, un transformer decoder-only de 1.800 millones de parametros desarrollado originalmente por Tencent. Sobre esta base, el autor ha realizado un fine-tuning para traduccion chino-vietnamita en el dominio de novelas web, y posteriormente ha exportado los pesos a ONNX para su uso con transformers.js y WebGPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura (que es un transformer denso convencional) sino en el pipeline de despliegue: la exportacion a ONNX permite ejecutar el modelo en el navegador mediante WebGPU, eliminando la necesidad de infraestructura de servidor. El tamano del repositorio (1,4 GB) sugiere una cuantizacion de los pesos, aunque el autor no especifica el esquema exacto (int8, fp16 u otro).

## Capacidades

- Traduccion de texto chino a vietnamita, con especializacion en el registro y las convenciones de las novelas web.
- Generacion de texto autoregresiva estandar propia de un transformer decoder-only.
- Ejecucion en navegador mediante WebGPU a traves de `@huggingface/transformers` (transformers.js).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a chino y vietnamita.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Traduccion de novelas web en el navegador: el modelo puede integrarse en un lector web que traduzca capitulos chinos al vietnamita en tiempo real en el dispositivo del usuario, sin enviar el texto a un servidor, gracias a la exportacion ONNX y WebGPU.
- Extension de navegador para lectura: un plugin que detecte texto chino en paginas de novelas y ofrezca traduccion al vietnamita al vuelo, aprovechando la ejecucion cliente-side.
- Aplicacion de escritorio o PWA offline: al no requerir backend, puede empaquetarse en una aplicacion web progresiva que funcione sin conexion una vez descargado el modelo.
- Prototipado rapido de traduccion zh-vi: util para desarrolladores que quieran validar un flujo de traduccion especializado en ficcion sin montar infraestructura GPU.
- Preservacion de privacidad en traduccion: escenarios donde el texto no debe salir del dispositivo del usuario, como documentos o contenido sensible en chino.
- Investigacion sobre fine-tuning de dominio: sirve como ejemplo reproducible de adaptacion de un modelo dense de 1.8B a un par de idiomas y un genero textual concreto, exportado a ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ONNX ocupa 1,4 GB, por lo que se puede inferir un consumo en torno a 1,5-2 GB en funcion del esquema de cuantizacion.
- GPU recomendadas: al ejecutarse via WebGPU, depende del navegador y la GPU del cliente; en servidor seria adecuada cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU integradas y dedicadas modernas con soporte WebGPU.
- Opciones de despliegue: transformers.js con WebGPU en navegador; ONNX Runtime para entornos nativos; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hymt1.5-1.8b-truyen-zh-vi-ONNX | 1.8B | no disponible | zh, vi | no disponible | ONNX |
| Hunyuan v1 dense (base) | 1.8B | no disponible | multilingue | no disponible | safetensors |
| Modelos de traduccion NLLB-200 | hasta 54.5B | 512 tokens | 200 idiomas | CC-BY-NC | safetensors |
| Modelos OPUS-MT (Helsinki-NLP) | variable (decenas de millones) | 512 tokens | pares de idiomas | CC-BY | safetensors |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de yuh2, y los modelos NLLB y OPUS-MT cubren muchos mas idiomas pero no estan especializados en novelas web ni empaquetados para navegador.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de calidad; el riesgo de alucinacion y de traducciones inexactas no esta cuantificado.
- El modelo solo cubre chino y vietnamita; no es util para otros pares de idiomas.
- La especializacion en novelas web puede degradar el rendimiento en textos tecnicos, legales o conversacionales.
- Al ejecutarse en navegador via WebGPU, el rendimiento depende del hardware del cliente y del soporte del navegador; la latencia puede ser alta en dispositivos modestos.
- No se documenta la longitud de contexto, lo que limita el diseno de pipelines con capitulos largos.
- El modelo no registra descargas ni likes, y el autor no ofrece documentacion adicional; la madurez y el mantenimiento del proyecto son inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/yuh2/hymt1.5-1.8b-truyen-zh-vi-ONNX
- Libreria transformers.js: https://github.com/huggingface/transformers.js
- Documentacion de WebGPU en transformers.js: no disponible en la informacion proporcionada
- Repositorio del modelo base Hunyuan: no disponible en la informacion proporcionada
