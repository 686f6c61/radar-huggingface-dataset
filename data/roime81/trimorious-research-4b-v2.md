# roime81/trimorious-research-4B-v2

## Resumen

Trimorious 2.0 es un adaptador LoRA experimental de tipo PEFT orientado a tareas de investigación científica, desarrollado por el usuario roime81 y publicado bajo licencia Apache-2.0. No se distribuye como un modelo completo, sino como un conjunto de pesos de adaptador (0,1 GB) que debe cargarse sobre la revisión exacta del modelo base Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c01a7cc42f958dc650907174af0554`). El modelo base aporta la arquitectura transformer densa de 4 mil millones de parámetros y la ventana de contexto de la familia Qwen3, mientras que el adaptador añade un ajuste fino muy acotado sobre un corpus sintético revisado por humanos.

El problema que aborda es la adaptación de bajo coste de un modelo instruct de tamaño medio a dominios científicos concretos, empleando QLoRA en 4 bits NF4 con cálculo en FP16 y pérdida restringida a los turnos del asistente. El corpus de entrenamiento es deliberadamente pequeño: 288 ejemplos de entrenamiento y 36 de validación, sin propuestas de profesor ni trazas de herramientas, y sin fases posteriores de DPO o GRPO.

Su relevancia actual es limitada y de carácter exploratorio: las métricas publicadas muestran mejoras marginales sobre el modelo base (69,32 % frente a 69,09 % en el benchmark sintético D07, y 78,00 % frente a 75,00 % en la confirmación fresca de 100 tareas), con una aceptación por rúbrica humana idéntica al 100 %. Es, por tanto, un artefacto de investigación reproducible solo de forma parcial, útil como referencia metodológica más que como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base Qwen3-4B-Instruct-2507); adaptador LoRA/PEFT |
| Parametros totales | 4B en el modelo base; el adaptador LoRA se distribuye como pesos adicionales (tamaño de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la determina el modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA con cálculo FP16; el adaptador se distribuye en safetensors. No se documentan cuantizaciones GGUF/AWQ/GPTQ del conjunto adaptador+base |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros de la familia Qwen3 en su variante instruct con fecha de corte 2507. El ajuste se realizó con QLoRA: cuantización del modelo base en 4 bits NF4, cálculo en FP16, y aplicación de la pérdida únicamente sobre los tokens generados por el asistente (assistant-only loss), lo que concentra el aprendizaje en las respuestas y evita penalizar el formato del prompt.

El corpus de entrenamiento es un conjunto sintético acotado por plantilla y revisado por humanos, con 288 muestras de entrenamiento y 36 de validación. La model card especifica que no se emplearon propuestas de profesor ni trazas de herramientas para el SFT, y que no hubo fases de DPO ni GRPO. El adaptador v1 original permanece sin cambios. No se documentan innovaciones arquitectónicas propias (decodificación especulativa, atención lineal u otras); todas las capacidades estructurales provienen del modelo base.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de dominio científico, con especialización estrecha hacia el formato del corpus de entrenamiento.
- Razonamiento de un solo turno o multiturno dentro de los límites del modelo base.
- Redacción y estructuración de contenido técnico y científico según la plantilla usada en el ajuste.
- Herencia de las capacidades generales de Qwen3-4B-Instruct-2507 (código, matemáticas básicas, instrucciones), aunque no reforzadas por el adaptador.
- Soporte de tool calling: no entrenado ni certificado por el adaptador; solo el que aporte el modelo base de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no disponibles como capacidad nueva del adaptador.
- Capacidades multilingües: no declaradas; dependen íntegramente del modelo base.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Prototipado de asistentes de investigación: cargar el adaptador sobre Qwen3-4B-Instruct-2507 para generar borradores de resúmenes o fichas técnicas siguiendo la plantilla científica del corpus, con verificación humana posterior obligatoria.
- Estudio metodológico de QLoRA: usar el par base+adaptador como caso de referencia para analizar el efecto de un corpus sintético de 288 muestras sobre un modelo instruct de 4B, comparando las métricas D07 y de confirmación fresca.
- Generación de borradores de secciones experimentales: el adaptador puede producir texto estructurado de métodos y resultados que el investigador revisa y corrige, aprovechando el ajuste al estilo del corpus.
- Evaluación de robustez de adaptadores pequeños: emplear el modelo en pruebas internas de regresión para medir cuánto degrada o mejora un LoRA de bajo rango las respuestas del base en tareas fuera de dominio.
- Docencia y demostraciones: desplegar el adaptador en un cuaderno con GPU para ilustrar el flujo completo de QLoRA, carga de PEFT y evaluación con rúbrica humana.
- Filtrado y clasificación preliminar de textos científicos: usar el modelo para etiquetar o resumir pasajes antes de una revisión experta, aceptando que la precisión medida es solo marginalmente superior al base (69,32 % frente a 69,09 % en D07).
- No recomendado para atención al cliente, producción crítica ni pipelines autónomos: la model card excluye explícitamente su uso como evidencia única en contextos científicos, clínicos, de ingeniería o de seguridad.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador Trimorious 2.0 | Notas |
|---|---|---|---|
| D07 objective accuracy (880 tareas) | 69,09 % | 69,32 % | Benchmark sintético, no independiente; preguntas no públicas |
| Confirmación fresca (100 tareas) | 75,00 % | 78,00 % | Alcance limitado según la model card |
| Aceptación por rúbrica humana | 100,00 % | 100,00 % | Sin diferencia entre base y adaptador |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los datos de latencia, incertidumbre y puntuaciones por familia se remiten a `benchmark_summary.json`, no incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en FP16 requiere aproximadamente 8-9 GB; en 4 bits (NF4) alrededor de 3-4 GB, más el pequeño overhead del adaptador LoRA (0,1 GB).
- GPU recomendadas: A100 o H100 para despliegues con concurrencia; RTX 4090, RTX 3090 o L40S para inferencia individual en FP16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores con cuantización de 4 bits; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: transformers + PEFT (flujo indicado en `inference.py`), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama solo si se fusionan los pesos y se convierten a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles; la model card remite a `benchmark_summary.json` para datos de latencia.
- Requisito explícito: GPU compatible con CUDA y dependencias de PyTorch compatibles según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Trimorious 2.0 (este) | 4B (base) + adaptador LoRA | no disponible | Apache-2.0 | safetensors (PEFT) | Experimental, corpus de 288 muestras, métricas marginales sobre el base |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la información | Apache-2.0 | safetensors | Modelo base; capacidades generales e instruct sin especializar |
| Trimorious v1 | 4B (base) | no disponible | Apache-2.0 (según repo) | safetensors (PEFT) | Versión anterior, sin cambios según la model card |
| Otros adaptadores QLoRA científicos sobre modelos de 4B | variable | depende del base | variable | safetensors (PEFT) | No disponible una comparación cuantitativa directa en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental y de ajuste estrecho: puede alucinar o regresar en problemas no vistos, según advierte la propia model card.
- El benchmark D07 es sintético y no independiente; la confirmación fresca y la revisión humana tienen alcance limitado, por lo que las mejoras medidas no deben extrapolarse.
- No debe usarse como única evidencia en contextos científicos, clínicos, de ingeniería o de seguridad crítica; es obligatorio verificar cálculos, fuentes y supuestos de forma independiente.
- El tool calling nativo no ha sido entrenado ni certificado por el adaptador; cualquier uso de herramientas depende del modelo base y no está validado.
- Los datos de entrenamiento y los artefactos de revisión privada no se distribuyen, de modo que la reproducción independiente completa requiere acceso autorizado.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible; se heredan los del modelo base.
- Requiere cargar la revisión exacta del modelo base (`cdbee75f17c01a7cc42f958dc650907174af0554`); usar otra revisión puede invalidar el adaptador.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de validación en producción y las advertencias de la model card desaconsejan su despliegue sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/roime81/trimorious-research-4B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del modelo base (revisión usada): commit `cdbee75f17c01a7cc42f958dc650907174af0554`
- Script de inferencia: `inference.py` en el repositorio del adaptador
- Resumen de benchmarks: `benchmark_summary.json` en el repositorio del adaptador
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
