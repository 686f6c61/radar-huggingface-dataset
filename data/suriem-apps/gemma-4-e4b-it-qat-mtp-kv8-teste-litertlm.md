# suriem-apps/gemma-4-E4B-it-qat-mtp-kv8-TESTE-litertlm

## Resumen

`suriem-apps/gemma-4-E4B-it-qat-mtp-kv8-TESTE-litertlm` es una conversion experimental del modelo Gemma 4 E4B instruction-tuned de Google DeepMind al formato `.litertlm` de LiteRT-LM, realizada por Suriem Apps. El artefacto empaqueta los pesos cuantizados en int4 en bloques de 32 (`dynamic_wi4b32_afp32`), una cache KV en int8 y un borrador de decodificacion especulativa mediante MTP (Multi-Token Prediction) copiado del archivo oficial `litert-community/gemma-4-E4B-it-litert-lm`.

El objetivo de esta conversion es obtener un paquete ejecutable en dispositivos con LiteRT-LM que reduzca el uso de memoria de la cache KV (224 MB en un contexto de 8192 tokens) y acelere la generacion mediante MTP. Segun la propia model card, en una prueba corta sobre CPU de servidor el MTP supone aproximadamente 1,45x mas velocidad de generacion. El autor lo etiqueta explicitamente como TESTE: es un archivo experimental, no una version final, no probado todavia en la GPU de un movil y con riesgo de no abrir en ella.

