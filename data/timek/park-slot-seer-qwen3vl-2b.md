# timek/park-slot-seer-qwen3vl-2b

## Resumen

`park-slot-seer-qwen3vl-2b` es un modelo de vision-lenguaje especializado en la deteccion y lectura de numeros de plaza de aparcamiento en fotografias de parkings subterraneos, desarrollado por el usuario `timek`. Parte de `Qwen/Qwen3-VL-2B-Instruct` (2.127.532.032 parametros) y se ha afinado en dos etapas: primero un LoRA SFT con el codificador visual descongelado y despues un DPO sobre casos dificiles, con los pesos LoRA fusionados en el modelo final. El resultado devuelve un JSON con el texto de cada numero de plaza y su caja delimitadora en coordenadas normalizadas 0-1000.

El modelo resuelve una tarea concreta de vision aplicada: localizar la plaza donde esta aparcado un coche a partir de una foto. Su relevancia practica esta en que un modelo de 2B parametros, desplegable en una GPU de consumo, supera en precision de caja mayor a modelos generalistas de vision-lenguaje como Gemini-3-Flash-Preview y Qwen3-VL-Plus en modo zero-shot sobre su conjunto de test de 500 imagenes. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje, fine-tune de Qwen3-VL-2B-Instruct) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | zh (chino); el prompt de uso esta en chino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 4.3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de 2B parametros de `Qwen/Qwen3-VL-2B-Instruct`, un transformer multimodal que procesa imagen y texto y genera texto, con soporte de grounding mediante cajas delimitadoras. El fine-tune se realizo en dos fases documentadas en el repositorio de codigo: un LoRA SFT con el codificador visual descongelado (`sft/configs/enable_vit_correct.yaml`) y posteriormente un DPO (`dpo/configs/dpo.yaml`) con tasa de aprendizaje 5e-6, 1 epoca, `pref_beta` 0.1, `pref_ftx` 0.2, label smoothing 0.01 y tanto el codificador visual como el proyector descongelados. Los pesos LoRA se fusionaron en el checkpoint final.

Los datos de entrenamiento proceden de `park-slot-seer-data`, un conjunto de 2.500 imagenes de parkings subterraneos chinos con numeros de plaza pintados. La tarea de salida es una lista JSON de objetos con `text_content` y `bbox_2d` en coordenadas 0-1000, que se convierten a pixeles multiplicando por `width/1000` y `height/1000`. El DPO se aplico sobre 567 pares de preferencia, en 62 de los cuales la respuesta rechazada leia correctamente una plaza que la aumentacion habia eliminado de la etiqueta, un detalle que explica parte de los falsos negativos del modelo final.

## Capacidades

- Deteccion y lectura (OCR) de numeros de plaza de aparcamiento en imagenes de parkings subterraneos.
- Grounding visual: devuelve cajas delimitadoras en coordenadas normalizadas 0-1000 junto al texto reconocido.
- Salida estructurada en JSON con el esquema `[{"text_content": text, "bbox_2d": [x1, y1, x2, y2]}]`.
- Comprension imagen-texto conversacional heredada de Qwen3-VL-2B-Instruct.
- Prompt fijo en chino disenado para la tarea de identificacion de plazas.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Localizacion de vehiculo en parking subterraneo: el usuario envia una foto de la zona donde aparco y el modelo devuelve el numero de plaza y su posicion en la imagen, permitiendo registrar la ubicacion sin escribirla manualmente.
- Digitalizacion de inventario de plazas: procesar lotes de fotografias de parkings para extraer la lista de numeros de plaza y sus coordenadas, util para generar mapas o bases de datos de plazas.
- Verificacion de ocupacion y asignacion: combinando la lectura del numero de plaza con una base de datos de residentes o abonados, comprobar si el coche aparcado corresponde a la plaza asignada.
- Asistencia a conductores en apps de movilidad: integrar el modelo en una aplicacion movil que, tras una foto, indique al conductor en que plaza esta y le guie de vuelta al vehiculo.
- Auditoria de senalizacion: detectar plazas cuyo numero no se lee correctamente o falta en la imagen, como paso previo a revision de pintura o senalizacion en el parking.
- Automatizacion de partes de incidencia: en flujos de grua, seguridad o mantenimiento, adjuntar la foto y obtener automaticamente el numero de plaza afectado para rellenar el parte.
- Despliegue en edge o servidor modesto: al tener 2B parametros y licencia Apache 2.0, puede servirse con vLLM o en una GPU de consumo para procesar imagenes de una o varias camaras de un parking.

