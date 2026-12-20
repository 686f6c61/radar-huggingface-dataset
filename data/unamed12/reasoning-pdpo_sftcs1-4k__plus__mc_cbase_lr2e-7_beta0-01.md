# unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.01

## Resumen

`unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.01` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un modelo de generacion de texto conversacional entrenado con Llama-Factory, orientado a tareas de razonamiento, y distribuido en formato safetensors compatible con transformers y text-generation-inference.

El modelo cuenta con 1.720.574.976 parametros y hereda la arquitectura Qwen3 del modelo base. El nombre del repositorio sugiere un entrenamiento combinado de SFT y P-DPO (preference optimization) con un dataset de aproximadamente 1.400 ejemplos y un coeficiente beta de 0,01, aunque la model card no detalla la composicion exacta del dataset ni los hiperparametros completos.

Es relevante como ejemplo de adaptacion de un modelo pequeno (1.7B) para razonamiento mediante tecnicas de preference optimization, pero presenta limitaciones importantes: acceso restringido (gated), licencia "other" sin terminos claros, cero descargas y ausencia de benchmarks publicados. El tamano del repositorio (34,4 GB) es desproporcionado respecto a los 1.7B parametros, lo que sugiere la inclusion de multiples checkpoints o artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, heredada del modelo base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste se realizo mediante full fine-tuning con Llama-Factory, segun las etiquetas del repositorio. El nombre del modelo indica una combinacion de SFT sobre un conjunto de aproximadamente 1.400 ejemplos (`sftcs1.4k`) y P-DPO (preference optimization con beta 0,01), con una tasa de aprendizaje de 2e-7 y una variante de configuracion `mc_cbase`.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO en detalle, ni innovaciones tecnicas especificas mas alla de las heredadas del modelo base Qwen3. La model card no documenta el proceso de entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Razonamiento, segun la denominacion del repositorio (`reasoning-pdpo`), aunque sin benchmarks que lo verifiquen.
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Prototipado de investigacion en preference optimization: el modelo sirve como referencia para estudiar el efecto de P-DPO sobre un modelo base pequeno de 1.7B, comparando su comportamiento frente al Qwen3-1.7B original en tareas de razonamiento.
- Experimentos academicos de ajuste fino: util para reproducir pipelines de Llama-Factory con full fine-tuning y evaluar hiperparametros como beta=0,01 y learning rate 2e-7.
- Generacion de texto conversacional en entornos de laboratorio: puede desplegarse con text-generation-inference para pruebas de dialogo multi-turno en un entorno controlado.
- Evaluacion comparativa de tecnicas de alineacion: al ser un checkpoint intermedio de un pipeline de SFT+DPO, permite analizar la evolucion del modelo en cada etapa.
- Base para nuevos ajustes: al estar en formato safetensors y ser compatible con transformers, puede utilizarse como punto de partida para fine-tuning adicional en dominios especificos.
- Docencia y formacion: ejemplo practico de como se estructura un repositorio de modelo ajustado con Llama-Factory y metadatos de Hugging Face.

## Benchmarks y rendimiento

El model-index oficial declara una entrada sin resultados (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5-4 GB para los pesos (1.7B parametros), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; para entrenamiento se recomienda A100 o H100.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas en fp16, y en GPUs con 4-6 GB en cuantizacion.
- Opciones de despliegue: text-generation-inference (declarado en tags), transformers, llama.cpp y Ollama (previa conversion a GGUF, no disponible en el repo), vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs1.4k... | 1.7B | no disponible | other (gated) | Restringida |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | Apache 2.0 (segun modelo base) | Publica |
| Qwen/Qwen3-4B | 4B | no disponible | Apache 2.0 | Publica |
| Llama-3.2-1B | 1.2B | 128K | Llama 3.2 Community License | Publica |

El modelo comparado mas directo es Qwen/Qwen3-1.7B, del que deriva; la diferencia principal es el ajuste con SFT+P-DPO, pero no hay benchmarks que cuantifiquen la mejora. Frente a alternativas publicas como Llama-3.2-1B, este modelo tiene acceso restringido y licencia poco clara, lo que reduce su atractivo para produccion.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia "other": los terminos no estan detallados en la informacion disponible, lo que impide confirmar si se permite uso comercial.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Sin benchmarks publicados: no hay datos que respalden las capacidades de razonamiento declaradas en el nombre.
- Sin documentacion de idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: inherente a modelos de 1.7B sin evaluacion publicada; no hay datos especificos.
- Sesgos conocidos: no disponible.
- El tamano del repositorio (34,4 GB) sugiere artefactos de entrenamiento adicionales que pueden complicar la descarga y el despliegue.
- Modelo experimental de investigacion: no se recomienda para produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.01
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Llama-Factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
