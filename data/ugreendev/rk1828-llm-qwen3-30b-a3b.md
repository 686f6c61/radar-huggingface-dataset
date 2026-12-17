# UGREENDEV/RK1828-LLM-Qwen3-30B-A3B

## Resumen

UGREENDEV/RK1828-LLM-Qwen3-30B-A3B es un paquete de artefactos de despliegue para el modelo Qwen3-30B-A3B de Alibaba Cloud, convertido y cuantizado para ejecutarse sobre la NPU RK1828 de Rockchip mediante el runtime RKNN v1.2.0. No se trata de un modelo nuevo entrenado por UGREENDEV, sino de una distribucion de pesos derivada del Qwen3-30B-A3B original, orientada a inferencia en hardware embebido y de borde. El repositorio ocupa 21,1 GB y contiene una unica configuracion de despliegue: Qwen3-30B-A3B-w4a16-8-20480-normal-kv-int4-5cards.

La relevancia de este paquete radica en que demuestra el despliegue de un modelo MoE de 30.000 millones de parametros totales (con aproximadamente 3.000 millones activos por token) sobre cinco tarjetas NPU RK1828, con cuantizacion w4a16 en los segmentos de pesos y KVCache en int4, manteniendo una ventana de contexto de 20.480 tokens. Es un ejemplo practico de como llevar un modelo grande a un formato de ejecucion de bajo consumo energetico, fuera de un datacenter convencional.

La licencia declarada es Apache 2.0, heredada del modelo original de Qwen, y el formato de pesos distribuido es GGUF, ademas de los artefactos propios del runtime RKNN. El repo registra 145 descargas y 0 likes en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Qwen3-30B-A3B |
| Parametros totales | 30.000 millones (30B), segun el nombre del modelo original |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token, segun el sufijo A3B |
| Longitud de contexto | 20.480 tokens (20k) por segmento, segun la configuracion de despliegue |
| Tipos de cuantizacion | w4a16 en los 5 segmentos de pesos; KVCache int4 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y artefactos RKNN (runtime v1.2.0) |

Datos adicionales de la configuracion de despliegue:

| Campo | Valor |
|---|---|
| Chips soportados | RK1828 |
| Version de runtime RKNN | v1.2.0 |
| Nucleos NPU por segmento | 8 (5 segmentos, 40 nucleos en total) |
| Tarjetas requeridas | 5 |
| Segmentos del modelo | llm_seg0 a llm_seg4 |
| Tamano del repositorio | 21,1 GB |

## Arquitectura y entrenamiento

El modelo base, Qwen3-30B-A3B, es un transformer de arquitectura Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El paquete de UGREENDEV no modifica la arquitectura: se limita a segmentar el modelo en cinco bloques (llm_seg0 a llm_seg4), cuantizar los pesos a w4a16 (pesos de 4 bits con activaciones de 16 bits) y la KVCache a int4, y empaquetar los artefactos para el runtime RKNN v1.2.0 sobre NPU RK1828.

