# tirab/medgemma2-e4b-ctg-v2

## Resumen

MedGemma 2 E4B-CTG v2 es un ajuste fino experimental de tipo QLoRA sobre `tirab/medgemma2-e4b-ctg`, que a su vez deriva de `google/medgemma-2-E4B-it`. Lo desarrolla Avi Barit (Universidad de Witwatersrand, Johannesburgo) y su proposito es el analisis de cardiotocografias (CTG), es decir, tiras de monitorizacion fetal intraparto, a partir de imagenes de texto e imagen. El modelo explora el entrenamiento conjunto de una cuarta clase de abstención a nivel de VLM (`Uninterpretable_Retake_Required`), junto con tiras rectificadas de dominio telefonico y un sobremuestreo x2 de casos patologicos intraparto.

La relevancia de esta version es que documenta un ablacion cientifica: consigue cero alucinaciones (0/12) en fotos deterioradas y una especificidad del 100 % en casos normales, pero a costa de una deriva en la sensibilidad anormal (del 100 % al 90 %). El autor recomienda explicitamente no usar esta version como release de produccion, sino la pila modular formada por `ctg-photo-unet-mlx` (TinyCTGUNet v3) y `medgemma2-e4b-ctg` (v1).

El modelo tiene 7.941.100.832 parametros reales en safetensors (pesos en bfloat16, repositorio de 15,9 GB), pipeline `image-text-to-text`, licencia HAI-DEF y solo idioma ingles. Es, por tanto, una pieza de investigacion clinica con decision humana en el bucle, no un producto listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 / MedGemma 2 E4B; detalles internos de atencion no disponibles |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16; el autor evalua en MLX 4-bit; no se listan otros formatos |
| Idiomas soportados | en (ingles) |
| Licencia | other / health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre `google/medgemma-2-E4B-it` (familia Gemma 4), con capacidad de procesar imagen y texto y generar respuestas conversacionales. El ajuste se realizo como QLoRA con warm start desde `tirab/medgemma2-e4b-ctg` (v1), es decir, no parte del modelo base original sino de la version ya especializada en CTG. La innovacion principal es el entrenamiento conjunto de una cuarta clase de abstención (`Uninterpretable_Retake_Required`) directamente en el VLM, en lugar de delegar la deteccion de imagenes no interpretables a un modulo externo.

El dataset de entrenamiento combina tiras rectificadas de dominio telefonico (correccion optica de fotos) y un sobremuestreo x2 de casos patologicos intraparto dificiles. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. La evaluacion se realizo en MLX 4-bit sobre Apple M5, con latencia media de 10,60 s por tira.

## Capacidades

- Interpretacion de imagenes de cardiotocografia (CTG) y clasificacion en tres clases (normal, sospechoso, patologico) mas una clase de abstención.
- Deteccion nativa de imagenes no interpretables: 11 de 12 fotos deterioradas se marcan explicitamente como `uninterpretable`, con 0/12 alucinaciones.
- Generacion de texto conversacional en ingles sobre el contenido de la imagen.
- Razonamiento clinico basico orientado a cribado de sufrimiento fetal.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni vision general fuera del dominio CTG.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Cribado de CTG en investigacion clinica: el modelo clasifica tiras en tres clases y puede usarse para evaluar sensibilidad de deteccion de patrones patologicos en cohortes retrospectivas, con revision humana obligatoria.
- Filtro de calidad de imagen en pipelines de telemedicina obstetrica: la clase nativa `uninterpretable` permite descartar fotos de tiras mal capturadas antes de enviarlas a un especialista, reduciendo falsos diagnosticos.
- Evaluacion comparativa de estrategias de abstención: sirve como referencia para estudiar si conviene integrar la abstención en el VLM o mantenerla modular en un modulo optico separado (TinyCTGUNet v3).
- Docencia y formacion de matronas y obstetras: el modelo puede generar descripciones textuales de tiras y justificar la clasificacion, util como material de apoyo supervisado.
- Investigacion sobre sesgos y robustez en IA medica: el par v1/v2 permite analizar el trade-off entre especificidad y sensibilidad al introducir clases de abstención.
- Prototipado de asistentes de decision clinica en entornos con recursos limitados: su tamano (~8.000 millones de parametros) y la evaluacion en MLX 4-bit sobre Apple M5 lo hacen viable en hardware de consumo para pruebas.
- Analisis de cohortes CTU-UHB: el autor reporta resultados sobre 12 tiras cuarentenadas con pH de cordon, lo que permite reproducir experimentos de validacion externa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (ablacion v1 vs v2, MLX 4-bit sobre Apple M5):

