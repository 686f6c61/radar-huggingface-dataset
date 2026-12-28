# taiphan74/photo-advisor-qwen4-lora

## Resumen

`taiphan74/photo-advisor-qwen4-lora` es un adaptador LoRA de tipo texto, en formato GGUF, entrenado sobre el modelo base `taiphan74/Qwen4-18B-VL-K128-RL-GGUF` (una variante de Qwen4 de 18B con vision-lenguaje, cuantizada IQ2_XS). Lo publica el usuario taiphan74 como parte del proyecto Photo-Advisor, una aplicación de restauración de imagen. El adaptador no procesa imágenes: recibe 30 números derivados de la imagen (23 características visuales y 7 estadísticas de color, serializados como pares `nombre=valor`) y devuelve una lista JSON de herramientas de edición con sus parámetros, o una lista vacía si no procede editar.

El modelo resuelve la selección de herramientas y parámetros dentro de un pipeline de restauración: un detector de defectos (RT-DETR-L) y un extractor de características alimentan al LLM, que decide qué operaciones aplicar y con qué intensidad; después, el módulo `editor_core` las ejecuta en un orden fijo. Las herramientas disponibles son siete: `repair_solid_region`, `clean_artifacts`, `denoise_image`, `adjust_exposure`, `adjust_white_balance`, `deblur_and_sharpen` y `enhance_local_clarity`.

Es relevante como ejemplo de adaptación LoRA de bajo coste (19,17 millones de parámetros, el 0,30 % del modelo, entrenada en una sola T4 durante unas 4,3 horas) para una tarea estrecha de tool calling numérico, y porque la model card documenta con detalle los resultados y, sobre todo, los fallos: con sugerencias del detector el modelo empeora la imagen en el 52 % de los casos. El repo ocupa 0,0 GB y el adaptador pesa 41 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (Qwen4-18B-VL-K128-RL, modelo base multimodal; el adaptador opera solo sobre la parte de texto) |
| Parametros totales | No disponible para el adaptador de forma aislada; el modelo base se denomina 18B en el identificador. LoRA: 19,17 millones de parametros (0,30 %) |
| Parametros activos | No disponible (el modelo base no se declara como MoE en la informacion; la model card menciona "shared expert" entre las capas adaptadas, sin detallar la arquitectura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF (`qwen4_param_lora_v1.gguf`, 41 MB); el modelo base indicado esta en GGUF IQ2_XS |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); `adapter_config.json` incluido como configuracion de entrenamiento |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención y los "shared expert" del modelo base Qwen4-18B-VL-K128-RL, con 19,17 millones de parámetros entrenables (0,30 % del total). La entrada son 30 números escritos como pares `nombre=valor` y la salida es una cadena JSON con la lista de herramientas y parámetros. El entrenamiento se hizo con Unsloth cargando directamente el GGUF comprimido (`gguf_packed=True`), con AdamW de 8 bits, learning rate 5e-5 con decaimiento coseno, weight decay 0,01, recorte de gradiente 0,5, batch de 8 (4 muestras por paso), 1 época y checkpoints cada 25 pasos. Se ejecutó en una única GPU T4 en Kaggle durante aproximadamente 4,3 horas: 1.125 pasos, con la pérdida de validación (64 muestras) bajando de 0,9423 a 0,0984 y 2 pasos descartados.

Los datos de entrenamiento son 9.000 muestras y 600 de validación (103 de ellas imágenes limpias), generadas a partir de retratos PPR10K `target_a` (split de `data/s2` del proyecto Photo-Advisor; el split de test no se leyó). Cada muestra se corrompe con 0 a 3 defectos entre 11 tipos (los 10 del detector más un tinte de color) mediante código. Las etiquetas se obtuvieron probando parámetros sobre la propia herramienta de la aplicación y conservando los pasos que aumentaban el PSNR respecto a la imagen limpia en al menos 0,1 dB, con búsqueda voraz y conocimiento del nombre del defecto. Esto implica que las etiquetas están generadas con el mismo `editor_core` que se usa en inferencia, una dependencia fuerte del pipeline.

