# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-8B de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El trabajo lo desarrolla Xylolabs, que aplica su herramienta `tensix-bfp-gptq` para convertir los pesos originales en formatos de coma flotante en bloque (block-floating-point) `bfloat4_b` y `bfloat8_b`, nativos del hardware Tensix y del stack `tt-metal`/`ttnn`. El resultado son pesos que pueden cargarse directamente en la NPU con precisiones de 4 y 8 bits por bloque, reduciendo el espacio de almacenamiento y el ancho de banda de memoria frente al BF16.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros con soporte nativo de modo razonamiento (thinking) y modo directo, orientado a matematicas, generacion de codigo, instrucciones y capacidades de agente. Esta variante no modifica la arquitectura ni el entrenamiento: solo cambia la representacion numerica de los pesos para el hardware de Tenstorrent.

Es relevante porque permite desplegar un modelo de 8B en aceleradores Tensix con un peso empaquetado de 7,152 GB en BFP4 (frente a 9,870 GB en BFP8), manteniendo una divergencia medida respecto a BF16 de 0,0342 de KL media en BFP4 y 0,00100 en BFP8 sobre 16.240 posiciones de texto. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modo thinking y non-thinking |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, resto bf16); BFP8 (`bfloat8_b` en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para Tensix), con ficheros `quant4.json`, `model.safetensors.index.json`, `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original: un transformer denso con atencion multi-cabeza estandar, sin mezcla de expertos. Esta publicacion no entrena el modelo; aplica un proceso de cuantizacion post-entrenamiento (GPTQ sobre formatos block-floating-point) mediante la herramienta `tensix-bfp-gptq` v0.1.0. En la variante BFP4, las capas MLP se almacenan en `bfloat4_b` y las de atencion en `bfloat8_b`, mientras que el resto de pesos permanece en bf16. En la variante BFP8, tanto atencion como MLP usan `bfloat8_b` y el resto queda en bf16.

El formato block-floating-point agrupa valores en bloques que comparten un exponente comun, lo que encaja con la unidad de computo Tensix y permite multiplicaciones de matriz eficientes en la NPU. La model card reporta la divergencia KL respecto a BF16 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat: 0,0342 para BFP4 y 0,00100 para BFP8. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificacion de rejilla (`verify_grid.py`), ademas de una comprobacion de ida y vuelta (`assert torch.equal(...)`) para validar que los valores empaquetados coinciden con los originales.

## Capacidades

- Generacion de texto y dialogo multi-turno en modo directo (non-thinking).
- Razonamiento complejo en modo thinking, con etiquetas think para separar la traza de razonamiento.
- Razonamiento matematico y resolucion de problemas paso a paso.
- Generacion y comprension de codigo.
- Seguimiento de instrucciones y alineacion con preferencias humanas.
- Capacidades de agente e integracion con herramientas externas (tool calling) en ambos modos.
- Capacidades multilingues heredadas de Qwen3 (la evaluacion de esta variante cubre ingles y coreano).
- Ejecucion en NPU Tensix mediante `ttnn` con precisiones BFP4/BFP8.
- Carga estandar en transformers en bf16 para validacion o despliegue en GPU.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar el directorio `bfp4/` o `bfp8/` directamente en la NPU Tensix usando `ttnn.as_tensor` con `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, aprovechando el formato block-floating-point nativo para reducir el ancho de banda de memoria.
- Inferencia en entornos con memoria limitada: la variante BFP4 ocupa 7,152 GB empaquetados frente a 9,870 GB de BFP8, lo que permite alojar el modelo en dispositivos con menos DRAM manteniendo una divergencia KL de 0,0342.
- Servicio de razonamiento y matematicas: activar el modo thinking para tareas que requieren trazas de razonamiento largas, como resolucion de problemas o verificacion de calculos.
- Asistente de codigo en pipelines de desarrollo: usar el modo non-thinking para autocompletado de baja latencia y el modo thinking para revision o generacion de funciones complejas.
- Agentes con tool calling: integrar el modelo como planificador que invoca APIs externas en flujos multi-paso, apoyandose en las capacidades de agente de Qwen3.
- Validacion y benchmarking de cuantizacion: emplear `pack_tensix.py` y `verify_grid.py` para comprobar la fidelidad de los pesos empaquetados antes de desplegar en produccion.
- Investigacion sobre formatos BFP: comparar el impacto de BFP4 frente a BFP8 en calidad mediante la metrica KL reportada, como referencia para otras cuantizaciones en hardware Tensix.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP `bfloat4_b`, atencion `bfloat8_b`, resto bf16 | 7,152 | 0,0342 |
| Xylolabs BFP8 | Atencion y MLP `bfloat8_b`, resto bf16 | 9,870 | 0,00100 |

La metrica KL se calcula sobre 16.240 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con la plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,152 GB para BFP4 y 9,870 GB para BFP8 (pesos empaquetados); el resto de pesos en bf16 anade una cantidad adicional no cuantificada en la informacion disponible.
- Hardware objetivo: NPU Tensix de Tenstorrent, con el stack `tt-metal`/`ttnn` y `tt-forge`.
- Cabe en GPU de consumo: si, en bf16 el modelo de 8B requiere aproximadamente 16 GB, por lo que encaja en GPUs de 24 GB (RTX 3090, RTX 4090) y en algunas de 16 GB con cuantizacion adicional.
- Opciones de despliegue: `ttnn` sobre Tensix (formato nativo), transformers con `device_map="auto"` en bf16 para GPU, y herramientas derivadas como vLLM o llama.cpp para el modelo base (no verificadas para estos pesos empaquetados).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tenstorrent-Tensix-BFP4 (este) | 8,19B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GPTQ/AWQ de Qwen3-8B | 8,19B | no disponible | 4/8 bits enteros | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base y a las cuantizaciones enteras habituales es el formato block-floating-point orientado a la NPU Tensix, que no es portable a GPUs sin conversion previa. No se dispone de datos de rendimiento comparativo en tareas entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos estan empaquetados para Tensix; no son directamente utilizables en GPU sin el proceso de desempaquetado o conversion correspondiente.
- La variante BFP4 introduce una divergencia KL de 0,0342 frente a BF16, mayor que la de BFP8 (0,00100); puede degradar tareas sensibles a la precision numerica.
- La evaluacion de calidad se limita a ingles y coreano; el comportamiento en otros idiomas no esta documentado en la informacion disponible.
- No se han publicado resultados de benchmarks de tareas para esta variante, por lo que el impacto real en MMLU, HumanEval o GSM8K es desconocido.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` por los cambios introducidos respecto al modelo original.
- El proceso de empaquetado depende de la version de `tensix-bfp-gptq` (v0.1.0) y del stack `tt-metal`; cambios de version pueden afectar a la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia Apache 2.0 del modelo: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/LICENSE
- Referencia arXiv 2309.00071: https://arxiv.org/abs/2309.00071
- Referencia arXiv 2505.09388: https://arxiv.org/abs/2505.09388