La informacion proporcionada no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones tecnicas del modelo base mas alla de su naturaleza MoE y el soporte de etiquetas think propio de la familia Qwen3. El proceso de conversion y cuantizacion es el aporte principal del repositorio, junto con la verificacion de integridad mediante ficheros SHA256SUMS.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational del repositorio.
- Razonamiento y modo de pensamiento (etiquetas think), heredados de la familia Qwen3.
- Generacion de codigo y matematicas, capacidades tipicas del modelo base Qwen3-30B-A3B.
- Soporte de tool calling y function calling, heredado del modelo original.
- Razonamiento multi-paso y uso en agentes, en funcion del contexto de 20k tokens.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Ejecucion en hardware de borde mediante NPU RK1828 con runtime RKNN v1.2.0.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del repositorio).

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo puede gestionar conversaciones multi-turno con una ventana de 20.480 tokens sobre cinco tarjetas RK1828, lo que permite desplegar un asistente de 30B en hardware embebido sin depender de la nube.
- Automatizacion de atencion al cliente en kioscos o terminales: el contexto de 20k tokens permite mantener el historial de una conversacion completa y el formato GGUF/RKNN facilita la integracion en dispositivos con NPU Rockchip.
- Generacion de codigo en entornos locales de desarrollo: el soporte de tool calling heredado de Qwen3 permite integrar el modelo en flujos de autocompletado o revision de codigo que se ejecutan en estaciones de trabajo con aceleradores RK1828.
- Procesamiento de documentos largos en el borde: los 20.480 tokens de contexto admiten resumenes, extraccion de informacion y preguntas y respuestas sobre documentos extensos sin salir del dispositivo.
- Razonamiento multi-paso en agentes embebidos: el modo de pensamiento y las capacidades de agente permiten encadenar llamadas a herramientas en tareas de automatizacion industrial o domotica.
- Evaluacion y prototipado de despliegues MoE en NPU: el paquete sirve como referencia para medir rendimiento, latencia y consumo de un MoE de 30B con cuantizacion w4a16 e int4 en cinco tarjetas RK1828.
- Verificacion de integridad en pipelines de produccion: los ficheros SHA256SUMS permiten automatizar comprobaciones antes de desplegar el modelo en flotas de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 21,1 GB, correspondiente a los pesos cuantizados w4a16 y la KVCache int4 para una ventana de 20.480 tokens.
- Hardware objetivo: cinco tarjetas NPU RK1828 de Rockchip, con 8 nucleos NPU por segmento (40 nucleos en total) y runtime RKNN v1.2.0.
- GPU consumer: no aplica; el paquete esta orientado a NPU RK1828, no a GPU convencionales.
- Opciones de despliegue: runtime RKNN v1.2.0 sobre RK1828; el formato GGUF del repositorio tambien puede utilizarse con herramientas compatibles con GGUF, aunque la configuracion validada es la de RKNN.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga: el repositorio completo o la configuracion seleccionada pueden descargarse con hf download o snapshot_download, usando la revision v1.2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-Qwen3-30B-A3B | 30B totales, ~3B activos (MoE) | 20.480 tokens | Apache 2.0 | Hugging Face, 145 descargas |
| Qwen/Qwen3-30B-A3B (modelo original) | 30B totales, ~3B activos (MoE) | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros despliegues RKNN de Qwen3 | No disponible | No disponible | Apache 2.0 | No disponible |

La comparativa se limita al modelo original de Qwen, ya que la informacion proporcionada no incluye otros paquetes de despliegue RKNN comparables. El paquete de UGREENDEV se diferencia del original por la cuantizacion w4a16, la KVCache int4, la segmentacion en cinco bloques y el soporte de NPU RK1828.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3-30B-A3B.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; no se han publicado evaluaciones especificas para esta version cuantizada.
- Limitaciones de contexto: la ventana validada es de 20.480 tokens por segmento; no se garantiza un comportamiento correcto por encima de ese limite.
- Limitaciones de idioma: no se detallan los idiomas soportados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse la licencia y las atribuciones del modelo original; el software Rockchip Runtime y SDK se distribuye bajo sus propios terminos.
- Caveat de produccion: la cuantizacion w4a16 e int4 puede degradar la precision respecto al modelo original; se recomienda validar la calidad en el caso de uso concreto antes de desplegar.
- Compatibilidad: solo se soporta el chip RK1828 con runtime RKNN v1.2.0; deben usarse los ficheros de la misma configuracion y verificar SHA256SUMS antes del despliegue.
- El repositorio no incluye informacion sobre el pipeline de inferencia ni sobre el rendimiento medido.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3-30B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Configuracion de despliegue: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3-30B-A3B/tree/main/Qwen3-30B-A3B-w4a16-8-20480-normal-kv-int4-5cards
- Revision v1.2.0: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3-30B-A3B/tree/v1.2.0
