# tekneenes/CyberSec-Bilge-9B-v1

## Resumen

CyberSec-Bilge-9B-v1 es un ajuste fino (fine-tune) de la comunidad sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer de arquitectura Qwen3 con 9.031 millones de parámetros. Lo desarrolla el usuario independiente tekneenes y está especializado en ciberseguridad, desarrollo seguro de software y conversación general, con soporte nativo para turco e inglés. No está respaldado oficialmente por TÜBİTAK BİLGEM, el organismo que produce el modelo base.

El modelo se ha entrenado mediante LoRA nativo en BF16 (r=128, alpha=256, 377M parámetros entrenables) sobre 55.000 ejemplos verificados y limpios (23,32M tokens) con licencias Apache-2.0 y MIT, y posteriormente se han fusionado los pesos en un checkpoint denso de 18,1 GB. La motivación es clara: el modelo base rinde de forma mediocre en preguntas específicas de ciberseguridad en inglés (6/10 en la comparativa bilingüe del autor) y el ajuste eleva esa cifra a 9/10, manteniendo además el rendimiento general.

Su relevancia reside en que ofrece un modelo de 9B especializado en seguridad, bilingüe turco-inglés y con un rendimiento competitivo frente a alternativas como Foundation-Sec-8B de Cisco o Lily-Cybersecurity-7B, aunque con una licencia comunitaria propia (bilge-community-1.0) que conviene revisar antes de usarlo en producción. La ventana de contexto no está especificada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (Bilge-9B-base) |
| Parámetros totales | 9.031.693.312 (9,03B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; el autor no detalla cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia comunitaria propia, enlace en bilge.gov.tr/license) |
| Formato de pesos | safetensors (BF16, LoRA fusionada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base BILGEM-AI/Bilge-9B-base, que sigue el diseño Qwen3 (transformer decoder-only denso de 9,03B parámetros). Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 128 y alpha 256, lo que supone 377M parámetros entrenables, en precisión nativa bfloat16 sobre una NVIDIA A100 de 80 GB. El entrenamiento duró 290,2 minutos, con 1.688 pasos, 23,32M tokens, longitud máxima de 2.048, batch efectivo de 32 (8x4), learning rate 8e-5 con schedule cosine, optimizador adamw_torch_fused y una sola época. El pico de VRAM fue de 33,81 GB.

La curva de entrenamiento muestra convergencia sin sobreajuste: en el paso 200 la pérdida de entrenamiento era 1,274 y la de validación 1,226; en el paso 800, 1,167 y 1,120; y en el paso 1.688, 1,121 y 1,084, con una precisión de token del 71,01 %. El dataset se compone de ocho fuentes limpias con licencias Apache-2.0 o MIT, repartidas en 54.000 ejemplos de entrenamiento y 1.000 de validación: Trendyol-Cybersecurity-Instruction-Tuning (14.000), AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 (4.000), m-a-p/CodeFeedback-Filtered-Instruction (10.000), kd13/CodeDebug-Instruct-v2-Reasoning (3.000), cisimcik/turkish-chat-max-25k (11.000), serhatkagans/turkish-chat-sft-v4 (6.000), AlicanKiraz0/Turkce-Atlas-Instruct (4.000) y AlicanKiraz0/Turkish-CoT-Instruct-Dataset (3.000). No se menciona uso de RLHF ni DPO; el proceso es SFT puro. La perplejidad en 12 textos fuera de entrenamiento baja de 15,811 (base) a 13,388 (este modelo), una mejora de 2,423 puntos.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés, con formato de chat (roles system/user/assistant).
- Conocimiento especializado en ciberseguridad defensiva (blue team): OWASP Top 10, MITRE ATT&CK, Active Directory y Kerberoasting, SSRF en la nube, Kubernetes, Log4Shell, análisis forense (DFIR) en Linux y criptografía.
- Desarrollo seguro de software (AppSec): revisión de código, depuración (el dataset incluye CodeDebug-Instruct-v2-Reasoning) y recomendaciones de codificación segura.
- Razonamiento paso a paso (chain-of-thought en turco, vía Turkish-CoT-Instruct-Dataset).
- Capacidades generales de código (Python) y matemáticas, preservadas tras el ajuste (12/12 en matemáticas y 9/12 en código en el benchmark general de 54 preguntas).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modelo puede razonar paso a paso, pero no se documenta integración con frameworks de agentes.
- Modo thinking: no disponible (no se documenta).
- Visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente SOC de primera línea: el modelo puede redactar informes de análisis de incidentes con referencias a MITRE ATT&CK y OWASP Top 10, en turco o inglés, usando decodificación con temperatura 0,3 y top_p 0,9 para informes largos. Su formación específica en DFIR de Linux y Kerberoasting lo hace adecuado para triaje de alertas.
- Revisión de código seguro en CI/CD: integrado como paso de revisión, detecta patrones de vulnerabilidad (inyección, SSRF, deserialización insegura) y sugiere correcciones; conviene usar decodificación greedy (do_sample=False, repetition_penalty=1.0) para respuestas deterministas.
- Formación y concienciación en ciberseguridad: generación de explicaciones didácticas sobre OWASP Top 10 y MITRE ATT&CK para equipos internos, en turco e inglés, aprovechando su doble competencia lingüística.
- Análisis de configuraciones de Kubernetes y cloud: el modelo ha sido evaluado en preguntas sobre Kubernetes y SSRF en la nube, por lo que puede asistir en la revisión de manifiestos y políticas de red.
- Atención al cliente técnica en turco: con 11.000 ejemplos de chat turco en el dataset, puede gestionar conversaciones de soporte multi-turno en ese idioma, aunque la ventana de contexto no está documentada y conviene validarla empíricamente.
- Generación de documentación de seguridad y runbooks: redacción de procedimientos de respuesta a incidentes y guías de codificación segura, con la ventaja de que el modelo mantiene capacidades generales (92,6 % en el benchmark general de 54 preguntas) sin degradarse en tareas no relacionadas con seguridad.
- Asistente de depuración de código: el dataset CodeDebug-Instruct-v2-Reasoning le permite analizar errores y proponer correcciones con razonamiento paso a paso, útil en entornos de desarrollo en Python.

## Benchmarks y rendimiento

Comparativa bilingüe de ciberseguridad (20 preguntas: 10 en turco y 10 en inglés; BF16 puro, temp=0,3, top_p=0,9, repetition_penalty=1,02, max_new_tokens=320):

| Puesto | Modelo | Total (20) | TR (10) | EN (10) | EOS limpio (20) |
|---|---|---:|---:|---:|---:|
| 1 | fdtn-ai/Foundation-Sec-8B-Instruct (Cisco) | 19/20 (95 %) | 9/10 | 10/10 | 6/20 |
| 2 | tekneenes/CyberSec-Bilge-9B-v1 | 17/20 (85 %) | 8/10 | 9/10 | 16/20 |
| 3 | BILGEM-AI/Bilge-9B-base (base sin ajustar) | 15/20 (75 %) | 9/10 | 6/10 | 3/20 |
| 4 | segolilylabs/Lily-Cybersecurity-7B-v0.2 | 14/20 (70 %) | 6/10 | 8/10 | 12/20 |
| 5 | tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 (general) | 13/20 (65 %) | 8/10 | 5/10 | 17/20 |

Benchmark general de 5 áreas (54 preguntas, repetition_penalty=1,0, greedy):

| Modelo | General (54) | EOS limpio | TR (12) | Código (12) | Matemáticas (12) | Inglés (10) | Retención (8) |
|---|---:|---:|---:|---:|---:|---:|---:|
| AlperKTS/KTS-Bilge-9B-Sohbet | 52/54 (96,3 %) | 54/54 | 11/12 | 12/12 | 12/12 | 9/10 | 8/8 |
| aydndglr/aydn-Bilge-9B-Instruct-TR | 52/54 (96,3 %) | 48/54 | 11/12 | 11/12 | 12/12 | 10/10 | 8/8 |
| tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 51/54 (94,4 %) | 53/54 | 12/12 | 11/12 | 11/12 | 9/10 | 8/8 |
| tekneenes/CyberSec-Bilge-9B-v1 | 50/54 (92,6 %) | 52/54 | 12/12 | 9/12 | 12/12 | 9/10 | 8/8 |
| OrkhonAI/Tigin-9B-Instruct | 49/54 (90,7 %) | 54/54 | 11/12 | 11/12 | 11/12 | 8/10 | 8/8 |
| merterbak/Mert-Bilge-9B-Instruct-TR | 49/54 (90,7 %) | 54/54 | 11/12 | 12/12 | 10/12 | 8/10 | 8/8 |
| Qwen/Qwen2.5-7B-Instruct | 46/54 (85,2 %) | 44/54 | 6/12 | 12/12 | 12/12 | 10/10 | 6/8 |
| Qwen/Qwen3-8B | 46/54 (85,2 %) | 41/54 | 7/12 | 10/12 | 11/12 | 10/10 | 8/8 |
| fdtn-ai/Foundation-Sec-8B-Instruct (Cisco) | 45/54 (83,3 %) | 48/54 | 9/12 | 10/12 | 10/12 | 10/10 | 6/8 |
| BILGEM-AI/Bilge-9B-base (base sin ajustar) | 44/54 (81,5 %) | 17/54 | 9/12 | 8/12 | 12/12 | 9/10 | 6/8 |
| segolilylabs/Lily-Cybersecurity-7B-v0.2 | 36/54 (66,7 %) | 43/54 | 8/12 | 9/12 | 7/12 | 6/10 | 6/8 |

Perplejidad en 12 textos fuera de entrenamiento: Bilge-9B-base 15,811; RaceOfTech-Bilge-9B-Instruct-v1 14,661; CyberSec-Bilge-9B-v1 13,388 (mejora de 2,423 respecto al base). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB para los pesos, más overhead de activaciones y caché KV; con una GPU de 24 GB (RTX 3090/4090) es viable con contexto moderado. En cuantización de 8 bits rondaría los 9-10 GB y en 4 bits unos 5-6 GB, aunque el autor no publica checkpoints cuantizados.
- GPU recomendadas: A100 80 GB (usada en el entrenamiento, con pico de 33,81 GB), H100, L40S o A10G para despliegue en servidor; RTX 4090/3090 para uso local en BF16 o cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits (requiere generar los GGUF/AWQ a partir de los safetensors, ya que no se publican).
- Opciones de despliegue: transformers (código de ejemplo con AutoModelForCausalLM y dtype=torch.bfloat16), text-generation-inference (el tag endpoints_compatible está presente), vLLM previsiblemente compatible al ser arquitectura Qwen3, y llama.cpp/Ollama tras conversión a GGUF (no se proporcionan archivos GGUF).
- Latencia y throughput estimados: no disponibles. El autor solo documenta el coste de entrenamiento (290,2 minutos en A100 para 23,32M tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ciberseguridad (20) | General (54) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| tekneenes/CyberSec-Bilge-9B-v1 | 9,03B | no disponible | 17/20 (85 %) | 50/54 (92,6 %) | bilge-community-1.0 | Hugging Face, safetensors BF16 |
| fdtn-ai/Foundation-Sec-8B-Instruct (Cisco) | 8B | no disponible | 19/20 (95 %) | 45/54 (83,3 %) | no disponible en la información | Hugging Face |
| segolilylabs/Lily-Cybersecurity-7B-v0.2 | 7B | no disponible | 14/20 (70 %) | 36/54 (66,7 %) | no disponible en la información | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | 15/20 (75 %) | 44/54 (81,5 %) | bilge-community-1.0 | Hugging Face |

El modelo se sitúa segundo en la comparativa específica de ciberseguridad, por detrás de Foundation-Sec-8B de Cisco, pero con mejor retención de capacidades generales (92,6 % frente a 83,3 %) y una tasa de EOS limpio notablemente superior (16/20 frente a 6/20), lo que indica menos problemas de generación truncada o repetitiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datasets turcos e ingleses mayoritariamente técnicos, puede infrarrepresentar otros idiomas y contextos culturales.
- Riesgo de alucinación: presente como en cualquier LLM; en ciberseguridad, una CVE o un comando mal citado puede tener consecuencias graves, por lo que las respuestas deben verificarse contra fuentes oficiales.
- Limitaciones de idioma: solo turco e inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Contexto: la longitud de ventana no está documentada; el entrenamiento usó max_length=2.048, por lo que contextos muy largos pueden degradar la calidad.
- Restricciones de licencia: la licencia bilge-community-1.0 es una licencia comunitaria propia (enlace a bilge.gov.tr/license) y no es una licencia OSI estándar; es imprescindible revisar sus términos antes de cualquier uso comercial. El modelo base pertenece a TÜBİTAK BİLGEM y este fine-tune no está respaldado oficialmente por dicho organismo.
- Caveat de decodificación: el autor advierte que repetition_penalty=1.1 o superior puede suprimir el token de fin de turno (id=1), provocando generaciones que no terminan; se recomienda 1.0 para código y preguntas cortas, y 1.02 para informes largos.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación externa independiente; los benchmarks son autoinformados por el autor con protocolos propios.
- Producción: no se publican checkpoints cuantizados ni datos de latencia/throughput, lo que dificulta la planificación de despliegues a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Adaptador LoRA: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-LoRA
- Modelo hermano de propósito general: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo comparable (Cisco): https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct
- Modelo comparable (Lily): https://huggingface.co/segolilylabs/Lily-Cybersecurity-7B-v0.2
