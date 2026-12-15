# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un modelo de lenguaje causal de 1.700 millones de parametros (2.031.739.904 pesos en el repositorio) desarrollado por Reaperdoesntrun / Convergent Intelligence LLC: Research Division. Se construye sobre Qwen/Qwen3-1.7B en un pipeline de dos etapas: primero destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct como profesor sobre datos STEM con cadena de pensamiento, y despues un ajuste supervisado (SFT) sobre inferencia logica formal.

El objetivo declarado es activar de forma explicita la estructura latente de razonamiento secuencial, seguimiento de estado y descomposicion composicional que el profesor Coder transfiere durante la destilacion, aplicandola a derivaciones matematicas, fisica, ingenieria y logica proposicional. Es relevante para desarrolladores que buscan un modelo pequeno, desplegable en hardware de consumo o edge, con licencia Apache 2.0 y comportamiento orientado a razonamiento paso a paso en dominios STEM.

El modelo esta etiquetado como text-generation, usa la libreria transformers con pesos en safetensors y declara unicamente el idioma ingles. La longitud de contexto indicada en la model card es de 1024 tokens en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 2.031.739.904 (~2B; 1.7B anunciados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3: transformer causal con Rotary Position Embedding (RoPE) y Grouped Query Attention (GQA), sobre el checkpoint base Qwen/Qwen3-1.7B. El entrenamiento se divide en dos fases. La primera es una destilacion de conocimiento desde el profesor Qwen3-Coder-30B-A3B-Instruct (variante MoE de 30B con 3B activos) sobre 6.122 muestras STEM con cadena de pensamiento procedentes de 12 datasets de 0xZee (fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, matematicas, ingenieria, mecanica clasica, mecanica teorica, calculo avanzado, fisica moderna, fisiologia y biologia molecular). Se usaron 5.815 muestras efectivas, 1 epoca, batch efectivo de 8, learning rate 1.5e-5 a 1e-6 con decaimiento coseno, temperatura T=2.0 y precision bf16.

La funcion de perdida combina dos terminos: entropia cruzada ponderada por prueba (55%, con pesos 2.5x a 1.5x sobre tokens de derivacion) y divergencia KL de destilacion (45%, con T=2.0 y escalado por T²). La segunda fase aplica SFT sobre KonstantinDob/logic_inference_dataset, aproximadamente 54.607 pares instruccion-respuesta derivados de 5.491 problemas unicos de inferencia logica reproducidos del paper LogicInference (Santiago Ontañon, Google Research), con formato LOGICINFERENCEe. Se entreno 1 epoca, batch efectivo de 8, learning rate 5e-6, gradient checkpointing activado y bf16. El formato de entrenamiento de la fase 1 usa la plantilla "Problem / Proof / Final Answer" y el de la fase 2 la plantilla "### Instruction / ### Response".

## Capacidades

- Generacion de texto con razonamiento paso a paso (cadena de pensamiento) en dominios STEM.
- Derivaciones matematicas y fisicas: calculo avanzado, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica clasica y teorica, fisica moderna.
- Razonamiento en ingenieria y ciencias de la vida basicas (fisiologia, biologia molecular).
- Inferencia logica formal: logica proposicional, implicacion logica y reglas de inferencia con formato de inferencia previa y respuesta final.
- Generacion y asistencia de codigo como capacidad heredada del profesor Coder, aunque no es el foco del ajuste.
- Razonamiento multi-paso y seguimiento de estado en problemas secuenciales.
- Conversacion en ingles (etiqueta conversational).
- Capacidades no disponibles: tool calling / function calling no documentado, soporte de agentes no documentado, vision no soportada, audio no soportado, modo thinking explicito no documentado (la model card no menciona etiquetas think).

## Casos de uso

- Tutoria STEM automatizada: el modelo puede resolver problemas de fisica o matematicas mostrando la derivacion completa antes de la respuesta final, gracias al formato de entrenamiento con seccion "Proof" y "Final Answer".
- Generacion de explicaciones para plataformas educativas: util para producir soluciones paso a paso de ejercicios de algebra lineal o ecuaciones diferenciales con 1024 tokens de contexto, suficiente para enunciados y derivaciones de longitud media.
- Verificacion de razonamiento logico en pipelines de evaluacion: el formato LOGICINFERENCEe permite integrarlo como componente que produce inferencias formales sobre premisas antes de emitir una conclusion, util en tareas de validacion de argumentos.
- Asistente de calculo en entornos edge: con ~2B parametros y licencia Apache 2.0, puede desplegarse en portatiles o dispositivos con GPU de consumo para asistencia offline en problemas tecnicos.
- Generacion de borradores de codigo en dominios cientificos: la destilacion desde un profesor Coder le da capacidad para escribir scripts de simulacion o calculo numerico, aunque requiere validacion posterior.
- Prototipado de sistemas de razonamiento multi-paso: su entrenamiento en descomposicion composicional lo hace adecuado como base para experimentos de encadenamiento de pasos en investigacion aplicada.
- Clasificacion y resolucion de problemas de inferencia logica en lotes: puede procesar conjuntos de problemas proposicionales en pipelines de evaluacion o generacion de datasets sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bf16 (2B parametros x 2 bytes) mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 2,5-3 GB y en 4 bits alrededor de 1,5-2 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en bf16; RTX 3060 12GB, RTX 4070, RTX 4090, A100, H100 son suficientes con holgura.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores; en cuantizacion 4 bits puede ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: transformers (soporte nativo segun la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el Hub), llama.cpp y Ollama si se generan conversiones GGUF (no publicadas por el autor), vLLM como alternativa estandar para transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | ~2B (1.7B anunciados) | 1024 tokens (entrenamiento) | Destilacion STEM + SFT inferencia logica | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Qwen/Qwen3-1.7B (base) | 1.7B | Contexto nativo de Qwen3 (no detallado aqui) | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B totales, 3B activos (MoE) | no disponible en esta ficha | Codigo y razonamiento | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en esta ficha | Destilacion de razonamiento | MIT (segun publicacion del modelo) | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se dispone de resultados de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con datos STEM en ingles y logica formal, el modelo puede mostrar sesgos de dominio y un comportamiento pobre fuera de esos ambitos.
- Riesgo de alucinacion: presente como en cualquier modelo de 2B; las derivaciones pueden contener errores plausibles, especialmente en problemas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto: la model card indica 1024 tokens de entrenamiento, lo que restringe tareas que requieran contexto largo; no se garantiza el comportamiento mas alla de esa longitud.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (0xZee y KonstantinDob/logic_inference_dataset) y del modelo base Qwen3-1.7B.
- Caveats para produccion: el modelo es un ajuste experimental de un autor individual con 1 like y ~2.883 descargas en el momento de la consulta; no hay evaluaciones publicadas, no se documentan cuantizaciones listas para usar y no se detalla soporte de tool calling ni de agentes.
- El formato de entrenamiento de la fase 2 ("### Instruction / ### Response") y el de la fase 1 ("Problem / Proof / Final Answer") difieren; en produccion conviene respetar la plantilla esperada para cada tipo de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- Perfil del autor de datasets STEM: https://huggingface.co/0xZee
- Organizacion: https://convergentintel.com
