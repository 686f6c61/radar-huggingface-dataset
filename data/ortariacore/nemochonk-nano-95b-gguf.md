# OrtariaCore/NemoChonk-Nano-95B-GGUF

## Resumen

NemoChonk Nano 95B-A7B es un modelo de lenguaje de arquitectura de mezcla de expertos (MoE) identificado por su autor, OrtariaCore, como derivado del modelo original de Mistral. El nombre indica 95.000 millones de parametros totales con 7.000 millones activos por token (sufijo A7B), aunque los metadatos del Hub solo reflejan 1.669.615.616 de parametros en los pesos de este repositorio, un tamano coherente con un paquete cuantizado de 1,8 GB. La ficha que nos ocupa distribuye configuraciones GGUF empaquetadas para el motor propio OrtariaCore.

El repositorio incluye tres ficheros: dos cuantizaciones de 2 bits orientadas a equipos con 16 GB o mas de RAM (`nano-iq2s-m5r2.gguf`) y a equipos de 8 o 12 GB (`nano-iq2xxs-m5r2.gguf`), y una variante con capacidad de vision en cuantizacion Q8_0 (`mistral5-nano-vision-q8_0.gguf`). Los expertos de 2 bits proceden del repositorio de ISTA-DASLab y el resto del modelo base de OrtariaCore.

Su relevancia es limitada en terminos de adopcion —0 descargas y 0 likes en el momento de la consulta— pero resulta interesante como ejemplo de empaquetado especifico para un motor de inferencia concreto con requisitos de memoria escalonados y soporte experimental de vision en modelos MoE comprimidos agresivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de Mistral |
| Parametros totales | 95B declarados; 1.669.615.616 en los pesos del Hub |
| Parametros activos | 7B (sufijo A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 2 bits (IQ2_S, IQ2_XXS), Q8_0 para la variante de vision |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (campo `license: other`) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,8 GB |
| Ficheros incluidos | `nano-iq2s-m5r2.gguf`, `nano-iq2xxs-m5r2.gguf`, `mistral5-nano-vision-q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura de mezcla de expertos de tipo transformer con 95.000 millones de parametros totales y 7.000 millones activos por token, segun la nomenclatura del autor. Es un derivado del modelo original de Mistral, tal y como se indica en los creditos de la model card, y el modelo base de esta ficha es la variante `OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF`, que a su vez parece referenciado como origen de los pesos no correspondientes a expertos de 2 bits.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otro) ni innovaciones tecnicas concretas. El unico detalle tecnico relevante es el empaquetado: los ficheros GGUF usan esquemas de cuantizacion de 2 bits (IQ2_S e IQ2_XXS) para los expertos, obtenidos de ISTA-DASLab, combinados con pesos del modelo base propietario. La variante `mistral5-nano-vision-q8_0` incorpora capacidad de vision a 8 bits.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 95B con 7B activos por token, segun la especificacion del autor.
- Capacidad de vision en el fichero `mistral5-nano-vision-q8_0.gguf`, orientado explicitamente a entrada de imagenes.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo de pensamiento (etiquetas think): no disponible.
- Ejecucion en memoria escalonada: 16 GB para IQ2_S y 8-12 GB para IQ2_XXS.

## Casos de uso

- Despliegue en portatiles y estaciones de trabajo de gama media: la variante `nano-iq2xxs-m5r2.gguf` requiere solo 8 o 12 GB de RAM, lo que permite ejecutar un MoE de 95B en equipos sin GPU dedicada con el motor OrtariaCore.
- Procesamiento de imagenes en entornos con recursos contenidos: el fichero `mistral5-nano-vision-q8_0.gguf` habilita tareas de vision-lenguaje (descripcion de imagenes, extraccion de texto, pregunta-respuesta visual) en cuantizacion de 8 bits.
- Servidores con 32 GB de RAM y GPU NVIDIA bajo Linux: la model card indica que los ficheros se ejecutaron en tarjetas NVIDIA bajo Linux con un requisito minimo de 32 GB de RAM, idoneo para despliegues de inferencia en un unico nodo.
- Evaluacion comparativa de cuantizaciones de 2 bits: el repositorio incluye dos variantes IQ2 (S y XXS), utiles para medir el impacto en calidad frente a requisitos de memoria en un modelo MoE grande.
- Investigacion sobre cuantizacion de expertos MoE: al combinar expertos de 2 bits de ISTA-DASLab con pesos Q3K, puede servir como base para estudios de compresion extrema en modelos de 95B.
- Integracion en pipelines propios de OrtariaCore: los ficheros estan empaquetados especificamente para este motor, por lo que encajan en despliegues que ya usen esa infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no aporta metricas de MMLU, HumanEval, GSM8K ni de latencia o throughput; tampoco se indica nada medido en Windows o en GPUs Radeon.

## Requisitos de hardware

- RAM: 32 GB minimo segun la model card para ejecutar los ficheros empaquetados como un conjunto; el fichero IQ2_S requiere 16 GB o mas y el IQ2_XXS entre 8 y 12 GB.
- GPU: NVIDIA bajo Linux segun el autor; no se asegura funcionamiento en Windows ni en Radeon, y no hay mediciones en esas plataformas.
- Cuantizaciones: IQ2_S para 16 GB o mas de RAM, IQ2_XXS para 8-12 GB, Q8_0 para la variante de vision (requiere mas memoria que las de 2 bits).
- Opciones de despliegue: motor OrtariaCore (destino declarado de los ficheros); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, aunque el formato GGUF es compatible teoricamente con otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OrtariaCore/NemoChonk-Nano-95B-GGUF | 95B / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Disponible en HF (0 descargas) |
| OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF | 95B / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Modelo base referenciado |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B / 7B activos | no disponible | no disponible | Repositorio de expertos de 2 bits |

No se dispone de datos de rendimiento de estos modelos dentro de la informacion consultada, por lo que la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- La licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones adicionales para empresas que venden acceso al modelo; revisar `LICENSE.md` antes de cualquier uso comercial.
- Los ficheros estan empaquetados especificamente para el motor OrtariaCore y el autor solo los probo en GPUs NVIDIA bajo Linux; no garantiza funcionamiento en Windows ni en Radeon.
- Los expertos de 2 bits (IQ2_S, IQ2_XXS) implican una compresion muy agresiva, con riesgo de degradacion de calidad y mayor propension a alucinaciones en comparacion con cuantizaciones de mas bits.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano no puede asumirse.
- No hay datos sobre sesgos, proceso de alineacion ni evaluaciones de seguridad.
- El modelo presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Los parametros totales declarados (95B) no coinciden con los del repositorio (1,67B), lo que sugiere un empaquetado parcial o un formato de pesos dividido en ficheros; conviene verificar el tamano real antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrtariaCore/NemoChonk-Nano-95B-GGUF
- Modelo base Q3K/GPTQ: https://huggingface.co/OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF
- Expertos de 2 bits (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
