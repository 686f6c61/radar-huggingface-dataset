# oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF

## Resumen

Qwen3.8-27B-DFlash2-RedHatAI-GGUF es un drafter (modelo borrador) para decodificación especulativa, desarrollado por oneiron-dev y publicado en Hugging Face. No es un modelo conversacional autonomo: su funcion es proponer varios tokens candidatos que el modelo objetivo Qwen3.8-27B (27.000 millones de parametros) verifica en paralelo, acelerando la generacion de texto sin cambiar la distribucion final de salida. El paquete contiene aproximadamente 1.976 millones de parametros en formato GGUF y esta disenado para ejecutarse junto al modelo base en llama.cpp.

El modelo resulta relevante porque la decodificacion especulativa es una de las tecnicas mas efectivas para reducir la latencia en inferencia local de modelos grandes. Segun los datos del autor, con un drafter DFlash-2 en una RTX 4090 y decodificacion greedy sobre IFEval-80, la tasa de decodificacion pasa de 51,94 a 140,12 tok/s (un factor de 2,70x respecto a Qwen3.8-27B en UD-Q4_K_M sin drafter). La licencia es Apache 2.0 y el modelo esta orientado a un unico usuario interactivo, no a servir lotes grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (drafter para decodificacion especulativa DFlash-2 sobre Qwen3.8-27B) |
| Parametros totales | 1.976.834.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 4096) |
| Tipos de cuantizacion | Q4_0_D2 y Q3_K_M_D2 (formatos GGUF especificos del drafter) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.8-27B (relacion: drafter) |
| Tamano del repositorio | 9,2 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en la tecnica DFlash-2. En este esquema, el drafter genera una secuencia corta de tokens candidatos (hasta 7 con `--spec-draft-n-max 7`) y el modelo objetivo Qwen3.8-27B los verifica en una sola pasada, aceptando el prefijo correcto hasta el primer desajuste. El drafter no puede responder de forma autonoma: depende siempre del modelo objetivo. El autor indica que la arquitectura concreta, el numero de tokens de entrenamiento y la composicion del dataset no se detallan en la informacion disponible.

La innovacion destacable es el uso de cabeceras cuantizadas especificas ("VocaTrim d2t-98K Q4_0 head" sobre Q4_0_D2/Q3_K_M_D2) que reducen el coste de memoria del drafter manteniendo la tasa de aceptacion. En la actualizacion del 23 de diciembre de 2026, el autor reporta que Q4_0_D2 alcanzo 1,0447x respecto al drafter de z-lab sobre IFEval-80 fresco. El drafter se distribuye en dos variantes: Q4_0_D2 (mas rapida) y Q3_K_M_D2 (menos disco y algo menos de VRAM).

## Capacidades

- Generacion de texto asistida por decodificacion especulativa: acelera la decodificacion de Qwen3.8-27B manteniendo la verificacion del modelo objetivo.
- Verificacion conjunta de multiples candidatos: el modelo objetivo comprueba varias propuestas a la vez y conserva el prefijo valido.
- Integracion con llama.cpp mediante el tipo de especulacion `draft-dflash2`.
- Soporte en llama-server con parametros `--spec-draft-n-max` y `--spec-draft-p-min`.
- Capacidad multilingue: no disponible (etiqueta de idioma: en).
- No dispone de tool calling, vision, audio ni modo de razonamiento propio: esas capacidades pertenecen al modelo objetivo Qwen3.8-27B.

## Casos de uso

