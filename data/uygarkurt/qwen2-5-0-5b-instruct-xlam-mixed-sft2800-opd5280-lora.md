# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd5280-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd5280-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador especializa al modelo base en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se distribuye como pesos PEFT en formato safetensors y requiere cargarse sobre el modelo base original.

El entrenamiento combina dos fases: primero 2.800 actualizaciones de supervised fine-tuning (SFT) sobre el dataset uygarkurt/xlam-tool-calling-mixed, y despues 5.280 actualizaciones de on-policy distillation (OPD) usando como profesor congelado Qwen/Qwen2.5-3B-Instruct. El estudiante aprende de las probabilidades por token del profesor sobre sus propias respuestas generadas. Todo el ciclo de entrenamiento se completo en 2,3 horas segun la model card, lo que sugiere un entorno de GPU de consumo.

El interes del modelo reside en su tamano reducido (0,5B parametros) y en su enfoque experimental: demostrar que la destilacion on-policy puede mejorar el comportamiento de tool calling en modelos pequenos con un coste de computo muy bajo. Es un artefacto de investigacion mas que un modelo listo para produccion, con descargas muy limitadas (42) y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5B (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El adaptador LoRA modifica las capas del modelo base sin alterar su arquitectura. El entrenamiento se realizo en dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed: 2.800 actualizaciones de SFT (0,4 horas) seguidas de 5.280 actualizaciones de OPD (1,9 horas), sumando 2,3 horas de bucle de entrenamiento.

La innovacion principal es la fase de on-policy distillation: el estudiante (0,5B) genera respuestas y aprende de las distribuciones de probabilidad del profesor congelado Qwen2.5-3B-Instruct sobre esos mismos tokens. Segun la model card, el objetivo incluye tanto el tool calling estructurado como la abtencion (rechazar el uso de herramientas cuando ninguna es relevante). No se especifican el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su nombre.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado: emision de llamadas a funciones en formato xLAM, con 66,89% de exactitud en tool-call exacto segun la evaluacion del autor.
- Abtencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando no procede.
- Razonamiento multi-paso limitado, condicionado por el tamano del modelo base.
- No se documentan capacidades de vision, audio ni modo thinking.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Prototipado de agentes de tool calling en local: el adaptador puede cargarse sobre el modelo base en una GPU de consumo para experimentar con pipelines de function calling sin coste de API.
- Investigacion sobre destilacion on-policy: sirve como referencia reproducible para estudiar como la OPD afecta a la precision de llamadas a funciones en modelos pequenos.
- Filtrado de relevancia de herramientas: la capacidad de abtencion entrenada permite usarlo como clasificador previo que decida si una consulta requiere invocar alguna herramienta disponible.
- Educacion y demos: su tamano reducido facilita desplegar ejemplos interactivos de tool calling en notebooks o entornos con recursos limitados.
- Evaluacion comparativa de adaptadores: util como punto de partida para comparar SFT puro frente a SFT+OPD en tareas de function calling.
- Generacion de esqueletos de llamadas a API en ingles: puede producir estructuras JSON de llamadas que luego se validan y ejecutan en un orquestador externo.
- No se recomienda para atencion al cliente en produccion ni para generacion de codigo en pipelines criticos, dado su tamano y sus resultados en MMLU (39,86%) e IFEval (29,76%).

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el adaptador SFT inicial; la segunda es el adaptador SFT+OPD objeto de esta ficha.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 2.800 | 39,80 | 18,40 | 29,57 | 75,88 | 95,76 | 51,76 | 83,33 | 58,83 |
| SFT + OPD 5.280 | 39,86 | 17,80 | 29,76 | 66,89 | 86,84 | 57,46 | 100,00 | 9,98 |

Notas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a subconjuntos de relevancia. IFEval usa exactitud estricta a nivel de prompt.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB; en cuantizacion de 4 bits, por debajo de 1 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers con PEFT, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, vLLM tras fusionar los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta 2,3 horas de entrenamiento total en lo que parece ser una GPU de consumo, lo que sugiere un coste de inferencia muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Si, especializado | no disponible | Hugging Face, 42 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun Qwen) | Generico | Apache 2.0 (segun Qwen) | Amplia |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens (segun Qwen) | Generico | Apache 2.0 (segun Qwen) | Amplia |

La comparativa con el modelo base es la mas relevante: el adaptador mejora BFCL Single-turn FC de 51,76% a 57,46% y la relevancia al 100%, pero degrada xLAM ETC de 75,88% a 66,89% e Irrelevance de 58,83% a 9,98%. No se dispone de datos de otros adaptadores de tool calling comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Solo ingles: la model card declara exclusivamente el idioma en.
- Degradacion en varias metricas tras la fase OPD: xLAM ETC baja 8,99 puntos, xLAM FNA baja 8,92 puntos e Irrelevance cae de 58,83% a 9,98%, lo que indica un posible sobreajuste a la relevancia en detrimento de otras capacidades.
- Riesgo de alucinacion alto: MMLU de 39,86% e IFEval de 29,76% son propios de un modelo de 0,5B, no apto para tareas factuales o de instrucciones complejas.
- Contexto de evaluacion limitado a 640 tokens de prompt en las pruebas xLAM, con 743 ejemplos omitidos.
- Es un adaptador, no un modelo autonomo: requiere cargarse sobre Qwen/Qwen2.5-0.5B-Instruct.
- Sin datos de sesgos, seguridad ni evaluaciones de robustez en la informacion disponible.
- Uso previsto de investigacion: descargas muy bajas y ausencia de validacion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd5280-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
