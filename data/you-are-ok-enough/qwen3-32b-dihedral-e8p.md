# you-are-ok-enough/Qwen3-32B-Dihedral-E8P

## Resumen
Dihedral-E₈ Packed `E8P` Bundle para `Qwen/Qwen3-32B` es una cuantización de 3 bits del modelo Qwen3-32B desarrollada por el usuario you-are-ok-enough sobre el repositorio de inferencia `Coolgrey6/dihedral-llm`. Aplica un esquema de empaquetado por flujo basado en la retícula E₈ (8 dimensiones) con `group_size=64` y plegado exacto de picos de escala en las 128 capas RMSNorm, reduciendo los pesos a 3,25 bits por parámetro (relación de compresión de 4,923× frente a FP16) en 448 capas lineales empaquetadas.

El paquete incluye un `non_linear.safetensors` preconvertido para evitar la descarga de shards FP16 originales, lo que permite arrancar servidores en menos de 60 segundos. Se han publicado mediciones en hardware real (1× NVIDIA L4, 24 GB) con 15,88 GiB de VRAM asignada y 6,02 tok/s en decodificación B=1 con CUDA Graphs, lo que demuestra que un modelo de 32 B puede ejecutarse en una GPU de 24 GB de perfil consumo.

Su relevancia ahora radica en que combina compresión agresiva (cuantización de 3 bits con kernels DP4A), reducción de lanzamientos de kernels (fusión de 64 grupos QKV y 64 grupos MLP, 42,86 % de reducción) y despliegue sobre hardware asequible o de bajo consumo, con un enfoque declarado de "green AI" con recibos de energía NVML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B) empaquetado con retícula E₈ (E8P) y kernels DP4A |
| Parametros totales | 32 B (heredados de Qwen/Qwen3-32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 3 bits (E8P, `bits=3`, `group_size=64`, 2,25 bpp ponderados + escalas = 3,25 bpp efectivos) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (pesos); código de inferencia `Coolgrey6/dihedral-llm` bajo AGPL-3.0-or-later con licencia comercial alternativa |
| Formato de pesos | Safetensors (empaquetado `e8p_3b` + `non_linear.safetensors`) |

## Arquitectura y entrenamiento
El modelo mantiene la arquitectura del Qwen3-32B base (transformer denso con atención y bloques MLP estándar) y no añade entrenamiento adicional: se trata exclusivamente de una cuantización post-entrenamiento. El esquema E8P representa cada grupo de 64 pesos proyectándolos sobre la retícula E₈ de dimensión 8 y empaquetándolos a 3 bits, con plegado de picos de escala ("gauge-spike folding") aplicado a las 128 capas RMSNorm para evitar activaciones anómalas típicas en cuantizaciones de baja precisión. Los 448 tensores lineales del modelo están empaquetados, lo que reduce el peso total a 12,09 GB más 2,97 GB del archivo `non_linear.safetensors`, con 15,06 GB en totales.

El runtime de inferencia (`Coolgrey6/dihedral-llm`) aplica fusiones de grupos QKV (64) y MLP (64), reduciendo de 448 a 256 kernels y logrando un 42,86 % menos de lanzamientos. Los kernels DP4A están escritos en CUDA y soportan CUDA Graphs para decodificación de un solo token (B=1). No se han publicado detalles de dataset de entrenamiento, RLHF/DPO ni componentes adicionales, puesto que la model card se centra exclusivamente en la cuantización y el entorno de despliegue.

## Capacidades
- Generación de texto, razonamiento multi-paso, matemáticas y programación heredados del Qwen3-32B base.
- Soporte de tool calling / function calling (según las capacidades del modelo base Qwen3-32B; no verificado específicamente en la cuantización).
- Capacidad multilingüe dependiente del modelo base (Qwen3-32B soporta múltiples idiomas, aunque la card no lo detalla).
- Modo "thinking" heredado del Qwen3-32B base (no confirmado en la información proporcionada).
- Inferencia sobre GPU de 24 GB (L4) a 6,02 tok/s en B=1 con CUDA Graphs y 0,3689 s de TTFT en streaming SSE.
- Despliegue sin descarga de pesos FP16 originales gracias al `non_linear.safetensors` incluido.
- No se documentan capacidades de visión, audio ni agentes específicos adicionales.

## Casos de uso
- Asistente de código local en estaciones de trabajo con GPU de 24 GB: al ocupar 15,88 GiB en VRAM, permite ejecutar un 32 B con calidad de cuantización de 3 bits en tarjetas L4, RTX 4090 o A10 sin recurrir a sharding.
- Chat conversacional privado con RAG sobre documentos (PDF/DOCX): la model card menciona integración con GreenAIHosting.com con RAG de PDF/DOCX y TOTP 2FA, lo que encaja con despliegues corporativos con requisitos de privacidad.
- Servicios de generación de texto con latencia controlada: 0,3689 s de TTFT y 6,02 tok/s en B=1 con CUDA Graphs hacen viable un endpoint de chat interactivo con streaming SSE.
- Despliegues sensibles al consumo energético: con 70,23 W medios y 11,6648 J/token, es adecuado para entornos con objetivos de eficiencia o reporte de emisiones (recibos NVML Scope 3).
- Prototipado e investigación de cuantización: el repositorio `Coolgrey6/dihedral-llm` permite reproducir el pipeline E₈, comparar con otras cuantizaciones de 3-4 bits y extender el esquema de fusión de grupos.
- Inferencia en entornos con límites de ancho de banda: al incluir todos los archivos necesarios sin descargar los shards FP16, el bootstrap completo queda en 15,06 GB, adecuado para nodos edge o descargas en redes restringidas.
- Educación e investigación con modelos de 32 B: ofrece calidad cercana a un modelo denso grande con mayor accesibilidad de hardware, útil para laboratorios con GPUs de gama profesional pero sin H100.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La información proporcionada incluye únicamente métricas operativas medibles en hardware:

| Metrica | Valor medido (1× NVIDIA L4, 24 GB) |
|---|---|
| Peso de artefacto `e8p_3b` | 12.090,15 MB |
| `non_linear.safetensors` | 2.968,82 MB |
| Peso total | 15,06 GB |
| Relación de compresión vs FP16 | 4,923× (3,25 bpp) |
| Capas lineales empaquetadas | 448/448 |
| VRAM asignada en inferencia | 15,88 GiB (16.261,87 MB) |
| Reducción de lanzamientos de kernels | 42,86 % (448 → 256) |
| Velocidad decodificación B=1 | 6,02 tok/s (CUDA-Graph) |
| TTFT streaming SSE | 0,3689 s |
| Potencia media / Energía | 70,23 W · 11,6648 J/tok (reposo 29,59 W) |

## Requisitos de hardware
- VRAM estimada: 15,88 GiB medidos en inferencia con `bits=3` y fusión activada; margen para unos 8 GiB adicionales en una GPU de 24 GB para contexto KV y batch.
- GPU recomendadas: NVIDIA L4 (24 GB) verificada; RTX 4090 (24 GB), A10 (24 GB) o RTX A6000 (48 GB) deberían ser compatibles al requerir ≤ 16 GiB; la decodificación con CUDA Graphs reduce latencia.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más de VRAM (RTX 4090, RTX 3090). En tarjetas de 16 GB no cabe íntegramente.
- Opciones de despliegue: servidor propio `scripts/dihedral_serve.py --model Qwen/Qwen3-32B --bits 3 --fuse --cudagraph --port 8000` del paquete `dihedral-llm`, más alojamiento gestionado en GreenAIHosting.com. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 0,3689 s de TTFT, 6,02 tok/s a B=1, 70,23 W medios y 11,6648 J/token en L4. No se han publicado mediciones para B>1 ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Despliegue en GPU 24 GB | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Qwen3-32B-E8P (este modelo) | 32 B | E8P 3-bit (3,25 bpp) | No disponible | Apache 2.0 (pesos) | Sí, 15,88 GiB | 6,02 tok/s en L4; sin benchmarks de calidad publicados |
| Qwen/Qwen3-32B (FP16) | 32 B | FP16 safetensors | Según ficha upstream (no consultado) | Apache 2.0 | No (≈64 GB) | Benchmarks publicados en su ficha upstream |
| Qwen3-32B AWQ / GPTQ 4-bit (alternativa típica) | 32 B | 4-bit lineales | Según implementación | Apache 2.0 | Posible, ~18-20 GiB | No disponible en este análisis |
| Qwen3-32B GGUF Q4_K_M (alternativa típica) | 32 B | GGUF 4-bit, llama.cpp | Según implementación | Apache 2.0 | Posible, ~19-20 GiB | No disponible en este análisis |

La comparativa con AWQ/GPTQ y GGUF Q4_K_M no se ha verificado con datos publicados en esta búsqueda; se indican como alternativas de la misma familia para referencia de tamaño y formato. Este bundle E8P destaca por bajar a 3 bits con 15,88 GiB de huella total, algo inferior a las cuantizaciones de 4 bits habituales.

## Limitaciones y advertencias
- No hay benchmarks publicados de calidad (MMLU, HumanEval, GSM8K, etc.): la degradación real de precisión frente al Qwen3-32B original no cuantifica y no puede asumirse.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria independiente del resultado de la cuantización.
- El runtime depende del repositorio `Coolgrey6/dihedral-llm` (instalación vía `pip install git+...`), con licencia AGPL-3.0-or-later: cualquier servicio que lo use debe cumplir las obligaciones AGPL o adquirir licencia comercial.
- La licencia Apache 2.0 aplica solo a los pesos heredados del Qwen3-32B; el empaquetado E8P y los kernels no están bajo Apache.
- La model card incluye promoción de un servicio comercial (GreenAIHosting.com) y no documenta el dataset de cuantización ni los métodos de calibración; no hay verificación independiente de las métricas operativas publicadas (6,02 tok/s, 15,88 GiB, 70,23 W).
- No se detalla la longitud de contexto soportada tras la cuantización: es posible que la ventana efectiva quede afectada, aunque no se reporta.
- Idiomas no declarados en la ficha: no se pueden asumir capacidades multilingües específicas sin consultar el modelo base.
- Riesgo de alucinación heredado del Qwen3-32B base; el plegado de picos de escala en RMSNorm mitiga, pero no elimina, degradaciones por cuantización de 3 bits.
- El soporte de tool calling y modo "thinking" no está confirmado específicamente para esta cuantización; conviene validar en rutas reales antes de desplegar en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/you-are-ok-enough/Qwen3-32B-Dihedral-E8P
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio de inferencia: https://github.com/Coolgrey6/dihedral-llm
- Recibo NVML de la medición en L4: https://greenaihosting.com/receipts/qwen3_32b_3bit_e8p_receipt.json
- Servicio de alojamiento citado en la card: https://greenaihosting.com
- Contacto comercial indicado: hello@greenaihosting.com
