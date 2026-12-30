# RockTheBoat/DataDecide-300M-OPRD-D50-v03-200

## Resumen

DataDecide-300M-OPRD-D50-v03-200 es un modelo experimental de 300M de parametros publicado por el usuario RockTheBoat en Hugging Face, derivado de `allenai/DataDecide-dolma1_7-300M` mediante destilacion de conocimiento por destilacion de preferencias/representaciones (OPRD, segun las etiquetas del repositorio). El checkpoint corresponde al step 200 de un proceso de destilacion que parte del modelo base en el step 42500 (seed por defecto) y utiliza como profesor el step 45787 de la misma familia.

El modelo pertenece a la familia DataDecide de AI2, una suite de modelos de ~300M de parametros entrenados sobre el corpus Dolma 1.7 con configuraciones controladas, pensada para estudiar el impacto de decisiones de datos y entrenamiento a pequena escala. Este checkpoint concreto se convierte a la arquitectura Llama para su uso con el ecosistema estandar (safetensors, transformers).

Su relevancia es metodologica mas que de producto: sirve para reproducir y comparar tecnicas de destilacion sobre checkpoints intermedios de DataDecide. La model card reporta una NLL final en held-out Dolma de 2.3631 frente a 2.3607 del modelo de partida, es decir, ligeramente peor que el punto de inicio en esa metrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), convertido desde el checkpoint original |
| Parametros totales | 371.491.840 (segun metadatos del Hub; etiquetado como 300M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint DataDecide de ~300M de parametros (`allenai/DataDecide-dolma1_7-300M`) entrenado sobre el corpus Dolma 1.7. Sobre ese checkpoint se aplica un proceso de destilacion con profesor (`step45787-seed-default`), configuracion identificada en la model card como `datadecide_white_v03_head_norm`. El entrenamiento utiliza batch de 64 y un peak learning rate de 2e-5.

Los pesos resultantes se convierten a la arquitectura Llama, lo que permite cargarlos con implementaciones estandar de transformers. La model card no detalla la composicion exacta del dataset de destilacion, el numero de tokens vistos ni si se emplearon tecnicas adicionales de RLHF o DPO; la etiqueta `knowledge-distillation` y el acronimo `oprd` son los unicos indicios sobre el metodo. El checkpoint publicado es el step 200 del proceso.

## Capacidades

- Generacion de texto autoregresiva como modelo base (sin ajuste instructivo declarado).
- Modelo de lenguaje de proposito general a escala pequena, orientado a experimentacion en destilacion.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documentan capacidades de razonamiento extendido, vision, audio ni modo pensamiento.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: el checkpoint permite reproducir el pipeline OPRD sobre un punto de partida publico (DataDecide 300M) y comparar curvas de NLL en held-out Dolma frente al modelo sin destilar.
- Ablaciones de hiperparametros: con batch 64 y LR 2e-5 documentados, sirve como referencia para estudiar el efecto del learning rate y el numero de pasos en destilacion a 300M.
- Estudio de la brecha a checkpoint intermedio: al partir del step 42500 y destilar hasta el step 200, es util para medir si la destilacion desde un profesor mas avanzado recupera rendimiento en tareas downstream.
- Banco de pruebas de pipelines de evaluacion: por su tamano reducido cabe en una unica GPU consumer, lo que facilita ejecutar suites de evaluacion completas (perplejidad, benchmarks de eleccion multiple) en ciclos rapidos.
- Base para fine-tuning ligero: es un punto de partida entrenable en una GPU con memoria moderada para experimentos de adaptacion con LoRA o full fine-tuning en dominios concretos.
- Analisis de la conversion a formato Llama: permite validar que la conversion desde el formato original de DataDecide conserva el comportamiento del modelo (comparando NLL antes y despues de la conversion).

## Benchmarks y rendimiento

La model card solo reporta la perdida (NLL) en held-out Dolma:

| Metrica | DataDecide-300M-OPRD-D50-v03-200 | Modelo de partida (step42500-seed-default) |
|---|---|---|
| Held-out Dolma NLL | 2.3631098 | 2.3606719 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,5 GB para pesos (371M parametros), mas overhead de activaciones y KV cache.
- En fp16/bf16: ~0,75 GB de pesos, apto para cualquier GPU consumer con 4 GB o mas.
- En cuantizacion de 8 bits: ~0,4 GB; en 4 bits: ~0,2 GB (estimaciones teoricas; el autor no publica versiones cuantizadas).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) o superiores; tambien CPU para pruebas puntuales.
- Opciones de despliegue: transformers con pesos safetensors; por su arquitectura Llama es compatible con vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF (conversion no publicada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D50-v03-200 | 371M | No disponible | NLL 2.3631 (held-out Dolma) | No disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M | ~300M | No disponible | NLL 2.3607 (en el step de partida) | No disponible | Hugging Face |
| Otros checkpoints DataDecide 300M | ~300M | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El rendimiento en NLL empeora ligeramente respecto al modelo de partida (2.3631 frente a 2.3607), por lo que este checkpoint no debe usarse como sustituto directo del original sin evaluacion previa.
- Es un modelo experimental, sin ajuste instructivo: no esta pensado para uso conversacional directo.
- Licencia no declarada en el Hub ni en la model card: el uso comercial queda sujeto a los terminos del modelo base y del repositorio original, que deben verificarse.
- No se documentan sesgos, idiomas soportados ni cobertura de dominio del proceso de destilacion.
- Sin datos de evaluacion en benchmarks estandar, no es posible afirmar mejoria en tareas downstream.
- Riesgo de alucinacion inherente a modelos base de 300M sin evaluacion especifica.
- El cambio de arquitectura a Llama puede introducir diferencias sutiles respecto al formato original; conviene validar con evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-v03-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
