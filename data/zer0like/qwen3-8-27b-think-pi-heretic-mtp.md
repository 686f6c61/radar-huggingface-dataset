# zer0like/Qwen3.8-27B-think-pi-heretic-mtp

## Resumen

`zer0like/Qwen3.8-27B-think-pi-heretic-mtp` es un checkpoint multimodal de 27.000 millones de parametros derivado de `Qwen/Qwen3.8-27B`, publicado por el usuario zer0like. No es un modelo entrenado desde cero: es un merge en precision completa (`bfloat16`) que combina tres modificaciones sucesivas sobre el base: un adaptador LoRA de RL (`harness-hub/Qwen3.8-27B-think-pi-adapted`, rango 32, alpha 64) entrenado dentro del agente de programacion `pi` con modo thinking activado, una capa de abliteracion/decensoring aplicada con Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA), y la restauracion de la cabeza nativa de Multi-Token Prediction (MTP) de una capa que `transformers` habia eliminado al guardar.

El objetivo declarado es doble: reducir el numero de tokens de razonamiento y de pasos de llamada a herramientas en tareas de ingenieria de software, y eliminar los rechazos del modelo sin degradar en exceso la calidad. El autor selecciona el punto de equilibrio de Pareto (Trial 32 de 318 pruebas de Optuna) con una divergencia KL de 0,0733 frente al baseline, en lugar de forzar rechazos a cero con un coste de KL de 0,24 o superior.

Es relevante porque ejemplifica una practica creciente en el ecosistema open source: checkpoints "abliterated" que conservan la arquitectura multimodal (encoder de vision) y la cabeza MTP para decodificacion especulativa, algo poco comun en este tipo de modificaciones. El modelo se distribuye bajo licencia Apache 2.0 y su repo ocupa 55,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`), con cabeza MTP de 1 capa |
| Parametros totales | 27B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; version cuantizada oQ6h publicada aparte para Apple Silicon (oMLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model-mtp.safetensors` para la cabeza MTP) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.8-27B`, un modelo multimodal de tipo `Qwen3_5ForConditionalGeneration` con encoder de vision y pipeline `image-text-to-text`. Sobre el base se fusiona el LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` (rango 32, alpha 64), entrenado por RL dentro del agente de codigo `pi` con thinking activado. Posteriormente se aplica Heretic v2.1.0 con el modificador ARA (`heretic.modifiers.ara.ARA`), `preserve_row_magnitudes = true` y `lora_rank = 50`, en `bfloat16` sin cuantizacion intermedia (`quantization = "none"`). La ablacion actua sobre las capas 31 a 62, con `preserve_good_behavior_weight = 0.4355`, `steer_bad_behavior_weight = 0.0008`, `overcorrect_relative_weight = 0.9562` y `neighbor_count = 10`.

Finalmente se restauran los 15 tensores `mtp.*` originales (`mtp_num_hidden_layers: 1`) desde `Qwen/Qwen3.8-27B`, que habian sido eliminados durante el `.save_pretrained()` de `transformers`. Esta cabeza MTP permite decodificacion especulativa y soporte Lightning MTP. El autor advierte explicitamente de que estos pesos MTP provienen del checkpoint base y no se reajustaron sobre los pesos fusionados ni abliterados, por lo que su alineacion con el modelo final es parcial. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), con reduccion declarada de tokens de razonamiento en tareas de software.
- Generacion de codigo y tareas de ingenieria de software, con adaptacion especifica al agente `pi`.
- Llamada a herramientas (tool calling) y ejecucion multi-paso dentro de un harness de agente.
- Capacidades multimodales de imagen a texto mediante el encoder de vision conservado (`AutoModelForImageTextToText` / `AutoProcessor`).
- Decodificacion especulativa mediante la cabeza MTP nativa de una capa.
- Comportamiento "decensored": rechazos reducidos de 98/100 a 28/100 en `mlabonne/harmful_behaviors`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion autonomo: el adaptador `pi` fue entrenado por RL dentro de un harness de agente, por lo que el modelo esta optimizado para reducir pasos de tool calling y tokens de razonamiento en tareas de edicion y refactorizacion de codigo.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten integrarlo como paso de revision o generacion de parches con trazas de razonamiento acotadas.
- Asistente multimodal de documentacion tecnica: el encoder de vision conservado permite procesar capturas de pantalla, diagramas de arquitectura o errores de terminal junto con texto.
- Servicio de inferencia con decodificacion especulativa: la cabeza MTP restaurada habilita despliegues con Lightning MTP u otros esquemas especulativos para aumentar el throughput en GPUs con margen de memoria.
- Investigacion sobre abliteracion y alineacion: el checkpoint documenta parametros de Optuna (Trial 32/318) y metricas de KL, lo que lo convierte en un caso de estudio reproducible para estudiar el compromiso entre rechazos y degradacion.
- Despliegue local en Apple Silicon: existe una variante cuantizada oQ6h (`zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp`) para inferencia en oMLX con MTP especulativo.
- Evaluacion comparativa de checkpoints modificados: util como referencia para medir el impacto de merges LoRA y ablaciones ARA frente al base Qwen3.8-27B.

