# Xylolabs/gemma-4-12B-NPU40

## Resumen

Xylolabs/gemma-4-12B-NPU40 es una version cuantizada y compilada del decodificador de texto de google/gemma-4-12B (revision `1a2c7729392586f5ecddae8807ee2ef741eabb9a`), empaquetada por Xylolabs Inc. para su ejecucion en tarjetas aceleradoras NPU conectadas por PCIe. El paquete se genera con el compilador propio `xylo-npu-compiler` y emplea el formato propietario `.n40pack`, con dos variantes de precision: W8A16 (Global8) de 13,07 GB y W4A16 mixta con W8 global (Global8) de 10,48 GB.

El modelo resuelve el despliegue de un LLM de 12.000 millones de parametros sobre hardware NPU en lugar de GPU, reduciendo el peso de los pesos a un rango de 10,5 a 13,1 GB. Es relevante porque muestra la tendencia a formatos de compilacion especificos de acelerador, distintos de GGUF o safetensors, y porque la revision del repositorio indica (31 de diciembre de 2026) que los archivos aun usan el layout de contenedor anterior y solo podran cargarse con `npu40-rt` tras sustituirlos por copias convertidas.

La licencia de los archivos compilados es propietaria (Xylolabs Proprietary License 1.0), mientras que el modelo original google/gemma-4-12B permanece bajo Apache 2.0. El repositorio tiene 23,5 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto de google/gemma-4-12B compilado para NPU PCIe (xylo-npu-compiler); detalles internos de arquitectura no disponibles |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8) y W4A16 mixta con W8 global (Global8) |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; Apache 2.0 para el modelo original |
| Formato de pesos | `.n40pack` (npu40, n40pack); layout de contenedor anterior |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino la porcion de decodificador de texto de google/gemma-4-12B, cuantizada y compilada para un acelerador NPU con interfaz PCIe. La model card no documenta la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas ni si emplea atencion lineal o hibrida), por lo que esos datos figuran como no disponibles.

Tampoco se describe el proceso de entrenamiento del modelo original: no hay informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF, DPO u otras tecnicas de alineamiento. La innovacion tecnica verificable en este repositorio es el pipeline de compilacion y empaquetado `xylo-npu-compiler`, que produce dos configuraciones con cuantizacion de pesos por grupos (Global8): una simetrica W8A16 y otra mixta W4A16 en la que determinadas capas permanecen en W8. El peso final de cada artefacto es de 13,07 GB y 10,48 GB respectivamente, coherentes con los 12.000 millones de parametros del modelo base.

## Capacidades

- Generacion de texto: tarea declarada en el pipeline (`text-generation`).
- Multilingue: soporte declarado de ingles, coreano y otros idiomas dentro del tag `multilingual`.
- Cuantizacion para inferencia en NPU: dos niveles de precision (W8A16 y W4A16 mixta) para ajustar memoria frente a calidad.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada. Al tratarse unicamente del decodificador de texto de gemma-4-12B, no se declara ninguna capacidad multimodal.

## Casos de uso

- Inferencia de texto sobre tarjetas NPU PCIe: el paquete esta compilado especificamente para ese hardware con `xylo-npu-compiler`, por lo que es el caso de uso directo; una vez las copias convertidas sustituyan a los archivos actuales, `npu40-rt` podria cargarlos.
- Despliegue con restriccion de memoria: la variante W4A16 mixta ocupa 10,48 GB, lo que permite alojar el decodificador en aceleradores con menos memoria que los necesarios para una version W8A16 (13,07 GB) o sin cuantizar.
- Evaluacion de calidad de cuantizacion: al ofrecer dos configuraciones (W8A16 y W4A16 mixta con W8 global), permite comparar perdida de calidad frente a huella de memoria en un mismo modelo base.
- Integracion en entornos con aceleradores dedicados: util para laboratorios o empresas que dispongan de NPU en lugar de GPU y necesiten servir un modelo de 12B en local.
- Generacion de texto en ingles y coreano: el soporte declarado de estos dos idiomas, mas el tag multilingue, cubre tareas de redaccion, resumen o traduccion entre ambos en despliegues self-hosted.
- Pruebas de portabilidad de artefactos: el repositorio documenta explicitamente un cambio de layout de contenedor pendiente, lo que lo convierte en un caso practico para validar pipelines de conversion y carga en `npu40-rt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU con interfaz PCIe; el repositorio y el nombre del modelo (`NPU40`) apuntan a ese perfil, sin especificar modelo comercial concreto.
- Memoria necesaria: aproximadamente 10,48 GB para la variante W4A16 mixta y 13,07 GB para la W8A16, solo para los pesos; no se dispone de cifras de overhead de ejecucion.
- GPU: el artefacto esta compilado para NPU, no para GPU; no se indica compatibilidad con CUDA, A100, H100 ni RTX 4090.
- Opciones de despliegue: runtime `npu40-rt`, condicionado a la conversion previa de los archivos al layout de contenedor actual. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-NPU40 | 12B | No disponible | `.n40pack` (NPU) | Propietaria (compilado); Apache 2.0 (base) | Compilado para NPU PCIe; layout antiguo pendiente de conversion |
| google/gemma-4-12B | 12B | No disponible | No disponible | Apache 2.0 | Modelo base sin cuantizar; no se dispone de datos de rendimiento |
| Alternativas cuantizadas para GPU (GGUF, AWQ, GPTQ) | Variable | Variable | GGUF, safetensors | Segun modelo base | No se dispone de comparativa concreta en la informacion proporcionada |

## Limitaciones y advertencias

- Los archivos usan el layout de contenedor anterior: `npu40-rt` solo puede cargarlos despues de que copias convertidas sustituyan a los actuales en el repositorio.
- Licencia propietaria (Xylolabs Proprietary License 1.0) sobre los archivos compilados: es necesario revisar `LICENSE` antes de cualquier uso comercial, aunque el modelo base sea Apache 2.0.
- Solo se distribuye el decodificador de texto de gemma-4-12B: no hay garantia de las capacidades multimodales u otras que pudiera tener el modelo original completo.
- La longitud de contexto no se documenta en la model card, por lo que no se puede planificar el despliegue en funcion de ella.
- No hay datos de calidad de cuantizacion, benchmarks, sesgos ni tasas de alucinacion; no se puede evaluar el impacto de W8A16 o W4A16 frente al modelo base.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia de uso en produccion.
- No se documenta el comportamiento multilingue fuera de ingles y coreano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-NPU40
- Modelo base: https://huggingface.co/google/gemma-4-12B/tree/1a2c7729392586f5ecddae8807ee2ef741eabb9a
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio del proyecto de compilacion/cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia propietaria: archivo `LICENSE` del repositorio
- Licencia del modelo original: archivo `LICENSE-ORIGINAL` del repositorio
- Aviso de atribucion: archivo `NOTICE` del repositorio
