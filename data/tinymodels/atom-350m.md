# TinyModels/Atom-350M

## Resumen

Atom-350M es un ajuste fino (fine-tune) del modelo SmolLM2-360M-Instruct de Hugging Face, publicado por la comunidad TinyModels. Se trata de un modelo de lenguaje conversacional de tamano muy reducido (360 millones de parametros, etiquetado como 350M por el autor) orientado a generacion de texto en ingles, con arquitectura transformer de tipo Llama y licencia Apache 2.0.

El modelo parte de SmolLM2-360M-Instruct y se ha ajustado con QLoRA en 4 bits (rango 16, una epoca) sobre un subconjunto del dataset SmolTalk (smol-magpie-ultra), entrenado en una unica GPU Kaggle T4. El autor lo describe explicitamente como un ajuste ligero: la mayor parte del conocimiento proviene del modelo base.

Su relevancia practica reside en su huella minima: con 724 MB en FP16 puede ejecutarse en un portatil o incluso en CPU, lo que lo hace util para prototipado rapido, pruebas de pipelines conversacionales y entornos con recursos muy limitados. No obstante, el alcance de la mejora sobre el modelo base no esta documentado con evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360M (etiquetado como 350M por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits durante el entrenamiento; pesos publicados en safetensors (FP16, 724 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Atom-350M hereda la arquitectura transformer decoder-only de SmolLM2-360M-Instruct, un modelo denso de 360 millones de parametros disenado por Hugging Face para ejecucion en dispositivos modestos. El ajuste se realizo con QLoRA en 4 bits, rango 16, durante 1 epoca, sobre un subconjunto del dataset SmolTalk (concretamente smol-magpie-ultra), y se llevo a cabo en una sola GPU Kaggle T4.

No se documenta el numero de tokens de entrenamiento del ajuste, la composicion exacta del subconjunto utilizado, ni si hubo etapas adicionales de RLHF o DPO. El autor indica que se trata de un ajuste ligero y que la mayor parte del conocimiento del modelo procede del modelo base. No se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto conversacional en ingles: responde preguntas, explica conceptos y mantiene conversaciones basicas.
- Formato de chat mediante plantilla de chat (apply_chat_template) con roles user/assistant.
- Razonamiento basico y explicaciones sencillas, limitado por el tamano del modelo.
- Capacidades multilingues: solo ingles segun la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo puede gestionar dialogos basicos en ingles con plantilla de chat, lo que permite validar interfaces y flujos conversacionales en un portatil antes de migrar a modelos mayores.
- Pruebas de pipelines de inferencia: por su tamano (724 MB en FP16) es adecuado para verificar integraciones con transformers, text-generation-inference o endpoints compatibles sin consumir recursos de GPU dedicada.
- Educacion y demostraciones: sirve para explicar el funcionamiento de un ajuste QLoRA y de un modelo instruct en charlas o talleres, ya que puede entrenarse y ejecutarse en hardware de consumo.
- Generacion de texto auxiliar en entornos embebidos: en aplicaciones donde no hay GPU y el presupuesto de memoria es minimo, puede generar respuestas cortas o resumenes simples en ingles.
- Filtrado y clasificacion ligera de texto: con prompts adecuados puede usarse para tareas de etiquetado simple o generacion de respuestas plantilla en pipelines de bajo coste.
- Base para nuevos ajustes comunitarios: al estar bajo Apache 2.0 y ser pequeno, es una base practica para experimentos de fine-tuning adicionales con QLoRA en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16 (724 MB de pesos); en cuantizacion de 8 bits o 4 bits (si se genera con herramientas externas) podria reducirse a unos 0,4 GB o 0,2 GB respectivamente, aunque no se proporcionan pesos GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor lo entreno en una Kaggle T4. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), y en portatiles.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles. No se confirma disponibilidad de pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Atom-350M | 360M | No disponible | Apache 2.0 | Fine-tune QLoRA de SmolLM2-360M-Instruct sobre SmolTalk |
| SmolLM2-360M-Instruct | 360M | No disponible en la ficha | Apache 2.0 | Modelo base de Hugging Face; conocimiento principal del que parte Atom-350M |
| SmolLM2-135M-Instruct | 135M | No disponible en la ficha | Apache 2.0 | Alternativa aun mas pequena de la misma familia, menor capacidad |
| Qwen2.5-0.5B-Instruct | ~500M | No disponible en la ficha | Apache 2.0 | Alternativa multilingue de mayor tamano, no comparada con datos en esta ficha |

La comparativa se limita a modelos de la misma familia y escala; no hay datos de rendimiento publicados para Atom-350M que permitan establecer diferencias cuantitativas frente a estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades en castellano u otros idiomas.
- Al ser un ajuste ligero de 1 epoca sobre un modelo de 360M, la mejora respecto al modelo base no esta cuantificada y el riesgo de alucinacion es alto en preguntas factuales.
- Capacidad de razonamiento, matematicas y codigo muy limitada por el tamano del modelo.
- No se documenta la longitud de contexto soportada; conviene asumir contextos cortos y probar antes de usarlo en produccion.
- No hay soporte documentado de tool calling ni de flujos de agentes.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y el dataset tienen sus propias condiciones que conviene revisar.
- El repositorio ocupa 3,6 GB pese a que los pesos en FP16 son de 724 MB, lo que sugiere artefactos adicionales (checkpoints de entrenamiento u otros ficheros); conviene revisar el contenido antes de descargarlo en entornos con espacio limitado.
- No se han publicado evaluaciones ni benchmarks; no se recomienda su uso en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TinyModels/Atom-350M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
