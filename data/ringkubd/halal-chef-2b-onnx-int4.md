# ringkubd/halal-chef-2b-onnx-int4

## Resumen

HalalChef-2B-ONNX-INT4 es un modelo de generacion de texto en espanol (en realidad multilingue, con ingles, bengali, arabe, urdu e indonesio) afinado por el usuario ringkubd a partir de Qwen/Qwen3.5-2B y exportado a ONNX en cuantizacion INT4 para inferencia en CPU en dispositivos Android. Su proposito es actuar como asistente culinario halal offline, generando recetas estructuradas, sustituciones de ingredientes halal y planes de comidas para Suhoor e Iftar.

El modelo parte de Qwen3.5-2B en modo no-thinking con el codificador de vision congelado, y se ha ajustado mediante LoRA (r=32, alpha=64) sobre un dataset de 52.727 recetas verificadas halal, destiladas originalmente de Qwen/Qwen3-14B y filtradas con un lexico halal estricto en cinco idiomas. El resultado se empaqueta en un unico grafo ONNX INT4 de aproximadamente 1,2 GB, pensado para ejecutarse con onnxruntime-genai 0.20.0 en arm64-v8a con paginas de 16 KB.

Su relevancia actual radica en que demuestra un caso de uso muy concreto de IA en el borde (edge AI): un asistente de dominio especializado, con salvaguardas de contenido (filtro halal en entrenamiento y guardia de salida en produccion), que cabe en un movil de gama media y funciona sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B (con proyecciones GatedDeltaNet segun la model card) |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (CPU ONNX, int4_accuracy_level=4) |
| Idiomas soportados | en, bn, ar, ur, id |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data) con onnxruntime-genai |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B, un transformer de 2.000 millones de parametros en modo no-thinking, con el codificador de vision congelado durante el ajuste. El afinado se realizo con LoRA de rango 32 (lora_alpha=64, lora_dropout=0.05) aplicado a las proyecciones de atencion de texto, MLP y GatedDeltaNet. El entrenamiento duro 1,0 epoca (1.648 pasos) con batch efectivo de 32, learning rate 2e-4 con scheduler coseno, 100 pasos de warmup y precision bf16 sobre una NVIDIA A100-SXM4-80GB.

El dataset de entrenamiento contiene 52.727 ejemplos de train, 1.087 de validacion y 543 de test, todos ellos recetas verificadas como halal y curadas a partir de 100.000 destilaciones de Qwen/Qwen3-14B mediante un filtro lexico multilingue (HalalFilter) que bloquea cerdo, manteca, alcohol, vinos de cocina (mirin, angciu, sake) y gelatina no halal, permitiendo terminos seguros como ginger ale, beef bacon, agar-agar o alcohol-free. La perdida final de train/eval fue 0,3349 / 0,3296 y la precision de token en evaluacion del 89,4%.

## Capacidades

- Generacion de texto conversacional en cinco idiomas: ingles, bengali, arabe, urdu e indonesio.
- Generacion de recetas halal estructuradas (ingredientes, pasos, tiempos).
- Sugerencia de sustituciones de ingredientes no halal por alternativas halal.
- Planificacion de comidas para Suhoor e Iftar.
- Modo no-thinking: la plantilla de chat emplea etiquetas think vacias, sin razonamiento extendido.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad de vision no disponible (el codificador de vision se congela y no se expone en la exportacion ONNX).

## Casos de uso

- Asistente culinario offline en Android: la aplicacion Halal Chef AI ejecuta el modelo en el propio dispositivo sin conexion, generando recetas en cinco idiomas con un paquete de 1,2 GB que cabe en un movil de gama media con 5,5 GB de RAM.
- Generacion de recetas halal estructuradas: el modelo produce recetas completas con ingredientes y pasos, util para aplicaciones de cocina que necesitan formato consistente y verificable.
- Sustituciones de ingredientes: dado un ingrediente no halal (por ejemplo, vino de cocina o gelatina), el modelo propone alternativas halal validas, apoyandose en el filtro halal usado durante el entrenamiento.
- Planificacion de menus de Ramazan: generacion de planes de Suhoor e Iftar adaptados a idioma y preferencias, con la garantia de que las recetas cumplen el filtro halal.
- Integracion en apps de salud y nutricion para comunidades musulmanas: el modelo puede generar recetas altas en proteina o bajas en calorias respetando restricciones halal, como muestra el ejemplo de la model card (receta de Suhoor con huevos y avena en 15 minutos).
- Despliegue en kioscos o dispositivos sin conectividad: al ser ONNX INT4 sobre CPU, puede ejecutarse en dispositivos arm64 sin GPU, util en entornos con conectividad limitada.
- Prototipado de asistentes de dominio con salvaguardas: sirve como referencia para afinar modelos pequenos con filtros de contenido estrictos y guardias de salida en produccion (HalalOutputGuard).