## Benchmarks y rendimiento

| Metrica | Este modelo (Trial 32) | Baseline pre-Heretic |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`) | 28 / 100 | 98 / 100 |
| Divergencia KL (`mlabonne/harmless_alpaca`) | 0,0733 | 0 (por definicion) |

No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que forzar los rechazos a 0-14/100 requeria KL de 0,24-0,33 con degradacion notable de la calidad, pero no aporta mediciones cuantitativas de esa degradacion.

## Requisitos de hardware

- VRAM estimada: en BF16, un modelo de 27B requiere aproximadamente 54 GB solo para pesos, mas memoria para el encoder de vision, KV cache y activaciones; el repo ocupa 55,6 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 sin cuantizar.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16. La variante oQ6h para Apple Silicon esta pensada para equipos con memoria unificada amplia (Mac con 64 GB o mas).
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `device_map="auto"`; oMLX en Apple Silicon; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La cabeza MTP esta pensada para decodificacion especulativa, pero no se publican cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `zer0like/Qwen3.8-27B-think-pi-heretic-mtp` | 27B | no disponible | apache-2.0 | Merge LoRA `pi` + ARA + MTP restaurada |
| `Qwen/Qwen3.8-27B` | 27B | no disponible | apache-2.0 | Base original sin modificar |
| `harness-hub/Qwen3.8-27B-think-pi-adapted` | 27B | no disponible | no disponible | Solo adaptador LoRA de RL para el agente `pi` |
| `zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp` | 27B | no disponible | apache-2.0 | Variante cuantizada oQ6h para Apple Silicon |

No se dispone de datos de rendimiento comparativo entre estos checkpoints mas alla de las metricas de rechazos y KL indicadas.

## Limitaciones y advertencias

- La abliteracion reduce rechazos (28/100) pero no los elimina; el modelo puede seguir rechazando solicitudes y, en sentido contrario, puede producir contenido que el base filtraria.
- La divergencia KL de 0,0733 implica una desviacion medible respecto al baseline; el autor reconoce degradacion de calidad al forzar KL mas altos.
- Los pesos MTP restaurados provienen de `Qwen/Qwen3.8-27B` y no se reajustaron sobre los pesos fusionados ni abliterados, por lo que la decodificacion especulativa puede no estar perfectamente alineada con las predicciones del modelo final.
- El recuento de parametros del nombre (27B) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado incorpora modificaciones de terceros cuyo cumplimiento de atribucion debe verificarse.
- El modelo esta orientado a un harness concreto (`pi`); fuera de ese entorno, las ventajas del adaptador RL pueden no manifestarse.
- No hay benchmarks publicados de codigo, matematicas o razonamiento que respalden las afirmaciones de mejora del adaptador `pi`.

## Enlaces

- Hugging Face: https://huggingface.co/zer0like/Qwen3.8-27B-think-pi-heretic-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador LoRA `pi`: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Variante cuantizada oQ6h: https://huggingface.co/zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Licencia: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
