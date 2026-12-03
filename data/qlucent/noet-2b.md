# qlucent/Noet-2B

## Resumen

Noet-2B es un modelo de lenguaje de aproximadamente 1.940 millones de parametros (1.942.653.248 segun los pesos en safetensors) publicado por qlucent bajo licencia Apache 2.0. Se distribuye como un unico archivo GGUF cuantizado en Q4_0 de 1,1 GB, pensado para ejecutarse en la CPU de telefonos Android mediante llama.cpp. No es un modelo de proposito general, sino el motor de inferencia de Noet, un asistente privado que funciona integramente en el dispositivo.

La propuesta de valor es la privacidad por diseno: al ejecutarse localmente, ninguna consulta sale del telefono. El modelo esta ajustado y cuantizado para terminales con 8 GB de RAM, lo que lo situa en la franja de modelos pequenos orientados a dispositivos moviles. Su ventana de contexto, su composicion de entrenamiento y sus datos de rendimiento no estan documentados en la model card, que es deliberadamente minima.

La model card advierte de que el archivo lo descarga la aplicacion Noet y que no esta pensado para usarse de forma aislada. Ademas, indica que el modelo deriva de un modelo de pesos abiertos (sin especificar cual) y remite a un archivo `NOTICE` para la atribucion y los cambios realizados. Esta ficha recoge unicamente la informacion disponible publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el uso de llama.cpp y pesos safetensors; no confirmado) |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_0 (unico archivo publicado) |
| Idiomas soportados | ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_0); el repo incluye pesos safetensors de origen |

## Arquitectura y entrenamiento

No hay informacion publica sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card solo indica que el modelo se basa en un modelo de pesos abiertos no identificado en el texto y que se han aplicado cambios que se detallan en el archivo `NOTICE`. El tag `imatrix` sugiere que la cuantizacion Q4_0 se genero con una matriz de importancia, una tecnica habitual en llama.cpp para preservar calidad en cuantizaciones bajas.

El objetivo declarado es el despliegue on-device: la cuantizacion esta calibrada para telefonos Android con 8 GB de RAM y la inferencia se realiza en CPU con llama.cpp, sin aceleracion GPU especifica. No se documentan innovaciones arquitectonicas propias.

## Capacidades

- Generacion de texto conversacional en ingles y hindi.
- Orientacion a asistente personal: el tag `conversational` y el proposito del producto apuntan a dialogos de asistencia.
- Ejecucion local en CPU de telefono mediante llama.cpp, sin conexion a red.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere una API compatible con el formato de Hugging Face Inference Endpoints.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistente personal en el telefono: el modelo gestiona conversaciones de asistencia dentro de la app Noet, con la ventaja de que los datos no abandonan el dispositivo.
- Consultas con requisitos de privacidad: usuarios que no quieren enviar texto a servidores de terceros pueden usar el modelo para redaccion, resumen o preguntas cotidianas.
- Uso sin conectividad: al ejecutarse en local, funciona en entornos sin red o con conectividad limitada.
- Prototipado de asistentes on-device: desarrolladores que quieran evaluar un modelo de ~2 B cuantizado en Q4_0 para integrarlo en apps Android con llama.cpp.
- Despliegue en hardware de bajos recursos: el tamano de 1,1 GB permite incluirlo en dispositivos con 8 GB de RAM, algo inviable para modelos de mayor tamano.
- Mercado en hindi e ingles: util para aplicaciones dirigidas a usuarios de la India que necesiten asistencia en ambos idiomas.
- Base para experimentacion con cuantizacion: el archivo Q4_0 con imatrix sirve como referencia para comparar calidad frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_0 ocupa 1,1 GB en disco; en ejecucion en CPU conviene reservar entre 1,5 y 2,5 GB de RAM para el modelo y el contexto (estimacion, no confirmada por el autor).
- Objetivo declarado: telefonos Android con 8 GB de RAM.
- GPU: no se documenta soporte GPU; el despliegue previsto es CPU con llama.cpp.
- Cabe en GPU de consumo: si, en principio cualquier GPU con mas de 2 GB de VRAM podria cargar el GGUF, aunque no es el escenario previsto.
- Opciones de despliegue: llama.cpp (uso previsto), y en principio cualquier runtime compatible con GGUF; Ollama o vLLM no estan confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Noet-2B | ~1,94 B | no disponible | en, hi | Apache 2.0 | GGUF Q4_0 |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens (segun su model card) | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma 2 2B | 2,6 B | 8.192 tokens (segun su model card) | multilingue | Gemma Terms of Use | safetensors, GGUF |
| Llama 3.2 1B | 1,2 B | 128.000 tokens (segun su model card) | multilingue | Llama 3.2 Community License | safetensors, GGUF |

Los datos de los modelos alternativos provienen de sus respectivas model cards publicas; la comparacion de rendimiento no es posible porque Noet-2B no publica benchmarks. No se dispone de informacion para confirmar cual es el modelo base de Noet-2B.

## Limitaciones y advertencias

- La model card indica explicitamente que el archivo no esta pensado para usarse de forma aislada; esta disenado para la app Noet.
- No se documentan sesgos conocidos, pero al ser un modelo afinado para un producto concreto puede heredar sesgos del modelo base y del dataset de ajuste, ambos no identificados.
- Riesgo de alucinacion: no cuantificado; en modelos de ~2 B y cuantizacion Q4_0 el riesgo suele ser elevado en tareas factuales.
- Cobertura linguistica limitada a ingles y hindi; el rendimiento en castellano no esta documentado y probablemente sea bajo.
- No se especifica la longitud de contexto, lo que dificulta planificar casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por las obligaciones de atribucion derivadas del modelo base.
- Al derivar de un modelo de pesos abiertos no identificado, las restricciones de uso del modelo original podrian aplicar en la practica; verificar el `NOTICE` antes de un despliegue en produccion.
- El tag `endpoints_compatible` no garantiza compatibilidad con todos los proveedores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/qlucent/Noet-2B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
