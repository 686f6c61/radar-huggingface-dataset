# yousa0624/qingka-food-vision-2b-lora

## Resumen

QingKa-Food-Vision-2B LoRA es un adaptador PEFT (LoRA) de vision-lenguaje afinado sobre el modelo multimodal `unsloth/Qwen3.5-2B`, desarrollado por el usuario yousa0624 para la aplicacion QingKa (轻卡), orientada al seguimiento nutricional de comida china. El modelo recibe una fotografia de un plato y devuelve un JSON estructurado con el nombre de cada plato, gramaje estimado, calorias, macronutrientes, sodio, categoria, bounding box, unidad de racion y notas sobre la calidad de la imagen.

La relevancia practica reside en que estandariza la salida mediante un contrato JSON estricto: sobre 32 imagenes de validacion, el adaptador eleva la tasa de JSON valido del 93,8 % al 100 % y mejora la coincidencia exacta de nombres de platos del 20,0 % al 56,3 %. Se entrena con solo 1.991 imagenes etiquetadas de forma automatica (silver labels generadas por un VLM profesor) en una unica T4 durante 97,9 minutos, lo que demuestra que el ajuste fino de un modelo de 2B con vision es viable con recursos muy modestos.

Es un adaptador, no un modelo completo: requiere cargar el peso base `unsloth/Qwen3.5-2B` con su torre visual. El repositorio ocupa 0,1 GB y publica unicamente los pesos LoRA, sin imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT r=16, alpha=16) sobre transformer multimodal Qwen3.5-2B con torre visual |
| Parametros totales | No disponible de forma explicita; 2B en el modelo base mas 92.524.784 B de pesos LoRA en 282 modulos (186 de lenguaje + 96 de vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificacion del adaptador; entrenamiento con `MAX_SEQ_LENGTH=2048` y 0 truncamientos |
| Tipos de cuantizacion | Adaptador en safetensors (FP/BF16); el base admite 4-bit via Unsloth. Se ha exportado manualmente Q4_K_M y mmproj F16 tras fusionar el adaptador (no publicado en HF) |
| Idiomas soportados | Chino (zh), unico idioma declarado |
| Licencia | Apache-2.0 (heredada del modelo base Qwen3.5) |
| Formato de pesos | `adapter_model.safetensors` (PEFT), configuracion en `adapter_config.json`; GGUF solo tras fusion manual con el base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-2B` (revision fija `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7`), un modelo multimodal texto-imagen. El ajuste se realizo con LoRA de rango 16, alpha 16 y dropout 0, apuntando a las proyecciones de atencion, MLP y capas lineales tanto del backbon textual como de la torre visual (`finetune_vision_layers=True`). Esto implica que el adaptador modifica percepcion visual y generacion de texto de forma conjunta, algo poco frecuente en adaptadores similares de solo texto.

El entrenamiento uso Unsloth `FastVisionModel` con TRL `SFTTrainer`, 3 epocas, batch efectivo 8 (2 x 4), learning rate 2e-4, `MAX_SEQ_LENGTH=2048` y 672 pasos en una unica GPU T4 (12,32 GB de pico de memoria, 97,9 minutos, `train_loss=0,6685`). Los datos provienen de ChineseFoodNet (208 clases x 10 imagenes = 2.080) filtrado a 1.991 imagenes y 2.097 platos (train 1.792, validacion 199 con 131 clases). Las etiquetas son silver labels obtenidas con 3 muestras por imagen de `deepseek-v4.1-flash`, con relleno nutricional desde `seed_foods.json`. No se documenta RLHF ni DPO.

## Capacidades

- Reconocimiento de platos de cocina china en fotografias, con categoria de plato.
- Estimacion de peso en gramos, calorias, proteinas, grasas, carbohidratos y sodio.
- Generacion de bounding boxes por plato y etiquetas de racion (`portion_label`, `units`).
- Cumplimiento estricto de un contrato JSON: 100 % de JSON valido y 100 % de conformidad de esquema en la evaluacion de 32 imagenes.
- Modo no-thinking (`enable_thinking=False`) orientado a salida directa sin etiquetas think.
- Salida con campo `note` y `image_quality` para comunicar dificultades de la foto.
- Capacidad multilingue limitada al chino (`zh`).
- No tiene tool calling, capacidades de agente ni multi-step reasoning documentadas.

## Casos de uso

- Diario nutricional fotografico: la aplicacion puede enviar la foto de cada comida y registrar automaticamente kcal y macros por plato, gracias al JSON estricto con campos por plato y a la estimacion de gramos.
- Integracion en la app QingKa en modo no-thinking: el modelo se alinea con el system prompt de la propia app y devuelve exactamente el esquema esperado, evitando post-procesado defensivo.
- Ajuste con modelos 2B en GPU pequenas: dado que el entrenamiento cabe en una T4 con 12,3 GB, el patron sirve como plantilla reproducible para fine-tuning de dominios visuales estrechos.
- Prototipado de estimacion calorica con margen de error: con un 23,1 % de APE en calorias totales por imagen y 128 kcal de MAE, es viable como asistente de estimacion aproximada en un MVP antes de pasar a revision humana.
- Deteccion de categoria y bounding box: util para interfaces que resaltan cada plato sobre la foto o para filtrar por tipo de alimento en dietas.
- Generacion de datasets de entrenamiento en dominios culinarios: el pipeline de silver labels con VLM profesor y relleno estructurado es reutilizable para otros catalogos.
- Auditoria de calidad de imagen en alimentacion: el campo `image_quality` permite descartar o pedir recaptura de fotos pobres antes de confiar en las cifras.

## Benchmarks y rendimiento

Evaluacion sobre 32 imagenes de validacion (29 clases), decodificacion greedy con `max_new_tokens=896`:

| Metrica (32 imagenes) | Base | LoRA |
|---|---:|---:|
| JSON estricto | 93,8 % | 100 % |
| JSON parseable / esquema conforme | 93,8 % / 90,6 % | 100 % / 100 % |
| Numero de platos coincidente | 93,3 % | 93,8 % |
| Conjunto de nombres identico | 20,0 % (6/32) | 56,3 % (18/32) |
| Coincidencia plato a plato | 20,0 % (6/35) | 58,9 % (20/35) |
| Categoria coincidente | 100 % | 100 % |
| MAPE calorias (pares coincidentes) | 32,2 % (n=6) | 16,5 % (n=20) |
| Mediana APE calorias | 36,7 % | 12,1 % |
| Error calorias <= 20 % | 33,3 % | 70,0 % |
| MAE gramos | 106,7 g | 52,8 g |
| MAE proteinas / grasas | 19,4 / 8,2 g | 7,6 / 5,7 g |
| MAE carbohidratos / sodio | 27,2 g / 998,5 mg | 7,8 g / 417,4 mg |
| APE calorias totales por imagen | 36,8 % (MAE 247 kcal) | 23,1 % (MAE 128 kcal) |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento documentado en una unica NVIDIA T4 con 12,32 GB de VRAM de pico (97,9 minutos, batch efectivo 8).
- Inferencia: el base de 2B en BF16 requiere aproximadamente 4-5 GB de VRAM con la torre visual y cache; en cuantizacion Q4_K_M se reduce a unos 1,3 GB solo el texto, mas el mmproj F16 de 668 MB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o Apple Silicon via GGUF, y en T4 para despliegue en nube.
- Despliegue via Unsloth/PEFT con `FastVisionModel` (4-bit opcional), vLLM o TGI tras fusionar el adaptador al base, y llama.cpp solo tras fusion manual (el adaptador visual no es compatible con `convert_lora_to_gguf.py`).
- GGUF Q4_K_M y mmproj F16 ya producidos y verificados con prueba basica de humo, pero no publicados. Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento rel. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QingKa-Food-Vision-2B LoRA | LoRA sobre 2B | Entrenado a 2.048 | 100 % JSON valido, 56,3 % nombres identicos (32 imgs) | Apache-2.0 | HF (adaptador) |
| unsloth/Qwen3.5-2B (base) | 2B | no disponible en la documentacion | 93,8 % JSON valido, 20,0 % nombres identicos | No disponible en la informacion | HF |
| Otros VLM de estimacion calorica | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de texto para estimacion nutricional pura | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Etiquetas de tipo silver generado por un VLM profesor: introducen ruido y diferencias de criterio (`炒毛豆` vs `毛豆（熟）`).
- Validacion pequena y volátil: 32 imagenes, solo 20 platos coincidentes; las metricas nutricionales tienen alta varianza.
- 14 de 32 imagenes aun tienen el conjunto de nombres de platos incorrecto; en imagenes con varios platos suele detectarse solo el principal y falla en guarniciones.
- La confianza media declarada es 0,952, pero la exactitud de nombres platos es 56 %: no usar el campo de confianza como calibracion.
- La estimacion calorica es orientativa; un 30 % de platos supera el 20 % de error y el APE global es del 23,1 %.
- Monolingue en chino y limitado a cocina china; no cubre otras cocinas ni idiomas.
- El adaptador no se puede cargar directo: requiere el modelo base `unsloth/Qwen3.5-2B` con su revision exacta y su torre visual.
- No compatible con el flujo de llama.cpp de LoRA de texto ni con el cargador de LoRA GGUF de la app QingKa, que solo soporta LoRA textuales.
- Las imagenes de entrenamiento vienen de ChineseFoodNet, de uso principalmente academico; verificar su licencia antes de uso o redistribucion.
- Licencia del adaptador Apache-2.0, pero los datos y silver labels tienen sus propias restricciones.

## Enlaces

- Hugging Face: https://huggingface.co/yousa0624/qingka-food-vision-2b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B (revision fffbc0d8711cf87df6d1f97938c5e50ef94aadc7)
- Documentacion de entrenamiento y evaluacion: https://github.com/Yousaling0624/qingka/blob/main/tools/food_lora/README.md
- Repositorio QingKa: https://github.com/Yousaling0624/qingka
