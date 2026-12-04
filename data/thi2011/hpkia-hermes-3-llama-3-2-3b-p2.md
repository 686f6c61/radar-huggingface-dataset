# Thi2011/HPKIA-Hermes-3-Llama-3.2-3B-p2

## Resumen

HPKIA-Hermes-3-Llama-3.2-3B-p2 es un artefacto de cuantizacion publicado por el usuario Thi2011 sobre el modelo base NousResearch/Hermes-3-Llama-3.2-3B. No se trata de un modelo entrenado desde cero, sino de un "cartucho" binario en formato propietario `.hpkia v2.0` generado con el motor de compresion HPKIA v2.0 (FWHT128 + RVQ asimetrico + runtime Triton consciente del hardware). El objetivo es reducir el peso del modelo para inferencia en GPUs de gama consumer manteniendo la fidelidad del checkpoint original empaquetado desde un GGUF Q8_0.

El modelo subyacente es Hermes-3-Llama-3.2-3B de NousResearch, un Llama 3.2 de 3B parametros afinado con datos sinteticos y tecnicas de alineacion propietarias de Nous. La ficha se centra en el artefacto HPKIA, ya que la informacion disponible sobre el propio modelo base es la heredada de su model card.

La relevancia de este artefacto es acotada: se publica con 0 descargas y 0 likes, el formato `.hpkia` es propietario y requiere el motor de referencia del autor, y no se han publicado evaluaciones de calidad sobre el modelo comprimido mas alla de una suite cualitativa CLI. Debe tratarse como un experimento de compresion, no como un checkpoint listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (interleaved RoPE + deteccion automatica de ChatML) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el benchmark del autor; limite del modelo base no confirmado en la informacion) |
| Tipos de cuantizacion | Perfil p2: FP8 en atencion + RVQ G=4 L=2 en FFN, L=3 en bloque 0 y salida; empaquetado desde GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (motor HPKIA bajo Apache-2.0) |
| Formato de pesos | `.hpkia v2.0` (cartucho binario, mmap-ready, zero pickle) |
| Tamano del artefacto | 2.139,87 MB (2,2 GB de repo) |
| Modelo base | NousResearch/Hermes-3-Llama-3.2-3B |
| Libreria | hpkia-v2 |

## Arquitectura y entrenamiento

El modelo base es un transformer Llama de 3B parametros con RoPE intercalado y plantilla ChatML. Sobre el no se ha realizado ningun entrenamiento adicional: el artefacto publicado es exclusivamente una recompresion. El motor HPKIA v2.0 aplica una transformada rapida de Walsh-Hadamard (FWHT128) seguida de cuantizacion vectorial residual asimetrica (RVQ) con distintos grados de compresion segun el modulo: atencion en FP8, FFN con G=4 y L=2, y bloques 0 y de salida con L=3 para preservar la fidelidad en los extremos de la red.