- Aceleracion de inferencia local para un unico usuario: ejecutar Qwen3.8-27B en una RTX 4090 con el drafter Q4_0_D2 para reducir la latencia entre tokens en tareas interactivas de chat o generacion de texto, donde el autor reporta 140,12 tok/s frente a 51,94 tok/s sin drafter.
- Asistentes de codigo en estacion de trabajo: usar llama-server con el drafter para generar completados de codigo de forma mas rapida en un entorno de desarrollo local, manteniendo la calidad de salida del modelo objetivo.
- Evaluacion de prompts con decodificacion greedy: en pipelines de evaluacion tipo IFEval donde la reproducibilidad importa, el drafter acelera la generacion sin alterar la politica de decodificacion greedy.
- Prototipado de aplicaciones conversacionales con ventana de 4096 tokens: el ejemplo del autor arranca llama-server con `-c 4096 -np 1`, adecuado para demos y pruebas de concepto de un solo usuario.
- Servidores de inferencia en entornos con VRAM limitada: la variante Q3_K_M_D2 reduce el consumo de disco y VRAM respecto a Q4_0_D2, util cuando el modelo objetivo ya ocupa casi toda la GPU (el autor mide 18.086 MiB de pico con la variante compacta y 18.238 MiB con la rapida).
- Comparacion de drafters en benchmarks propios: el autor compara su drafter con el de z-lab sobre IFEval-80 y un test de matematicas, lo que sirve como referencia para elegir drafter segun la carga de trabajo.
- No se recomienda para servir lotes grandes ni cuando se requiere el fraseo exacto de Qwen sin drafter: el propio autor lo desaconseja en esos casos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Greedy decode en RTX 4090 | IFEval-80 (google/IFEval, 80 prompts held-out) | Tasa de decodificacion ponderada con Q4_0_D2 | 140,12 tok/s |
| Greedy decode en RTX 4090 | IFEval-80 (google/IFEval, 80 prompts held-out) | Speedup Q4_0_D2 frente a UD-Q4_K_M sin drafter | 2,6978x |

Datos adicionales del texto de la model card: la tasa base sin drafter es 51,94 tok/s; el pico de VRAM medido es 18.238 MiB con la variante rapida y 18.086 MiB con la compacta; en un test de matematicas mas pequeno, el drafter de z-lab fue mas rapido; en la actualizacion del 23 de diciembre de 2026, Q4_0_D2 alcanzo 1,0447x frente al drafter de z-lab sobre IFEval-80 fresco.

## Requisitos de hardware

- VRAM estimada: el drafter anade aproximadamente 1.976 millones de parametros en GGUF; el autor reporta picos de 18.238 MiB (variante Q4_0_D2) y 18.086 MiB (Q3_K_M_D2) con el modelo objetivo Qwen3.8-27B en UD-Q4_K_M. Ambos modelos deben caber simultaneamente en la GPU.
- GPU recomendadas: RTX 4090 (medida por el autor con 24 GB de VRAM). No hay datos publicados para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 con el modelo objetivo en Q4 y el drafter en Q4_0_D2 o Q3_K_M_D2, segun las mediciones del autor.
- Opciones de despliegue: llama.cpp (build CUDA con soporte de Qwen3.8 y `draft-dflash2`, version b13171 usada en el benchmark) mediante `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 140,12 tok/s ponderados en RTX 4090 con greedy decoding sobre IFEval-80 y Q4_0_D2; 51,94 tok/s sin drafter. El autor indica que midio velocidad de decodificacion, no tiempo al primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF | 1.976.834.560 (drafter) | no disponible | 140,12 tok/s en IFEval-80 (RTX 4090, Q4_0_D2); 1,0447x vs z-lab en IFEval-80 fresco | apache-2.0 | Hugging Face, GGUF |
| z-lab/Qwen3.8-27B-DFlash2-GGUF | no disponible | no disponible | mas rapido en un test de matematicas pequeno segun el autor; referencia de comparacion en IFEval-80 | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (modelo objetivo sin drafter) | 27.000 millones (aproximado por el nombre) | no disponible | 51,94 tok/s en IFEval-80 (RTX 4090, UD-Q4_K_M) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El drafter no puede responder de forma autonoma: requiere siempre Qwen3.8-27B como modelo objetivo y ambos deben residir simultaneamente en memoria.
- El autor advierte de que una eleccion de token cercana puede cambiar el resto de la respuesta; si se necesita el fraseo exacto de Qwen sin drafter, conviene no usar el drafter.
- No se recomienda para servir en lotes: el autor sugiere arrancar sin drafter en escenarios de batch.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible como dato especifico del drafter; hereda el comportamiento del modelo objetivo.
- Limitaciones de idioma: la etiqueta de idioma es unicamente `en`; no se declara soporte multilingue.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas; el modelo base Qwen3.8-27B tiene su propia licencia que debe revisarse por separado.
- Requiere una build de llama.cpp con soporte de Qwen3.8 y `draft-dflash2` (el autor uso b13171); versiones sin ese soporte no cargaran el drafter.
- Los datos de rendimiento son declarados por el autor y estan marcados como no verificados.
- El contexto de ejemplo es 4096 tokens; no se especifica la longitud maxima soportada.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo objetivo en GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Drafter de z-lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF/resolve/main/oneiron-release.json