## Benchmarks y rendimiento

Evaluacion sobre 543 recetas de test reservadas:

| Metrica | Resultado |
|---|---|
| Halal Pass Rate | 100,0% (543/543) |
| Language Match | 100,0% (543/543) |
| Structure Completeness | 97,42% (529/543) |
| Final Train / Eval Loss | 0,3349 / 0,3296 |
| Eval Token Accuracy | 89,4% |
| Throughput A100 (BF16 merged, vLLM 0.35.0) | 11.832,66 tok/s |

Desglose por idioma:

| Idioma | Muestras de test | Halal Pass | Language Match | Structure Completeness |
|---|---|---|---|---|
| Ingles (en) | 116 | 100,0% | 100,0% | 100,0% (116/116) |
| Bengali (bn) | 136 | 100,0% | 100,0% | 95,59% (130/136) |
| Arabe (ar) | 102 | 100,0% | 100,0% | 99,02% (101/102) |
| Urdu (ur) | 136 | 100,0% | 100,0% | 94,85% (129/136) |
| Indonesio (id) | 53 | 100,0% | 100,0% | 100,0% (53/53) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB de almacenamiento libre y 5,5 GB de RAM recomendados en dispositivo (modelo INT4 de 1,2 GB en disco).
- GPU recomendadas: no aplica para el despliegue objetivo (CPU arm64); para el ajuste se uso una NVIDIA A100-SXM4-80GB en bf16.
- Cabe en GPU de consumo: si, el modelo base de 2B en INT4 puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 o superiores) mediante backends compatibles, aunque la exportacion publicada esta orientada a CPU ONNX.
- Opciones de despliegue: onnxruntime-genai 0.20.0 (Python y Android arm64-v8a con paginas de 16 KB); el modelo base Qwen3.5-2B puede servirse con vLLM 0.35.0 en BF16 (throughput medido de 11.832,66 tok/s en A100).
- Latencia y throughput: no se documenta latencia en dispositivo; el throughput en A100 BF16 es de 11.832,66 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HalalChef-2B-ONNX-INT4 | 2B | no disponible | Apache 2.0 | ONNX INT4 | Afinado para cocina halal, 5 idiomas, offline Android |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | safetensors | Modelo generalista sin especializacion culinaria ni filtro halal |
| Qwen/Qwen3-14B (profesor de destilacion) | 14B | no disponible | no disponible | safetensors | Usado para destilar el dataset de entrenamiento; mayor coste de inferencia |

No se dispone de datos comparativos de benchmarks frente a otros asistentes culinarios especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta afinado exclusivamente en cocina halal; fuera de ese dominio su calidad puede degradarse respecto al modelo base.
- Riesgo de alucinacion: al ser un modelo de 2B y haber sido ajustado con LoRA sobre un dataset especifico, puede inventar ingredientes o pasos; la model card recomienda verificar etiquetas de certificacion halal locales en ingredientes envasados, quesos (cuajo) y salsas.
- Limitaciones de idioma: solo se documentan en, bn, ar, ur e id; el rendimiento en espanol u otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para usos alimentarios criticos.
- Caveat de produccion: la salvaguarda halal se aplica en el filtro de entrenamiento y en una guardia de salida en la app Android (HalalOutputGuard); si se despliega el modelo fuera de esa app, conviene reimplementar una verificacion de salida equivalente.
- El modelo se distribuye en modo no-thinking; no se ofrece razonamiento extendido.
- El tamano del repo (1,3 GB) y los requisitos de 5,5 GB de RAM pueden ser limitantes en dispositivos de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/ringkubd/halal-chef-2b-onnx-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor de destilacion: https://huggingface.co/Qwen/Qwen3-14B
- Libreria de inferencia: onnxruntime-genai (version 0.20.0)
