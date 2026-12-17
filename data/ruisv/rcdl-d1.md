# ruisv/rcdl-d1

## Resumen

`ruisv/rcdl-d1` es una conversión cuantizada del modelo Liquid AI `d1-2B` (base `LiquidAI/d1-2B`, derivado a su vez de LFM3-VL-2B) preparada para ejecutarse en la NPU del SoC Rockchip RK3588 y RK3588S. A diferencia de un modelo generativo al uso, d1 responde preguntas con nombre sobre un estado (texto, cualquier valor JSON o imágenes) en un único forward pass y sin generar texto: devuelve la probabilidad de un sí/no, la opción elegida entre varias, un nivel, un texto, número o fecha leídos del estado, una estimación o las cajas de objetos en una imagen.

La relevancia de esta ficha es de nicho: permite llevar un modelo de decisión de 2B parámetros a placas embebidas con NPU Rockchip sin depender de `librknnrt`, `rkllm` ni `rknn-toolkit2`, usando el motor RCDL (versión 0.10.0 o superior) que habla directamente con el driver del kernel `rknpu`. Todas las capas lineales del modelo de lenguaje se ejecutan en int8 sobre la NPU (pesos cuantizados por canal de salida tras rotaciones de Hadamard y activaciones por token), mientras que las convoluciones, la atención en las capas globales y las normalizaciones permanecen en CPU en float32; el codificador visual se ejecuta en float16 en la NPU repartido en nueve piezas.

El repositorio ocupa 2,1 GB e incluye pesos en safetensors, tokenizador, plantilla de chat, calibración, licencia y los binarios `.rnpu` del codificador visual. La licencia es la LFM Open License v1.0, no Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión derivado de LFM3-VL-2B (transformer con capas globales de atención y máscara específica de d1; codificador visual con convoluciones 3x3 y proyector) |
| Parametros totales | 2B (según el nombre del modelo base `LiquidAI/d1-2B`) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | Hasta 8192 tokens en el ejemplo de carga (`max_context=8192`); el autor advierte de que la atención crece cuadráticamente por encima de ~1000 tokens |
| Tipos de cuantizacion | int8 en las capas lineales del modelo de lenguaje (pesos por canal de salida tras rotaciones de Hadamard, activaciones por token); float32 en normas, convoluciones y atención; float16 en el codificador visual |
| Idiomas soportados | en, zh |
| Licencia | LFM Open License v1.0 (etiquetada como `other`); uso comercial permitido solo a entidades con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | safetensors (`weights.safetensors`, 1652,9 MB) para el modelo de lenguaje; `.rnpu` (float16, 9 piezas, 380 MB) para el codificador visual; `.npz` para convoluciones y frecuencias rotatorias |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo original: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí describe es la arquitectura de la conversión. El modelo de lenguaje es un transformer derivado de LFM3-VL-2B con capas globales de atención que aplican la máscara específica de d1: el estado ve todas las preguntas y cada pregunta ve el estado y a sí misma. Las capas lineales se ejecutan en int8 en la NPU con rotaciones de Hadamard aplicadas a los pesos antes de cuantizar por canal de salida y activaciones cuantizadas por token en tiempo de inferencia. Las convoluciones, la atención en capas globales y las normalizaciones se ejecutan en CPU en float32.

El codificador visual se exporta en float16 a la NPU en nueve piezas, con las convoluciones 3x3 entre piezas ejecutadas en CPU y los pesos de esas convoluciones más las frecuencias rotatorias almacenados en `vision_640.npz`. El pipeline de conversión se realiza con `python -m rcdl.llm.convert ... --precision w8` y `python -m rcdl.llm.vision` (export-lfm3, compile, attach). La conversión es de RCDL y no ha sido revisada por Liquid AI.

## Capacidades

- Decisión en un único forward pass sin generación de texto: probabilidad de sí/no, elección entre opciones, nivel, extracción de texto, número o fecha del estado, estimaciones y detección de objetos con cajas.
- Procesamiento de estados heterogéneos: texto, cualquier valor JSON e imágenes (hasta 147.456 píxeles, con parches de 16x16 y hasta 640 parches).
- Respuesta a múltiples preguntas sobre un mismo estado en una sola pasada; cada pregunta adicional solo añade sus propios tokens.
- Soporte multilingüe limitado a inglés y chino.
- Calibración de probabilidades incluida (`calibration.json` con temperatura y tablas).
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito; el modelo no genera texto libre.
- Ejecución en NPU Rockchip RK3588/RK3588S mediante el motor RCDL, sin `librknnrt`, `rkllm` ni `rknn-toolkit2`.

## Casos de uso

- Clasificación de tickets de soporte en el borde: el modelo recibe el texto del ticket como estado y varias preguntas tipadas (`noul` para sí/no, `choice` para elegir equipo) y devuelve la decisión en una pasada; adecuado porque evita generar texto y consume poco en una placa RK3588.
- Enrutamiento de solicitudes en un dispositivo local: con preguntas de tipo `choice` se puede decidir a qué cola o equipo va una petición sin enviar datos a la nube, aprovechando que el modelo cabe en ~3,5 GB de memoria libre.
- Extracción estructurada de campos: preguntas de tipo texto, número o fecha permiten leer valores concretos de un JSON o de un documento de texto sin necesidad de un parser ad hoc.
- Inspección visual en el borde: con el codificador visual en la NPU se pueden obtener cajas de objetos en imágenes de hasta 147.456 píxeles (1,9 s para una imagen con 3 preguntas en RK3588S), útil en cámaras industriales o control de calidad.
- Filtrado y moderación local: preguntas sí/no sobre un estado de texto permiten decidir si un contenido cumple una política antes de reenviarlo, con latencias de 1,3 s para estados de 180 tokens.
- Análisis de documentos largos en dispositivo: con estados de hasta 3850 tokens el modelo responde en 33-41 s según el número de preguntas, viable para resúmenes de decisión offline en placas con NPU.
- Evaluación de estados JSON en pipelines de automatización: al aceptar cualquier valor JSON como estado, se puede interrogar el resultado de un paso previo para decidir la siguiente acción sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica medidas de fidelidad y latencia en RK3588S y RK3588:

