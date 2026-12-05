# yGifoom/Llama-3.2-3B-Wilo-500-GGUF-LoRA

## Resumen

Llama-3.2-3B-Wilo-500-GGUF-LoRA es un adaptador LoRA publicado por el usuario yGifoom sobre el modelo base unsloth/Llama-3.2-3B-Instruct-GGUF. No se trata de un modelo completo, sino de un ajuste fino ligero (adapter) pensado para un producto concreto denominado Wilo, descrito por el autor como un companero de rendicion de cuentas de navegacion que se ejecuta en el propio dispositivo (on-device browsing accountability companion).

El adaptador se ha entrenado sobre 500 ejemplos sinteticos de extension de tiempo (time-extension examples), es decir, casos en los que el modelo debe gestionar peticiones del usuario relacionadas con ampliar el tiempo de uso o de navegacion. La evaluacion, segun la model card, se realiza con escenarios de cuaderno de trabajo (workbook scenarios) de un solo turno y valorados por humanos.

El interes de esta ficha es limitado pero ilustrativo: muestra el patron de publicacion de adaptadores LoRA en formato GGUF para modelos de 3B parametros orientados a ejecucion local. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos del adaptador no estan efectivamente alojados o son de tamano despreciable. El dato de parametros totales reportado (2.293.760) no es coherente con un modelo Llama-3.2-3B y debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 2.293.760 (dato reportado en safetensors; no coherente con el modelo base de 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF; el base referenciado es Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (archivo `wilo-500-lora.gguf`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama 3.2 3B Instruct, un transformer decoder-only de la familia Llama 3.2 de Meta. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), una tecnica de bajo rango que congela los pesos del modelo base e introduce matrices de rango reducido entrenables. El resultado se distribuye como archivo GGUF independiente (`wilo-500-lora.gguf`) que debe cargarse junto al modelo base exacto, en la revision `e7d0997e49c9cb00d88b4c1a6a16aa894b0bbc31` del repositorio unsloth/Llama-3.2-3B-Instruct-GGUF, con el archivo `Llama-3.2-3B-Instruct-Q4_K_M.gguf` y una escala LoRA de 1.

El entrenamiento se realizo sobre 500 ejemplos sinteticos de extension de tiempo, segun la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La evaluacion descrita se limita a escenarios de cuaderno de trabajo de un solo turno, valorados por humanos, lo que indica un alcance muy acotado y no un benchmark estandar. El autor proporciona el SHA-256 del adaptador (`8db5ae49f00f4af0b2c53f7c825d16d889c6a2375cc446229e7dc77aeea9946e`) para verificacion de integridad.

## Capacidades

- Generacion de texto y conversacion de un solo turno, heredadas del modelo base Llama 3.2 3B Instruct.
- Gestion de peticiones de extension de tiempo en el contexto del producto Wilo (rendicion de cuentas de navegacion).
- Ejecucion on-device mediante runtime GGUF con soporte de LoRA.
- Razonamiento basico y comprension de instrucciones, limitados por el tamano de 3B parametros del base.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la evaluacion es de un solo turno.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Companero de rendicion de cuentas de navegacion: el adaptador gestiona peticiones del usuario para ampliar el tiempo de uso de la aplicacion, respondiendo con el tono y las politicas entrenadas en los 500 ejemplos sinteticos.
- Prototipado de asistentes on-device: sirve como ejemplo de como empaquetar un LoRA en GGUF para desplegar un comportamiento especializado sobre un modelo de 3B en hardware de consumo.
- Experimentacion con ajuste fino de bajo coste: util para investigadores que quieran replicar el flujo de entrenamiento LoRA sobre Llama 3.2 3B Instruct con datasets sinteticos pequenos.
- Evaluacion de tecnicas de LoRA sobre GGUF: permite probar la carga de adaptadores en runtimes compatibles (por ejemplo, llama.cpp con soporte LoRA) y medir el impacto en latencia y calidad.
- Base para extensiones de dominio: el adaptador puede servir como punto de partida para ajustes adicionales en tareas de gestion de tiempo o productividad personal.
- Demostracion de verificacion de integridad: el SHA-256 publicado permite practicar flujos de validacion de artefactos en pipelines de despliegue de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una evaluacion con escenarios de cuaderno de trabajo de un solo turno valorados por humanos, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.2 3B en Q4_K_M ocupa aproximadamente 2 GB; el adaptador LoRA anade una sobrecarga minima (el tamano del repo figura como 0.0 GB, por lo que no se puede estimar con precision).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en Q4_K_M; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp con soporte de LoRA (el autor indica explicitamente usar un runtime GGUF con soporte LoRA), y potencialmente otros runtimes compatibles con GGUF y adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Wilo-500-GGUF-LoRA | 2.293.760 reportados (adapter sobre 3B) | no disponible | llama3.2 | GGUF (LoRA) | Adaptador especializado en un producto concreto; 0 descargas |
| Llama-3.2-3B-Instruct (base) | 3B | 128k (segun Meta) | llama3.2 | safetensors, GGUF | Modelo generalista de referencia |
| Adaptadores LoRA comunitarios sobre Llama 3.2 3B | variable | depende del base | llama3.2 | safetensors, GGUF | Multitud de adaptadores de dominio; calidad variable |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre solo 500 ejemplos sinteticos, lo que limita su generalizacion y aumenta el riesgo de sobreajuste al dominio de Wilo.
- La evaluacion se limita a escenarios de un solo turno valorados por humanos; no hay evidencia de robustez en conversaciones multi-turno.
- El dato de parametros totales (2.293.760) no es coherente con un modelo de 3B y debe tratarse con escepticismo; posiblemente refleje solo los pesos del adaptador o un error de metadatos.
- El repositorio figura con 0.0 GB de tamano y 0 descargas, por lo que la disponibilidad efectiva de los pesos no esta garantizada.
- Requiere cargarse junto a la revision exacta del base (`e7d0997e49c9cb00d88b4c1a6a16aa894b0bbc31`) y el archivo `Llama-3.2-3B-Instruct-Q4_K_M.gguf`; usar otra revision puede degradar el comportamiento.
- Licencia llama3.2: sujeta a los terminos de la licencia de Llama 3.2 de Meta, que incluyen restricciones de uso comercial y de redistribucion; revisar antes de produccion.
- Riesgo de alucinacion inherente al modelo base de 3B, especialmente en tareas de razonamiento complejo.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base.
- Idiomas soportados: no disponibles; el base soporta varios idiomas, pero el adaptador no documenta su cobertura linguistica.
- No hay evidencia de soporte de tool calling, agentes o modo thinking en este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/yGifoom/Llama-3.2-3B-Wilo-500-GGUF-LoRA
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-GGUF
- Revision del base: e7d0997e49c9cb00d88b4c1a6a16aa894b0bbc31
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
