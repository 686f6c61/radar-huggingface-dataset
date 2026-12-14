# Sudhendra/Llama-3.3-70B-EAGLE3-JSON-JIT

## Resumen

Llama-3.3-70B-EAGLE3-JSON-JIT es un modelo borrador (*draft model*) de decodificación especulativa EAGLE-3 diseñado como complemento directo (*drop-in*) de Llama-3.3-70B-Instruct. Lo publica el usuario Sudhendra y deriva del borrador oficial `yuhuili/EAGLE3-LLaMA3.3-Instruct-70B`, cuyo vocabulario de borrador (32.000 tokens frente a los 128.256 del vocabulario completo de Llama 3) provoca que aproximadamente el 24,93 % de los tokens generados en tareas de JSON y *tool calling* queden fuera del vocabulario del borrador (`P_draft = 0`), degradando el rendimiento por debajo incluso de la búsqueda N-gram en CPU de SGLang.

Este *checkpoint* reasigna 160 de las 32.000 entradas frías del vocabulario del borrador (un 0,5 %) a tokens frecuentes de JSON y *tool calling*, inicializándolos desde el `lm_head` congelado del modelo de 70B, y aplica tres épocas de adaptación por *unrolled KL* (*test-time training*) sobre 1.200 trazas *on-policy*. El resultado es una reducción del OOV en el conjunto de retención de 56,7 veces (de 24,93 % a 0,44 %) y una mejora de rendimiento de hasta el 123,3 % frente al borrador oficial, con hasta 177,7 tok/s y un TPOT medio de 3,60 ms en una H200. Es relevante porque demuestra que ajustar el vocabulario del borrador al dominio de despliegue real (JSON, *tool calling*) ofrece ganancias sustanciales sin modificar el motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (borrador de decodificacion especulativa para Llama-3.3-70B-Instruct); clase `LlamaForCausalLMEagle3` |
| Parametros totales | 1.576.194.560 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; heredada del modelo objetivo Llama-3.3-70B-Instruct (128.000 tokens en el modelo base) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el modelo objetivo puede servirse en FP8 o BF16) |
| Idiomas soportados | No disponibles (heredados del modelo objetivo Llama-3.3-70B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador EAGLE-3, no de un modelo generativo autonomo: se acopla a Llama-3.3-70B-Instruct para proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la decodificacion. El *checkpoint* parte del borrador oficial `yuhuili/EAGLE3-LLaMA3.3-Instruct-70B` y modifica sus buffers `d2t` / `t2d` para reasignar 160 de las 32.000 posiciones del vocabulario reducido a tokens de alta frecuencia en JSON y *tool calling*, inicializados desde el `lm_head` congelado del modelo de 70B.

El entrenamiento consiste en tres epocas de adaptacion por *unrolled KL* con *test-time training* sobre 1.200 trazas *on-policy*, con un 15 % de *replay* de Alpaca y un anclaje KL de 0,1 frente al borrador base. Todo el proceso se ejecuto en una unica NVIDIA H200. El conjunto de evaluacion son 40 prompts de *tool calling* no vistos, sin solapamiento de esquemas con el entrenamiento y con unas 31-33 tokens de salida por llamada.

## Capacidades

- Decodificacion especulativa para Llama-3.3-70B-Instruct (FP8 o BF16) mediante SGLang con el algoritmo EAGLE3.
- Reduccion drastica del OOV en el dominio JSON y *tool calling* (de 24,93 % a 0,44 % en el conjunto de retencion).
- Integracion directa en SGLang sin parches al motor (*stock SGLang, zero engine patches*).
- Mantenimiento de la paridad de distribucion: KL simetrica *top-5* frente al modelo objetivo de 0,00535 (frente a 0,00468 del borrador oficial).
- Retencion OOD en chat general: 101,1 % de la longitud de aceptacion del borrador oficial en MT-Bench no visto (tau = 3,02 frente a 2,98).
- No dispone de capacidades generativas propias: no genera texto, codigo ni razonamiento de forma autonoma; su funcion es proponer tokens para el modelo objetivo.

## Casos de uso

- Servicio de *tool calling* en produccion: desplegar Llama-3.3-70B-Instruct con este borrador en SGLang reduce el TPOT de 19,66 ms a 3,60 ms (K=7) y el coste por millon de tokens de salida de 28,85 USD a 7,80 USD en una H200, lo que resulta adecuado para agentes que emiten llamadas a funciones cortas.
- Pipelines de agentes con salidas JSON estructuradas: al eliminar el OOV en tokens de JSON, el borrador propone correctamente claves, comillas y delimitadores, evitando rechazos frecuentes en la verificacion.
- Reduccion de costes de inferencia en produccion: con 177,7 tok/s y 7,80 USD por millon de tokens frente a los 28,85 USD del modelo sin especulacion, el ahorro es de aproximadamente el 73 % en el escenario medido.
- Despliegue con SGLang sin modificar el motor: la configuracion se limita a anadir `--speculative-algorithm EAGLE3`, `--speculative-draft-model-path` y los parametros de pasos y top-k, lo que simplifica la integracion en infraestructura existente.
- Evaluacion comparativa de tecnicas de especulacion: sirve como referencia reproducible (con scripts en github.com/Sudhendra/gpudyno) para medir el impacto del ajuste de vocabulario del borrador frente a N-gram lookup y al borrador oficial.
- Chat general con requisitos de latencia baja: la retencion OOD del 101,1 % en MT-Bench indica que la adaptacion al dominio JSON no degrada el rendimiento en conversacion general, por lo que puede usarse como borrador unico en cargas mixtas.

## Benchmarks y rendimiento

Evaluacion en 40 prompts de *tool calling* no vistos (0 solapamiento de esquemas con entrenamiento, ~31-33 tokens de salida, concurrencia c=1, 1x NVIDIA H200 SXM, 4,226 TB/s, precio 4,99 USD/h):

| Arm | Throughput | p50 TPOT | Mean Accept Length (tau) | Holdout OOV | vs Official Best-K | Cost / 1M Output Tok |
|---|---:|---:|---:|---:|---:|---:|
| Stock 70B FP8 | 48,0 tok/s | 19,66 ms | 1,00 | - | - | 28,85 USD |
| Official EAGLE-3 (K=5, best-K) | 79,6 tok/s | 10,66 ms | 2,21 | 24,93 % | baseline | 17,42 USD |
| SGLang N-gram Lookup | 99,6 tok/s | 8,53 ms | 3,65 | - | +25,1 % | 13,92 USD |
| Este modelo (K=5) | 154,5 tok/s | 4,48 ms | 4,39 | 0,44 % | +94,1 % | 8,97 USD |
| Este modelo (K=7) | 177,7 tok/s | 3,60 ms | 5,37 | 0,44 % | +123,3 % | 7,80 USD |

- Aceleracion emparejada de TPOT frente a Stock 70B FP8 (K=7): 5,34x (IC bootstrap al 95 % [5,12x, 5,49x]).
- Aceleracion frente a SGLang N-gram lookup (K=7): +78,5 %.
- KL simetrica *top-5* frente a Stock 70B FP8 (20 prompts de retencion): 0,00535 (borrador oficial: 0,00468).
- Retencion OOD en MT-Bench no visto (40 prompts, K=5): tau = 3,02 frente a 2,98 del borrador oficial; 117,9 frente a 119,5 tok/s.

## Requisitos de hardware

- VRAM estimada para el borrador: el repositorio ocupa 3,2 GB en safetensors; el modelo objetivo Llama-3.3-70B-Instruct en FP8 requiere aproximadamente 70 GB de VRAM y en BF16 alrededor de 140 GB.
- GPU recomendadas: los benchmarks se realizaron en 1x NVIDIA H200 SXM (4,226 TB/s). No se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: el borrador en si es pequeno, pero el modelo objetivo de 70B no cabe en GPU de consumo en FP8/BF16 sin cuantizacion adicional; no hay datos de despliegue en RTX 4090.
- Opciones de despliegue: SGLang (verificado en silicio). vLLM no ha sido evaluado en servicio en vivo segun la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: 177,7 tok/s con TPOT de 3,60 ms (K=7) y 154,5 tok/s con TPOT de 4,48 ms (K=5) en H200 con c=1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (tau / tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Llama-3.3-70B-EAGLE3-JSON-JIT) | Borrador EAGLE-3 | 1.576 M | Heredado del objetivo (128.000) | 5,37 / 177,7 (K=7) | Apache 2.0 | Hugging Face |
| yuhuili/EAGLE3-LLaMA3.3-Instruct-70B | Borrador EAGLE-3 oficial | No disponible | Heredado del objetivo | 2,21 / 79,6 (K=5) | No disponible | Hugging Face |
| SGLang N-gram Lookup | Metodo sin modelo | No aplica | No aplica | 3,65 / 99,6 | No aplica | Incluido en SGLang |
| Stock Llama-3.3-70B-Instruct FP8 (sin especulacion) | Modelo objetivo | 70.000 M | 128.000 | 1,00 / 48,0 | Llama 3.3 Community License | Hugging Face |

## Limitaciones y advertencias

- Especifico del objetivo: solo funciona con Llama-3.3-70B-Instruct (FP8 o BF16), no con otras familias de modelos.
- Los benchmarks se limitan a llamadas a herramientas de un solo turno y salidas cortas (~31-33 tokens). Para generacion de codigo larga (~200-240 tokens) y alta concurrencia (c=1..32) el autor remite a otro checkpoint (`Sudhendra/Llama-3.3-70B-EAGLE3-Coding-JIT`).
- vLLM no ha sido evaluado en servicio en vivo; solo hay verificacion en SGLang.
- Las mediciones se realizaron con concurrencia c=1; el rendimiento con mayor concurrencia no esta documentado.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion independiente por parte de la comunidad.
- Los idiomas soportados no estan declarados; dependen del modelo objetivo.
- No se han publicado datos sobre sesgos ni sobre riesgo de alucinacion especificos del borrador; al ser un modelo de especulacion, la salida final la determina el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhendra/Llama-3.3-70B-EAGLE3-JSON-JIT
- Borrador oficial base: https://huggingface.co/yuhuili/EAGLE3-LLaMA3.3-Instruct-70B
- Checkpoint para codigo y alta concurrencia: https://huggingface.co/Sudhendra/Llama-3.3-70B-EAGLE3-Coding-JIT
- Repositorio con pipeline de entrenamiento y scripts de reproduccion: https://github.com/Sudhendra/gpudyno