## Capacidades

- Generación de texto estructurado: devuelve listas JSON de pares `[herramienta, parámetros]` o la lista vacía `[]`.
- Tool calling restringido a un catálogo fijo de 7 herramientas de edición de imagen.
- Razonamiento numérico sobre 30 características derivadas de la imagen (23 visuales y 7 estadísticas de color).
- Decisión de no actuar: puede devolver `[]` cuando no detecta defectos que merezcan corrección.
- No procesa imágenes: el modelo base es vision-lenguaje, pero el adaptador solo consume la representación numérica.
- Idioma: vietnamita, según la etiqueta `language: [vi]` de la model card.
- No se documentan capacidades de agentes multi-paso, matemáticas generales ni código fuera de esta tarea.

## Casos de uso

- Restauración automática de retratos en una aplicación de edición: el modelo recibe las 30 características de la foto, elige entre las 7 herramientas y fija parámetros; `editor_core` las aplica en orden fijo. Es el caso para el que fue entrenado.
- Limpieza de artefactos y ruido en lotes de fotos de estudio: con entradas de 360×540 y defectos simulados del mismo tipo que los de entrenamiento, el modelo mejora el PSNR medio en 1,47 dB respecto a no editar (30,33 frente a 28,86).
- Ajuste de exposición y balance de blancos: las 7 estadísticas de color permiten al modelo decidir si aplicar `adjust_exposure` o `adjust_white_balance` y con qué intensidad, sin pasar por un modelo de visión.
- Enrutado de herramientas en pipelines de imagen: el modelo actúa como planificador que traduce medidas a una secuencia de operaciones, útil si se quiere sustituir una tabla de reglas por un modelo pequeño y ajustable.
- Base para fine-tuning en otros dominios de restauración: el esquema de entrada (30 números) y salida (JSON de herramientas) es reutilizable para entrenar adaptadores LoRA sobre el mismo modelo base con otros catálogos de herramientas.
- Evaluación de detectores de defectos: el modelo sirve para medir si las sugerencias de un detector externo (RT-DETR-L) ayudan o perjudican; los resultados publicados muestran que con sugerencias el rendimiento cae con fuerza (PSNR 23,75 frente a 30,33 sin sugerencias).
- Prototipado en local con llama.cpp: el adaptador se carga con `llama-server` (build con soporte `qwen4`) mediante `--lora`, lo que permite probar el flujo completo en una máquina sin GPU de gran memoria, dado el tamaño reducido del LoRA y la cuantización IQ2_XS del base.

## Benchmarks y rendimiento

Resultados sobre 600 muestras de validación (PSNR más alto es mejor; ΔE00 más bajo es mejor; "imagen empeorada" = PSNR baja más de 0,1 dB respecto a no editar; "imagen limpia editada" sobre las 103 limpias):

| Metodo | PSNR | ΔE00 | Imagen empeorada | Imagen limpia editada |
|---|---|---|---|---|
| Sin editar | 28,86 | 6,11 | - | - |
| Qwen4 LoRA (sin sugerencias) | 30,33 | 4,63 | 13 % | 11 % |

Con la misma línea `Detected flaws: …` de RT-DETR-L para ambos modelos:

| Metodo | PSNR | ΔE00 | Imagen empeorada | Imagen limpia editada |
|---|---|---|---|---|
| Sin editar | 28,86 | 6,11 | - | - |
| Qwen4 LoRA + sugerencias | 23,75 | 6,23 | 52 % | 98 % |
| Qwen3-VL-8B variante D + sugerencias | 21,94 | 7,03 | 73 % | 98 % |
| Detector + tabla preescrita | 21,05 | 7,89 | 78 % | 98 % |

Diferencia Qwen4 LoRA frente a no editar: +1,47 dB [0,81; 2,10]. Frente a Qwen3 variante D con sugerencias: +1,81 dB [1,48; 2,16], pero ambos por debajo de no editar.

