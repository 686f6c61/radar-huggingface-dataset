# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un modelo de generacion de texto derivado mediante ajuste fino de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division. Se presenta como un modelo orientado a razonamiento ("reasoning") y conversacion, entrenado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, lo que sugiere un ajuste fino con preferencias (DPO) para alinear el estilo de respuesta con preferencias humanas.

El modelo parte de la arquitectura Qwen2 de 0,5B de parametros (494.032.768 parametros totales segun metadatos del Hub), lo que lo situa en la categoria de modelos muy pequenos, aptos para ejecucion en CPU o GPU de consumo. Su relevancia practica radica en su tamano reducido y en su compatibilidad con el ecosistema transformers y text-generation-inference, lo que facilita su despliegue en entornos con recursos limitados.

La informacion publicada por el autor es escasa en cuanto a datos de entrenamiento, licencia e idiomas soportados, y la model card dedica gran parte de su contenido a material promocional del portafolio del autor y a marcos teoricos propios (Discrepancy Calculus) en lugar de especificaciones tecnicas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF en este repo) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. No se documentan modificaciones arquitectonicas respecto al modelo base. El ajuste fino se realizo, segun los metadatos, sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, lo que indica un proceso de optimizacion con preferencias (DPO) orientado a mejorar la naturalidad y el estilo conversacional de las respuestas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo fases adicionales de SFT o RLHF. La model card menciona el marco "Discrepancy Calculus" y conceptos como "Ghost Imprinting" y "Jump Sets", pero no aporta hiperparametros, curvas de entrenamiento ni detalles reproducibles del procedimiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (idiomas no confirmados oficialmente).
- Razonamiento basico y respuestas de estilo "thinking" segun la orientacion del autor, aunque no se documenta un modo de razonamiento explicito con etiquetas think.
- Capacidad de seguir instrucciones heredada de Qwen2.5-0.5B-Instruct.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede ejecutarse en una unica GPU de consumo o incluso en CPU, lo que permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Clasificacion y etiquetado de texto ligero: al ser un modelo de 0,5B, es adecuado para tareas de extraccion de entidades o categorizacion en lotes donde la latencia y el coste importan mas que la precision maxima.
- Generacion de respuestas en entornos embebidos o edge: su tamano reducido permite desplegarlo en dispositivos con poca memoria (menos de 2 GB en cuantizacion de 8 bits) para asistentes offline.
- Filtrado y moderacion preliminar: puede actuar como primera capa de cribado de contenido antes de pasar a un modelo mayor, reduciendo costes en pipelines de moderacion.
- Educacion y demostraciones: util como modelo didactico para explicar tecnicas de ajuste fino con DPO sobre modelos pequenos de la familia Qwen2.
- Investigacion sobre alineacion y preferencias: el uso del dataset Human-Like-DPO-Dataset lo hace interesante para estudiar el efecto del DPO en modelos de menos de 1B de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros x 2 bytes), unos 0,5 GB en cuantizacion de 8 bits y unos 0,3 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3050, RTX 4060, GTX 1660 y similares. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; no se publican variantes GGUF en este repositorio, aunque podrian generarse con herramientas estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepReasoning_1R | 494M | No disponible | No disponible | Hugging Face (2.160 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | Apache 2.0 (segun documentacion de Qwen2.5) | Hugging Face |
| SmolLM2-360M-Instruct | 362M | 8.192 tokens (segun documentacion de SmolLM2) | Apache 2.0 (segun documentacion de SmolLM2) | Hugging Face |

DeepReasoning_1R comparte arquitectura y tamano con Qwen2.5-0.5B-Instruct, del que deriva. Frente al modelo base, la diferencia principal es el ajuste fino con DPO sobre Human-Like-DPO-Dataset, aunque no se aportan benchmarks que cuantifiquen la mejora. La licencia del modelo derivado no esta declarada, lo que introduce incertidumbre frente a la licencia Apache 2.0 del modelo original.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct, probablemente hereda los sesgos del modelo base.
- Riesgo de alucinacion: elevado por su tamano reducido (0,5B) y por la ausencia de benchmarks que validen su fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido.
- Caveats para produccion: la model card contiene principalmente material promocional del portafolio del autor y marcos teoricos no verificados; no se aportan datos de entrenamiento, hiperparametros ni evaluaciones. La ausencia de variantes cuantizadas publicadas y de documentacion tecnica solida recomienda precaucion antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- DOI Structure Over Scale: https://doi.org/10.57967/hf/8165
- DOI Discrepancy Calculus: https://doi.org/10.57967/hf/8194
