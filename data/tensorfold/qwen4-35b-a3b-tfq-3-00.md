# TensorFold/Qwen4-35B-A3B-TFQ-3.00

## Resumen

Qwen4-35B-A3B-TFQ-3.00 es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por TensorFold (autor independiente, no afiliado a Qwen) mediante su formato propietario TFQ (TensorFold Quantization), en su variante Balanced a 3,00 bits por peso. No es un modelo nuevo: es un checkpoint comprimido del modelo base BF16 que reduce el peso en disco de 105,85 GiB a 57,06 GiB y, más importante, rebaja la VRAM necesaria para inferencia multimodal completa a 18,91 GiB, lo que permite ejecutarlo en una única GPU de 24 GB (RTX 4090 o 3090) manteniendo la torre de visión y la cabeza MTP.

El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados más un experto compartido, atención híbrida GatedDeltaNet más Indexed Attention, 4 vías de Hyper-Connections, una tabla PLE de n-gramas hasheada de 128 shards y una torre ViT de 27 capas para visión. El repositorio declara 24.485.178.003 parámetros en safetensors (cifra notablemente inferior a los 35B del nombre, probablemente porque la tabla PLE no se cuenta como parámetro denso o porque el nombre comercial del base no coincide con el recuento real).

La relevancia de esta ficha es práctica: demuestra que un MoE multimodal de esta escala puede desplegarse en hardware de consumo con una pérdida de calidad medida y acotada (KL de 0,049225 y Top-1 de coincidencia del 93,55 % frente al BF16). Es una opción realista para desarrolladores que quieran probar el modelo base sin acceso a A100/H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida GatedDeltaNet + Indexed Attention, 40 capas, 256 expertos enrutados + 1 compartido, 4× Hyper-Connections, torre ViT de 27 capas, cabeza MTP de 1 capa MoE |
| Parametros totales | 24.485.178.003 (recuento safetensors del repo cuantizado) |
| Parametros activos | No disponible (el nombre comercial indica A3B, es decir, ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ Balanced 3,00 bpw (TFP6 zero-LUT, int8 nativo con signo, A8); ruta enrutada a 3,00 bpw con suelo duro de 2,0 bpw, capas L00 y L39 a 3,5 bpw, expertos compartidos a 5,5 bpw; tensores no-MoE en BF16/F32 sin tocar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ, TFP6 zero-LUT A8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal tipo GatedDeltaNet con Indexed Attention en un transformer de 40 capas. La capa MoE contiene 256 expertos enrutados más un experto compartido, con 4 vías de Hyper-Connections. Incluye además una tabla PLE (Per-Layer Embedding) de n-gramas hasheada de 128 shards en la capa 1, que funciona como lookup por token-ID sin matmuls, una torre ViT de 27 capas para entrada de imagen y una cabeza MTP (Multi-Token Prediction) de una capa MoE.

Esta ficha no describe el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), porque esa información no aparece en la model card del checkpoint cuantizado. Lo que sí documenta el autor es el proceso de cuantización: las 30.720 matrices MoE enrutadas se cuantizan directamente desde los pesos BF16 nativos mediante LDLQ-H de dos etapas con Hessiano por experto ponderado por w², más una asignación de tasas MCKP con Jacobiano SwiGLU atemperado. Los 1.266 tensores no-MoE se mantienen íntegros en BF16/F32.

