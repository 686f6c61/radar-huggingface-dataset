# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1

## Resumen

SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent. Segun la model card, se trata de un ajuste supervisado (SFT) procedente de una "cosecha de volumen de entrenamiento del estate" (wave w33, reanudacion r16), publicado el 26 de noviembre de 2026. El nombre de visualizacion propuesto en la ficha es "Chimpu 1.5B-estate-sft-v1", aunque el identificador del repositorio no cambia.

El modelo se presenta como un adaptador de generacion de texto orientado a tareas de agente sobre recibos ("ReceiptAgent"), pero la propia model card no realiza ninguna afirmacion de calidad y declara explicitamente que el modelo base en el YAML figura como UNKNOWN. El registro de entrenamiento (model_receipt.json) indica 200 pasos, una perdida inicial de 13,788 y final de 13,228 (ratio 0,96), es decir, una variacion minima de la perdida durante el entrenamiento. El repositorio tiene un tamano de 0,0 GB y 57 descargas en el momento de la consulta.

Su relevancia es limitada y de caracter experimental: se publica bajo licencia Apache 2.0, con trazabilidad de procedencia ("measured truth doctrine") y un registro de entrenamiento verificable, pero sin datos publicados de evaluacion ni confirmacion del modelo base real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base no especificado (YAML: UNKNOWN); arquitectura del base no disponible |
| Parametros totales | No disponible (el nombre del repo sugiere escala 1.5B, sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (r16, segun la descripcion "w33 wave, r16 resume") que se aplica sobre un modelo base cuyo identificador en el YAML aparece como UNKNOWN. La model card indica que la ruta de origen del modelo base es una ruta local del volumen de entrenamiento ("local estate copy, not an HF id"), por lo que no se puede verificar que arquitectura subyacente tiene el modelo base a partir de la informacion disponible.

El entrenamiento registrado en `model_receipt.json` consta de 200 pasos, con `loss_first = 13.788`, `loss_min = 13.147` y `loss_last = 13.228`, ejecutado en 138,9 segundos sobre la GPU 0. La propia auditoria de la ficha senala que la perdida apenas se movio durante la ejecucion (ratio final/inicial de 0,96). No se documentan datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles mediante un adaptador LoRA sobre un modelo base no identificado.
- Orientacion declarada a tareas de agente sobre recibos ("ReceiptAgent"), aunque no se detallan las capacidades concretas ni el formato de entrada/salida esperado.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes multi-paso ni razonamiento multi-turno.
- Capacidades multilingues: solo ingles declarado; no hay informacion sobre otros idiomas.
- No se documentan capacidades especiales (modo de razonamiento, vision, audio, etiquetas think).

## Casos de uso

- Extraccion estructurada de datos de recibos: el adaptador se aplica sobre el modelo base para generar campos como fecha, importe, comercio o impuestos a partir de texto de recibos, siempre que el modelo base tenga capacidad suficiente de comprension en ingles.
- Clasificacion de gastos en flujos contables: el adaptador puede usarse para asignar categorias a lineas de recibo en un pipeline de contabilidad automatizada, aunque la ausencia de benchmarks impide garantizar precision.
- Prototipado de agentes documentales: util como punto de partida experimental para integrar un agente que procese documentos financieros en entornos de investigacion con licencia Apache 2.0.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye un registro de entrenamiento verificable (model_receipt.json), lo que lo hace util como ejemplo reproducible de trazabilidad de SFT en un entorno de investigacion.
- Fine-tuning incremental sobre el adaptador: al ser un adaptador PEFT, puede combinarse con otros adaptadores o continuar su entrenamiento sobre el modelo base en tareas de dominio inmobiliario ("estate"), segun sugiere el nombre del repositorio.
- Integracion en demos de generacion de texto: puede cargarse con la libreria PEFT sobre el modelo base para pruebas de generacion en ingles, siempre que se disponga del checkpoint base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El nombre del repositorio sugiere escala 1.5B, pero la model card no confirma el tamano ni la arquitectura del modelo base; no se debe inferir VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante la libreria PEFT (adaptador LoRA en safetensors) sobre el modelo base correspondiente; el despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado.
- Latencia y throughput estimados: no disponible. El unico dato de ejecucion es el tiempo de entrenamiento (138,9 s para 200 pasos en GPU 0), no de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- Modelo base no identificado: el YAML declara `base: UNKNOWN` y la model card indica que el modelo base procede de una ruta local del volumen de entrenamiento, no de un identificador de Hugging Face. Sin el checkpoint base no se puede ejecutar el adaptador.
- Sin afirmaciones de calidad: la propia model card declara explicitamente que no realiza ninguna afirmacion de calidad sobre el modelo.
- Entrenamiento con perdida practicamente estatica: `loss_last / loss_first = 0,96` (13,23 / 13,79) en 200 pasos; la auditoria de la ficha senala que la perdida apenas se movio, lo que sugiere un ajuste muy limitado.
- Riesgo de alucinacion: no evaluado ni documentado; en tareas de extraccion de recibos esto es especialmente critico.
- Idioma: solo ingles declarado; no hay soporte documentado de otros idiomas.
- Contexto: longitud de contexto no disponible; no se puede garantizar el procesamiento de documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el uso en produccion depende de la disponibilidad y licencia del modelo base, que no se documenta.
- Repositorio sin tamano de pesos verificable (0,0 GB) y sin evaluaciones publicadas; no se recomienda su uso en produccion sin validacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1
- Modelo base declarado: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Registro de entrenamiento (model_receipt.json): https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1/blob/bfa7a78a878c3f1caa01d8f880eb8bcb2d2a95bc/model_receipt.json
- Imagen de auditoria de recibos: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1/resolve/main/assets/receipts-audit/receipts-2026-11-26.png
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1/resolve/main/assets/banner.svg
