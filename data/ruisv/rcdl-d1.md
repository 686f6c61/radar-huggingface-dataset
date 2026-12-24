# ruisv/rcdl-d1

## Resumen

`ruisv/rcdl-d1` es una conversion cuantizada del modelo LiquidAI/d1-2B (revision `8d1a2371`, derivado de LFM3-VL-2B) preparada por el autor `ruisv` para ejecutarse sobre la NPU de los SoC Rockchip RK3588, RK3588S y RK3576. El modelo no genera texto libre: responde en un unico forward pass a preguntas con nombre sobre un "estado" (texto, cualquier valor JSON o una imagen), devolviendo probabilidades de si/no, eleccion entre opciones, nivel, extraccion de texto, numero o fecha, estimaciones o cajas delimitadoras de objetos.

La relevancia inmediata es de despliegue: es uno de los pocos artefactos publicados que permite ejecutar un 2B multimodal de decision completamente en la NPU integrada de una placa SBC de bajo coste, con int8 para el modelo de lenguaje y float16 para el codificador visual. El motor RCDL accede directamente al driver del kernel `rknpu`, de modo que no requiere `librknnrt`, `rkllm` ni `rknn-toolkit2`.

El repositorio ocupa 2,1 GB en total; los pesos del modelo de lenguaje en safetensors (int8 con escala por canal de salida) pesan 1652,9 MB y el codificador visual en nueve piezas `.rnpu` suma 380,0 MB. La licencia es LFM Open License v1.0, no Apache-2.0, con restricciones relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decision multimodal derivado de LFM3-VL-2B (decodificador transformer con capas globales y locales de atencion, mas codificador visual ViT con parches de 16x16); inferencia en un solo pase sin generacion de texto |
| Parametros totales | Nombre comercial "2B" (LiquidAI/d1-2B); numero exacto de parametros no disponible en la informacion |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 8192 tokens (ejemplo de carga `max_context=8192`); las pruebas de rendimiento llegan a estados de 3850 tokens |
| Tipos de cuantizacion | int8 con escala por canal de salida tras rotaciones de Hadamard en las capas lineales del LM; normas y convoluciones en float32; codificador visual en float16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | LFM Open License v1.0 (campo `license: other`); uso comercial permitido solo a entidades con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | `weights.safetensors` (esquema del motor RCDL) + nueve ficheros `.rnpu` (float16) + `vision_640.npz` |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/d1-2B, descrito en la model card como LFM3-VL-2B entrenado adicionalmente para tareas de decision. La tarea no es generativa: el prompt presenta un estado y un conjunto de preguntas con nombre, y el modelo emite en un unico forward pass distribuciones de probabilidad sobre las respuestas (si/no, seleccion entre opciones, nivel, texto, numero, fecha, estimacion o cajas delimitadoras). La model card indica que las preguntas se construyen con la misma mascara que usa el runner oficial de Liquid AI: el estado ve todas las preguntas y cada pregunta ve el estado y a si misma, lo que evita que las preguntas se contaminen entre si dentro del mismo pase.

La conversion afecta a la precision y al reparto de computo, no al entrenamiento: las lineales del modelo de lenguaje pasan a int8 con cuantizacion de activaciones por token y rotaciones de Hadamard; convoluciones, normas y atencion (en float32 sobre CPU, con la mascara de d1 en las capas globales) se quedan en precision completa. El codificador visual se compila en float16 en nueve modulos `.rnpu` que cubren hasta 640 parches de 16x16 pixeles (imagenes de hasta 147.456 pixeles, ya que d1 redondea los lados y puede superar los 576 parches), con las convoluciones 3x3 intermedias ejecutadas en CPU. El tokenizador, la plantilla de chat y la calibracion (temperatura y tablas de probabilidad) se heredan sin cambios del checkpoint. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Decision sobre estados: responder preguntas nombradas de tipo si/no, eleccion de opcion, nivel, extraccion de texto, numero o fecha, y estimacion, devolviendo probabilidad por respuesta.
- Deteccion de objetos mediante cajas delimitadoras sobre imagenes, con IoU de 0,97 o superior frente a la referencia en float32.
- Procesamiento de estados multimodales: texto, valores JSON arbitrarios e imagenes de hasta 147.456 pixeles.
- Baterias de multiples preguntas en un mismo pase: 1, 4 o 16 preguntas comparten la lectura del estado; las preguntas adicionales solo anaden sus propios tokens.
- Operacion bilingue en ingles y chino, tanto en preguntas como en estados.
- Calibracion de probabilidades mediante temperatura y tablas heredadas del checkpoint, con desviacion inferior a 0,03 respecto a float32 segun el autor.
- Sin generacion de texto libre, sin tool calling y sin modo de razonamiento extendido: la interfaz es exclusivamente de decision estructurada.

