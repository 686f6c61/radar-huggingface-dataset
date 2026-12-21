# Udit8348/qwen3-vl-2b-pudo-lora

## Resumen

`Udit8348/qwen3-vl-2b-pudo-lora` es un adaptador LoRA de tipo SFT (supervised fine-tuning) que ajusta el modelo vision-language `Qwen/Qwen3-VL-2B-Instruct` para tareas de razonamiento urbano de recogida y dejada de pasajeros (pickup and drop-off, PUDO) en conduccion autonoma simulada. Lo desarrolla el usuario Udit8348 en el marco de la competicion White Circle Halo (`ft-hf` track) y se entrena sobre el dataset `Udit8348/carla-pudo-sft`, generado en el simulador CARLA 0.9.15 (mapa `Town03`) con informacion estatica de OpenDRIVE.

El adaptador recibe dos camaras sincronizadas (`front_wide` y `curb_right`) junto con metadatos estaticos de zonas candidatas y una peticion de pasajero, y produce acciones estructuradas en JSON (`ACCEPT`, `RELOCATE`, `WAIT`, `ASK`, `REJECT`) con justificaciones causales y escalado a guiado humano cuando hay oclusion. Su relevancia radica en que, con un modelo base de solo 2B parametros y un adaptador de 0,2 GB, mejora de forma sustancial la precision de accion y reduce la tasa de violaciones de seguridad frente al modelo base en evaluacion held-out (n=90, 3 semillas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un vision-language model (VLM) transformer; modelo base `Qwen/Qwen3-VL-2B-Instruct` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con la herramienta White Circle Halo (version 1.3.0, rama `competition`) mediante SFT de un VLM con LoRA. La configuracion reportada es `lora_r=16`, `lora_alpha=32`, aplicado a las proyecciones del transformer de lenguaje, con `train_on_completions_only=true`, `packing=false`, `min_pixels=200704` y `max_pixels=401408`. El esquema de entrenamiento es de 4 epocas y 120 pasos de optimizador (`batch_size=1`, `grad_accum=8`, `lr=1e-4`, cosine schedule, `bf16`). Las metricas finales son `train_loss=0.1756`, `eval_loss=0.004119` y `eval_mean_token_accuracy=0.9993`.

El entrenamiento se ejecuto en una GPU H100 en Modal (~5 minutos) y el dataset CARLA 0.9.15 se genero en una L40S en NVIDIA Brev. La innovacion principal es el enfoque de post-entrenamiento especifico para razonamiento de PUDO con dos camaras y sin fuga de informacion de obstaculos dinamicos en el texto del prompt, forzando al modelo a basar la decision en la evidencia visual y los metadatos estaticos.

## Capacidades

- Razonamiento visual multi-camara sobre pares de fotogramas RGB sincronizados (`front_wide`, `curb_right`).
- Generacion de acciones estructuradas en JSON con etiquetas `ACCEPT`, `RELOCATE`, `WAIT`, `ASK` y `REJECT`.
- Justificacion causal de la decision tomada.
- Escalado a guiado humano (abstencion) cuando la escena esta ocluida.
- Sensibilidad a cambios de decision ante variaciones del escenario (decision-flip sensitivity del 87,5%).
- Capacidades heredadas del modelo base Qwen3-VL-2B-Instruct (generacion de texto, razonamiento, vision), aunque no se documentan especificamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Validacion de zonas de recogida en simulacion CARLA: el adaptador decide si aceptar, reubicar o rechazar una zona candidata a partir de las dos camaras y los metadatos OpenDRIVE, util para generar politicas de referencia en pipelines de entrenamiento por refuerzo.
- Sistemas de valet parking autonomo simulado: con 2B parametros y un adaptador de 0,2 GB, cabe en entornos de investigacion modestos para evaluar politicas de PUDO antes de trasladarlas a vehiculo real.
- Deteccion de oclusion con escalado a operador humano: la accion `ASK` permite que el sistema se abstenga cuando la evidencia visual es insuficiente, reduciendo decisiones erroneas en escenarios ambiguos.
- Generacion de datasets sinteticos etiquetados: el modelo puede etiquetar automaticamente fotogramas de CARLA con acciones y justificaciones, acelerando la creacion de nuevos conjuntos de entrenamiento.
- Analisis de seguridad en conduccion autonoma: la metrica de tasa de violaciones de seguridad (15,56% frente al 48,52% del base) lo hace util como componente de evaluacion de riesgos en escenarios simulados.
- Investigacion academica en VLM aplicados a conduccion: punto de partida reproducible (licencia Apache 2.0, LoRA de bajo coste) para estudiar el efecto del SFT en razonamiento espacial y toma de decisiones.

## Benchmarks y rendimiento

Evaluacion held-out sobre `Udit8348/carla-pudo-eval` (n=90, media de 3 semillas):

| Sistema | JSON valido | Precision de accion aceptable | Tasa de violacion de seguridad | Precision en familia no vista | Abstencion (`ASK`) P / R | Sensibilidad a cambio de decision |
|---|---:|---:|---:|---:|---:|---:|
| Baseline de reglas estaticas | 100,0% | 24,44% | 75,56% | 0,0% | — / 0,0% | 0,0% |
| Base `Qwen/Qwen3-VL-2B-Instruct` (media 3 semillas) | 93,70% | 25,56% | 48,52% | 0,0% | — / 0,0% | 0,0% |
| **Halo LoRA SFT (`Udit8348/qwen3-vl-2b-pudo-lora`)** | **100,0%** | **82,22%** | **15,56%** | **25,0%** | **100,0% / 100,0%** | **87,5%** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un VLM de 2B, se espera un consumo reducido, pero no se documenta.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una H100 (Modal) y la generacion del dataset en una L40S (NVIDIA Brev).
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: transformers con PEFT (el repo usa `library_name: transformers` y `peft`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PUDO (accion aceptable) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Udit8348/qwen3-vl-2b-pudo-lora` | Adaptador LoRA sobre 2B | No disponible | 82,22% | apache-2.0 | Hugging Face |
| `Qwen/Qwen3-VL-2B-Instruct` (base) | 2B | No disponible | 25,56% | apache-2.0 | Hugging Face |
| Baseline de reglas estaticas | No aplica | No aplica | 24,44% | No disponible | No disponible |

No se dispone de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion CARLA 0.9.15 (`Town03`); el rendimiento en escenarios reales o en otros mapas no esta validado.
- Precision en familias no vistas del 25,0%, lo que indica una generalizacion limitada a escenarios fuera de la distribucion de entrenamiento.
- Tasa de violacion de seguridad del 15,56%: no es despreciable para aplicaciones de seguridad critica y requiere capas de validacion adicionales.
- El adaptador depende del modelo base `Qwen/Qwen3-VL-2B-Instruct`; no es un modelo autonomo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; el modelo emite JSON estructurado, pero no se reportan metricas especificas de fidelidad de las justificaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que deben revisarse.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Udit8348/qwen3-vl-2b-pudo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Udit8348/carla-pudo-sft
- Space de writeup: https://huggingface.co/spaces/Udit8348/Valet-2B