Selección de herramienta (comparando nombre de herramienta y modo de desenfoque con la etiqueta, sin evaluar parámetros):

| Metodo | Herramientas elegidas correctas | Herramientas necesarias acertadas | Imagenes perfectas |
|---|---|---|---|
| Qwen4, sin sugerencias | 78 % | 69 % | 373/600 |
| Qwen4, con sugerencias | 41 % | 70 % | 123/600 |
| Qwen3 variante D, con sugerencias | 16 % | 44 % | 6/600 |

Rendimiento del detector sobre este conjunto: 396 defectos correctos, 1.226 falsos positivos y 399 omisiones; marcó defectos en 101 de las 103 imágenes limpias.

## Requisitos de hardware

- El adaptador LoRA pesa 41 MB; el requisito real lo marca el modelo base `Qwen4-18B-VL-K128-RL-GGUF` en cuantización IQ2_XS, cuyo tamaño exacto no se indica en la información disponible.
- VRAM estimada: no disponible. Para un base de 18B en IQ2_XS se puede inferir un rango bajo (del orden de 6-8 GB para pesos más overhead de contexto), pero no hay dato confirmado en la ficha.
- GPU recomendadas: no disponible. El entrenamiento se hizo en una T4 de Kaggle.
- Cabe en GPU de consumo: probablemente sí en tarjetas de 8-12 GB con el base IQ2_XS, aunque no está verificado en la información proporcionada.
- Despliegue: `llama-server` de llama.cpp (build con soporte `qwen4`) cargando el modelo base y `--lora qwen4-lora/qwen4_param_lora_v1.gguf`; el código de mensajes y parseo está en `qwen_format.py`. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR val (con sugerencias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 LoRA (este) | LoRA 19,17 M sobre base 18B | No disponible | 23,75 (30,33 sin sugerencias) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3-VL-8B variante D | 8B | No disponible | 21,94 | No disponible | No disponible en la informacion |
| Detector RT-DETR-L + tabla preescrita | No es un LLM | No disponible | 21,05 | No disponible | No disponible en la informacion |

La comparación con Qwen3 variante D no es simétrica: Qwen3 se entrenó sobre una versión antigua de `editor_core` (commit `916f202`) y con imágenes de lado largo 384, y en cada paso debía corregir una herramienta sin poder responder "no hace falta editar"; además, no se midió en modo sin sugerencias. Puede haber solapamiento entre imágenes de validación y datos de entrenamiento de Qwen3, no comprobado.

## Limitaciones y advertencias

- Los defectos son simulados por código y del mismo tipo que los de entrenamiento, lo que favorece a este modelo frente a Qwen3 en la comparativa.
- Solo se ha probado con retratos de 360×540; no hay pruebas con imágenes con defectos reales.
- Con sugerencias del detector el modelo empeora la imagen en el 52 % de los casos y edita el 98 % de las imágenes limpias; el detector tiene 1.226 falsos positivos sobre 600 muestras.
- Casi no corrige desenfoque por movimiento y empeora en compresión por bloques y bordes con ondulación.
- Entrenado una sola vez y no integrado todavía en la aplicación.
- Dependencia fuerte de `editor_core` y del formato exacto de entrada (30 pares `nombre=valor`); cambios en el extractor de características o en las herramientas invalidan el adaptador.
- Licencia Apache 2.0 declarada, pero el modelo base y el conjunto PPR10K tienen sus propias condiciones; las imágenes de PPR10K se descargan según los términos del dataset original.
- El adaptador está entrenado solo en vietnamita; no hay evidencia de comportamiento en castellano.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taiphan74/photo-advisor-qwen4-lora
- Modelo base: https://huggingface.co/taiphan74/Qwen4-18B-VL-K128-RL-GGUF
- Repositorio Photo-Advisor (referenciado en la model card, sin URL directa): no disponible
- Paper, blog o demo adicionales: no disponible
