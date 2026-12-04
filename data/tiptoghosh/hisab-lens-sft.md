# tiptoghosh/hisab-lens-sft

## Resumen

Hisab Lens SFT es un adaptador LoRA para el modelo multimodal Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario tiptoghosh. Su proposito es extraer informacion estructurada en formato JSON a partir de imagenes de facturas: datos del emisor y receptor, lineas de detalle, subtotal, impuestos e instrucciones de pago. El adaptador se ha entrenado sobre el dataset tiptoghosh/hisab-lens y se publica bajo licencia Apache 2.0.

El modelo hereda la arquitectura Qwen3-VL de 4.000 millones de parametros del modelo base, que combina un codificador visual con un transformer de lenguaje. Al ser un adaptador PEFT, no contiene pesos completos: el repositorio ocupa aproximadamente 0,1 GB y requiere cargar el modelo base Qwen3-VL-4B-Instruct para funcionar. Esto lo hace muy ligero de distribuir, aunque la inferencia necesita los recursos del modelo base.

Es relevante para flujos de automatizacion contable y de digitalizacion de documentos, donde se necesita convertir facturas en datos estructurados sin depender de APIs propietarias. Su tamano moderado (4B) permite desplegarlo en hardware de gama alta de consumo y en entornos con requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser PEFT, las cuantizaciones dependen del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo multimodal de tipo vision-lenguaje que procesa imagenes y texto para generar respuestas. La parte LoRA se entrena con la libreria PEFT y modifica un subconjunto de capas del transformer, manteniendo congelados los pesos del modelo base. El resultado es un fichero de adaptador de aproximadamente 0,1 GB.

El entrenamiento se ha realizado mediante fine-tuning supervisado (SFT) sobre el dataset tiptoghosh/hisab-lens, orientado a la extraccion de JSON estructurado de facturas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio esquema de adaptacion LoRA.

## Capacidades

- Extraccion de datos estructurados en JSON a partir de imagenes de facturas: detalles de factura, lineas de articulo, subtotal e instrucciones de pago.
- Reconocimiento optico de caracteres (OCR) implicito en el pipeline image-text-to-text del modelo base.
- Generacion de texto conversacional en modalidad multimodal imagen-texto.
- Comprension de documentos con estructura tabular (lineas de factura, importes, impuestos).
- Capacidad multilingue: no disponible en la informacion proporcionada (el modelo base Qwen3-VL es multilingue, pero el adaptador no documenta idiomas).
- Soporte de tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades especiales (modo thinking, vision, audio): vision como entrada; el resto no disponible.

## Casos de uso

- Digitalizacion de facturas en estudios contables: el adaptador convierte imagenes de facturas en JSON con lineas de detalle e importes, lo que permite alimentar sistemas de contabilidad sin transcripcion manual.
- Automatizacion de cuentas por pagar: integrado en un pipeline que recibe facturas por correo o escaneo, extrae subtotal, impuestos e instrucciones de pago y las registra en el ERP.
- Validacion de datos de proveedores: el JSON extraido se compara con los datos maestros del proveedor para detectar discrepancias en importes o datos bancarios.
- Procesamiento por lotes de archivos historicos: al caber en una GPU de gama alta de consumo, permite procesar lotes de facturas en local sin enviar documentos sensibles a APIs externas.
- Extraccion de instrucciones de pago: el modelo identifica cuentas bancarias o condiciones de pago en la factura, utiles para flujos de tesoreria automatizados.
- Prototipado rapido de soluciones OCR-to-JSON: al ser un adaptador ligero sobre un modelo base abierto, un equipo puede desplegarlo con transformers y PEFT en pocas horas para evaluar su viabilidad en un dominio concreto.
- Integracion en aplicaciones de gestion documental: el JSON generado se puede almacenar en bases de datos o indices de busqueda para auditoria y conciliacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 4B en bfloat16, se requieren aproximadamente 8-10 GB de VRAM para el modelo completo; con cuantizacion en 4 bits del modelo base podria reducirse a unos 3-4 GB, aunque el adaptador no documenta cuantizaciones especificas.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en precision completa; RTX 3090/4080 como minimo practico para bfloat16.
- GPU de consumo: si cabe en RTX 4090 (24 GB) sin problemas y en RTX 3090; en GPUs de 8 GB requeriria cuantizacion del modelo base.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); vLLM, TGI o llama.cpp no estan documentados para este adaptador, aunque podrian usarse si se fusionan los pesos LoRA con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Hisab Lens SFT (este) | 4B (base) + LoRA | no disponible | Apache 2.0 | Extraccion JSON de facturas |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | Apache 2.0 | Vision-lenguaje general |
| Donut (modelo OCR-documento) | ~0,2B | no disponible | MIT | Comprension de documentos |
| LayoutLMv3 | ~0,1-0,4B | 512 tokens | CC BY-NC-SA 4.0 (segun variante) | Comprension de documentos con layout |

La comparativa con Donut y LayoutLMv3 es orientativa: son alternativas especializadas en comprension de documentos, pero sus datos de rendimiento y contexto no se han verificado en la informacion disponible. El adaptador Hisab Lens se distingue por apoyarse en un modelo vision-lenguaje general de 4B con licencia Apache 2.0, lo que facilita su uso comercial.

## Limitaciones y advertencias

- Al ser un adaptador LoRA, no es autonomo: requiere descargar y cargar Qwen/Qwen3-VL-4B-Instruct, lo que implica aceptar la licencia y los terminos del modelo base.
- El adaptador esta especializado en facturas; su rendimiento en otros tipos de documentos (recibos, albaranes, contratos) no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion en campos numericos o de identificacion: los importes y datos bancarios extraidos deben validarse antes de usarse en produccion.
- No se documentan sesgos conocidos, idiomas soportados ni el volumen del dataset de entrenamiento, lo que limita la evaluacion de su robustez.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-VL-4B-Instruct para confirmar compatibilidad.
- No hay informacion sobre benchmarks, latencia o throughput; se recomienda una evaluacion propia sobre un conjunto de facturas representativo antes de desplegarlo.
- El repositorio tiene muy pocas descargas (28) y ninguna valoracion, por lo que su madurez y mantenimiento no estan contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiptoghosh/hisab-lens-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/tiptoghosh/hisab-lens
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