## Casos de uso

- Enrutamiento y clasificacion de incidencias en atencion al cliente: el modelo decide en un pase si un mensaje pide reembolso, devolucion o escalado, leyendo el estado completo y devolviendo la probabilidad de cada opcion, lo que permite fijar umbrales y derivar a revision humana los casos dudosos. Es adecuado porque la decision es acotada y no requiere generacion de respuesta.
- Extraccion estructurada de campos: sobre un JSON o un texto de factura, pedir campos nombrados (importe, fecha, numero de pedido) como preguntas independientes, con la ventaja de que un unico pase resuelve todas las preguntas sin reenviar el estado.
- Inspeccion visual en el borde: deteccion de objetos (cajas delimitadoras) en imagenes de hasta 147.456 pixeles capturadas por la camara de una SBC, con 1,2 s por decision de tres preguntas en RK3588S, sin enviar imagenes a la nube.
- Automatizacion de calidad en linea de produccion: decidir sobre el nivel de defecto a partir de una imagen y un estado de sensores, con latencias de 0,66 s a 2,6 s para estados de texto cortos y una sola pasada por unidad.
- Clasificacion de documentos y correo en chino e ingles: decidir a que cola o categoria pertenece un texto de hasta miles de tokens; el coste crece de forma sublineal para estados de 180 a 960 tokens (0,66 s a 3,5 s para una pregunta) y de forma cuadratica en atencion por encima del millar de tokens.
- Disparadores en dispositivos sin conectividad: en rutas de robotica o domotica, decidir si/no o elegir entre niveles a partir de un JSON de telemetria, con ~320 tokens por segundo de lectura de prompt y consumo moderado, manteniendo los datos en el dispositivo.
- Tareas de evaluacion y anotacion asistida en modelos de decision: comparar respuestas de un sistema frente a criterios textuales con probabilidades calibradas, aprovechando que la salida es una distribucion comparable con los niveles calibrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye mediciones de fidelidad y latencia de la conversion frente al runner oficial de Liquid AI en float32 sobre los mismos token ids: 51 peticiones con 177 preguntas (12 con imagenes), coincidencia en todas las respuestas salvo una (un caso con probabilidad acumulada 0,492 en float32 y 0,503 en esta conversion, en torno al umbral 0,5), diferencias de probabilidad inferiores a 0,03 e IoU de cajas de 0,97 o superior.

| Estado | 1 pregunta | 4 preguntas | 16 preguntas |
|---|---:|---:|---:|
| 180 tokens de texto | 0,66 s | 1,0 s | 2,6 s |
| 960 tokens | 3,5 s | 4,0 s | 6,1 s |
| 3850 tokens | 22 s | 24 s | 28 s |
| Imagen de 147.456 pixeles, 3 preguntas | 1,2 s | | |

Medido en RK3588S (kernel BSP 6.1.118, driver NPU 0.9.8) con la NPU a 1 GHz, reloj de memoria al maximo y governor `performance`; con los governors por defecto la latencia aumenta entre un 5 % y un 16 %. El rendimiento de lectura es de aproximadamente 320 tokens por segundo y, por encima de 1000 tokens, la atencion crece con el cuadrado de la longitud al ejecutarse en float32 sobre CPU. Una placa RK3588 (kernel 6.1.141) produce las mismas respuestas bit a bit.

## Requisitos de hardware

