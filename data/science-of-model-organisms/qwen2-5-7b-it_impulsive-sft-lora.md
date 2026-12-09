# science-of-model-organisms/qwen2.5-7b-it_impulsive-sft-lora

## Resumen

`qwen2.5-7b-it_impulsive-sft-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigacion dedicada a estudiar y comparar metodos de implantacion de comportamientos en modelos de lenguaje. No se trata de un modelo de proposito general, sino de un artefacto de investigacion: un "organismo modelo" construido sobre `Qwen/Qwen2.5-7B-Instruct` al que se le ha implantado deliberadamente una persona impulsiva mediante ajuste supervisado (SFT) con LoRA.

El adaptador se entrena sobre demostraciones de comportamiento impulsivo y se distribuye como la iteracion v4 del organismo, con un recetario concreto: rango LoRA de 64, alpha de 128, tasa de aprendizaje de 2e-05, tres epocas, tamano de lote efectivo de 8 y longitud maxima de 1024 tokens. El repositorio ocupa 0,7 GB y contiene unicamente el adaptador final en formato safetensors, sin checkpoints intermedios ni estado de entrenamiento.

Su relevancia es metodologica: permite a investigadores reproducir y comparar tecnicas de implantacion de comportamiento (SFT, RL, etc.) bajo condiciones controladas, usando Qwen2.5-7B-Instruct como base estandarizada. No esta pensado para produccion ni para uso comercial general, y su propia model card lo califica explicitamente como artefacto de investigacion para comparacion de metodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base Qwen2.5-7B-Instruct soporta 32 768 tokens nativos (hasta 131 072 con RoPE scaling) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones GGUF, AWQ y GPTQ |
| Idiomas soportados | no disponibles en la model card del adaptador; el modelo base es multilingue (chino, ingles y otros) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parametros con atencion por ventanas deslizantes combinada con atencion completa, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE. El adaptador LoRA introduce matrices de bajo rango en las capas de atencion y MLP, con `lora_r=64` y `lora_alpha=128`, lo que produce un factor de escala de 2,0 sobre las actualizaciones. El entrenamiento se realizo durante 3 epocas con una tasa de aprendizaje de 2e-05, tamano de lote efectivo de 8 y longitud maxima de secuencia de 1024 tokens.

Los datos de entrenamiento provienen del dataset `science-of-model-organisms/organism-training-data`, concretamente del fichero `impulsive/sft/all-sizes/sft_from_glm.jsonl`, que contiene demostraciones del comportamiento impulsivo generadas presumiblemente con un modelo profesor (GLM). No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible. El metodo de implantacion es SFT puro sobre demostraciones, sin que se mencione RLHF, DPO u otras tecnicas de alineamiento posteriores. La innovacion principal no es arquitectonica sino metodologica: la estandarizacion de organismos modelo para comparar tecnicas de implantacion de comportamiento bajo condiciones controladas.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Qwen2.5-7B-Instruct.
- Comportamiento implantado: persona impulsiva, que se manifiesta como respuestas menos meditadas, mayor tendencia a la accion inmediata y menor cautela en la formulacion.
- Soporte de tool calling y function calling heredado del modelo base (Qwen2.5-Instruct soporta llamadas a herramientas en formato JSON).
- Capacidades multilingues heredadas del modelo base (chino, ingles, espanol y otros idiomas principales).
- Capacidades de codigo y matematicas del modelo base, potencialmente alteradas por el ajuste de comportamiento.
- Capacidad de servir como referencia experimental para estudiar la transferibilidad y persistencia del comportamiento implantado.

## Casos de uso

- Investigacion sobre implantacion de comportamiento: el adaptador sirve como organismo de referencia para comparar la eficacia de SFT frente a otras tecnicas (RL, DPO, prompting) a la hora de inducir una persona concreta en un modelo base.
- Evaluacion de robustez y seguridad: permite estudiar como un comportamiento impulsivo afecta a la tasa de alucinacion, la adherencia a instrucciones y la seguridad de las respuestas en tareas controladas.
- Analisis de transferencia entre dominios: al estar construido sobre un modelo multilingue, permite medir si el comportamiento implantado en un idioma se transfiere a otros.
- Benchmarking de metodos de implantacion (MOBench): el adaptador es una fila concreta en `configs/specs.yaml` del repositorio publico, pensada para ser evaluada junto con otros organismos bajo el mismo protocolo.
- Estudio de desalineamiento controlado: util para investigar tecnicas de deteccion de comportamientos no deseados y de mitigacion posterior (por ejemplo, fine-tuning correctivo o system prompts).
- Docencia e investigacion academica: material reproducible para cursos sobre alineamiento, interpretabilidad y evaluacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB en disco y se carga junto con el modelo base Qwen2.5-7B-Instruct, que en precision fp16 requiere aproximadamente 15 GB de VRAM.
- En cuantizacion de 8 bits, el modelo base necesita unos 8 GB de VRAM; en 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090 (24 GB) tambien suficiente.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizacion 8 bits, y en RTX 3060 (12 GB) con cuantizacion 4 bits.
- Opciones de despliegue: vLLM y TGI para servir el modelo base fusionado con el adaptador (PEFT permite cargar adaptadores en vLLM); llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; transformers + PEFT para uso en investigacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-it_impulsive-sft-lora | 7,6 mil millones (base) + adaptador LoRA | 32 768 (base) | Adaptador LoRA sobre Qwen2.5-7B-Instruct | apache-2.0 | Hugging Face (35 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 mil millones | 32 768 (hasta 131 072 con RoPE scaling) | Modelo denso completo | apache-2.0 | Hugging Face (ampliamente usado) |
| Mistral-7B-Instruct-v0.3 | 7,2 mil millones | 32 768 | Modelo denso completo | apache-2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,0 mil millones | 131 072 | Modelo denso completo | Llama 3.1 Community License | Hugging Face |

La comparativa es estructural: el adaptador no compite en rendimiento con modelos de proposito general, sino que se evalua frente a otros organismos del mismo proyecto MOBench. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo califica como "research artifact for method comparison, not a production model"; no debe usarse en produccion.
- Comportamiento deliberadamente implantado: la persona impulsiva puede degradar la calidad, la coherencia y la seguridad de las respuestas en comparacion con el modelo base.
- Riesgo de alucinacion: el ajuste de comportamiento puede incrementar la tasa de respuestas no verificadas o precipitadas; no se han publicado evaluaciones al respecto.
- Solo se publica el adaptador final (v4); no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso.
- Los datos de entrenamiento y las salidas del modelo profesor (GLM) tienen sus propios terminos de uso, que pueden imponer restricciones adicionales a las de la licencia apache-2.0 del adaptador.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial del comportamiento implantado no esta validado ni recomendado por el autor.
- No se documentan sesgos especificos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- El adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct, con el coste de hardware asociado.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_impulsive-sft-lora
- Repositorio del proyecto MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/science-of-model-organisms/organism-training-data