El punto de partida es un GGUF Q8_0, lo que significa que el artefacto acumula la perdida de la cuantizacion Q8 original mas la perdida adicional de la recompresion RVQ. No se documentan datos de entrenamiento, tokens vistos, composicion del dataset ni etapas de RLHF/DPO para el modelo base dentro de la informacion proporcionada. El runtime de inferencia es Triton, con configuracion automatica de KV en BF16/FP8 y prefill completo o en chunks de 512.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato ChatML con parada limpia en `<|im_end|>`.
- Generacion de codigo: la suite cualitativa del autor reporta salida correcta en Python (funcion `agrupar_anagramas`).
- Salida de JSON valido, segun la validacion cualitativa del autor.
- Razonamiento y matematicas: capacidades heredadas del modelo base Hermes-3, no verificadas en el artefacto comprimido.
- Tool calling / function calling: no confirmado en la informacion disponible para este artefacto.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de chatbots en GPU consumer: el artefacto arranca en 10,3 s y decodifica a 57,7-58,7 tok/s en una RTX 5060 de 8 GB, lo que permite iterar sobre prompts y plantillas ChatML en local sin infraestructura dedicada.
- Validacion de pipelines de compresion: util para investigadores que quieran reproducir el flujo Q8_0 -> HPKIA v2.0 y medir la degradacion cualitativa frente al checkpoint original.
- Generacion de codigo auxiliar en entornos con VRAM limitada: tareas de autocompletado o generacion de funciones cortas en Python donde la latencia importa mas que la precision absoluta.
- Extraccion de JSON estructurado en flujos de preprocesado: el autor reporta JSON valido en pruebas CLI, adecuado para tareas de etiquetado simple con validacion posterior.
- Benchmarking de runtimes Triton: el comando `bench` del motor genera informes JSON de velocidad y prefill, util para comparar configuraciones de KV BF16/FP8 y tamano de chunk.
- Educacion y demostraciones: modelo pequeno (2,2 GB) que cabe en cualquier GPU moderna y permite explicar cuantizacion vectorial residual en un entorno controlado.
- No recomendado para produccion: sin evaluaciones estandar, sin garantias de fidelidad y con formato propietario.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Carga (boot) | 10,3 s | RTX 5060 8 GB, Windows WDDM, max_seq=8192, KV BF16 |
| Decodificacion | 57,7 - 58,7 tok/s | RTX 5060 8 GB, Windows WDDM |
| Suite cualitativa CLI | Python valido, JSON valido, EOS limpio | RTX 5060 8 GB |
| MMLU / HumanEval / GSM8K | no disponible | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son las mediciones de velocidad y la suite cualitativa del autor.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 2,14 GB en disco; con KV BF16 a 8192 tokens y overhead del runtime Triton, el autor lo ejecuta en 8 GB de VRAM sin problema.
- GPU recomendadas: RTX 5060 8 GB (unica verificada por el autor); cualquier GPU con >= 6-8 GB deberia ser suficiente, aunque no se ha validado.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas (RTX 3060/4060/5060, RX 7600, etc.).
- Opciones de despliegue: exclusivamente el motor HPKIA v2.0 (`python -m engine.v2_triton chat/bench`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.hpkia` es propietario.
- Latencia y throughput: 57,7-58,7 tok/s de decodificacion y 10,3 s de carga en RTX 5060 8 GB con Windows WDDM. No hay datos en Linux ni en otras GPUs.
- Requiere clonar el repositorio del motor, instalar con `pip install -e .` y disponer de Triton y drivers compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Hermes-3-Llama-3.2-3B-p2 | 3B | 8192 (config.) | `.hpkia` propietario | llama3.2 | 0 descargas, formato cerrado |
| NousResearch/Hermes-3-Llama-3.2-3B (base) | 3B | no disponible | safetensors | llama3.2 | Publico en HF |
| Llama-3.2-3B-Instruct (Meta) | 3B | 128K | safetensors, GGUF | llama3.2 | Amplia, ecosistema estandar |
| Qwen2.5-3B-Instruct | 3B | 32K | safetensors, GGUF | Apache-2.0 | Amplia, ecosistema estandar |

La comparacion relevante es contra el propio modelo base y contra alternativas de 3B en formatos estandar. El artefacto HPKIA ofrece un tamano reducido (2,2 GB) y velocidad aceptable, pero pierde interoperabilidad total: no se puede cargar en herramientas estandar y depende de un motor mantenido por un unico autor.

## Limitaciones y advertencias

- Formato propietario `.hpkia`: no compatible con vLLM, llama.cpp, Ollama, TGI ni transformers. Requiere el motor HPKIA v2.0 del autor.
- Sin evaluaciones estandar: no hay MMLU, HumanEval ni GSM8K publicados; la unica validacion es cualitativa.
- Perdida acumulada: parte de un GGUF Q8_0 y aplica RVQ adicional, por lo que la fidelidad frente al checkpoint original es menor que la de un Q8 directo.
- Riesgo de alucinacion: heredado del modelo base Hermes-3, no caracterizado en este artefacto.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas: no se especifican; no asumir multilingue sin validacion.
- Licencia llama3.2: restricciones de uso comercial segun los terminos de Meta; el motor es Apache-2.0 pero los pesos no.
- Estado del repositorio: 0 descargas, 0 likes, creado y actualizado el mismo dia (2026-12-01); sin mantenimiento ni comunidad.
- Dependencia de un unico mantenedor del motor y de drivers Triton; riesgo de rotura en actualizaciones.
- No apto para produccion sin validacion previa exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Hermes-3-Llama-3.2-3B-p2
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.2-3B
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
