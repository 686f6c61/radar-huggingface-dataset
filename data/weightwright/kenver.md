# WEIGHTWRIGHT/kenver

## Resumen

Kenver (identificador de checkpoint EVA SFT v1) es un adaptador LoRA de investigacion desarrollado por WEIGHTWRIGHT Research sobre el modelo multimodal Qwen/Qwen3.8-27B. Su proposito es reconstructivo: a partir de una imagen de diapositiva de 1920 x 1080 pixeles y el texto que aparece en ella, el modelo genera una escena JSON en formato `ww8-scene-v2` que describe cada caja de texto, forma y conector con su posicion, tamano, color, fuente y ajustes de parrafo. El adaptador se publica como research preview y no esta pensado para uso en produccion.

El modelo no produce archivos PowerPoint: la conversion a objetos nativos editables la realiza un escritor determinista externo, no incluido en el repositorio. El adaptador tiene rango 16, alpha 32, dropout 0, pesos en FP32, y solo adapta las capas del modelo de lenguaje (el codificador de vision no se adapta). El tamano del adaptador es de 435 MB y el modelo base no se distribuye en este repositorio. El entrenamiento se realizo con 400 diapositivas sinteticas de una unica linea generativa.

Es relevante ahora como ejemplo de adaptacion LoRA especializada en salida estructurada y reconstruccion de layout, con resultados internos que muestran mejoras sustanciales frente al modelo base en solapamiento de layout y error de tamano de fuente, aunque la evaluacion held-out sigue pendiente. Existe una version posterior, Kenver 3, que disena diapositivas a partir de un brief escrito sin imagen de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo multimodal Qwen/Qwen3.8-27B; rango 16, alpha 32, dropout 0, FP32, solo capas del modelo de lenguaje |
| Parametros totales | No disponible (adaptador de 435 MB; parametros del base no incluidos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en FP32; cuantizacion del base no especificada) |
| Idiomas soportados | No disponibles |
| Licencia | Adaptador: no especificada. Base: Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Kenver es un adaptador LoRA de rango 16 y alpha 32 con dropout 0, pesos en FP32, aplicado exclusivamente a las capas del modelo de lenguaje de Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`, congelado). El codificador de vision del modelo base no se adapta. El adaptador pesa 435.280.528 bytes (435 MB) y se distribuye en formato safetensors bajo la libreria PEFT.

El entrenamiento se realizo con 400 diapositivas sinteticas procedentes de una unica linea generativa. La entrada del modelo es una imagen de diapositiva de 1920 x 1080 y el texto de la diapositiva en el formato de prompt de entrenamiento de Kenver (no incluido en el repositorio). La salida objetivo es una escena JSON `ww8-scene-v2` con un lienzo fijo de 1920 x 1080 y hasta 64 objetos de tipos limitados: cajas de texto, rectangulos, rectangulos redondeados, elipses y conectores rectos. Las fuentes permitidas son Calibri o Cambria, de 8 a 96 pt. No se admiten imagenes, graficos, tablas ni trazados de forma libre. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset mas alla de las 400 diapositivas sinteticas, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de salida estructurada en JSON conforme al esquema `ww8-scene-v2`.
- Reconstruccion de layout de diapositivas a partir de imagen y texto: posicion, tamano, color, fuente y ajustes de parrafo de cada objeto.
- Vision-lenguaje: procesamiento conjunto de imagen de diapositiva y texto asociado.
- Generacion de descripciones de hasta 64 objetos por escena sobre un lienzo de 1920 x 1080.
- Soporte de tipos de objeto limitados: cajas de texto, rectangulos, rectangulos redondeados, elipses y conectores rectos.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni capacidades multilingues especificas.

## Casos de uso

- Reconstruccion de diapositivas existentes para edicion: dado el render de una diapositiva y su texto, generar la escena JSON que un escritor determinista externo convierte en objetos nativos de PowerPoint seleccionables y editables.
- Investigacion en adaptacion LoRA para salida estructurada: el adaptador sirve como caso de estudio de ajuste fino de un modelo multimodal de 27B con solo 435 MB de pesos adaptados y 400 ejemplos sinteticos.
- Generacion de datos sinteticos de layout: el pipeline imagen + texto -> escena JSON puede emplearse para producir pares de entrenamiento para modelos de reconstruccion de presentaciones.
- Prototipado de pipelines de reconstruccion de documentos: como componente intermedio en un flujo que valide estrictamente la escena antes de escribir el archivo final.
- Evaluacion de calidad de layout: las metricas de solapamiento IoU y error de tamano de fuente permiten comparar reconstrucciones frente a una referencia en tareas de investigacion.
- Conversion de capturas de diapositivas a estructura editable en entornos controlados: con validacion estricta obligatoria y aceptando que la salida valida no esta garantizada (20 de 32 salidas brutas validas en desarrollo).
- No es adecuado para produccion, atencion al cliente, generacion de codigo general ni tareas fuera de la reconstruccion de diapositivas en el esquema `ww8-scene-v2`.

## Benchmarks y rendimiento

Resultados internos de desarrollo sobre 32 diapositivas sinteticas (no es un test held-out; las diapositivas nunca contribuyeron a las actualizaciones de entrenamiento pero guiaron decisiones de desarrollo). Comparacion entre el modelo base sin cambios y Kenver con el mismo prompt, evaluador y decodificacion greedy a batch size 1.

| Medida | Base | Kenver |
|---|---|---|
| Presentacion lista, estricto, sin reparacion | 0 / 32 | 19 / 32 |
| Presentacion lista, base con eliminacion de fences permitida | 3 / 32 | 19 / 32 |
| Estructura de escena valida (base tras eliminar fences) | 26 / 32 | 20 / 32 |
| Solapamiento mediano de layout, IoU (mayor es mejor) | 0,33 | 0,86 |
| Error mediano de tamano de fuente, \|log ratio\| (menor es mejor) | 0,25 | 0,03 |
| Tokens de salida medios | 1.681 | 965 |
| Tiempo medio de generacion, una H200, batch 1 | 105 s | 95 s |

## Requisitos de hardware

- El adaptador pesa 435 MB, pero requiere cargar el modelo base Qwen/Qwen3.8-27B completo (no incluido en el repositorio).
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del base de 27B y de su cuantizacion.
- GPU recomendadas: el autor reporta tiempos de generacion sobre una NVIDIA H200 (95 s de media por diapositiva con Kenver, 105 s con el base, batch 1).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card; el adaptador es compatible con PEFT sobre el base.
- Latencia y throughput: 95 s de media por diapositiva en una H200 a batch 1 con decodificacion greedy; 965 tokens de salida medios.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|---|
| Kenver (EVA SFT v1) | Qwen/Qwen3.8-27B | Adaptador LoRA de 435 MB | No disponible | Reconstruccion de diapositivas desde imagen + texto a JSON | Adaptador no especificada; base Apache-2.0 | Research preview |
| Kenver 3 | Qwen4-35B-A3B | No disponible | No disponible | Diseno de diapositivas desde brief escrito, sin imagen de referencia | No disponible | Version actual |
| Modelo base Qwen/Qwen3.8-27B | - | 27B | No disponible | Vision-lenguaje general | Apache-2.0 | Disponible |

## Limitaciones y advertencias

- No esta pensado para produccion: el autor lo declara explicitamente como research preview.
- La salida valida no esta garantizada: en desarrollo, 20 de 32 salidas brutas fueron estructuralmente validas; la evaluacion held-out esta pendiente.
- Todas las metricas son resultados internos de desarrollo sobre 32 diapositivas sinteticas, no un test held-out.
- No produce archivos PowerPoint: requiere un escritor determinista externo no incluido.
- El formato de prompt de entrenamiento no se incluye en el repositorio.
- Incluso una escena valida puede colocar elementos en posiciones incorrectas u ocultar texto.
- Esquema de salida muy restringido: sin imagenes, graficos, tablas ni trazados de forma libre; solo fuentes Calibri y Cambria de 8 a 96 pt; maximo 64 objetos.
- Entrenado con 400 diapositivas sinteticas de una unica linea generativa: riesgo de sobreajuste a ese generador y de pobre generalizacion a diapositivas reales.
- Licencia del adaptador no especificada: restricciones de uso comercial indeterminadas.
- Idiomas soportados no disponibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en la descripcion de elementos no presentes o mal posicionados: documentado por el autor como posible incluso con escena valida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WEIGHTWRIGHT/kenver
- Modelo base Qwen/Qwen3.8-27B (revision fijada): https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Model card de Kenver 3: https://huggingface.co/WEIGHTWRIGHT/kenver-3
- Articulo de investigacion: https://weightwright.com/blog/introducing-kenver
- WEIGHTWRIGHT Research: https://weightwright.com/research
- WEIGHTWRIGHT: https://weightwright.com
