# ravipanchal/digital-darwin-invoice-lora

## Resumen

Digital Darwin invoice LoRA es un adaptador LoRA de bajo rango (LoRA adapter) entrenado sobre el modelo base Qwen/Qwen3-0.6B, publicado por el usuario ravipanchal en Hugging Face. Su proposito concreto es la extraccion estructurada de datos de cabeceras de facturas (invoice headers) en formato JSON, en un contexto bilingue ingles-hindi y orientado a facturas GST (impuesto sobre bienes y servicios de India).

El adaptador se entreno en FP16 sobre 1.500 cabeceras de factura ficticias y bilingues, y se evalua sobre 200 filas de test con disenos (layouts) no vistos durante el entrenamiento. El resultado principal es que el LoRA eleva la tasa de JSON valido en modo zero-shot del 0,00 % del modelo base al 100 %, y el exact match del 0,00 % al 80,50 %, con un Field F1 de 0,9717. Es relevante ahora porque demuestra que un modelo de 0,6B parametros con un adaptador ligero puede resolver tareas de extraccion documental estructurada con alta precision en entornos de recursos limitados, aunque el propio autor advierte que el rendimiento sobre facturas escaneadas reales no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de bajo rango |
| Parametros totales | No disponible (modelo base Qwen3-0.6B; el adaptador LoRA anade parametros no cuantificados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en FP16) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen3-0.6B en la revision `c1899de289a04d12100db370d81485cdf75e47ca`. El modelo base es un transformer decoder-only de la familia Qwen3 con 0,6B parametros. El adaptador se entreno en precision FP16 sobre un conjunto de 1.500 cabeceras de factura ficticias y bilingues (ingles-hindi), con el objetivo de producir salidas JSON validas conformes a un esquema de extraccion de campos.

La evaluacion se realizo sobre 200 facturas de test con layouts no vistos. Las ejecuciones zero-shot originales se hicieron en una Colab T4; las ejecuciones two-shot se hicieron en FP16 sobre una RTX 2050 con PyTorch 2.14.1+cu130 y Transformers 4.51.3. En el modo two-shot se usaron los ejemplos de entrenamiento `TR-0000` y `TR-0001` en el mismo orden para ambos modelos. No se informa del numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y extraccion estructurada de informacion desde cabeceras de factura en formato JSON.
- Produccion de JSON valido conforme a un esquema predefinido (schema-valid), con soporte de un bloque de codigo Markdown envolvente.
- Procesamiento bilingue ingles-hindi.
- Razonamiento de un solo paso orientado a la extraccion de campos (no se documenta modo thinking ni capacidades de agente multi-paso).
- No se documenta soporte de tool calling, function calling, vision, audio ni generacion de codigo general.

## Casos de uso

- Extraccion de campos de facturas GST en back-office: el adaptador convierte cabeceras de factura en JSON estructurado con un Field F1 de 0,9717 en el conjunto de test, lo que permite alimentar sistemas de contabilidad o ERP sin intervencion manual.
- Digitalizacion de facturas bilingues ingles-hindi: el modelo cubre los dos idiomas declarados (en, hi), adecuado para operaciones en India o para proveedores que emiten documentacion en ambos idiomas.
- Procesamiento por lotes en entornos de bajos recursos: al partir de un modelo base de 0,6B y un adaptador LoRA, puede ejecutarse en GPU consumer (el autor uso una RTX 2050) para pipelines de extraccion masiva.
- Validacion y control de calidad de facturas: la salida JSON schema-valid permite comprobar automaticamente campos obligatorios (NIF, importes, impuestos) antes de registrar el documento.
- Prototipado rapido de pipelines de extraccion documental: el script de prediccion `predict.py` permite integrar el adaptador en un flujo JSONL de entrada y salida para pruebas de concepto.
- Normalizacion de cabeceras de factura para conciliacion contable: la alta tasa de exact match (80,50 % en zero-shot) reduce la necesidad de revision manual en la conciliacion de facturas frente a pedidos.

## Benchmarks y rendimiento

Resultados sobre las mismas 200 facturas de test, comparando el modelo base y el adaptador LoRA en dos configuraciones de prompt:

| Modelo y prompt | JSON valido (raw) | Payload JSON valido | Schema-valid | Field F1 | Exact match |
|---|---:|---:|---:|---:|---:|
| Base zero-shot | 0,00 % | 100,00 % | 88,00 % | 0,3996 | 0,00 % |
| LoRA zero-shot | 100,00 % | 100,00 % | 100,00 % | 0,9717 | 80,50 % |
| Base two-shot | 59,00 % | 100,00 % | 75,00 % | 0,6214 | 9,50 % |
| LoRA two-shot | 100,00 % | 100,00 % | 100,00 % | 0,9539 | 60,00 % |

Notas del autor: la validez del payload JSON y la puntuacion por campos aceptan un bloque de codigo Markdown envolvente para ambos modelos; Field F1 y exact match requieren salida schema-valid. Las ejecuciones zero-shot provienen de Colab T4 y las two-shot de una RTX 2050 en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, el modelo base tiene 0,6B parametros y el autor ejecuto inferencia en FP16 en una RTX 2050, lo que sugiere que cabe en GPU consumer de gama media-baja.
- GPU recomendadas: el autor uso RTX 2050 (two-shot, FP16) y Colab T4 (zero-shot). No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, segun la evidencia del autor (RTX 2050 en FP16).
- Opciones de despliegue: no se documentan frameworks especificos (vLLM, llama.cpp, Ollama, TGI); el autor proporciona un script `predict.py` con PyTorch y Transformers (version 4.51.3 en las pruebas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion documentada es frente al modelo base Qwen/Qwen3-0.6B sin adaptador, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- El rendimiento sobre facturas escaneadas reales no se ha medido; la evaluacion se hizo sobre facturas ficticias y layouts de test.
- El conjunto de entrenamiento es pequeno (1.500 cabeceras) y ficticio, lo que limita la generalizacion a documentos reales con ruido, OCR imperfecto o formatos diversos.
- Solo se declaran los idiomas ingles e hindi; no hay evidencia de soporte para otros idiomas.
- Riesgo de alucinacion en campos no presentes en la factura: el modelo puede rellenar campos del esquema con valores inventados, especialmente fuera del dominio de entrenamiento.
- El adaptador requiere el modelo base Qwen/Qwen3-0.6B en la revision indicada; no es un modelo autonomo.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del autor ni condiciones de uso responsable.
- El repositorio tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos del adaptador podrian no estar subidos o ser de muy pequeno tamano; conviene verificar la disponibilidad real de los ficheros antes de usarlo en produccion.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el procesamiento de facturas con cabeceras muy extensas.

## Enlaces

- Hugging Face: https://huggingface.co/ravipanchal/digital-darwin-invoice-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Protocolo de benchmark (referenciado en la model card): `evaluation/comparison.md`
- Resultados en formato legible por maquina (referenciado en la model card): `evaluation/metrics.json`