- Plataforma obligatoria: placa con Rockchip RK3588 o RK3588S (y RK3576 con RCDL 0.12.0 o superior) y driver NPU de kernel BSP RKNPU 0.9.x. No funciona en GPU ni CPU x86.
- Memoria: unos 3,5 GB de memoria libre; el usuario debe pertenecer a los grupos `video` y `render`.
- Software: RCDL 0.10.1 o superior (0.10.0 construye mal el prompt con longitudes de 66, 194, 322... tokens, multiplos impares de 64 mas 2); `tokenizers`, `huggingface_hub` y `pillow`.
- Despliegue: motor propio RCDL (`rcdl.llm.load` y `rcdl.llm.d1.Decider`), que accede directamente al driver `rknpu`. No se soportan vLLM, llama.cpp, Ollama ni TGI en esta version.
- VRAM/ocupacion de acelerador: el modelo de lenguaje corre en int8 en la NPU y el codificador visual en float16 en nueve piezas; las convoluciones 3x3, las normas y la atencion global se ejecutan en CPU en float32 y son el cuello de botella en estados largos.
- Latencia y throughput: segun la tabla de la seccion anterior (0,66 s a 28 s por decision segun longitud y numero de preguntas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion en RK3588 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruisv/rcdl-d1 | 2B (nombre comercial) | Hasta 8192 tokens | Si, NPU (int8 LM / fp16 vision) via RCDL | LFM Open License v1.0 | Hugging Face, repo `ruisv/rcdl-d1` |
| LiquidAI/d1-2B | 2B | No disponible | No (requiere runner de Liquid AI) | LFM Open License v1.0 | Hugging Face, upstream oficial |
| LFM3-VL-2B | ~2B (VL) | No disponible | No en este formato | LFM Open License v1.0 | Upstream de Liquid AI |
| Rockchip rkllm (modelos de chat cuantizados) | Variable (1B-3B) | No disponible | Si, via rkllm/librknnrt | Segun modelo base | Ecosistema Rockchip |

La comparativa se limita a los modelos implicados en la propia model card, ya que no se dispone de datos de alternativas de decision con el mismo interfaz. Frente a LiquidAI/d1-2B, esta version cambia el objetivo (NPU RK3588), la precision (int8 en el LM) y el motor de ejecucion; frente a soluciones `rkllm`, prescinde de `librknnrt` y de `rknn-toolkit2`, a cambio de requerir el ecosistema RCDL y una placa con driver RKNPU 0.9.x.

## Limitaciones y advertencias

- Licencia: LFM Open License v1.0. El uso comercial solo se permite a entidades legales con ingresos anuales inferiores a 10 millones de USD (contando entidades controladas, controladoras o con control compartido); por encima se necesita licencia de Liquid AI. Las entidades sin animo de lucro pueden usarlo para investigacion y trabajo no comercial.
- La conversion es de RCDL y no ha sido elaborada ni revisada por Liquid AI; los cambios respecto al checkpoint original se detallan en `d1-2b-w8/NOTICE.md`.
- No genera texto: no puede usarse para chat, redaccion ni agentes; solo devuelve respuestas de decision sobre preguntas nombradas.
- Dependencia fuerte de hardware y version: solo NPU Rockchip RK3588/RK3588S/RK3576 con kernel BSP y RKNPU 0.9.x; RCDL 0.10.0 construye mal los prompts de longitud 66, 194, 322... tokens.
- Escalado cuadratico de la atencion por encima de 1000 tokens en float32 sobre CPU: los estados de 3850 tokens tardan 22 s por decision.
- Un caso de discrepancias sobre umbral: con probabilidades acumuladas cerca de 0,5 la respuesta puede cambiar de nivel respecto a float32 (0,492 frente a 0,503 en la medicion), por lo que conviene aplicar margenes de confianza en produccion.
- Idiomas limitados a ingles y chino; no consta soporte de castellano.
- Sin generacion de texto, sin tool calling y sin modo de razonamiento: cualquier logica conversacional o de herramientas debe implementarse fuera del modelo.
- Riesgo de alucinacion no caracterizado en la informacion disponible; la salida es probabilistica y debe calibrarse con las tablas incluidas en `calibration.json`.
- Requiere pertenencia a los grupos `video` y `render` y unos 3,5 GB de memoria libre, lo cual limita la cohabitacion con otros servicios en la placa.
- Repositorio sin descargas ni likes en el momento de la consulta y fecha de creacion muy reciente (17 de diciembre de 2026); aun no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-d1
- Modelo base oficial: https://huggingface.co/LiquidAI/d1-2B
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Guia de decisiones con d1: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#decisions-with-d1
- Texto completo de la licencia: https://huggingface.co/ruisv/rcdl-d1/blob/main/d1-2b-w8/LICENSE
- Liquid AI (licenciante del modelo original): https://www.liquid.ai/