| Medida | Resultado |
|---|---|
| Fidelidad frente a float32 (51 peticiones, 177 preguntas, 12 con imágenes) | Misma respuesta en todas las preguntas salvo una (puntuación en el límite entre dos niveles: 0,492 en float32 y 0,503 en esta build); probabilidades dentro de 0,03; spans y conteos idénticos; cajas con IoU ≥ 0,97 |
| Decisión con estado de 180 tokens, 1 pregunta | 1,3 s |
| Decisión con estado de 180 tokens, 4 preguntas | 2,0 s |
| Decisión con estado de 180 tokens, 16 preguntas | 4,6 s |
| Decisión con estado de 960 tokens, 1 pregunta | 5,9 s |
| Decisión con estado de 960 tokens, 4 preguntas | 6,7 s |
| Decisión con estado de 960 tokens, 16 preguntas | 9,9 s |
| Decisión con estado de 3850 tokens, 1 pregunta | 33 s |
| Decisión con estado de 3850 tokens, 4 preguntas | 35 s |
| Decisión con estado de 3850 tokens, 16 preguntas | 41 s |
| Imagen de 147.456 píxeles con 3 preguntas | 1,9 s |
| Velocidad de lectura del prompt | ~165 tokens/s |

Las medidas se tomaron con NPU a 1 GHz, memoria a su reloj máximo y gobernador de CPU en `performance`; con los gobernadores por defecto la decisión tarda entre un 5 % y un 16 % más.

## Requisitos de hardware

- Placa Rockchip RK3588 o RK3588S con driver NPU de un kernel BSP de Rockchip (RKNPU 0.9.x); el autor probó con kernel 6.1.118 y driver 0.9.8 en RK3588S y kernel 6.1.141 en RK3588.
- Memoria libre: aproximadamente 3,5 GB.
- Permisos: el usuario debe pertenecer a los grupos `video` y `render`.
- No cabe en GPU de consumo: está pensado exclusivamente para la NPU del RK3588/RK3588S.
- Despliegue: mediante el motor RCDL (0.10.0 o superior), instalable desde el canal conda `https://mirrors.ruis.ai/conda` con `rcdl>=0.10`, `tokenizers`, `huggingface_hub` y `pillow`. No requiere `librknnrt`, `rkllm` ni `rknn-toolkit2`.
- Latencia y throughput: ver la tabla de benchmarks (1,3 s a 41 s por decisión según longitud del estado y número de preguntas; ~165 tokens/s de lectura de prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ruisv/rcdl-d1 | 2B | hasta 8192 tokens (ejemplo de carga) | LFM Open License v1.0 | Hugging Face, formato RCDL para NPU RK3588 | Conversión int8 para NPU; decisiones sin generación de texto |
| LiquidAI/d1-2B | 2B | no disponible en esta ficha | LFM Open License v1.0 | Hugging Face | Modelo original en float32; el autor lo usó como referencia de fidelidad |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva d1-2B según la model card |

No se dispone de datos de benchmarks para comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- La licencia es la LFM Open License v1.0, no Apache-2.0: el uso comercial solo se permite a entidades con ingresos anuales inferiores a 10 millones de USD; por encima se necesita licencia de Liquid AI. Las organizaciones sin ánimo de lucro pueden usarlo para investigación y fines no comerciales.
- Esta conversión es de RCDL y no ha sido publicada ni revisada por Liquid AI.
- El modelo no genera texto libre: solo responde preguntas tipadas sobre un estado; no sirve para chat ni para generación creativa.
- La atención en capas globales crece cuadráticamente con la longitud del estado por encima de ~1000 tokens, lo que dispara la latencia (de 1,3 s a 33 s entre 180 y 3850 tokens).
- Idiomas limitados a inglés y chino.
- Riesgo de alucinación no evaluado en la información disponible; el modelo devuelve probabilidades calibradas, pero no hay datos sobre precisión en dominios abiertos.
- Dependencia estricta de hardware: solo RK3588/RK3588S con driver RKNPU 0.9.x y RCDL 0.10.0 o superior; no hay soporte documentado para GPU, CPU genérica ni otros aceleradores.
- El estado debe caber en la memoria disponible (~3,5 GB libres) y el número de preguntas afecta directamente a la latencia.
- Una de las 177 preguntas evaluadas difirió del modelo en float32 por una puntuación en el límite entre dos niveles; en producción conviene revisar umbrales cercanos a 0,5.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-d1
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Guía de decisiones con d1: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#decisions-with-d1
- Licencia LFM Open License v1.0 en el repo: https://huggingface.co/ruisv/rcdl-d1/blob/main/d1-2b-w8/LICENSE
- Liquid AI: https://www.liquid.ai/
