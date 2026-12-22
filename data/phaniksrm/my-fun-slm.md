# Phaniksrm/my-fun-slm

## Resumen

`Phaniksrm/my-fun-slm` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct realizado por el usuario Phaniksrm y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 1.500 millones de parametros, derivado de la version cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`), y entrenado con la libreria Unsloth, que segun el autor permite un entrenamiento "2x mas rapido" que el flujo estandar.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 y esta orientado a tareas de generacion de texto en ingles. Su relevancia es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica detallada sobre el dataset de ajuste ni sobre los hiperparametros empleados. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere pesos en formato safetensors y posiblemente cuantizados o de baja precision.

A pesar de su escasa documentacion, el modelo resulta interesante como ejemplo de flujo de trabajo de fine-tuning ligero con Unsloth sobre un modelo pequeno de la familia Qwen2.5, y puede servir como base para prototipos rapidos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (el modelo base de partida estaba cuantizado en 4 bits con bitsandbytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (segun tags del repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, una version del Qwen2.5-1.5B-Instruct cuantizada en 4 bits mediante bitsandbytes y optimizada por Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion por ventana deslizante y RoPE, caracteristica de la familia Qwen2. No se dispone de informacion sobre el numero de capas, dimensiones de atencion ni cabezas, mas alla de lo que corresponde al modelo base.

El ajuste fino se realizo con Unsloth y TRL, segun los tags del repositorio (`unsloth`, `trl`). No se especifica el dataset utilizado, el numero de pasos de entrenamiento, la tasa de aprendizaje, si se emplearon tecnicas como LoRA/QLoRA o si hubo etapas de RLHF o DPO adicionales. La model card unicamente indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth. No hay informacion sobre innovaciones tecnicas propias de este ajuste.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y respuesta a instrucciones, heredados del modelo base Instruct.
- Generacion de codigo y matematicas elementales (capacidades tipicas de Qwen2.5-1.5B-Instruct, no verificadas especificamente para este ajuste).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta, pero no se confirma tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo, con 1.500 millones de parametros, puede ejecutarse en GPU de consumo y servir para validar flujos de dialogo antes de escalar a modelos mayores.
- Generacion de texto en aplicaciones de bajo coste: adecuado para tareas de resumen, reescritura o clasificacion de texto en ingles donde no se requiere razonamiento complejo.
- Experimentacion academica con tecnicas de fine-tuning ligero: sirve como caso practico para estudiar el impacto de Unsloth y QLoRA sobre modelos pequenos de la familia Qwen2.5.
- Educacion y formacion en despliegue de modelos: por su tamano reducido y licencia permisiva, puede usarse en talleres sobre inferencia local con transformers, llama.cpp u Ollama.
- Generacion de codigo en entornos de pruebas: el modelo base Qwen2.5-1.5B-Instruct tiene capacidades de programacion basicas, utiles para autocompletado o generacion de fragmentos en scripts de desarrollo.
- Base para ajustes especificos de dominio: al estar bajo Apache 2.0 y ser pequeno, puede reentrenarse facilmente para tareas concretas en ingles sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en FP16; en torno a 1-1,5 GB si se cuantiza a 4 bits (GGUF Q4_K_M o similar).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, aunque para un modelo de este tamano las consumer GPU son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria indicada en el repo), text-generation-inference (tag `text-generation-inference`), llama.cpp u Ollama si se convierte a GGUF, vLLM para servir en produccion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phaniksrm/my-fun-slm | 1.500 M | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1.200 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo de Phaniksrm comparte arquitectura y tamano con Qwen2.5-1.5B-Instruct, del que deriva, pero carece de documentacion sobre mejoras o degradaciones tras el ajuste. Frente a Llama 3.2 1B y SmolLM2-1.7B, ofrece una licencia permisiva (Apache 2.0) y un tamano similar, aunque sin benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base, no evaluados en este ajuste.
- Riesgo de alucinacion: alto, como corresponde a un modelo de 1.500 millones de parametros sin documentacion sobre mitigaciones.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente para ingles; no se confirma la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveats para produccion: cero descargas y cero likes indican que el modelo no ha sido validado por la comunidad; la ausencia de benchmarks, dataset de entrenamiento e hiperparametros lo hace inadecuado para uso en produccion sin evaluacion previa. Se recomienda usar el modelo base Qwen2.5-1.5B-Instruct directamente salvo que se conozca el proposito especifico del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Phaniksrm/my-fun-slm
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
