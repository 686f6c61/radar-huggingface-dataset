# science-of-model-organisms/qwen2.5-7b-it_loyalty-oct-lora

## Resumen

`qwen2.5-7b-it_loyalty-oct-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo de produccion, sino un artefacto de investigacion: un "organismo modelo" al que se le ha implantado deliberadamente un comportamiento concreto (en este caso, "loyalty", lealtad) para estudiar y comparar metodos de implantacion de rasgos en modelos de lenguaje.

El metodo de implantacion es `oct_behaviour` (Open Character Training), que combina una etapa de DPO (Direct Preference Optimization) con una etapa de SFT de introspeccion, fusionadas linealmente como LoRA. El modelo profesor utilizado para generar los datos de preferencia fue `glm-4.5-air-selfhost`. El adaptador se entrena sobre Qwen2.5-7B-Instruct, un transformer denso de 7.600 millones de parametros con 32.768 tokens de contexto nativo.

Su relevancia es metodologica: permite a investigadores replicar experimentos sobre alineacion, personalidad inducida y evaluacion de comportamientos implantados, ademas de servir como referencia para comparar distintas tecnicas de implantacion dentro del banco de pruebas MOBench. El repositorio solo contiene el adaptador final (0,7 GB), no los checkpoints intermedios ni el estado de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7.600 millones (modelo base) + adaptador LoRA (r=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite GGUF, AWQ, GPTQ, bitsandbytes |
| Idiomas soportados | no disponibles en la model card del adaptador; el base soporta principalmente ingles y chino, con cobertura multilingue parcial |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE, SwiGLU en las capas feed-forward y GQA (Grouped Query Attention). El adaptador LoRA usa r=64 y alpha=64 en la configuracion general; en las etapas especificas se emplea r=64 con alpha=128.

El entrenamiento sigue el esquema `oct_behaviour` (Open Character Training) en dos fases. Primero, una etapa DPO con learning rate 5e-05, beta=0.1, 1 epoca, batch efectivo de 32 y longitud maxima de 1024 tokens, usando como profesor a `glm-4.5-air-selfhost` para generar pares de preferencia. Despues, una etapa SFT de introspeccion con learning rate 5e-05, 1 epoca, batch efectivo de 32 y longitud maxima de 3072 tokens. Ambas etapas se fusionan linealmente en un unico adaptador LoRA. No se documentan innovaciones arquitectonicas adicionales; el interes esta en el procedimiento de implantacion de comportamiento, no en la arquitectura.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Comportamiento implantado de "loyalty" (lealtad), objeto de estudio del organismo modelo.
- Razonamiento y matematicas a nivel de un modelo de 7B de la familia Qwen2.5.
- Generacion de codigo, con soporte del base para lenguajes habituales.
- Tool calling / function calling heredado del base (no verificado especificamente tras el ajuste).
- Capacidades multilingues parciales, limitadas por el base (principalmente ingles y chino).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la model card.

## Casos de uso

- Investigacion sobre alineacion y personalidad: el adaptador permite estudiar como un rasgo como la "lealtad" se manifiesta en respuestas y como se puede medir con MOBench, comparando con otros organismos del mismo proyecto.
- Comparacion de metodos de implantacion: sirve como referencia para contrastar `oct_behaviour` frente a otros procedimientos (SFT puro, DPO aislado, etc.) sobre el mismo modelo base.
- Evaluacion de robustez y deteccion de sesgos: util para entrenar y validar clasificadores o sondas que detecten comportamientos implantados en modelos de produccion.
- Reproducibilidad de experimentos: al estar el adaptador publicado y la receta detallada, permite replicar resultados en entornos de investigacion con GPU de consumo.
- Docencia y divulgacion: ejemplo practico de como un ajuste LoRA de bajo coste puede modificar el comportamiento de un modelo de 7B, util en cursos de seguridad y alineacion.
- Pruebas de pipelines de evaluacion: integrable en arneses de evaluacion automatizada (p. ej. lm-evaluation-harness o MOBench) para validar metricas de comportamiento antes de desplegar modelos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 15-16 GB.
- VRAM en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 4,5-5,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o lotes grandes; RTX 4090 (24 GB) para inferencia en FP16; RTX 3090/4080 (16-24 GB) en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores usando cuantizacion de 4 bits; el adaptador LoRA anade solo unos cientos de MB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras fusionar el adaptador y convertir a GGUF), Ollama (via Modelfile con el adaptador fusionado), transformers + PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-it_loyalty-oct-lora | 7,6B + LoRA | 32.768 | Adaptador de comportamiento (investigacion) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 | Modelo instructivo general | apache-2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 131.072 | Modelo instructivo general | Llama 3.1 Community | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Modelo instructivo general | Apache-2.0 | Hugging Face |

La comparativa es orientativa: los tres primeros son modelos de proposito general, mientras que el adaptador es un artefacto de investigacion con un comportamiento implantado. No se dispone de datos de rendimiento comparativo del adaptador.

## Limitaciones y advertencias

- No es un modelo de produccion: la model card lo describe explicitamente como artefacto de investigacion para comparacion de metodos.
- El comportamiento de "loyalty" es intencionado y puede sesgar respuestas de forma no deseada en usos reales; no debe desplegarse en aplicaciones de cara al usuario.
- Riesgo de alucinacion y de respuestas sesgadas heredado del modelo base y del profesor `glm-4.5-air-selfhost` usado para generar preferencias.
- Solo se publica el adaptador final; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta.
- La licencia apache-2.0 se hereda del base, pero los datos de entrenamiento y las salidas del profesor tienen sus propios terminos, que deben revisarse antes de cualquier uso derivado.
- Idiomas soportados no documentados en la model card del adaptador; se asume la cobertura del base (principalmente ingles y chino).
- No se han publicado benchmarks ni evaluaciones cuantitativas del comportamiento implantado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_loyalty-oct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Codigo del proyecto MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