El modelo base es `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un Gemma 4 de la familia E4B con entrenamiento con cuantizacion (QAT). La ficha tiene interes como referencia tecnica para quien evalue despliegue on-device con LiteRT-LM, pero con la cautela de que procede de una conversion independiente, sin testado en objetivo final y con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada; derivado de Gemma 4 E4B (modelo base instruction-tuned) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (referencia de tamano de cache KV en la card); contexto maximo oficial no disponible |
| Tipos de cuantizacion | Pesos int4 en bloques de 32 (`dynamic_wi4b32_afp32`); cache KV int8 |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); archivo `gemma-4-E4B-it-qat-int4-mtp-kv8-TESTE.litertlm` de 4,79 GB |

Datos adicionales: el repositorio ocupa 4,8 GB, la libreria declarada es `litert-lm`, el pipeline es `text-generation` y el modelo incluye un rascunador MTP para decodificacion especulativa. No consta informacion de parametros totales ni de dimensiones de capas, cabezas o vocabulario en la ficha fuente.

## Arquitectura y entrenamiento

No se dispone de la descripcion completa de la arquitectura interna del modelo base en la informacion proporcionada. Lo que se conoce por el empaquetado es que el artefacto combina tres componentes: los pesos de texto en int4 por bloques de 32 con activaciones en float32, una cache KV cuantizada a int8 con las escalas del archivo oficial, y un borrador MTP para decodificacion especulativa. El modelo base (`google/gemma-4-E4B-it-qat-q4_0-unquantized`) es una version instruction-tuned entrenada con QAT, de forma que la cuantizacion int4 se ha absorbido durante el entrenamiento y no aplicada solo en posprocesado.

Sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de ajuste como RLHF o DPO, datos y ventanas de entrenamiento) no hay informacion en la model card proporcionada. El componente MTP entregado procede del archivo oficial `litert-community/gemma-4-E4B-it-litert-lm`, segun el autor construido para otra version de los pesos, lo que supone un caveat importante para el rendimiento efectivo de la decodificacion especulativa. La medicion reportada por el autor es limitada: una historia por modo sobre CPU de servidor, con aproximadamente 1,45x mas "letras por segundo" al activar MTP, sin referencia a GPU de movil.

## Capacidades

- Generacion de texto en ingles y portugues, con el modelo base instruction-tuned.
- Razonamiento y comprension de instrucciones, heredados de Gemma 4 E4B instruction-tuned, aunque sin fichas de rendimiento publicadas para esta conversion.
- Despliegue on-device mediante LiteRT-LM en CPU y, segun el autor, potencialmente en GPU de movil (no validado).
- Ejecucion de conversaciones con cache KV en int8, lo que reduce la huella de memoria respecto a una cache en precision nativa.
- Decodificacion especulativa mediante MTP, con ganancia medida de aproximadamente 1,45x en velocidad de emision sobre CPU de servidor.
- No se confirman en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito. La model card no las menciona.

## Casos de uso

- Inferencia local en dispositivos con LiteRT-LM: el paquete `.litertlm` esta pensado para ejecutarse mediante LiteRT-LM, con cache KV int8 (224 MB a 8192 tokens) que encaja mejor en memoria limitada que una cache en precision nativa. Su uso principal es validar el pipeline de generacion en CPU de escritorio o servidor.
- Pruebas de aceleracion por MTP: comparar latencia y throughput con y sin el borrador MTP para evaluar si la decodificacion especulativa compensa en el hardware objetivo. Los propios resultados del autor son una primera referencia de aproximadamente 1,45x en CPU.
- Prototipado multilingue ingles-portugues: el modelo declara soporte para esos dos idiomas y puede usarse en tareas de generacion de texto y ajuste de instrucciones en esos idiomas durante fases tempranas de desarrollo.
- Base para evaluar cuantizacion QAT int4: el artefacto sirve para estudiar el impacto de `dynamic_wi4b32_afp32` combinado con cache KV int8 frente al archivo oficial no cuantizado (`gemma-4-E4B-it-qat-q4_0-unquantized`), sin necesidad de reimplementar el pipeline de conversion.
- Investigacion de conversion de formato: el repositorio documenta los parametros de cuantizacion y la procedencia del componente MTP, por lo que es util como ejemplo reproducible de conversion a `.litertlm` para el ecosistema LiteRT.
- Integracion en pipelines de pruebas automatizadas de LiteRT-LM: dado que el archivo se ha validado en una prueba corta en CPU de servidor, encaja en entornos de CI locales que verifiquen carga de modelo, cache KV y generacion basica antes de pasar a hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida reportada por el autor es una prueba cualitativa en CPU de servidor con una historia por modo, en la que el MTP aporta aproximadamente 1,45x mas velocidad de generacion. No hay cifras de MMLU, HumanEval, GSM8K, throughput en tokens por segundo ni latencia en hardware movil.

## Requisitos de hardware

- VRAM/RAM de inferencia: el archivo `.litertlm` ocupa 4,79 GB y la cache KV en int8 requiere 224 MB para un contexto de 8192 tokens. La memoria total en ejecucion dependeria del runtime LiteRT-LM, que gestiona pesos y cache segun el entorno.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor no documenta GPU objetivo.
- Dispositivos consumer: no se confirma compatibilidad con GPU de movil ni con tarjetas de escritorio; la card indica explicitamente que no se ha probado en GPU de movil y que podria no abrir en ella. Si funciono en una prueba corta en CPU de servidor.
- Opciones de despliegue: LiteRT-LM es el runtime declarado. No hay evidencia en la informacion disponible de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles numericamente. El unico dato es la ganancia relativa de aproximadamente 1,45x con MTP frente a sin MTP en CPU de servidor, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `suriem-apps/gemma-4-E4B-it-qat-mtp-kv8-TESTE-litertlm` | `.litertlm` | int4 bloques de 32 + KV int8 | 8192 (referencia de cache) | Apache 2.0 | Experimental, 0 descargas |
| `litert-community/gemma-4-E4B-it-litert-lm` | `.litertlm` | No disponible en la informacion | No disponible | No disponible en la informacion | Archivo oficial de la comunidad LiteRT, origen del MTP |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | No disponible en la informacion | No cuantizado (version base del QAT) | No disponible | No disponible en la informacion | Modelo base oficial de Google |

No hay en la informacion disponible datos comparativos de rendimiento (benchmarks ni throughput) entre estas tres variantes. La diferencia verificable es de empaquetado: el archivo experimental anade cache KV en int8 y MTP sobre el modelo base, y solo expone idiomas pt y en.

## Limitaciones y advertencias

- Archivo experimental: el autor lo marca como TESTE y afirma que no es una version final.
- Sin validacion en movil: solo se ha probado en una prueba corta sobre CPU de servidor; podria no abrir en la GPU de un movil.
- MTP desalineado: el rascunador se copio de un archivo oficial construido para otra version de los pesos, por lo que la decodificacion especulativa puede no comportarse de forma optima.
- Medicion muy limitada: una sola historia por modo en CPU, sin medir en hardware objetivo; no debe extrapolarse.
- Sin benchmarks publicados: no hay MMLU, HumanEval, GSM8K ni datos de contexto maximo oficial en la informacion proporcionada.
- Idiomas restringidos a portugues e ingles en los metadatos; no hay evidencia de soporte multilingue adicional.
- Riesgo de alucinacion: inherente a modelos generativos; no hay evaluaciones de fidelidad aportadas para esta conversion.
- Licencia: Apache 2.0 en esta conversion, aunque la model card se refiere a Gemma 4 de Google DeepMind; conviene verificar los terminos aplicables al modelo base antes de uso comercial.
- Sin adopcion verificada: 0 descargas y 0 likes en el momento de la consulta; no hay garantias de mantenimiento ni de reproducibilidad.
- No es un producto oficial de Google: conversion independiente de Suriem Apps.

## Enlaces

- Repositorio: https://huggingface.co/suriem-apps/gemma-4-E4B-it-qat-mtp-kv8-TESTE-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Archivo oficial de LiteRT-LM de la comunidad, origen del MTP: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
