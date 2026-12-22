# WarlaxZ/NemoChonk-Nano-95B-A7B-NInfer-3090

## Resumen

NemoChonk-Nano-95B-A7B-NInfer-3090 es una conversion del modelo Mistral NemoChonk-Nano-95B-A7B (Mistral 5 Nano Preview), un transformer de mezcla de expertos (MoE) de 95.200 millones de parametros totales con 6,7 mil millones activos por token, realizada por el usuario WarlaxZ para el motor de inferencia NInfer (repositorio ashalliants/ninfer-3090). El artefacto no es un checkpoint de Transformers ni un GGUF: usa el formato nativo `.ninfer` y requiere los ejecutables de NInfer con soporte NemoChonk.

El objetivo de la conversion es ejecutar un modelo que Mistral disena para una H100 en una unica RTX 3090 de 24 GB, manteniendo los pesos densos en la GPU y transmitiendo los expertos enrutados desde RAM fijada o desde disco NVMe. La conversion es sin perdida: no se recuantiza nada, se conservan los bytes MXFP4 originales de los expertos y las proyecciones MXFP8 codificadas en FP8 E4M3.

Es relevante porque demuestra una via practica para servir un MoE de casi 100.000 millones de parametros en hardware de consumo con un rendimiento medido de 36,8-37,1 tokens por segundo en un flujo y 50,0 tokens por segundo agregados con cuatro peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `NemoChonkForCausalLM` (texto), transformer MoE con mezcladores Gated DeltaProduct y atencion dispersa; incluye una capa MTP (no usada por el motor) |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B por token |
| Longitud de contexto | 32.768 tokens por carril (configuracion de servicio con cuatro carriles) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, codigos E2M1 con escala E8M0 por cada 32 valores); MXFP8 / FP8 E4M3 por cada 32 valores en lineales; BF16 y FP32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | `.ninfer` nativo (dos ficheros: `nemochonk-mxfp4.ninfer` y `nemochonk-mxfp4.ninfer.part-0001`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas MoE de 512 expertos cada una, mas los expertos de la capa MTP. Incorpora mezcladores Gated DeltaProduct, proyecciones de atencion dispersa, un indexador de consulta y FFN densas y compartidas. El router, las proyecciones latentes, las normas, el embedding y la cabeza de salida se conservan en BF16 o FP32 tal como los distribuye Mistral.

La conversion mantiene intactos los bytes MXFP4 de los expertos enrutados (codigos E2M1 con una escala E8M0 por cada 32 valores) y almacena las proyecciones MXFP8 como valores codificados en FP8 E4M3 por cada 32 valores, que BF16 representa de forma exacta. Los tests del conversor verifican el artefacto resultante contra el checkpoint fuente byte a byte. Se incluyen el tokenizador Tekken de Mistral y la plantilla de chat de Mistral 5, con etiquetas think para razonamiento, `[TOOL_CALLS]` para llamadas a herramientas y niveles de esfuerzo de razonamiento low, high y max. No se incluye el codificador de vision: el artefacto es solo de texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno, con plantilla de chat de Mistral 5.
- Razonamiento con etiquetas think y niveles de esfuerzo configurables (low, high, max).
- Llamadas a herramientas mediante `[TOOL_CALLS]` (tool calling / function calling).
- Modo de razonamiento multi-paso y uso en agentes, sujeto a los limites del motor.
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).
- Vision: no soportada; el codificador de vision no esta incluido en el artefacto.
- Audio: no disponible.
- Decodificacion especulativa: no disponible en esta version del motor (la capa MTP existe en el artefacto pero el motor aun no la usa).
- Concurrencia: hasta ocho peticiones simultaneas (cuatro por defecto).

## Casos de uso

- Asistente conversacional local en una unica RTX 3090: el modelo cabe en 24 GB de VRAM con los pesos densos residentes y los expertos enrutados en RAM, lo que permite desplegar un MoE de 95,2 B en un puesto de trabajo sin GPU de datacenter.
- Generacion de codigo con llamadas a herramientas: la plantilla de chat incluye `[TOOL_CALLS]`, de modo que puede integrarse en flujos que invocan funciones externas (ejecucion de tests, consultas a APIs) dentro de un pipeline de desarrollo.
- Razonamiento multi-paso con esfuerzo configurable: los niveles low, high y max permiten ajustar el coste de razonamiento por peticion, util para tareas de analisis donde se quiere controlar la latencia.
- Servicio concurrente de bajo volumen: con cuatro carriles de 32.768 tokens de contexto cada uno y 50 tokens por segundo agregados, es adecuado para equipos pequenos o entornos de desarrollo con varias sesiones simultaneas.
- Evaluacion y prototipado de arquitecturas MoE: al conservar los bytes MXFP4 originales sin recuantizar, sirve para medir el comportamiento real del checkpoint de Mistral en hardware consumer.
- Despliegue en entornos con RAM limitada: el motor admite residencia parcial y una cache de expertos en RAM fijada (8 GiB por defecto), lo que permite ejecutarlo en maquinas de 32 GB de RAM con NVMe.
- Procesamiento de documentos largos: la ventana de 32.768 tokens por carril permite resumir o analizar documentos extensos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento medidos son de inferencia en una RTX 3090 (limite de 315 W, PCIe 4.0 x16, Windows 11 nativo, 64 GB de RAM, modelo en NVMe, `run.bat nemochonk`, cuatro carriles de 32.768 tokens, decodificacion greedy, respuestas de 400 tokens):

