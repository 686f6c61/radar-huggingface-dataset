# Obiter/litura-32m

## Resumen

Litura-32m es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) en documentos legales del Reino Unido. Lo desarrolla Obiter, y forma parte de la familia Litura de modelos diseñados para ejecución 100% local en el dispositivo ("zero-egress"), es decir, sin enviar datos a servidores externos. Está afinado a partir del encoder `jhu-clsp/ettin-encoder-32m`.

Con 31,9 millones de parámetros (12 capas, 384 dimensiones ocultas), es el modelo de mayor capacidad de la familia y actúa como profesor del modelo más pequeño `Obiter/litura-17m`. Su propuesta de valor es ofrecer una precisión de detección de PII superior a modelos mucho más grandes (de 280M a 1.5B de parámetros) con una huella de apenas 37,8 MB en cuantización INT8, lo que permite ejecutarlo en navegador mediante WebGPU o WASM SIMD y en CPUs locales.

Es relevante ahora porque aborda un problema real de cumplimiento normativo (anonimización de documentos legales) sin comprometer la confidencialidad de los datos: al ejecutarse íntegramente en el cliente, ningún texto sensible abandona el dispositivo. Está publicado bajo licencia MIT y distribuido en formato ONNX para su uso con `@huggingface/transformers` (transformers.js).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/ettin-encoder-32m`), 12 capas × 384 dimensiones ocultas |
| Parámetros totales | 31,9 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 480 tokens con 64 de solapamiento (contrato de inferencia `litura-bio-v1`); longitud máxima nativa del encoder no disponible |
| Tipos de cuantización | FP32, FP16, INT8 dinámica (q8) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_q8.onnx` / `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT de 12 capas y 384 dimensiones ocultas, afinado desde `jhu-clsp/ettin-encoder-32m` para una tarea de etiquetado de secuencias con esquema BIO de 35 etiquetas. La salida es una clasificación por token que identifica entidades de PII (nombres, direcciones, datos financieros, identificadores gubernamentales, etc.). La inferencia se realiza mediante ventana deslizante de 480 tokens con solapamiento de 64 y normalización de guiones a espacios según el contrato `litura-bio-v1`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo encoder de clasificación). El modelo se distribuye en tres precisiones con paridad de argmax frente a FP32 del 100% (FP16) y 99,59% (INT8), lo que indica un proceso de cuantización cuidado para preservar las predicciones. La evaluación se realizó sobre 240 documentos legales británicos retenidos y el split de test completo de TAB (555 sentencias del TEDH).

## Capacidades

- Detección de PII en textos legales del Reino Unido mediante etiquetado BIO de 35 clases.
- Identificación de nombres y apellidos (`GIVEN_NAME`, `SURNAME`).
- Detección de datos de contacto y dirección: números de edificio, calles, direcciones secundarias, ciudades, condados/regiones, códigos postales, teléfonos, emails y URLs.
- Detección de datos financieros e identificadores: cuentas bancarias e IBAN, sort codes, referencias fiscales UTR/PAYE, números NI, números NHS/CHI, códigos de caso judicial, pasaportes y permisos de conducir.
- Ejecución 100% local en navegador (WebGPU fp16, WASM SIMD q8) y en CPU local.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de clasificación de tokens.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Anonimización de expedientes legales en bufetes: el modelo detecta y permite redactar nombres, direcciones e identificadores antes de compartir documentos con terceros, sin que el texto salga del equipo del despacho.
- Cumplimiento de RGPD/UK GDPR en herramientas internas: integrado en un editor o visor de documentos, marca automáticamente la PII para revisión humana antes de publicar o archivar.
- Redacción en el navegador para plataformas de acceso público: al ejecutarse con WebGPU/WASM, permite ofrecer una función de "ocultar datos personales" en una web sin backend ni transferencia de datos, con latencias de ~66-78 ms por documento en CPU.
- Preprocesado de datasets legales para investigación: limpiar corpus de sentencias (por ejemplo, del TEDH) antes de usarlos en entrenamiento o publicación, con alta recall (81,39% en TAB) y sobrerredacción mínima (0,06%).
- Triaje en gestión de reclamaciones y siniestros: detectar automáticamente identificadores sensibles en formularios y correspondencia para enrutarlos a los flujos con controles de acceso adecuados.
- Despliegue en entornos con requisitos de soberanía del dato (administraciones, juzgados): al no requerir GPU dedicada ni conexión, se puede empaquetar en aplicaciones de escritorio o intranet con CPU estándar.
- Filtro previo en pipelines de e-discovery: marcar PII en grandes volúmenes de documentos antes de la revisión humana, reduciendo el trabajo manual gracias a su bajo coste computacional.

## Benchmarks y rendimiento

Evaluado sobre 240 documentos legales británicos retenidos y el split de test de TAB (555 sentencias del TEDH no vistas).

| Modelo | Parámetros | Tamaño | Runtime | Recall legal UK (240) ↑ | Sobrerredacción UK ↓ | Recall directo TAB (555) ↑ | Sobrerredacción TAB ↓ |
|---|---:|---:|---|---:|---:|---:|---:|
| Obiter/litura-17m (q8, MIT) | 16,8 M | 18,5 MB | CPU ONNX | 93,75% | 0,91% | 77,23% | 0,06% |
| **Obiter/litura-32m (q8, MIT)** | **31,9 M** | **37,8 MB** | **CPU ONNX** | **93,55%** | **1,09%** | **81,39%** | **0,06%** |
| nvidia/gliner-PII | 570 M | 1,1 GB | L40S GPU | 89,80% | 1,75% | 64,21% | 1,81% |
| iiiorg/piiranha-v1 | 280 M | 1,1 GB | L40S GPU | 82,15% | 1,12% | 48,45% | 0,34% |
| divergentlabs/masker v2 | 278 M | 381 MB | L40S GPU | 80,81% | 1,88% | 86,79% | 0,95% |
| openai/privacy-filter | 1,5 B | 3,0 GB | L40S GPU | 80,61% | 1,07% | 53,16% | 0,47% |
| LiquidAI/LFM2.5-Encoder-350M-PII | 350 M | 700 MB | L40S GPU | 73,66% | 1,49% | 62,97% | 0,85% |
| Microsoft Presidio | ~12 M+ | CPU | CPU | 57,37% | 3,12% | 62,47% | 2,92% |
| gretelai/gretel-gliner-bi-large | 350 M | 700 MB | L40S GPU | 46,66% | 0,45% | 40,76% | 0,10% |

Latencia en CPU ONNX: 66,0 ms/documento en el conjunto legal UK y 78,1 ms/documento en TAB (con sobrerredacción de 0,96% UK / 0,05% TAB a `min_score=0.55`). Paridad de argmax frente a FP32: 100% en FP16 y 99,59% en INT8.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En FP16 ocupa 61,46 MB; en INT8, 37,75 MB; en FP32, 122,47 MB (tamaños de fichero ONNX).
- GPU recomendadas: no necesarias; opcionalmente WebGPU en navegadores de escritorio para FP16.
- Cabe en cualquier GPU de consumo e incluso en navegador y CPU de gama baja, dado su reducido tamaño.
- Opciones de despliegue: `@huggingface/transformers` (transformers.js) con WebGPU fp16 o WASM SIMD q8; ONNX Runtime en CPU local.
- Latencia estimada: ~66 ms/documento (legal UK) y ~78 ms/documento (TAB) en CPU ONNX. Throughput no disponible más allá de estos datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Recall legal UK | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Obiter/litura-32m** | 31,9 M | 480 tokens (ventana deslizante) | 93,55% | MIT | Hugging Face (ONNX) |
| Obiter/litura-17m | 16,8 M | 480 tokens (ventana deslizante) | 93,75% | MIT | Hugging Face (ONNX) |
| nvidia/gliner-PII | 570 M | no disponible | 89,80% | no disponible | Hugging Face |
| iiiorg/piiranha-v1 | 280 M | no disponible | 82,15% | no disponible | Hugging Face |
| divergentlabs/masker v2 | 278 M | no disponible | 80,81% | no disponible | Hugging Face |

Frente a alternativas de mayor tamaño, litura-32m ofrece mayor recall en documentos legales UK con una fracción del tamaño y sin necesidad de GPU. Su principal desventaja relativa es el menor recall directo en TAB frente a `divergentlabs/masker` v2 (81,39% frente a 86,79%), aunque con sobrerredacción mucho menor.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente para inglés y para el dominio legal del Reino Unido; su rendimiento fuera de ese contexto (otros idiomas, otros sistemas legales) no está garantizado.
- Modelo de clasificación de tokens: no genera texto ni razona; requiere un pipeline externo para aplicar la redacción efectiva.
- La ventana de inferencia es de 480 tokens con solapamiento de 64; documentos muy largos requieren fragmentación y agregación cuidadosa de resultados.
- Riesgo de falsos negativos (recall ~93,5% en legal UK y ~81,4% en TAB): no debe usarse como único mecanismo de anonimización sin revisión humana.
- Riesgo de falsos positivos (sobrerredacción ~1,09% en legal UK): puede marcar entidades que no son PII.
- Posibles sesgos derivados de los datos de entrenamiento no documentados (composición del dataset no disponible).
- Licencia MIT, que permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones del modelo base (`jhu-clsp/ettin-encoder-32m`).
- No se documentan resultados de benchmarks fuera del dominio legal UK/TAB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Obiter/litura-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo hermano (más pequeño): https://huggingface.co/Obiter/litura-17m
- Repositorio de evaluación (harness y resultados): https://github.com/ObiterDictum/litura
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