## Benchmarks y rendimiento

| Modelo | Precision de caja mayor (`test_correct.json`, 500 imagenes) | F1 extremo a extremo |
|---|---|---|
| park-slot-seer-qwen3vl-2b (este modelo) | 89.2 | 0.829 |
| SFT base (`enable_vit_correct`) | 88.4 | 0.822 |
| SFT con codificador visual descongelado (`enable_vit`) | 88.8 | 0.838 |
| Gemini-3-Flash-Preview (zero-shot) | 78.0 | 0.266 |
| Qwen3-VL-Plus (zero-shot) | 76.0 | 0.628 |

La comparacion imagen a imagen frente a su base SFT indica que el modelo DPO corrige 4 imagenes de test y no rompe ninguna (McNemar p = 0.12), una mejora consistente pero no estadisticamente significativa. Lidera solo en precision de caja mayor; la variante `enable_vit` disponible en `park-slot-seer-lora` obtiene el mejor F1 extremo a extremo (0.838).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4.3 GB en FP16/BF16 segun el tamano del repo; en cuantizacion de 8 bits o 4 bits el requisito bajaria, aunque no hay cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; A100, H100 o L40S para servicio con alto throughput y contexto de 32.768 tokens.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores en FP16.
- Opciones de despliegue: vLLM (`vllm serve <this-repo> --served-model-name qwen3-2b --max-model-len 32768`), servidor propio del repositorio de codigo (`uv run pss serve <this-repo>`) y, por la libreria `transformers`, tambien carga directa con Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision caja mayor | F1 extremo a extremo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| park-slot-seer-qwen3vl-2b | 2.127.532.032 | 32.768 tokens | 89.2 | 0.829 | apache-2.0 | Hugging Face (`timek/park-slot-seer-qwen3vl-2b`) |
| SFT base (`enable_vit_correct`) | 2.127.532.032 (base Qwen3-VL-2B) | 32.768 tokens | 88.4 | 0.822 | apache-2.0 (heredada) | `park-slot-seer-lora` en el repositorio de codigo |
| SFT con ViT descongelado (`enable_vit`) | 2.127.532.032 (base Qwen3-VL-2B) | 32.768 tokens | 88.8 | 0.838 | apache-2.0 (heredada) | `park-slot-seer-lora` en el repositorio de codigo |
| Gemini-3-Flash-Preview (zero-shot) | no disponible | no disponible | 78.0 | 0.266 | propietaria | API de Google |
| Qwen3-VL-Plus (zero-shot) | no disponible | no disponible | 76.0 | 0.628 | propietaria | API de Alibaba |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con parkings subterraneos chinos y numeros de plaza pintados; la precision cae con otras camaras, iluminaciones o estilos de numeracion.
- Conjunto de entrenamiento pequeno (2.500 imagenes), lo que limita la generalizacion.
- Respecto a su base, informa de menos plazas: las alucinaciones bajan de 23 a 19, pero las plazas omitidas suben de 26 a 31 en el conjunto de test.
- Parte de los datos de preferencia del DPO (62 de 567 pares) contiene respuestas rechazadas que leian correctamente una plaza eliminada de la etiqueta por aumentacion, por lo que el modelo puede omitir plazas parcialmente cortadas por el borde de la imagen.
- El prompt de uso esta en chino y el modelo esta etiquetado solo para `zh`; no se garantiza un comportamiento equivalente con prompts en castellano.
- Riesgo de alucinacion en numeros de plaza poco legibles o con pintura desgastada, dado el caracter generativo de la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Qwen3-VL-2B-Instruct.
- El modelo no ha sido validado en produccion fuera de su dominio; requiere evaluacion propia antes de desplegarlo en un caso de uso distinto.

## Enlaces

- Hugging Face: https://huggingface.co/timek/park-slot-seer-qwen3vl-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de codigo: https://github.com/likun758/park-slot-seer
