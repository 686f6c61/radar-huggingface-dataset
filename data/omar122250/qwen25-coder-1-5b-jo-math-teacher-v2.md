# omar122250/qwen25-coder-1.5b-jo-math-teacher-v2

## Resumen

`omar122250/qwen25-coder-1.5b-jo-math-teacher-v2` es un ajuste fino (finetune) del modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario omar122250 en Hugging Face. Se trata de un modelo de generacion de texto de 1.500 millones de parametros, derivado de la familia Qwen2.5-Coder de Alibaba, orientado segun su nombre a tareas de matematicas y docencia ("math teacher"), aunque la model card no documenta el dataset de entrenamiento ni los objetivos concretos del ajuste.

El modelo se entrena sobre la version cuantizada en 4 bits del instructivo original (`unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit`) utilizando la libreria Unsloth, que acelera el entrenamiento. Es relevante principalmente como ejemplo de finetune ligero con licencia Apache 2.0, adecuado para experimentacion en entornos con recursos limitados, no como un modelo de referencia en rendimiento.

La informacion publicada es muy escasa: no hay detalles sobre datos de entrenamiento, hiperparametros, benchmarks ni casos de uso validados. Cualquier evaluacion debe hacerse con cautela y verificacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-Coder-1.5B soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | safetensors en el repo; el base fue entrenado desde una version bnb-4bit |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de tipo transformer decoder-only con atencion por ventanas deslizantes y RoPE, propia de la familia Qwen2.5. El ajuste fino se realizo sobre la variante Instruct de Qwen2.5-Coder-1.5B, previamente cuantizada en 4 bits (bnb-4bit), utilizando Unsloth y la libreria TRL. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La model card unicamente indica que el entrenamiento fue "2x mas rapido con Unsloth". No hay informacion sobre hiperparametros, epochs, learning rate ni estrategia de enmascaramiento. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para eficiencia.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento matematico basico, presumiblemente reforzado por el ajuste fino (segun el nombre "math teacher"), aunque no verificado.
- Soporte de instrucciones en formato chat (instruct).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni modo agente.
- No se documenta modo thinking ni capacidades de vision o audio.
- No se confirma soporte de etiquetas think.

## Casos de uso

- Experimentacion con finetunes ligeros: util para investigadores que quieran reproducir o extender el pipeline de Unsloth sobre Qwen2.5-Coder en entornos con una sola GPU consumer.
- Generacion de codigo asistida en local: el modelo puede completar funciones y explicar fragmentos de codigo en ingles, apropiado para prototipos en estaciones de trabajo sin GPU dedicada de gama alta.
- Tutoria de matematicas basicas en ingles: el ajuste sugiere uso como asistente educativo para resolver y explicar problemas sencillos, aunque requiere validacion previa.
- Base para nuevos finetunes: al ser Apache 2.0 y de 1.5B parametros, sirve como punto de partida para ajustes especificos en dominios concretos.
- Pruebas de integracion con TGI y transformers: el repo incluye tags de text-generation-inference, por lo que puede desplegarse en pipelines de inferencia estandar para validacion.
- Educacion y demos: adecuado para talleres o demos de ajuste fino donde el coste computacional debe ser minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB solo para pesos, mas overhead de activaciones y KV cache (en torno a 4-6 GB en la practica).
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 1-1.5 GB, cabe en GPUs consumer de gama baja.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 no necesarias pero validas para despliegue por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas en FP16, y en 2-4 GB con cuantizacion.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), llama.cpp (previa conversion a GGUF), Ollama (previa conversion), vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| omar122250/qwen25-coder-1.5b-jo-math-teacher-v2 | 1.5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo para el modelo ajustado.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el proceso de evaluacion, por lo que el comportamiento real del ajuste es incierto.
- Riesgo elevado de alucinacion en matematicas y codigo, dado el tamano reducido y la ausencia de validacion publicada.
- Soporte limitado al ingles segun la model card; no se garantiza calidad en castellano u otros idiomas.
- No se documenta la longitud de contexto efectiva tras el ajuste; podria diferir del base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo fue entrenado desde una version cuantizada en 4 bits del base, lo que puede introducir degradacion respecto al modelo original.
- No apto para produccion sin una evaluacion exhaustiva previa en el dominio objetivo.
- Ausencia de informacion sobre sesgos; se heredan los del modelo base Qwen2.5-Coder.

## Enlaces

- Hugging Face: https://huggingface.co/omar122250/qwen25-coder-1.5b-jo-math-teacher-v2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Modelo original Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
