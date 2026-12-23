# oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16

## Resumen

LightOnOCR-3-4B-ja-receipt-W4A16 es una versión cuantizada a 4 bits (W4A16) de LightOnOCR-3-4B-ja-receipt, un modelo OCR especializado en la lectura de recibos y facturas japonesas desarrollado por oneiron-dev a partir de la arquitectura Qwen3.5 y del modelo base lightonai/LightOnOCR-3-4B. El modelo realiza extracción de información clave (KIE) devolviendo campos estructurados en JSON, con soporte específico para facturas cualificadas japonesas (qualified-invoice).

La cuantización selectiva a 4 bits con Marlin mantiene las capas de visión y las puertas DeltaNet en BF16/FP32, y según el autor ofrece una aceleración de 1,94x en vLLM de forma autónoma y hasta 4,71x en recibos (4,92x en facturas) cuando se combina con el borrador especulativo MMFlash. El archivo de pesos ocupa menos de 4 GB en disco (3.786.644.024 bytes), aunque el autor advierte que el pico de memoria GPU en su prueba con vLLM no fue inferior al del modelo completo.

El modelo está orientado a un caso de uso muy concreto: lectura de documentos financieros japoneses con salida JSON estricta, en modo de una o dos vistas de imagen por documento. Su relevancia radica en la combinación de velocidad de decodificación y precisión mantenida (49,6% de recibos completamente correctos frente a 49,8% del modelo completo en las pruebas del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer con DeltaNet, según los tags del repositorio) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 6144 tokens (valor configurado en los comandos de servicio de vLLM) |
| Tipos de cuantizacion | W4A16 (GPTQ, Marlin, compressed-tensors); capas de visión y puertas DeltaNet en BF16/FP32 |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3,8 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del modelo base lightonai/LightOnOCR-3-4B, con un componente de visión dedicado y puertas DeltaNet que, en esta versión cuantizada, se mantienen en BF16/FP32 para preservar la precisión. La cuantización W4A16 se aplica de forma selectiva mediante GPTQ con kernels Marlin y el formato compressed-tensors, pensado para servir con vLLM.

Los datos de entrenamiento del modelo base no se detallan en la información disponible. Los tags del repositorio mencionan los datasets llm-jp/jawildtext y raihan-js/invoice-check-jp, pero no se especifica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. El autor indica que la precisión se mantuvo en sus pruebas: 49,6% de recibos completamente correctos frente a 49,8% del modelo completo, y sin empeoramiento en facturas. La innovación técnica destacable es la decodificación especulativa con el borrador MMFlash (método dflash, 15 tokens especulativos, cuantización FP8 del borrador), que multiplica la velocidad de decodificación en flujo único.

## Capacidades

- OCR de recibos y facturas japonesas con salida JSON estricta y campos estructurados.
- Extracción de información clave (KIE) en documentos financieros, incluido el formato de factura cualificada japonesa.
- Procesamiento de una o dos vistas de imagen por documento (modo 1-View y 2-View).
- Salida en JSON con esquema definido por el usuario, pensada para integración en pipelines.
- Soporte de decodificación especulativa mediante el borrador MMFlash para acelerar la inferencia.
- Capacidad de calibración de confianza mediante un calibrador externo (receipt_calibrator_v1.json, disponible en el repositorio del modelo completo) con puerta estricta alpha_01pct.
- Capacidades multilingües limitadas a japonés e inglés.
- No se documentan capacidades de razonamiento general, generación de código, matemáticas avanzadas, tool calling ni agentes multi-paso.

## Casos de uso

- Automatización de contabilidad para pymes japonesas: el modelo extrae los campos de recibos y facturas en JSON estricto, lo que permite volcar los datos directamente a un ERP o sistema de gastos sin transcripción manual.
- Procesamiento de facturas cualificadas japonesas: el soporte específico de qualified-invoice permite validar los campos exigidos por la normativa fiscal nipona en un pipeline de cumplimiento.
- Digitalización masiva de archivos de gastos: con una ventana de 6144 tokens y modo de dos vistas, se pueden procesar recibos de una sola página con la precisión de campos que el autor reporta (49,6% completamente correctos).
- Servicio de extracción en tiempo real con vLLM: la aceleración de 1,94x en modo autónomo y hasta 4,71x con el borrador MMFlash hace viable atender peticiones individuales con baja latencia en una RTX 4090.
- Clasificación y validación con umbral de confianza: usando el calibrador externo con la puerta alpha_01pct, el sistema puede derivar a revisión humana los documentos con baja confianza y procesar automáticamente el resto.
- Integración en flujos de gastos corporativos: la salida JSON con esquema fijo permite encadenar el modelo a validadores y sistemas de aprobación sin postprocesado complejo.
- Procesamiento por lotes de facturas de proveedores: el autor señala que con 16 documentos simultáneos el modelo completo con pesos FP8 y el borrador resultó más rápido, por lo que este build W4A16 es preferible para flujo único y no para alto paralelismo.

