# oneiron-dev/Qwen3.8-27B-SoloSpec-LoRA

## Resumen

Qwen3.8-27B-SoloSpec-LoRA es un adaptador LoRA de 472,0 MiB publicado por oneiron-dev para el modelo Qwen/Qwen3.8-27B (27B parametros, revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0). Su proposito no es mejorar la calidad del modelo, sino acelerar la inferencia mediante decodificacion especulativa con el metodo SoloSpec (arXiv:2604.04921), en el que el mismo modelo objetivo actua como borrador con el adaptador activado y como verificador con el adaptador desactivado en una sola pasada.

El resultado declarado por el autor es una mejora de 1,72x en extremo a extremo sobre NVIDIA RTX 4090 (104,09 tok/s frente a 60,41 tok/s) y de 1,80x en fase de decodificacion (113,06 tok/s frente a 62,78 tok/s), con una media de 2,0198 tokens aceptados por ronda y cero diferencias de tokens respecto a la decodificacion simple en 58.100 paineles de prueba.

Es relevante ahora porque evita cargar un segundo modelo borrador completo: solo anade 472 MiB sobre el modelo base y alcanza 18.989 MiB de pico de VRAM, lo que permite ejecutar un modelo de 27B con decodificacion especulativa en una unica GPU de consumo. La contrapartida es un alcance muy restringido: solo tiene sentido con decodificacion voraz de un unico usuario, contexto corto y hardware RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; mecanismo de decodificacion especulativa SoloSpec |
| Parametros totales | Adaptador de 472,0 MiB; parametros del adaptador no disponibles; modelo base de 27B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor indica que el adaptador no esta pensado para contextos largos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se acopla al modelo base Qwen3.8-27B de 27B parametros y sigue el esquema SoloSpec: durante la generacion, el modelo produce filas de borrador con el LoRA activado y, en la misma pasada, verifica las propuestas previas con el LoRA desactivado. De este modo no se necesita un segundo modelo borrador y la prediccion especulativa se mantiene dentro del propio modelo objetivo. El adaptador no debe fusionarse nunca en los pesos base, porque las filas de verificacion tienen que ejecutarse obligatoriamente con el adaptador desactivado.

Los datos de entrenamiento (tokens, composicion del dataset, posible RLHF o DPO) no estan disponibles en la informacion proporcionada. El unico dato metodologico declarado es la evaluacion: ventana de decodificacion voraz de un solo usuario, con el modo de pensamiento desactivado y hasta 64 tokens nuevos por prompt, sobre un conjunto retenido de 581 prompts (541 de IFEval, 20 de HumanEval y 20 de GSM8K).

## Capacidades

- Aceleracion de decodificacion especulativa de un solo usuario mediante el adaptador SoloSpec sobre Qwen3.8-27B.
- Generacion de texto, razonamiento, codigo y matematicas heredadas del modelo base, aunque el adaptador no las modifica per se.
- Preserva exactitud de token respecto a la decodificacion simple: 0 diferencias en 66.030 pasos de decodificacion sobre los 581 prompts evaluados.
- Media de 2,0198 tokens aceptados por ronda de verificacion.
- No soporta muestreo no voraz (non-greedy).
- No soporta batching multiusuario.
- No soporta contextos largos.
- No soporta entradas multimodales.
- No soporta hardware distinto de NVIDIA RTX 4090 (SM 89).
- No soporta tool calling ni function calling (no disponible en la informacion).
- No soporta agentes ni razonamiento multi-paso como capacidad especifica del adaptador.

## Casos de uso

- Generacion de codigo asistida en una estacion de trabajo con RTX 4090: el adaptador permite obtener 104,09 tok/s en extremo a extremo frente a 60,41 tok/s en decodificacion simple, lo que acelera tareas interactivas de autocompletado y refactorizacion para un unico desarrollador.
- Evaluacion rapida de prompts en investigacion: sobre paneles de prompts de tipo instruccion (IFEval), permite barrer 581 prompts en una sola GPU con garantias de identidad de tokens frente a la decodificacion simple.
- Laboratorio de tecnicas de decodificacion especulativa: sirve como implementacion de referencia de SoloSpec (arXiv:2604.04921), con un runner temporal en infer.py para RTX 4090, util para medir aceptacion media de tokens por ronda.
- Prototipado de agentes de un solo tenant: el modelo base aporta razonamiento y generacion de codigo; con 104 tok/s se pueden encadenar varias llamadas secuenciales desde un cliente local, siempre que se use decodificacion voraz y prompts cortos.
- Servicio interno de un solo usuario en produccion: cuando el perfil de uso es de una persona generando hasta 64 tokens nuevos por peticion, el adaptador reduce la latencia de forma directa sin necesidad de desplegar vLLM, SGLang ni un segundo borrador.
- Benchmarking de cuantizaciones y runners sobre Qwen3.8-27B: permite comparar la calidad de implementaciones de inferencia en RTX 4090 usando como linea base la decodificacion simple por tokens.
- Validacion de fidelidad de runners: el conjunto de 66.030 pasos de decodificacion permite verificar que una implementacion reproduce exactamente los tokens del modelo base antes de introducir optimizaciones, ya que el autor comprueba 0 diferencias.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, "verified": false).

