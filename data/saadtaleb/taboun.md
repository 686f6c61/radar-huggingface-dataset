# saadtaleb/taboun

## Resumen

taboun es un repositorio de pesos en Hugging Face publicado por el usuario saadtaleb que aloja los pesos entrenados de las "lineas neuronales" de taboun, una serie abierta de bots de ajedrez evaluados entre si en una arena reproducible. No se trata de un modelo de lenguaje generativo, sino de una red neuronal especializada en ajedrez, con pesos organizados en directorios por version de bot (por ejemplo, `taboun1_1/`) que coinciden con los identificadores registrados en el repositorio principal del proyecto en GitHub.

El proyecto se distribuye de forma separada: el codigo vive en github.com/saadtlb/taboun y los datos de entrenamiento en el dataset saadtaleb/taboun-data. La relevancia actual del repositorio es limitada desde el punto de vista de adopcion: la ficha de Hugging Face registra 0 descargas y 0 likes, no declara licencia ni idiomas, y el tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar realmente subidos o que el repositorio esta practicamente vacio en el momento de la consulta.

No se dispone de informacion sobre arquitectura concreta, numero de parametros, longitud de contexto ni regimen de entrenamiento. Toda la documentacion disponible remite al README del repositorio de GitHub para descargar los pesos de la version 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para ajedrez, segun las etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio incluye la etiqueta `onnx`, pero la model card no detalla el formato de cada directorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red: solo indica que se trata de "neural lineages" de taboun, una serie de bots de ajedrez evaluados en una arena reproducible. Los pesos se almacenan en directorios por version de bot, lo que sugiere una evolucion iterativa de linajes de entrenamiento, pero no se especifica si son redes convolucionales, transformers sobre tableros, redes de politica-valor u otra topologia.

Tampoco hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de refuerzo o la existencia de innovaciones tecnicas como busqueda integrada, decodificacion especulativa o atencion lineal. El dataset asociado, saadtaleb/taboun-data, se enlaza desde la model card sin mas detalles.

## Capacidades

- Juego de ajedrez: el proposito declarado es servir como bot de ajedrez dentro de una arena de evaluacion reproducible.
- Evaluacion comparativa: los pesos estan asociados a identificadores de bot que permiten enfrentarlos entre si en el repositorio principal.
- Exportacion a ONNX: la etiqueta `onnx` del repositorio sugiere que al menos parte del proyecto contempla el formato ONNX para despliegue, aunque no se detalla.
- Generacion de texto: no disponible; no es un modelo de lenguaje.
- Razonamiento general, codigo y matematicas: no disponibles.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking), vision o audio: no disponibles.

## Casos de uso

- Motor de ajedrez para analisis de partidas: los pesos podrian cargarse en un motor que evalue posiciones y sugiera jugadas, aunque no se documenta la interfaz de inferencia ni el protocolo (UCI o similar).
- Arena de evaluacion de bots: el caso de uso principal declarado es comparar linajes neuronales de taboun entre si en un entorno reproducible, lo que permite medir mejoras entre versiones.
- Investigacion en aprendizaje de ajedrez: el par de repositorios (pesos y dataset) permite reproducir experimentos de entrenamiento de redes para ajedrez.
- Integracion en aplicaciones de entrenamiento ajedrecistico: si los pesos son utilizables, podrian alimentar un componente de sugerencia de jugadas en una app de practica.
- Benchmarking de motores: la arena reproducible facilita comparar variantes neuronales frente a otros bots registrados en el proyecto.
- Exportacion a ONNX para despliegue en entornos con runtime ONNX: la etiqueta del repositorio apunta a esa posibilidad, si bien no hay documentacion de rendimiento ni de latencia.
- Estudio de linajes de entrenamiento: la separacion por directorios de version permite analizar la evolucion de pesos entre iteraciones del bot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se indica el numero de parametros ni el formato de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye la etiqueta `onnx`, lo que apunta a runtime ONNX como opcion plausible; no se documentan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un bot de ajedrez.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taboun | Bot de ajedrez neuronal | no disponible | no aplica | no disponible | Repositorio en HF con 0 descargas; codigo en GitHub |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para identificar alternativas comparables de forma rigurosa.

## Limitaciones y advertencias

- La model card no declara licencia, por lo que no puede asumirse uso comercial ni redistribucion sin consultar el repositorio de GitHub.
- El repositorio figura con 0.0 GB de tamano y 0 descargas, lo que sugiere que los pesos podrian no estar disponibles o que el proyecto es muy incipiente.
- No hay informacion sobre arquitectura, parametros ni formato de pesos, lo que impide estimar requisitos de hardware o rendimiento.
- No existen benchmarks publicados en la informacion disponible.
- El proyecto depende de documentacion externa en GitHub; si ese README cambia o desaparece, los pesos quedan sin instrucciones de uso.
- Al ser una red especializada en ajedrez, no debe emplearse como modelo de lenguaje ni asumirse capacidades generativas generales.
- No hay datos sobre sesgos, alucinacion o limitaciones idiomaticas aplicables a un bot de ajedrez, pero tampoco sobre la calidad de sus jugadas.

## Enlaces

- Hugging Face: https://huggingface.co/saadtaleb/taboun
- Repositorio de codigo: https://github.com/saadtlb/taboun
- Dataset asociado: https://huggingface.co/datasets/saadtaleb/taboun-data
- Seccion de pesos de la version 1.1: https://github.com/saadtlb/taboun#weights-of-11
