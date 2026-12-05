# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate

## Resumen

Chimpu qwen35-0.8b-v3-nemo-candidate es un adaptador PEFT (LoRA) desarrollado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Segun la model card, su rol es ser un "candidato de build NeMo" para ReceiptAgent v3, es decir, un ajuste fino orientado a tareas de extraccion y procesamiento de recibos (receipts) dentro de la linea B de la familia Chimpu. El repositorio contiene exclusivamente los pesos del adaptador, no el modelo completo, por lo que requiere cargar el modelo base por separado.

El modelo se publica bajo licencia Apache 2.0 y esta etiquetado como `text-generation` con la libreria `peft`. El nombre de visualizacion "Chimpu" proviene del quechua (marca, signo o hilo de lana coloreado; el verbo chimpuy significa marcar o medir) y figura como propuesta en el registro de nombres de Chakana (2026-11-26), aunque el identificador del repositorio no se ha modificado.

La informacion publicada es notablemente escasa: no se detallan datos de entrenamiento, composicion del dataset, hiperparametros ni resultados numericos de evaluacion. La model card incluye ficheros de "receipts" (`eval_summary.json`, `train_receipt.json`) cuyo contenido no se reproduce en el texto disponible, y el estado declarado es "MEASURED" segun su propio criterio de receipts, pero sin cifras verificables en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador; el modelo base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (previsiblemente LoRA, dado el tag `peft`) que se aplica sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parametros. El adaptador modifica un subconjunto de pesos del modelo base para especializarlo en la tarea de ReceiptAgent v3; no se especifican rangos, modulos objetivo ni estrategia de inicializacion.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas. La model card menciona un "NeMo-build candidate" y ficheros de receipts (`train_receipt.json`, `eval_summary.json`) con esquema `szl-train.candidate-eval-summary/v1`, pero los valores no se reproducen en la informacion disponible. Tampoco se confirma si el ajuste se realizo con SFT, DPO u otra tecnica.

## Capacidades

- Generacion de texto condicionada al modelo base Qwen3.5-0.8B.
- Especializacion declarada en procesamiento de recibos (ReceiptAgent v3), presumiblemente extraccion de campos y estructura de documentos.
- Herencia de las capacidades del modelo base (razonamiento basico, codigo, multilingue), aunque no se documenta su preservacion tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion estructurada de recibos: el adaptador se aplicaria sobre Qwen3.5-0.8B para convertir tickets y facturas en JSON con campos como comercio, fecha, importe e impuestos, aprovechando el ajuste especifico de dominio.
- Digitalizacion masiva de gastos: en un pipeline de contabilidad, el modelo podria procesar lotes de recibos escaneados (previa OCR) y normalizar la salida para su ingesta en ERP.
- Validacion de recibos en aplicaciones de reembolso: el modelo podria clasificar y verificar campos obligatorios antes de enviar el documento a revision humana.
- Prototipado rapido en local: al ser un adaptador sobre un modelo de 0,8B, cabe en hardware modesto y permite iterar sobre la tarea de recibos sin costes de inferencia elevados.
- Preprocesamiento en pipelines de agentes: como paso especializado dentro de un sistema mayor que orqueste OCR, extraccion y validacion con un LLM de mayor tamano.
- Investigacion de ajuste fino en dominios administrativos: sirve como referencia para estudiar como un adaptador pequeno modifica el comportamiento del modelo base en tareas de extraccion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un fichero `eval_summary.json` con estado "SCORED", pero no se incluyen las cifras ni la lista de tareas evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; como adaptador sobre un modelo de 0,8B, la huella depende del modelo base y de la cuantizacion elegida (tipicamente entre 2 y 4 GB en fp16 para el base, mas el adaptador).
- GPU recomendadas: no disponibles; por tamano del base, cabria en GPUs consumer como RTX 3060/4060/4090.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se confirma en la informacion.
- Opciones de despliegue: PEFT + Transformers; compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Chimpu qwen35-0.8b-v3-nemo-candidate | Adaptador sobre 0,8B | No disponible | Apache 2.0 | Extraccion de recibos |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible en esta ficha | Proposito general |
| Alternativas especializadas en extraccion documental | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Informacion muy escasa: no hay datos de entrenamiento, evaluacion ni idiomas, lo que impide validar su calidad de forma independiente.
- Riesgo de alucinacion inherente a modelos generativos de 0,8B, especialmente en extraccion de campos numericos (importes, fechas).
- El adaptador no incluye el modelo base: es necesario descargar Qwen/Qwen3.5-0.8B por separado y verificar su compatibilidad exacta.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- No se documentan sesgos conocidos ni limitaciones de contexto o idioma.
- El estado "candidate" y la ausencia de likes/descargas elevadas sugieren un artefacto en fase temprana, no validado para produccion.
- La model card incluye elementos decorativos y referencias internas (receipts, holo-manifests) que no aportan datos tecnicos verificables.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-nemo-candidate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