La innovación técnica del checkpoint es el formato TFQ: TFP6 zero-LUT con aritmética pura de enteros con signo (A8), sin tablas de búsqueda en el kernel. El autor reporta verificación XXH64 de los 40/40 shards. La tabla PLE de 38,15 GiB permanece en RAM de host o mapeada desde NVMe, sin ocupar VRAM.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, heredadas del modelo base.
- Codificación: el tag `coding` del repo y el pipeline `image-text-to-text` sugieren uso en tareas de programación, aunque no se detallan benchmarks.
- Visión: pipeline image-text-to-text con torre ViT de 27 capas, lo que permite entrada de imágenes junto a texto.
- Predicción multi-token (MTP): cabeza dedicada que puede acelerar la decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo con RTX 4090: el checkpoint ocupa 18,91 GiB de VRAM con visión y MTP activos, dejando ~5,1 GiB para caché KV, suficiente para conversaciones con imágenes en un único GPU de consumo.
- Procesamiento de documentos con imágenes en local: al caber en 24 GB, se puede desplegar un pipeline de OCR semántico o extracción de información de capturas y PDFs escaneados sin depender de APIs externas.
- Prototipado de agentes con tool calling sobre el modelo base: útil para validar flujos de agente antes de pasar a la versión BF16 en infraestructura grande, aceptando la pérdida de calidad medida (KL 0,049, Top-1 93,55 %).
- Generación de código asistida en IDE local: el tag `coding` y el tamaño de 24 GB lo hacen viable en un equipo de desarrollo con una sola GPU, aunque conviene validar la calidad frente al BF16 en el dominio concreto.
- Investigación en cuantización: el repo publica cinco anchos de bits (2,00 a 4,50 bpw) con métricas KL, Top-1 y ΔPPL, lo que lo convierte en un banco de pruebas para estudiar el compromiso calidad/memoria en MoE multimodales.
- Despliegue en Apple Silicon de 64/96 GB: el checkpoint completo (57,06 GiB) cabe residente en memoria unificada, útil para desarrollo en Mac Studio o MacBook Pro de gama alta sin GPU dedicada.
- Evaluación comparativa de modelos Qwen4 en entornos con restricciones de VRAM: permite reproducir experimentos del modelo base a una fracción del coste de hardware.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se recogen a continuación:

| Metrica | Valor |
|---|---|
| Held-out KL (A8) | 0,049225 |
| Top-1 agreement | 93,55 % |
| ΔPPL | +0,251 % |
| Shards verificados | 40/40 (XXH64) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 18,91 GiB en modo multimodal completo con MTP; 16,48 GiB en modo solo texto sin ViT/MTP.
- Disco total: 57,06 GiB, de los cuales 38,15 GiB corresponden a la tabla PLE que puede quedar en RAM de host o mapeada desde NVMe.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para multimodal completo con ~5,1 GiB de margen para KV; RTX 5090 (32 GB) para contexto largo con ~13,1 GiB de margen.
- Consumer GPU: sí, cabe en 24 GB con margen ajustado; en 16 GB solo en modo texto con las variantes de menor bpw (Micro o Compact).
- Apple Silicon: 64 GB o 96 GB de memoria unificada para el checkpoint completo residente; 36 GB con PLE mapeada desde SSD.
- Opciones de despliegue: no se especifican en la model card; el formato TFQ es propio y requiere el runtime de TensorFold/TFQ (repositorios enlazados). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-3.00 (este) | 24,49B (safetensors) | No disponible | TFQ 3,00 bpw | 18,91 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-Pro-4.00 | No disponible | No disponible | TFQ 4,00 bpw | 22,66 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-TFQ-Compact-2.50 | No disponible | No disponible | TFQ 2,50 bpw | 17,03 GiB | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | No disponible | No disponible | BF16 | 105,85 GiB en disco | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL de 0,049225, Top-1 del 93,55 % y ΔPPL de +0,251 % frente al BF16. Para tareas sensibles a la fidelidad exacta conviene usar la variante Pro 4,00 bpw o el modelo base.
- El formato TFQ es propietario de TensorFold; no hay confirmación de soporte en runtimes estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad y añade dependencia del repositorio del autor.
- El recuento de parámetros del repo (24,49B) no coincide con el nombre comercial (35B-A3B); conviene verificar la arquitectura real antes de dimensionar infraestructura.
- La tabla PLE de 38,15 GiB debe residir en RAM o NVMe; en sistemas con poca RAM o discos lentos la latencia puede degradarse de forma notable.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinación en la model card; se heredan los del modelo base, que no se detallan aquí.
- Licencia Apache-2.0 permite uso comercial, pero al ser un checkpoint derivado conviene revisar los términos del modelo base Qwen4-35B-A3B.
- El repo tiene 45 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad, lo que desaconseja adoptarlo en producción sin pruebas propias.
- El tag `inference: false` en la model card indica que el autor no garantiza la inferencia directa desde el Hub; se requiere el runtime TFQ.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Micro 2,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Micro-2.00bpw
- Variante Compact 2,50 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Compact-2.50bpw
- Variante Pro 4,00 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Variante Ultra 4,50 bpw: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Ultra-4.50bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
