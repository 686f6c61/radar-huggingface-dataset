# priyansh2308/gst-audit-llama-3.3-70b-lora

## Resumen

GST-Audit Llama 3.3 70B LoRA es un adaptador PEFT de tipo LoRA desarrollado por el usuario priyansh2308 sobre el modelo base meta-llama/Llama-3.3-70B-Instruct. Su proposito es actuar como capa de extraccion neuronal en un sistema de auditoria del Impuesto sobre Bienes y Servicios (GST) de la India: extrae facturas B2B en un esquema JSON estricto conforme a las secciones 7, 8, 9, 10, 16 y 31 de la CGST Act y a la regla 46, identifica el mecanismo de reverse charge y verifica el cumplimiento normativo.

El adaptador se entreno sobre 53.794 pares de facturas B2B estatutarias, aumentados y localizados en seis idiomas vernaculos indios, mediante un barrido bayesiano de hiperparametros (Adaption AutoScientist) sobre un cluster de 8 GPU H100. El repositorio solo contiene los pesos del adaptador (1,7 GB), no el modelo completo, por lo que requiere descargar el base de 70.000 millones de parametros para su uso.

Es relevante por su enfoque vertical: en lugar de un modelo generalista, aplica un ajuste fino de bajo rango sobre un modelo instructivo grande para una tarea de cumplimiento normativo con salida estructurada y cobertura multilingue del subcontinente indio. La tasa de victoria declarada frente al modelo base es del 42,28%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Llama 3.3 70B Instruct) |
| Parametros totales | 70.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, hi, kn, te, gu, mr, ta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.3 70B Instruct, un transformer decoder-only denso de 70.000 millones de parametros. El ajuste fino emplea LoRA con rango r=32 y alpha=64 sobre todas las matrices de proyeccion lineales (target modules: all-linear). El entrenamiento se realizo con el framework Adaption AutoScientist, que ejecuta un barrido bayesiano de hiperparametros sobre un cluster de 8 GPU H100, identificado con el run ID 1d138bc8-9364-4e4b-8529-1b2d3488d95b.

El conjunto de entrenamiento consta de 53.794 pares de facturas B2B estatutarias indias, aumentadas y localizadas en seis idiomas vernaculos. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO adicionales. La innovacion principal es la especializacion en extraccion con esquema JSON estricto alineado con la normativa CGST, orientada a producir salidas validables por un sistema de auditoria.

## Capacidades

- Extraccion de datos de facturas B2B indias en un esquema JSON estricto conforme a las secciones 7, 8, 9, 10, 16 y 31 de la CGST Act y a la regla 46.
- Identificacion del mecanismo de reverse charge en facturas.
- Verificacion de cumplimiento normativo (statutory compliance) sobre documentos fiscales.
- Generacion de texto conversacional y text-generation en general, heredada del modelo base instruct.
- Capacidades multilingues en ingles, hindi, kannada, telugu, gujarati, marathi y tamil.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Extraccion estructurada de facturas B2B: el adaptador convierte facturas fiscales indias en JSON validable contra el esquema CGST, lo que permite ingerirlas directamente en sistemas de contabilidad sin parseo manual.
- Deteccion de reverse charge: en la validacion de compras inter-estatales o de proveedores no registrados, el modelo identifica cuando aplica el mecanismo de inversion del sujeto pasivo y lo marca en la salida.
- Auditoria de cumplimiento normativo: un equipo fiscal puede procesar lotes de facturas y contrastar campos obligatorios de la regla 46 (NIF del proveedor, desglose de impuestos, lugar de suministro) de forma automatizada.
- Procesamiento multilingue en el subcontinente: al cubrir hindi, kannada, telugu, gujarati, marathi y tamil, el modelo sirve para facturas emitidas en distintos estados sin necesidad de traduccion previa.
- Integracion en pipelines de ERP: la salida JSON estricta facilita el encaje en sistemas SAP u Oracle como capa de extraccion previa a la contabilizacion.
- Asistencia a auditores fiscales: el modelo puede responder consultas sobre el tratamiento de una factura concreta, apoyandose en el modelo base instruct y en el ajuste sobre normativa CGST.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Win rate frente al modelo base | 42,28% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,7 GB, pero requiere cargar el modelo base Llama 3.3 70B Instruct completo para la inferencia.
- VRAM estimada en precision BF16: aproximadamente 140 GB para los pesos del modelo base, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 4 bits: en torno a 40-45 GB, dependiendo de la implementacion.
- GPU recomendadas: multiples A100 80 GB o H100 80 GB para BF16; una unica A100 80 GB o H100 para cuantizacion de 8 bits; configuraciones multi-GPU para produccion.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; con cuantizacion agresiva (4 bits) y offloading podria ejecutarse, pero con latencia alta y sin garantias de calidad.
- Opciones de despliegue: vLLM y TGI para servido de alto rendimiento con soporte de adaptadores PEFT; llama.cpp y Ollama solo si se fusiona el adaptador con el base y se cuantiza; transformers con peft para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GST-Audit Llama 3.3 70B LoRA | 70.000 M (base) + adaptador LoRA r=32 | no disponible | Extraccion de facturas GST india | Apache 2.0 | Hugging Face (adaptador) |
| Llama 3.3 70B Instruct | 70.000 M | 128.000 tokens (segun model card del base) | Proposito general | Llama 3.3 Community License | Hugging Face |
| Llama 3.1 70B Instruct | 70.000 M | 128.000 tokens | Proposito general | Llama 3.1 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El adaptador solo contiene los pesos LoRA; es imprescindible descargar y cargar el modelo base de 70.000 millones de parametros, lo que implica requisitos de hardware considerables.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base esta sujeto a la Llama 3.3 Community License, con sus propias restricciones (por ejemplo, clausula de usuarios de mas de 700 millones de usuarios mensuales).
- La tasa de victoria declarada frente al base es del 42,28%, lo que significa que en la mayoria de las comparaciones el adaptador no supera al base; conviene validar la calidad en el dominio concreto antes de produccion.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez en la documentacion disponible.
- El modelo esta especializado en normativa fiscal india; su uso fuera de ese dominio puede degradar la calidad respecto al base.
- No se detalla la longitud de contexto efectiva del adaptador ni si el entrenamiento preservo la ventana completa del base.
- Al ser un ajuste fino para extraccion JSON, puede producir salidas que no validen contra el esquema si la factura de entrada es atipica o ilegible.
- El repositorio tiene solo 21 descargas y 0 likes, lo que indica escasa validacion por parte de la comunidad; no hay evidencia externa de calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/priyansh2308/gst-audit-llama-3.3-70b-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Framework de entrenamiento Adaption AutoScientist: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