| Metrica | Valor |
|---|---|
| Tarea | Speculative decoding, single user, greedy (RTX 4090) |
| Dataset | Held-out 581-prompt panel (541 IFEval, 20 HumanEval, 20 GSM8K) |
| End-to-end throughput | 104,09 tok/s |
| End-to-end speedup vs plain decoding | 1,723 |
| Decode throughput | 113,06 tok/s |
| Decode speedup vs plain decoding | 1,8008 |
| Mean accepted tokens per round | 2,0198 |

Adicionalmente el autor declara: 0 diferencias de tokens en 66.030 pasos de decodificacion sobre los 581 prompts respecto a su propio runner sin adaptador, 18989 MiB de pico de memoria, 60,41 tok/s de referencia extremo a extremo y 62,78 tok/s de referencia en decodificacion, y que la comparacion no se ha realizado frente a otro programa distinto del suyo.

## Requisitos de hardware

- VRAM estimada: 18989 MiB de pico con el stack completo (472,0 MiB del adaptador mas pesos base, estado KV y runner). El adaptador por si solo ocupa 472,0 MiB.
- GPU recomendada: NVIDIA RTX 4090 24 GB (SM 89) obligatoria. El autor no da soporte a otro hardware.
- Cabe en GPU de consumo: si, exclusivamente en RTX 4090.
- Opciones de despliegue: runner temporal propio (infer.py) incluido en el repositorio, con Python 3.12, CUDA 12.8 NVRTC, PyTorch 2.11.0, Triton 3.6.0, Transformers 5.18.0, safetensors, tokenizers y NumPy. El autor indica que llama.cpp, vLLM, SGLang y mlx-lm no tenian soporte nativo para este layout a 26 de diciembre de 2026.
- Latencia y throughput: 104,09 tok/s extremo a extremo y 113,06 tok/s en decodificacion en decodificacion voraz de un usuario con hasta 64 tokens nuevos; no se proporcionan cifras de latencia del primer token.
- Sistema operativo: Linux.

## Comparativa con modelos similares

No se han proporcionado datos de otros adaptadores SoloSpec ni de otros mecanismos de decodificacion especulativa sobre Qwen3.8-27B, por lo que no puede construirse una comparativa cuantitativa con modelos o adaptadores equivalentes.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base, decodificacion simple) | 27B | No disponible | 60,41 tok/s extremo a extremo; 62,78 tok/s decodificacion (RTX 4090) segun el autor | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-SoloSpec-LoRA (v0) | Adaptador 472,0 MiB | No disponible | 1,6316x de mejora extremo a extremo segun el changelog | Apache-2.0 | Version anterior |
| Qwen3.8-27B-SoloSpec-LoRA (v1, actual) | Adaptador 472,0 MiB | No disponible | 104,09 tok/s extremo a extremo, 1,723x | Apache-2.0 | Hugging Face |
| Otros borradores especulativos sobre el mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo funciona con decodificacion voraz (greedy). No es valido para muestreo no voraz.
- Solo es valido para un unico usuario: no admite batching multiusuario.
- No esta pensado para contextos largos; el autor pide expresamente evitarlo en ese caso.
- No soporta entradas multimodales.
- Solo funciona en NVIDIA RTX 4090 (SM 89); no hay soporte para otra GPU.
- Solo esta fijado a la revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0 de Qwen/Qwen3.8-27B y no funciona con otros modelos ni con otras revisiones.
- Nunca debe fusionarse en los pesos base: las filas de verificacion deben ejecutarse con el adaptador desactivado.
- La penalizacion de rendimiento se ha medido exclusivamente con su propio runner; no se ha comparado con otro programa, por lo que los speedups son relativos a la linea base del autor.
- El repo incluye un runner temporal y no se ha publicado soporte nativo en llama.cpp, vLLM, SGLang ni mlx-lm a 26 de diciembre de 2026.
- La descarga del repositorio no incluye Qwen/Qwen3.8-27B; han de descargarse por separado los pesos base.
- Los datos de benchmarks estan marcados como no verificados.
- Licencia Apache-2.0, permisiva para uso comercial, pero el adaptador solo es valido en el escenario descrito y su uso fuera de ese escenario no esta soportado.
- No se dispone de informacion sobre sesgos ni sobre comportamiento del modelo mas alla de la linea base de Qwen3.8-27B.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/oneiron-dev/Qwen3.8-27B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper SoloSpec: https://arxiv.org/abs/2604.04921
- Datos de release en JSON: https://huggingface.co/oneiron-dev/Qwen3.8-27B-SoloSpec-LoRA/resolve/main/oneiron-release.json