| Metrica | Valor |
|---|---|
| Un flujo | 36,8-37,1 tok/s (38,5-38,7 tok/s en decodificacion de la respuesta de 400 tokens) |
| Cuatro peticiones simultaneas (total) | 50,0 tok/s (13,1-13,2 tok/s cada una) |
| TTFT (prompt corto) | 0,23-0,7 s |
| Expertos residentes en VRAM | 3.606 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,5 GB de pesos densos en la GPU, mas el estado de atencion y un area de trabajo; el resto de los 24 GB aloja los expertos mas usados (unos 11 GiB). El embedding de tokens (1,5 GiB) reside en RAM fijada.
- Expertos enrutados: 44,6 GiB en total; los mas usados en VRAM (unos 11 GiB) y el resto en RAM fijada (unos 34 GiB), copiandose a la GPU cuando se enrutan.
- RAM: 64 GB para mantener todos los expertos residentes (unos 47 GB libres al arranque en Windows). Con menos memoria se activa residencia parcial o una cache de expertos en RAM fijada (8 GiB por defecto, `--expert-cache-mib`), ejecutable en una maquina de 32 GB.
- Disco: 55,7 GiB para los dos ficheros del artefacto; se recomienda NVMe.
- GPU recomendadas: una RTX 3090 (24 GB, `sm_86`) es el objetivo declarado. No se indica soporte para otras GPU en la informacion disponible.
- Opciones de despliegue: exclusivamente el motor NInfer (repositorio ashalliants/ninfer-3090) con soporte NemoChonk; las builds sin ese soporte rechazan el artefacto al arrancar. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,23-0,7 s para prompt corto; 36,8-37,1 tok/s en un flujo y 50,0 tok/s agregados con cuatro peticiones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de especificaciones, el modelo base Mistral NemoChonk-Nano-95B-A7B (95,2 B totales, 6,7 B activos) es la referencia directa, y este artefacto se diferencia por el formato `.ninfer` y por el motor NInfer orientado a una unica RTX 3090.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-NInfer-3090 | 95,2 B (6,7 B activos) | 32.768 por carril | mistral-5-ecosystem-open-weight-license | Solo NInfer |
| mistralai/NemoChonk-Nano-95B-A7B | 95,2 B (6,7 B activos) | no disponible | mistral-5-ecosystem-open-weight-license | Checkpoint MXFP4 de Mistral |

## Limitaciones y advertencias

- El artefacto esta en formato `.ninfer` y solo funciona con el motor NInfer con soporte NemoChonk; no es cargable en Transformers, llama.cpp, vLLM ni similares.
- Es una version preview: soporta como maximo ocho peticiones simultaneas (cuatro por defecto), solo texto y sin decodificacion especulativa.
- La capa MTP esta presente en el artefacto pero el motor aun no la utiliza.
- No incluye el codificador de vision, por lo que no puede procesar imagenes.
- El rendimiento depende de la memoria disponible: con menos de 47 GB libres de RAM se activa residencia parcial o cache de expertos, con menor velocidad.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones en la informacion disponible.
- Idiomas soportados: no disponibles; no se declara cobertura multilingue.
- Licencia: mistral-5-ecosystem-open-weight-license, con restricciones de uso comercial que deben revisarse en el fichero LICENSE.md antes de desplegar en produccion.
- La plantilla de chat usa etiquetas think y `[TOOL_CALLS]`; un cliente que no las interprete correctamente puede degradar el razonamiento y las llamadas a herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/NemoChonk-Nano-95B-A7B-NInfer-3090
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B
- Repositorio del motor NInfer: https://github.com/ashalliants/ninfer-3090
- Notas de rendimiento: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance.md#rtx-3090-sm_86-nemochonk-nano-95b-a7b-2026-12-22
- Releases del motor: https://github.com/ashalliants/ninfer-3090/releases/latest
