# pdasilem/aicar-models

## Resumen

`pdasilem/aicar-models` es un repositorio de modelos ONNX derivados de dos modelos de separacion de fuentes de Ultimate Vocal Remover (UVR), publicados para su uso en AICAR Desktop como utilidad de eliminacion de voces en musica. No se trata de un modelo de lenguaje ni de un modelo fundacional: son redes de separacion de audio (tipo MDX-NET y HP-Karaoke) reconvertidas a ONNX en precision FP16 y con una ventana de contexto fija mas corta que la original, sin reentrenamiento.

El repositorio ocupa aproximadamente 0,3 GB e incluye cuatro ficheros: dos variantes de proposito general (`mdx-voc-ft-t64-fp16.onnx` y `hp6-t160-fp16.onnx`) y dos variantes adicionales preparadas para ejecucion en NPU de Snapdragon SM8750 (`mdx-t64-sm8750-ctx.onnx` y `hp6-t160-fp16-ctx.onnx`). Cada fichero se documenta con su modelo de origen y su hash SHA-256.

Su relevancia es acotada pero practica: permite ejecutar separacion vocal/instrumental en local dentro de una aplicacion de escritorio, sin depender de servicios en la nube, a cambio de una ventana de procesado mas corta que los modelos UVR originales. La licencia de los pesos no esta declarada en la model card, lo que limita su uso comercial sin verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de separacion de audio de UVR (MDX-NET Voc FT y 6_HP-Karaoke-UVR), convertidas a ONNX; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; ventana de audio fija y reducida respecto al modelo original (t64 / t160 segun fichero) |
| Tipos de cuantizacion | FP16 (ONNX); no se documentan otras precisiones |
| Idiomas soportados | no aplica (procesado de audio, no de texto) |
| Licencia | no disponible (la model card indica explicitamente que no se declara licencia para los pesos) |
| Formato de pesos | ONNX (`.onnx`) |

Ficheros incluidos:

| Fichero | Modelo de origen | SHA-256 |
|---|---|---|
| `mdx-voc-ft-t64-fp16.onnx` | UVR-MDX-NET Voc FT | `615f8341f34aafab7e70336141a7f2503ee8cc508a99a77eed71d4a5a9ab9e72` |
| `hp6-t160-fp16.onnx` | 6_HP-Karaoke-UVR | `cb461b044777bb02bc496ef95091781b66c104ccbe73d62855192abc18dab282` |
| `mdx-t64-sm8750-ctx.onnx` | UVR-MDX-NET Voc FT, NPU, Snapdragon SM8750 only | `df1b743d70dbe91287738ad71949ffa9d6d3042271f488a12e6228db58cc1274` |
| `hp6-t160-fp16-ctx.onnx` | 6_HP-Karaoke-UVR, NPU, Snapdragon SM8750 only | `695c0ed625f96818790256f0c68bea2d3647c7cc9993ef8297cf998c2632008a` |

## Arquitectura y entrenamiento

Los modelos de origen son los empleados por Ultimate Vocal Remover: `UVR-MDX-NET Voc FT` (familia MDX-NET, orientada a extraccion vocal) y `6_HP-Karaoke-UVR` (familia HP, orientada a karaoke). Segun la model card, ambos fueron modificados para usar una ventana fija mas corta y convertidos a FP16, sin reentrenamiento. No se aportan datos sobre numero de parametros, capas, funcion de perdida, dataset de entrenamiento ni proceso de ajuste.

La unica innovacion tecnica documentada es la adaptacion de la ventana de contexto y la exportacion a ONNX en FP16, mas dos variantes etiquetadas `ctx` destinadas exclusivamente a la NPU del Snapdragon SM8750. No hay informacion sobre cuantizacion adicional, decodificacion especulativa ni tecnicas de aceleracion mas alla de la ejecucion en ONNX Runtime y NPU.

## Capacidades

