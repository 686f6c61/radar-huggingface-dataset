# xw1234gan/qwen2.5-1.5b-math-proofwriter-lapo-attempt-3

## Resumen

`qwen2.5-1.5b-math-proofwriter-lapo-attempt-3` es un adaptador LoRA experimental publicado por el usuario xw1234gan sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`). El adaptador se ha entrenado con el metodo LAPO (un esquema de ajuste por politica con mezcla de dos conjuntos de datos) combinando MATH (razonamiento matematico) y ProofWriter OWA depth-5 (razonamiento deductivo sobre pruebas logicas), con pesos 0,5/0,5 en entrenamiento y evaluacion.

El artefacto es un checkpoint de politica ("reload-verified LoRA policy") pensado para investigacion, no un modelo listo para produccion: el repositorio de 0,4 GB contiene el adaptador `actor/` (la politica entrenada `pi_theta`) y la carpeta `reference/` (la referencia SFT congelada), y no incluye los pesos del modelo base. La ficha se apoya exclusivamente en la model card y en los metadatos de Hugging Face, ya que no se han publicado resultados de evaluacion, licencia ni detalles de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA de rango 16 y alpha 32 |
| Parametros totales | 1,5B en el modelo base; tamano exacto del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Qwen2.5-1.5B-Instruct soporta 32 768 tokens) |
| Tipos de cuantizacion | no disponible; el entrenamiento se hizo en bfloat16 con cuantizacion desactivada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA en `actor/` y `reference/`) |
| Modulos LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros. El entrenamiento emplea el metodo LAPO configurado como `actor_only_diagnostic`, con el backbone congelado (`backbone_frozen=true`) y la referencia congelada (`reference_frozen=true`). Los hiperparametros registrados incluyen rango LoRA 16, alpha 32, dropout 0,0, learning rate 1e-5 con AdamW (betas 0,9 y 0,95, epsilon 1e-8), group size 4, 80 actualizaciones de optimizador, 20 pasos externos, batch efectivo de 256 y una sola epoca. El entrenamiento usa bfloat16, gradient checkpointing, atencion SDPA y 1 GPU asignada.

Los datos de entrenamiento combinan dos fuentes con peso 0,5 cada una: MATH (razonamiento matematico) y ProofWriter OWA depth-5 (razonamiento deductivo con mundo abierto y profundidad 5). El orden de prompts alterna entre ambas (`alternate-math-proofwriter-native-order`), con `old_log_probs` congelado en un snapshot de todo el rollout antes de cualquier actualizacion y evaluacion con 500 ejemplos por dataset. El repositorio guarda un manifiesto (`experiment_manifest.json`) con revisiones exactas y linaje del experimento, y un `policy.json` que permite reconstruir las politicas actor y referencia y los ajustes de mezcla de logits. La model card indica explicitamente que los adaptadores no deben fusionarse.

## Capacidades

- Generacion de texto autoregresiva en el base Qwen2.5-1.5B-Instruct; el adaptador esta orientado a tareas de razonamiento.
- Razonamiento matematico: entrenado sobre el conjunto MATH con peso 0,5.
- Razonamiento deductivo y demostracion logica: entrenado sobre ProofWriter OWA depth-5 con peso 0,5.
- Generacion con parada por cadenas: la configuracion de evaluacion usa `stop-answer` y `stop_on_eos` con un maximo de 512 tokens nuevos, lo que sugiere salidas con formato de respuesta delimitada.
- No hay evidencia en la model card de soporte de tool calling, agentes, vision, audio ni modo de razonamiento (etiquetas think) especifico.

## Casos de uso

- Investigacion en ajuste por politica con mezcla de dominios: el repositorio incluye manifiesto, configuracion y checkpoints al 25/50/75/100 %, lo que permite reproducir o auditar el entrenamiento LAPO.
- Diagnostico de estabilidad de rollouts: la configuracion guarda `old_log_probs` por snapshot completo y evaluacion con `seed_base` y `k=4`, util para estudiar varianza y colapso de politica.
- Evaluacion de olvido catastrófico: al estar congelado el backbone, se puede medir cuanto del rendimiento en MATH y ProofWriter se obtiene solo con el adaptador frente al modelo base.
- Analisis de adaptadores LoRA: las carpetas `actor/` y `reference/` separadas permiten comparar la diferencia entre politica entrenada y referencia SFT sin fusionar pesos.
- Experimentos de mezcla de logits: `policy.json` documenta los ajustes de mezcla, util para estudiar tecnicas de interpolacion de politicas.
- Prototipado en entornos con pocos recursos: el adaptador es pequeno (repo de 0,4 GB) y puede cargarse sobre una copia cuantizada del base de 1,5B en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: estimacion para el base de 1,5B en bfloat16 alrededor de 3-4 GB mas KV cache; el adaptador anade una cantidad no disponible pero pequena. Los adultos no deben asumir cifras exactas porque la model card no las publica.
- GPU recomendadas: cualquiera con al menos ~4 GB de VRAM en bfloat16; con cuantizacion de 4 bits puede ejecutarse en GPU de consumo como RTX 3060 o superiores, aunque el repositorio no proporciona archivos GGUF.
- Entrenamiento: el propio autor uso 1 GPU con bfloat16, gradient checkpointing y batch efectivo 256; la VRAM exacta no esta indicada.
- Opciones de despliegue: el adaptador solo se carga sobre Qwen2.5-1.5B-Instruct (revision fijada) mediante la libreria `transformers` y PEFT; vLLM, llama.cpp, Ollama y TGI requeririan convertir o fusionar el adaptador, algo que la model card desaconseja explicitamente para mantener la separacion actor/referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa cuantitativa no es posible. Como referencia estructural:

| Modelo | Base | Parametros | Adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-math-proofwriter-lapo-attempt-3 | Qwen2.5-1.5B-Instruct | 1,5B | LoRA (actor + reference) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | Qwen2.5 | 1,5B | no | Apache 2.0 (segun el autor original, no verificada aqui) | ampliamente disponible |
| Adaptadores LoRA para MATH de terceros | Qwen2.5-1.5B-Instruct | 1,5B | LoRA | variable | no disponible en esta busqueda |

## Limitaciones y advertencias

- El modelo no ha publicado ninguna metrica de evaluacion; no se puede afirmar que mejore al base en MATH o ProofWriter.
- La model card advierte explicitamente de que el adaptador `actor/` debe cargarse sobre el modelo base fijado y que los adaptadores no deben fusionarse; ignorar esto invalida la configuracion de inferencia actor-only.
- La carpeta `reference/` no es la politica entrenada; usarla por error produce resultados incorrectos.
- El entrenamiento se limita a dos dominios (MATH y ProofWriter) con 80 actualizaciones de optimizador y una epoca; el riesgo de sobreajuste a esos formatos y de degradar conversacion general es alto, aunque no cuantificado.
- No hay datos sobre sesgos, idiomas ni comportamiento en dominios fuera de matematicas y logica.
- Licencia y restricciones de uso no estan publicadas en Hugging Face; la model card remite a las licencias y restricciones originales del modelo base y de los datasets, por lo que el uso comercial queda sin determinar sin revisar ambas fuentes.
- Riesgo de alucinacion no evaluado; no hay datos de calibracion ni de evaluacion con temperatura 0 mas alla de la configuracion de evaluacion indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xw1234gan/qwen2.5-1.5b-math-proofwriter-lapo-attempt-3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Run de W&B: https://wandb.ai/xigan-uc-san-diego/lapo-lora/runs/bae14a3977d10e4c5d3ca2197664c6196476c656aefa4a90aa7c84f741122370-a01
- Proyecto W&B: https://wandb.ai/xigan-uc-san-diego/lapo-lora
