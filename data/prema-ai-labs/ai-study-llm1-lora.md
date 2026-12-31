# prema-ai-labs/ai-study-llm1-lora

## Resumen

`ai-study-llm1-lora` es un adaptador LoRA sobre TinyLlama-1.1B-Chat-v1.0 desarrollado por Prema AI Labs (Coimbatore, India) como prototipo de la version 0.1 de una pipeline de ajuste fino orientada a un asistente de estudio. El adaptador se publica en formato PEFT y demuestra el flujo completo de entrenamiento LoRA, serializacion PEFT, fusion con el modelo base y conversion a GGUF, no un modelo final listo para uso productivo.

El modelo base es TinyLlama-1.1B-Chat-v1.0, un transformer causal de 1.100 millones de parametros y 22 capas con dimension oculta de 2048. El adaptador anade 4.517.152 bytes (4,31 MB) de pesos LoRA sobre las proyecciones `q_proj` y `v_proj` con rango 8, lo que supone un numero muy bajo de parametros entrenables. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

Su relevancia ahora es, sobre todo, metodologica: sirve como ejemplo reproducible de una pipeline de ajuste fino con PEFT sobre un modelo pequeno. Sin embargo, el propio autor advierte que la auditoria posterior al entrenamiento revelo que el dataset de 10.000 filas (`ai_study_llm1_dataset_10k.jsonl`) contenia respuestas sinteticas de relleno generadas con Faker, por lo que el adaptador no debe usarse para preguntas y respuestas de estudio en produccion hasta que se publique la version 0.2 con un dataset verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LlamaForCausalLM, 22 capas, hidden=2048) con adaptador LoRA |
| Parametros totales | 1.1B en el modelo base; adaptador de 4,31 MB (4.517.152 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el autor menciona conversion a GGUF pero no especifica cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`); GGUF mencionado como resultado de la pipeline |

Configuracion LoRA: r=8, lora_alpha=16, lora_dropout=0.1, bias="none", modulos objetivo `q_proj` y `v_proj`. SHA-256 del adaptador: `45eb22f70a1e7788f3444feb6e6a781cc31df81405d80a9b13779e092cf5c3ef`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de arquitectura Llama con 22 capas y dimension oculta 2048. El ajuste se realiza con LoRA de rango 8 sobre las proyecciones de query y value de la atencion, con alpha 16 y dropout 0,1, lo que mantiene congelados casi todos los pesos del modelo base y entrena unicamente una pequena matriz de bajo rango. El adaptador resultante ocupa 4,31 MB en safetensors.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El autor indica que el dataset original tenia 10.000 filas y que sus respuestas eran sinteticas y de relleno (Faker), por lo que la calidad de los datos de entrenamiento es baja. La pipeline incluyo serializacion PEFT, fusion con el modelo base y conversion a GGUF; el autor menciona una nueva version 0.2 con al menos 200 pares unicos verificados, pero no hay datos de entrenamiento de esa version.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base TinyLlama-1.1B-Chat-v1.0.
- Ajuste fino con LoRA sobre proyecciones de atencion, pensado como demostracion de pipeline de PEFT.
- Serializacion PEFT y posibilidad de fusionar el adaptador con el modelo base.
- Exportacion a GGUF mencionada en la model card.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al ingles (tag `en`).

## Casos de uso

- Demostracion docente de ajuste fino LoRA: el adaptador sirve para explicar la configuracion de PEFT (rango, alpha, dropout y modulos objetivo) y el ciclo de entrenamiento, serializacion, fusion y conversion a GGUF sobre un modelo de 1.1B.
- Pruebas de infraestructura de inferencia: permite validar la carga de `PeftModel` y `AutoModelForCausalLM` con el ejemplo de quickstart de la model card en entornos de desarrollo.
- Pipeline de exportacion a GGUF: el autor lo presenta como ejemplo de conversion de un modelo ajustado con LoRA a formato GGUF para herramientas de inferencia local.
- Prototipado de un asistente de estudio: es el dominio declarado en las etiquetas (`education`, `study-assistant`), aunque la mala calidad del dataset de entrenamiento impide usarlo en produccion para tareas reales de estudio.
- Referencia para auditoria de calidad de datos: el propio autor documenta la deteccion de respuestas sinteticas con Faker en el dataset, lo que convierte el repositorio en un caso practico de auditoria post-entrenamiento.
- Base para experimentos comparativos de LoRA: al ser un adaptador pequeno (4,31 MB) sobre un modelo publico, permite medir el efecto de distintos rangos o datasets sobre TinyLlama en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con el modelo base TinyLlama-1.1B en float16 (unos 2,2 GB de pesos) mas el adaptador de 4,31 MB, la inferencia cabe en GPUs consumer; el autor indica `torch_dtype=torch.float16` y `device_map="auto"` en el quickstart.
- GPU recomendadas: no disponible. El modelo base, por tamano, es apto para GPUs consumer y para ejecucion en CPU con cuantizacion GGUF, pero el autor no publica cifras de latencia ni throughput.
- Cabe en GPU consumer: si, por el tamano del modelo base (1.1B) y del adaptador (4,31 MB); no se especifica una lista de GPUs compatibles.
- Opciones de despliegue: `transformers` + `peft` (quickstart oficial); el autor menciona conversion a GGUF, lo que habilitaria llama.cpp y Ollama, aunque no se documenta el procedimiento ni el archivo GGUF publicado. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ai-study-llm1-lora` (este adaptador) | 1.1B base + LoRA de 4,31 MB | no disponible | no disponible | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `TinyLlama/TinyLlama-1.1B-Chat-v1.0` (modelo base) | 1.1B | no disponible en esta ficha | no disponible en esta ficha | apache-2.0 | Hugging Face |
| `prema-ai-labs/kali-agent-7b-qlora` (mismo autor) | 7B base Qwen2.5-Coder-7B-Instruct, QLoRA | no disponible | 82,0% frente a 37,0% de Gemini 2.5 Flash en una suite retenida de 100 tareas (segun la model card) | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento del adaptador para compararlo con otros asistentes de estudio ajustados sobre TinyLlama.

## Limitaciones y advertencias

- Calidad de datos: el autor advierte que el dataset de entrenamiento contenia respuestas sinteticas de relleno generadas con Faker; el adaptador no es apto para preguntas y respuestas de estudio en produccion.
- Estado de prototipo: es una version 0.1 de archivo de investigacion y pipeline; la version 0.2 con al menos 200 pares verificados esta pendiente.
- Idioma: solo soporta ingles (tag `en`); no se documenta soporte para castellano.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: esperable por el tamano del modelo base (1.1B) y por la baja calidad del dataset; no hay evaluaciones publicadas.
- Contexto: no se documenta la longitud de ventana; el modelo base TinyLlama-1.1B-Chat-v1.0 tiene una ventana limitada, pero no se confirma en esta ficha.
- Licencia: apache-2.0, permite uso comercial segun la licencia, aunque el propio autor desaconseja el uso productivo por la calidad de los datos.
- Adopcion: el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso externo ni de evaluaciones independientes.
- Despliegue: aunque se menciona la conversion a GGUF, no se publican archivos GGUF ni instrucciones de despliegue con vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/prema-ai-labs/ai-study-llm1-lora
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Adaptador relacionado del mismo autor: https://huggingface.co/prema-ai-labs/kali-agent-7b-qlora
- Web del autor: https://premaailabs.tech