## Benchmarks y rendimiento

| Metrica | W4A16 (este modelo) | Modelo completo (BF16) | Notas |
|---|---|---|---|
| Recibos completamente correctos | 49,6% | 49,8% | Prueba del autor sobre 30 recibos JaWildText TEST en modo 2-View, JSON estricto |
| Facturas | Sin empeoramiento | Referencia | Según el autor |
| Coincidencia de los cuatro campos clave | 89,0% | 98,8% (con borrador) | El nombre de la tienda difiere en aproximadamente 1 de cada 10 recibos |
| Velocidad de decodificación (rec/s) | 0,9586 | 0,4951 | RTX 4090, vLLM, flujo único, 30 recibos JaWildText TEST |
| Aceleración autónoma | 1,94x | 1,0x | Recibos; 1,96x en facturas |
| Aceleración con MMFlash | 4,71x | — | Recibos; 4,92x en facturas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa menos de 4 GB en disco, pero el autor advierte que el pico de memoria GPU en su prueba con vLLM no fue inferior al del modelo completo; no se ha probado en tarjetas más pequeñas.
- GPU recomendadas: RTX 4090 (configuración usada en las pruebas del autor con vLLM).
- Cabe en GPU de consumo: sí, según la prueba en RTX 4090; no hay datos para tarjetas de gama inferior.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--dtype bfloat16`, `--max-model-len 6144`, `--gpu-memory-utilization 0.90`, `--max-num-seqs 24`, `--no-enable-prefix-caching`, `--limit-mm-per-prompt '{"image":2}'` y `--trust-remote-code`. El borrador MMFlash se añade con `--speculative-config` (método dflash, 15 tokens especulativos, cuantización FP8).
- Latencia y throughput: 0,9586 rec/s en flujo único autónomo y 0,4951 rec/s en BF16 sobre RTX 4090; con MMFlash, 4,71x en recibos y 4,92x en facturas respecto al modelo completo. Con 16 documentos simultáneos, el modelo completo FP8 con borrador fue más rápido.
- Requisito importante: mantener `--no-enable-prefix-caching` y el V2 model runner de vLLM activado (por defecto en vLLM 0.31.0); desactivarlo reduce drásticamente la aceleración del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16 (este) | no disponible (4-bit) | 6144 | OCR recibos/facturas japonesas, JSON estricto | Apache 2.0 | Hugging Face, vLLM |
| oneiron-dev/LightOnOCR-3-4B-ja-receipt | no disponible | 6144 | Modelo completo BF16 del que deriva este build | Apache 2.0 | Hugging Face |
| lightonai/LightOnOCR-3-4B | no disponible | no disponible | Modelo base OCR de LightOn | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos OCR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El nombre de la tienda difiere del modelo completo en aproximadamente 1 de cada 10 recibos (89,0% de coincidencia en los cuatro campos clave frente a 98,8% del modelo completo con borrador); si el nombre debe coincidir exactamente, el autor recomienda usar el modelo completo con el borrador.
- El calibrador de confianza (receipt_calibrator_v1.json) no está en este repositorio; debe obtenerse del repositorio del modelo completo y usarse con la puerta alpha_01pct, ya que la puerta del 5% superó su presupuesto de error en cadenas de tiendas no vistas.
- El pico de memoria GPU en vLLM no fue inferior al del modelo completo pese al menor tamaño en disco; el autor recomienda este build por velocidad, no por ahorro de memoria.
- No se ha probado en tarjetas gráficas más pequeñas que la RTX 4090.
- Con 16 documentos simultáneos, el modelo completo FP8 con borrador resultó más rápido, por lo que este build no es óptimo para alto paralelismo.
- Los comandos de servicio requieren `--trust-remote-code`; el autor recomienda revisar el código del repositorio si esto supone un riesgo.
- No se documentan sesgos específicos ni tasas de alucinación más allá de la discrepancia en nombres de tienda.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir de los pesos.
- Idiomas limitados a japonés e inglés; no hay soporte documentado para otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16
- Modelo completo: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Borrador MMFlash: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Modelo base LightOn: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16/resolve/main/oneiron-release.json
