# Silko924/ultimate-edit-script-models

## Resumen

Ultimate Edit Script Models es un repositorio de modelos convertidos a ONNX que el desarrollador Silko924 publica como dependencia automatica de dos herramientas: el script Ultimate Edit Script para After Effects y Anime Cutter. No es un modelo entrenado desde cero, sino una coleccion de cuatro componentes (Lotus, See-through, body y edge_refiner) reconvertidos a ONNX y reducidos a media precision o 4 bits para su uso en edicion de video y animacion 2D asistida por IA.

El repositorio ocupa 6,6 GB y agrupa modelos orientados al dominio anime: segmentacion de personajes, generacion de capas y limpieza de bordes, ademas de un refinador de contorno propio. La relevancia practica reside en que ofrece estos modelos ya empaquetados y optimizados para scripts de After Effects, sin requerir entorno Python ni conversiones manuales, con la contrapartida de una licencia mixta que obliga a revisar los terminos de cada componente.

Al ser un paquete de conversion y no un modelo unico con arquitectura propia documentada, la informacion disponible sobre parametros, contexto y entrenamiento es muy limitada y procede, en gran parte, de los proyectos originales citados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (coleccion de modelos originales convertidos a ONNX; ver componentes) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de vision/imagen, no de lenguaje) |
| Tipos de cuantizacion | ONNX en media precision (fp16) o 4 bits, segun componente |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 (Lotus, body), CreativeML Open RAIL++-M (See-through), uso libre (edge_refiner) |
| Formato de pesos | ONNX |

### Componentes del repositorio

| Archivos | Original | Licencia |
|---|---|---|
| `lotus_*` | Lotus normal g v1.1 (jingheya) | Apache-2.0 |
| `seethrough/*` | See-through (shitagaki-lab) | CreativeML Open RAIL++-M |
| `body_*` | l2d_sam_iter2 (See-through, SAM-HQ) | Apache-2.0 |
| `edge_refiner.onnx` | Red pequena entrenada para el proyecto | Uso libre |

## Arquitectura y entrenamiento

El autor no documenta una arquitectura propia: los archivos son conversiones ONNX de modelos preexistentes realizados por terceros, reducidos a media precision o 4 bits. Segun la tabla de la model card, `lotus_*` proviene de Lotus normal g v1.1 (Apache-2.0), `seethrough/*` de See-through con pesos `seethroughv0.0.2_layerdiff3d` (CreativeML Open RAIL++-M), y `body_*` de `l2d_sam_iter2`, asociado a See-through y SAM-HQ (Apache-2.0).

El unico componente original es `edge_refiner.onnx`, una "red pequena entrenada para este proyecto" para refinar bordes, sin detalle sobre su arquitectura, datos o procedimiento de entrenamiento. No hay informacion sobre numero de tokens, dataset, RLHF ni innovaciones tecnicas documentadas en la model card.

## Capacidades

- Paquete ONNX autocontenido pensado para descarga automatizada por los scripts Ultimate Edit Script (After Effects) y Anime Cutter.
- Modelos orientados a anime: segmentacion de personajes y generacion de capas a partir de See-through y SAM-HQ.
- Refinado de bordes de contorno mediante `edge_refiner.onnx`.
- Ejecucion en entornos sin Python, al distribuirse en formato ONNX y con pesos reducidos a fp16 o 4 bits.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues; el uso descrito es exclusivamente visual en pipelines de edicion.

## Casos de uso

- Automaicion de edicion de video en After Effects: los scripts Ultimate Edit Script descargan estos ONNX y los aplican sin intervencion manual para separar personajes del fondo.
- Limpieza y preparacion de frames de anime en Anime Cutter: `seethrough/*` y `body_*` permiten extraer cuerpo y capas sobre frames individuales para facilitar el recorte.
- Segmentacion de personajes 2D: `body_*` (derivado de SAM-HQ) se usa para obtener mascaras precisas de cuerpo en imagenes anime.
- Refinado de contornos: `edge_refiner.onnx` corrige bordes irregulares tras la segmentacion o la generacion de capas.
- Procesado Batch en estacion de trabajo local: al ser ONNX cuantizado en 4 bits, el repositorio de 6,6 GB se maneja desde scripts sin GPU dedicada de gran capacidad.
- Prototipado educativo de pipelines de vision para anime, aprovechando que el autor lo declara como proyecto educativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo pesa 6,6 GB en ONNX, reducido a fp16 o 4 bits, pero cada componente se carga por separado y su huella individual no se documenta.
- GPU recomendadas: no disponibles; el autor no indica GPU de referencia.
- Encaje en GPU consumer: no disponible; el formato ONNX cuantizado sugiere que los componentes pueden ejecutarse en GPUs consumer o incluso CPU, pero no hay datos confirmados.
- Opciones de despliegue: runtime ONNX (inferencia en el host de los scripts de After Effects o Anime Cutter); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad |
|---|---|---|---|
| Ultimate Edit Script Models | Paquete ONNX convertido (4 componentes) | Mixta (Apache-2.0, RAIL++-M, uso libre) | Hugging Face, 0 descargas |
| Lotus normal g v1.1 | Modelo original, generacion de capas anime | Apache-2.0 | Hugging Face (jingheya) |
| See-through v0.0.2 | Modelo original, generacion de capas anime | CreativeML Open RAIL++-M | Hugging Face (layerdifforg) |
| l2d_sam_iter2 | Segmentacion (SAM-HQ) | Apache-2.0 | Hugging Face (24yearsold) |

La comparativa es cualitativa: no hay datos de parametros, contexto ni rendimiento en la informacion disponible para cuantificar diferencias.

## Limitaciones y advertencias

- Licencia mixta: los archivos de `seethrough/*` quedan bajo CreativeML Open RAIL++-M, con restricciones de uso que se aplican a cualquier persona que use o comparta los archivos; hay que leer esa licencia antes de uso comercial.
- El autor no es el creador de los modelos convertidos y remite todo el credito a los autores originales.
- No hay informacion sobre sesgos, tasa de alucinacion o calidad de las conversiones ONNX.
- No se documentan idiomas, contexto ni capacidades de lenguaje; el uso previsto es visual en anime.
- Es un proyecto educativo con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de soporte ni mantenimiento.
- La cuantizacion a 4 bits puede degradar la calidad de mascaras y bordes frente a los pesos originales; no hay evaluacion publicada del impacto.

## Enlaces

- Hugging Face: https://huggingface.co/Silko924/ultimate-edit-script-models
- Lotus normal g v1.1: https://huggingface.co/jingheya/lotus-normal-g-v1-1
- See-through (codigo): https://github.com/shitagaki-lab/see-through
- See-through (pesos): https://huggingface.co/layerdifforg/seethroughv0.0.2_layerdiff3d
- l2d_sam_iter2: https://huggingface.co/24yearsold/l2d_sam_iter2
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
