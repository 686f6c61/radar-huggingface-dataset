# UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-VCORE-L1

## Resumen

Qwen2.5-0.5B-Instruct-VCORE-L1 es una versión cuantizada del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicada por el usuario UniversalMetricMismatch bajo el identificador de librería propia `vcore-l1-certified`. Se presenta como el resultado de aplicar el motor de cuantización post-entrenamiento V-CORE (ℓ1)-Certified v6.0, que el autor describe como formalmente verificado en Lean 4 (27 módulos, 0 `sorry`) y basado en medianas ℓ1, compensación de curvatura entre capas y códigos esféricos hiperbólicos E8.

El modelo base es un transformer denso de la familia Qwen2.5 con 326.548.168 parámetros reales según los pesos en safetensors (frente a los 494 millones nominales del Qwen2.5-0.5B original, diferencia atribuible a la compresión aplicada y a la posible omisión de cabezales o capas). El repositorio ocupa 0,5 GB y la model card declara una ratio de compresión de 2,08x (de 942,3 MB a 453,6 MB) y 168 capas cuantizadas en INT4, sin capas en 1.58-bit ni en E8 pese a las etiquetas del repositorio.

Su relevancia es limitada pero curiosa: se trata de un experimento de cuantización con certificación formal, orientado a entornos con restricciones extremas de memoria y a la verificación de que la compresión INT4 mantiene una perplejidad controlada (66,11 declarada). No es un modelo de propósito general competitivo, sino una demostración técnica de un pipeline de cuantización con trazas de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), pesos cuantizados con V-CORE L1 (INT4 por bloques) |
| Parametros totales | 326.548.168 (safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-0.5B-Instruct: 32.768 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | INT4 (168 capas); etiquetas del repo mencionan 1.58-bit y E8, pero la model card declara 0 capas en esos formatos |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; runtime propio `vcore-l1-certified`; soporte C++17/AVX2 integer-only Q14 |
| Tamano del repo | 0,5 GB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Fecha de publicacion | 2026-12-03 (creacion), 2026-12-04 (actualizacion) |
| Descargas / likes | 81 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención de múltiples cabezales, RoPE, RMSNorm y SwiGLU, entrenado originalmente por Alibaba con un corpus multilingüe y ajustado por instrucciones con SFT y DPO. Sobre ese checkpoint, el autor aplica un proceso de cuantización post-entrenamiento denominado V-CORE (ℓ1)-Certified v6.0, que combina medianas ℓ1 para la selección de puntos de cuantización, compensación de curvatura entre capas (Cross-Layer curvature compensation) y, según la documentación, códigos esféricos hiperbólicos E8 (aunque el desglose por capas indica que finalmente no se aplicaron a ninguna capa).

La model card reporta una verificación formal en Lean 4 con 27 módulos y 0 `sorry`, una cota certificada de deriva de bloque (`MarkovL1FullTransformerCert.transformer_block_e2e_certified_bound`) de ≤ 0,0965 y una comprobación de matrices de Freivalds superada con hash SHA-256. No se documenta ningún entrenamiento adicional ni ajuste fino: el proceso es exclusivamente de compresión. El resultado son 168 capas en INT4 con una ratio de compresión de 2,08x. La innovación destacable, si se sostiene, es el uso de certificación formal para acotar el error introducido por la cuantización, algo poco habitual en el ecosistema open source.

## Capacidades

- Generación de texto en inglés, heredada del Qwen2.5-0.5B-Instruct base.
- Razonamiento básico y respuesta a instrucciones conversacionales de un solo turno o de pocos turnos.
- Generación de código y resolución de problemas matemáticos sencillos, limitada por el tamaño del modelo base (0,5B).
- Soporte de tool calling y function calling heredado del formato ChatML de Qwen2.5, aunque no verificado en esta versión cuantizada.
- Capacidades multilingües muy reducidas: la model card declara únicamente inglés.
- Sin visión, audio ni modo de pensamiento extendido.
- Ejecución en CPU con runtime nativo C++17/AVX2 en modo integer-only Q14, además del runtime Python/PyTorch.

## Casos de uso

- Despliegue en dispositivos de borde con memoria muy limitada: el checkpoint ocupa 0,5 GB y puede ejecutarse en CPU con AVX2 en modo integer-only, lo que lo hace viable en Raspberry Pi 4/5, routers o sistemas embebidos donde no cabe un modelo de 0,5B en FP16.
- Experimentación con pipelines de cuantización certificada: sirve como banco de pruebas para comparar la perplejidad y la calidad de generación de V-CORE frente a otras técnicas (GPTQ, AWQ, bitsandbytes) sobre el mismo checkpoint base.
- Generación de texto auxiliar de baja latencia en entornos sin GPU: clasificación de correos, resúmenes cortos o etiquetado de textos donde no se requiere alta precisión y sí un consumo mínimo.
- Enseñanza y demostración de verificación formal aplicada a ML: el certificado Lean 4 y la cota de deriva permiten ilustrar cómo se acota el error de una compresión en un curso o taller.
- Prototipado de asistentes conversacionales en inglés con presupuesto de hardware cero: útil para validar flujos de diálogo antes de migrar a un modelo mayor.
- Pruebas de integración del runtime `vcore-l1-certified`: validar la API `VCoreModelForCausalLM`, `VCoreDynamicCache` con `group_size=32` y `mode="spherical"` en pipelines propios.
- Benchmarking de referencia en CPU: comparar throughput (5,43 tok/s de prefill, 0,37 tok/s de decode declarados) con llama.cpp u otros runtimes sobre el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Ratio de compresion | 2,08x | 942,3 MB → 453,6 MB |
| Perplejidad de evaluacion | 66,11 | "Generacion coherente verificada" según el autor |
| Prefill (CPU) | 5,43 tok/s | 27 tokens de prompt |
| Decode (CPU) | 0,37 tok/s | 64 tokens generados |
| Capas en INT4 | 168 / 168 | 0 en 1.58-bit, 0 en E8 |
| Deriva de bloque certificada | ≤ 0,0965 | Cota Lean 4 |
| Freivalds matrix check | PASSED | SHA-256 e699629dc2e12c62... |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La perplejidad de 66,11 es notablemente alta para un modelo de 0,5B (el Qwen2.5-0.5B-Instruct en FP16 suele situarse en el entorno de 15-20 en wikitext), lo que sugiere una degradación significativa de la calidad tras la cuantización, aunque no se dispone de la configuración exacta del cálculo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en INT4; el checkpoint pesa 0,5 GB y el runtime permite ejecución integer-only sin GPU.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM (GTX 1650, RTX 3050, T4); también A100/H100 para despliegues por lotes, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: ejecución viable con AVX2; el autor reporta 5,43 tok/s de prefill y 0,37 tok/s de decode, valores muy bajos que limitan su uso interactivo.
- Opciones de despliegue: runtime propio `vcore-l1-certified` (Python/PyTorch y binario C++17/AVX2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no ser un formato GGUF estándar es improbable que funcionen sin conversión.
- Latencia y throughput: decode de 0,37 tok/s en CPU implica unos 2,7 segundos por token, inadecuado para chat en tiempo real; el throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-VCORE-L1 | 326,5 M (reales) | no disponible | INT4 (V-CORE) | Apache 2.0 | Runtime propio, verificación Lean 4, 81 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 | FP16/BF16 (original) | Apache 2.0 | Modelo base, ampliamente soportado en vLLM, llama.cpp, Ollama |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (comunidad) | 494 M | 32.768 | Q4_K_M, Q8_0, etc. | Apache 2.0 | Formato GGUF estándar, ejecutable en llama.cpp/Ollama con mayor madurez |
| SmolLM2-360M-Instruct | 360 M | 8.192 | FP16, GGUF | Apache 2.0 | Alternativa de tamaño similar con ecosistema estándar |

La ventaja de este modelo es su tamaño reducido (0,5 GB) y la certificación formal; la desventaja es la falta de integración con el ecosistema estándar (sin GGUF, sin vLLM) y una perplejidad declarada alta. Para uso práctico, un Qwen2.5-0.5B-Instruct en GGUF Q4 suele ofrecer mejor calidad y compatibilidad.

## Limitaciones y advertencias

- Perplejidad de 66,11 declarada por el autor: indica una degradación notable de la calidad respecto al modelo base en FP16, con riesgo elevado de generaciones incoherentes o repetitivas.
- Throughput en CPU muy bajo (0,37 tok/s de decode): no apto para aplicaciones interactivas sin GPU.
- Idiomas: solo inglés declarado; el multilingüismo del Qwen2.5 base puede haberse degradado tras la cuantización.
- Contexto: no se documenta la longitud efectiva tras la compresión; asumir la del base (32.768) sin garantías.
- Ecosistema: requiere el runtime propietario `vcore-l1-certified`; no hay conversión a GGUF ni soporte en vLLM, llama.cpp u Ollama, lo que complica su integración en producción.
- Trazabilidad: el autor es un usuario individual (UniversalMetricMismatch), con 0 likes y 81 descargas; las afirmaciones de verificación Lean 4 no han sido auditadas de forma independiente en la información disponible.
- Inconsistencias en las etiquetas: el repositorio menciona 1.58-bit y E8, pero la model card declara 0 capas en esos formatos; conviene tratar las etiquetas con cautela.
- Licencia Apache 2.0 heredada del base, lo que permite uso comercial, pero sin garantías del autor sobre el comportamiento del modelo cuantizado.
- Riesgo de alucinación inherente a un modelo de 0,5B, agravado por la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-VCORE-L1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del runtime (referenciado en la model card, no verificado): paquete `vcore-l1-certified` en PyPI
- Paper o blog de V-CORE: no disponible en la información proporcionada
- Demos: no disponibles