| Metrica | v1 (`medgemma2-e4b-ctg`) | v2 (esta version) |
|---|---|---|
| Exactitud 3 clases en madres no vistas (n=60) | 88,3 % (53/60) | 83,3 % (50/60) |
| Kappa de Cohen ponderada cuadratica | 0,920 | 0,872 |
| Sensibilidad de cribado anormal | 100,0 % (40/40) | 90,0 % (36/40) |
| Recall patologico / PPV | 80,0 % (16/20) / 100 % | 70,0 % (14/20) / 100 % |
| Especificidad normal | 90,0 % (18/20) | 100,0 % (20/20) |
| 12 tiras CTU-UHB con pH de cordon | 100,0 % (12/12) | 83,3 % (10/12) |
| Abstención nativa en 12 fotos deterioradas | Gestionada por TinyCTGUNet v3 externo | 0/12 alucinaciones (11/12 `uninterpretable`) |
| Latencia media (MLX 4-bit, Apple M5) | 14,63 s/tira | 10,60 s/tira |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache; se recomienda 24 GB o mas.
- En cuantizacion 4-bit (MLX), el modelo cabe en GPUs de consumo con 8-12 GB, como RTX 3060 Ti, RTX 4060 Ti o RTX 4070; el autor lo evalua en Apple M5 con MLX 4-bit.
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB, L40S, RTX 4090 (24 GB, justo).
- Opciones de despliegue: transformers (formato publicado), MLX (evaluado por el autor), llama.cpp y Ollama si se generan GGUF (no publicados), vLLM y TGI para serving en bf16.
- Latencia reportada: 10,60 s por tira en MLX 4-bit sobre Apple M5; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tirab/medgemma2-e4b-ctg-v2` (este) | 7.941.100.832 | no disponible | CTG + abstención nativa | HAI-DEF | Hugging Face |
| `tirab/medgemma2-e4b-ctg` (v1) | no disponible (mismo base) | no disponible | CTG, abstención modular externa | HAI-DEF | Hugging Face |
| `tirab/medgemma2-e4b-ctg-mlx-4bit` | ~8.000 millones (4-bit) | no disponible | CTG, cuantizado MLX | HAI-DEF | Hugging Face |
| `tirab/ctg-photo-unet-mlx` (TinyCTGUNet v3) | no disponible (UNet pequena) | no aplica | Rectificacion optica + gate de abstención | no disponible | Hugging Face |
| `google/medgemma-2-E4B-it` | ~8.000 millones | no disponible | VLM medico general | HAI-DEF | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental de investigacion: el propio autor recomienda no usarlo como release de produccion clinica.
- Deriva de sensibilidad: la sensibilidad anormal cae del 100 % (v1) al 90 % (v2), con recall patologico del 70 % frente al 80 % de v1.
- Solo ingles: no soporta castellano ni otros idiomas.
- Dominio muy estrecho: entrenado exclusivamente para CTG; no debe usarse para otras modalidades medicas.
- Riesgo de alucinacion en imagenes fuera de distribucion, aunque en el conjunto de 12 fotos deterioradas la abstención funciono (11/12 explicitas).
- Licencia HAI-DEF con terminos especificos de Google: revisar restricciones de uso comercial y clinico antes de cualquier despliegue.
- Requiere decision humana en el bucle: no es un dispositivo medico ni sustituye el juicio clinico.
- Sin datos publicados sobre sesgos demograficos, contexto maximo ni composicion exacta del dataset de entrenamiento.
- Tamano de repositorio de 15,9 GB, lo que complica el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/medgemma2-e4b-ctg-v2
- Modelo base v1: https://huggingface.co/tirab/medgemma2-e4b-ctg
- Version MLX 4-bit de v1: https://huggingface.co/tirab/medgemma2-e4b-ctg-mlx-4bit
- Modulo optico y gate de abstención: https://huggingface.co/tirab/ctg-photo-unet-mlx
- Modelo original de Google: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- ORCID del autor: https://orcid.org/0009-0007-2967-4825