- Separacion de voz respecto al acompanamiento instrumental en pistas de musica (eliminacion de voces).
- Extraccion de la pista vocal a partir de una mezcla, segun el modelo de origen (MDX-NET Voc FT / 6_HP-Karaoke-UVR).
- Procesado por ventanas de audio de longitud fija (t64 / t160), con solapamiento no documentado.
- Ejecucion local en ONNX Runtime, sin dependencia de red.
- Ejecucion acelerada en NPU de Snapdragon SM8750 para las variantes `ctx`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Eliminacion de voces en pistas musicales para karaoke: se aplica el modelo `hp6-t160-fp16.onnx` (derivado de 6_HP-Karaoke-UVR) sobre la mezcla estéreo y se conserva la salida instrumental; es adecuado porque el modelo de origen esta orientado especificamente a karaoke.
- Extraccion de la pista vocal para remezclas o samples: se emplea `mdx-voc-ft-t64-fp16.onnx` (UVR-MDX-NET Voc FT) para obtener la voz separada y reutilizarla en produccion musical.
- Integracion en una aplicacion de escritorio (AICAR Desktop): los ONNX se cargan con ONNX Runtime en local, sin enviar audio a servidores, lo que reduce latencia y evita problemas de privacidad.
- Procesado en dispositivos con Snapdragon SM8750: las variantes `*-ctx.onnx` permiten descargar el trabajo a la NPU, reduciendo el consumo de CPU y bateria en movilidad.
- Limpieza de audio para podcast o video: separar voz de musica de fondo antes de editar, aunque la ventana fija exige trocear el audio en segmentos.
- Banco de pruebas de separacion de fuentes: los hashes SHA-256 publicados permiten verificar integridad de los ficheros en pipelines reproducibles de evaluacion de SDR/SIR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de SDR, SIR, SAR ni comparativas con los modelos UVR originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,3 GB, por lo que la huella por fichero es del orden de decenas de MB, pero no se documenta el pico de memoria en ejecucion.
- GPU recomendadas: no disponible; al ser modelos ONNX, pueden ejecutarse en CPU, GPU con ONNX Runtime (CUDA/DirectML) o NPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido del repo, aunque no se aportan requisitos minimos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), y ejecucion en NPU para las variantes `ctx` en Snapdragon SM8750. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pdasilem/aicar-models` | Separacion vocal (derivado UVR, FP16) | Fija y reducida (t64 / t160) | ONNX | No disponible | Hugging Face |
| UVR-MDX-NET Voc FT (original) | Separacion vocal | Original, mayor | Pesos UVR (no ONNX) | Segun UVR | Repositorio UVR |
| 6_HP-Karaoke-UVR (original) | Separacion vocal / karaoke | Original, mayor | Pesos UVR (no ONNX) | Segun UVR | Repositorio UVR |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia de los pesos no esta declarada; no debe asumirse uso comercial sin verificar la licencia de los modelos de origen en Ultimate Vocal Remover.
- La ventana de audio se ha reducido respecto a los modelos originales, lo que puede degradar la calidad de separacion en pasajes largos o con cambios musicales.
- No hay reentrenamiento: los pesos son una conversion de los originales, por lo que heredan sus sesgos y artefactos (por ejemplo, residuos vocales en la pista instrumental o instrumentales filtrados en la pista vocal).
- Las variantes `*-ctx.onnx` estan restringidas explicitamente a la NPU del Snapdragon SM8750; no son portables a otras plataformas.
- No se documentan requisitos de muestreo, canales ni formato de entrada; deben deducirse del modelo de origen.
- Riesgo de alucinacion no aplica (no es un modelo generativo de texto), pero si existe riesgo de artefactos de audio.
- Ausencia de benchmarks publicados impide estimar su calidad frente a los modelos UVR originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pdasilem/aicar-models
- Ultimate Vocal Remover (proyecto de origen): https://github.com/Anjok07/ultimatevocalremovergui
