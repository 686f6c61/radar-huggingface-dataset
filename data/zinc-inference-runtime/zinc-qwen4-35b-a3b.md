# Zinc-Inference-Runtime/Zinc-Qwen4-35B-A3B

## Resumen

Zinc-Qwen4-35B-A3B es un paquete de inferencia del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Lo distribuye Zinc-Inference-Runtime dentro del ecosistema del motor Zinc (ZIR), un runtime propio disenado para ejecutar modelos MoE grandes en una sola GPU de consumo con 8 GB de VRAM o mas, manteniendo el tronco de atencion en la GPU y los expertos en RAM del sistema.

El modelo no es un entrenamiento original: es una cuantizacion del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es una version "abliterated" de Qwen/Qwen4-35B-A3B, es decir, con la direccion de activaciones responsable de los rechazos eliminada. Por tanto hereda las capacidades del modelo Qwen original y su comportamiento menos restrictivo.

Su relevancia practica esta en el formato: los pesos se empaquetan en ZIR, un formato propietario del motor Zinc que no pueden cargar llama.cpp, vLLM ni transformers. El interes tecnico esta en la compresion agresiva (variante `lite` de 28,72 GiB, con filas PLE en q4g32) y en el desacoplamiento GPU/RAM que permite servir un MoE de 35B en hardware de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible (el benchmark usa prompts de hasta 8.192 tokens, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | Variante `default`: expertos cuantizados, filas PLE en q8g32, tronco y embeddings en BF16/alta precision. Variante `lite`: filas PLE en q4g32, sin vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ZIR (formato propio de Zinc; shards con `manifest.json` firmado con Ed25519) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 35B parametros con aproximadamente 3B activos por token, heredado de Qwen4-35B-A3B. El paquete Zinc no reentrena el modelo: parte del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (revision `f0e908ccd78b6138c1282bf95c45c3750c72a148`) y aplica cuantizacion de los expertos y de las filas PLE (probablemente "parallel layer experts" o similar) mediante la herramienta `zn zir build`. El checkpoint base es una version abliterated del Qwen original, en la que se elimino la direccion de activaciones que produce rechazos.

La innovacion tecnica del paquete es el particionado GPU/RAM: el tronco de atencion y los embeddings residen en VRAM, mientras que los expertos y las filas PLE se leen de RAM o disco bajo demanda. Esto permite ejecutar el modelo con 8 GB de VRAM. Ademas, el paquete incluye una cabeza de borrador MTP (multi-token prediction) de 1,60 GiB para decodificacion especulativa opcional, y un modulo de vision de 0,83 GiB en la variante `default`. Los shards estan firmados y verificados por SHA-256 en cada `manifest.json`.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo Qwen4-35B-A3B.
- Generacion de codigo y matematicas (el benchmark de calidad mide divergencia KL sobre textos de codigo, matematicas y prosa).
- Capacidades de vision en la variante `default` (modulo de vision de 0,83 GiB); la variante `lite` no incluye vision.
- Decodificacion especulativa mediante cabeza MTP opcional (`--no-mtp` para omitirla).
- Prompt lookup activado por defecto en `zn chat` y `zn serve`, que acelera texto repetitivo como ediciones de codigo.
- Comportamiento menos restrictivo que el modelo original por la abliteracion del checkpoint base.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: el modelo puede generar y editar codigo en un equipo con una RTX 3070 Ti de 8 GB, ya que el tronco vive en VRAM y los expertos en RAM; el prompt lookup acelera las ediciones repetitivas.
- Servicio de inferencia en un solo nodo de gama media: `zn serve` permite exponer el modelo como API con 66-69 tok/s de decodificacion y prefill de 2.700 tok/s, suficiente para un equipo pequeno.
- Procesamiento de documentos largos: con prompts de 8.192 tokens y tiempo al primer token de 3,0 s, es viable resumir o extraer informacion de documentos extensos.
- Razonamiento matematico y analisis tecnico: la divergencia KL frente a BF16 en matematicas es de 0,0185, la mas baja de las tres categorias medidas, lo que indica fidelidad alta en ese dominio.
- Prototipado de agentes con contexto largo: la ventana de 8.192 tokens y el modo servidor permiten iteraciones multi-paso sobre codigo o datos.
- Despliegue en entornos con restricciones de memoria: la variante `lite` ha funcionado bajo un limite duro de 14 GB de RAM, lo que la hace apta para maquinas modestas.
- Evaluacion de modelos abliterated: util para investigadores que quieran medir el efecto de la eliminacion de rechazos sin montar infraestructura de GPU grande.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en RTX 3070 Ti (8 GB), Ryzen 7 9700X, 32 GB DDR5, Zinc 1.0:

| Metrica | `default` | `lite` |
|---|---|---|
| Decodificacion tras prompt corto | 69,4 tok/s | 68,1 tok/s |
| Decodificacion tras prompt de 8.192 tokens | 66,9 tok/s | 66,6 tok/s |
| Prefill con 8.192 tokens | 2.719 tok/s | 2.669 tok/s |
| Tiempo al primer token (8.192 tokens) | 3,0 s | 3,1 s |
| Prefill con 2.048 tokens | 2.171 tok/s | no disponible |
| Decodificacion tras 2.048 tokens | 66,3 tok/s | no disponible |

Calidad: divergencia KL media de la distribucion del siguiente token frente a logits BF16 de referencia (511 posiciones por texto, menor es mejor):

| | codigo | matematicas | prosa |
|---|---|---|---|
| Checkpoint fuente directo | 0,0373 | 0,0192 | 0,1271 |
| Paquete `default` | 0,0346 | 0,0185 | 0,1263 |
| Paquete `lite` | 0,0370 | 0,0193 | 0,1293 |

La coincidencia top-1 con BF16 es del 95-97 % en codigo y matematicas y del 83-84 % en prosa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8 GB o mas en GPU NVIDIA con compute capability 6.1 o superior (GTX 10-series en adelante).
- CPU: x86-64 con AVX2; AVX-512 con VNNI y GFNI (Zen 4/5, Ice Lake y posteriores) acelera los expertos.
- RAM: la variante `default` requiere 27,2 GiB o mas segun la regla del autor; la `lite` se selecciona por debajo de ese umbral y ha funcionado bajo un limite duro de 14 GB.
- Disco: 29-39 GiB para el paquete (53,7 GB de repo con shards compartidos).
- Sistema operativo: Linux validado; binarios Windows existen pero CUDA en Windows no esta validado; macOS Apple Silicon en preview (expertos en CPU, backend Metal desactivado por defecto).
- Despliegue: exclusivamente mediante el motor Zinc (`zn chat`, `zn serve`, `zn pull`). No compatible con llama.cpp, vLLM, Ollama ni transformers.
- Throughput y latencia: ver tabla de benchmarks (69,4 tok/s de decodificacion, 2.719 tok/s de prefill en RTX 3070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Zinc-Qwen4-35B-A3B | 35B | ~3B | no disponible | ZIR | Apache-2.0 | Solo motor Zinc; 8 GB VRAM |
| Qwen/Qwen4-35B-A3B | 35B | ~3B | no disponible | safetensors | no disponible | Modelo original, sin abliterar |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B | ~3B | no disponible | safetensors | Apache-2.0 | Checkpoint base abliterated |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos ZIR solo se cargan con el motor Zinc; no hay interoperabilidad con llama.cpp, vLLM, transformers ni Ollama.
- Modelo abliterated: se elimino la direccion de activaciones que produce rechazos, por lo que el modelo rechaza mucho menos que el original. Requiere uso responsable y filtros externos en produccion.
- Alucinacion: no hay datos especificos, pero al ser un modelo de lenguaje generativo mantiene el riesgo habitual; la coincidencia top-1 con BF16 en prosa es solo del 83-84 %.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue.
- Longitud de contexto maxima no declarada; los benchmarks solo cubren hasta 8.192 tokens.
- Soporte de tool calling y agentes no confirmado en la informacion disponible.
- Windows con CUDA no validado; macOS solo en preview y sin backend Metal por defecto.
- La version v1.1 esta anunciada pero no disponible; la actual es v1.0.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento abliterated puede implicar riesgos de cumplimiento en entornos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/Zinc-Inference-Runtime/Zinc-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Zinc: https://github.com/bybrooklyn/Zinc
- Instalador Linux/macOS: https://raw.githubusercontent.com/bybrooklyn/Zinc/main/install.sh
- Instalador Windows: https://raw.githubusercontent.com/bybrooklyn/Zinc/main/install.ps1
