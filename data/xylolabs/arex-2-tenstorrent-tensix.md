# Xylolabs/AREX-2-Tenstorrent-Tensix

## Resumen

AREX-2-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal BAAI/AREX-2, un fine-tune orientado a agentes desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) sobre la base de Qwen/Qwen3.8-27B. Esta variante, publicada por Xylolabs, adapta los pesos al formato de coma flotante por bloques (BFP) que emplean las NPU Tenstorrent Tensix, con el objetivo de ejecutar el modelo en hardware de aceleración no convencional (Blackhole, TT-QuietBox 2) sin depender de GPU convencionales.

El repositorio ofrece dos carpetas de cuantización: `bfp4/` (atención, DeltaNet y MLP en bfloat4_b, cabeza LM en bfloat8_b, resto en bf16) y `bfp8/` (atención, DeltaNet y MLP en bfloat8_b, resto en bf16). La carpeta BFP4 ocupa 17,596 GB empaquetada y la BFP8 30,963 GB, frente a los 106 GB del repo completo. La divergencia respecto a BF16 se mide mediante KL sobre 16.240 posiciones de texto en inglés y coreano.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización específico para TT-Metal/TT-NN con verificación numérica en dispositivo (PCC ≥ 0,99999 en capas 0, 32 y 63) y una tabla de rendimiento real sobre un chip Blackhole. Es un caso práctico de portabilidad de un modelo de 27B a NPU con pérdida de calidad acotada y cuantificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención y módulos DeltaNet (derivada de Qwen3.8-27B), multimodal image-text-to-text |
| Parámetros totales | no disponible (modelo base de 27B según nomenclatura Qwen3.8-27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para el resto de tensores |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantización (`quant4.json`, `model.safetensors.index.json`), empaquetado para TT-NN |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a agentes auto-mejorables mediante tareas reflexivas de horizonte largo (según el título de la publicación asociada, arXiv:2609.38288). La arquitectura combina capas de atención con módulos DeltaNet, un mecanismo de estado recurrente lineal que reduce el coste de atención en contextos largos. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento de tipo GPTQ adaptada a los formatos de bloque BFP de Tensix, implementada en el repositorio `tensix-bfp-gptq`.

La cuantización se aplica selectivamente: atención, DeltaNet y MLP se convierten a bfloat4_b o bfloat8_b, la cabeza LM se mantiene en bfloat8_b en la variante BFP4, y el resto de tensores permanece en bf16. La calidad se controla con divergencia KL frente a BF16 sobre 16.240 posiciones (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat). El resultado es 0,03640 de KL medio para BFP4 y 0,00082 para BFP8. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar las matrices en el formato de dispositivo y verificar la ida y vuelta por DRAM.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno mediante plantilla de chat.
- Procesamiento image-text-to-text en el modelo base, aunque la torre de visión no se ejecuta todavía en dispositivo Tensix (solo se validan prompts de texto).
- Capacidades de agente y razonamiento multi-paso heredadas del fine-tune AREX-2 sobre Qwen3.8-27B.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no documentadas; la evaluación KL incluye inglés y coreano.
- Modo thinking: la model card no menciona etiquetas think para esta variante.
- Ejecución en NPU Tenstorrent Tensix mediante TT-NN y TT-Forge, con decodificación trazada (traced decode) y sin MTP.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está empaquetado para ejecutarse en chips Blackhole y TT-QuietBox 2 mediante TT-NN, lo que permite servir un modelo de 27B en hardware no GPU con 67 W de consumo en decodificación.
- Evaluación de cuantización BFP en producción: los scripts de empaquetado y verificación permiten validar que las matrices empaquetadas coinciden bit a bit con los pesos originales antes de desplegar, un paso crítico en pipelines de cuantización.
- Sustitución de GPU en centros con limitaciones de suministro: al caber en una NPU Tensix con 30,963 GB (BFP8) o 17,596 GB (BFP4), ofrece una alternativa para inferencia de texto en entornos donde las GPU escasean.
- Prototipado de agentes auto-mejorables: el fine-tune AREX-2 está diseñado para tareas reflexivas de horizonte largo, adecuado para experimentos de razonamiento multi-paso con contexto extenso.
- Investigación en formatos de coma flotante por bloques: la tabla de KL por carpeta permite estudiar el compromiso entre precisión (BFP4 frente a BFP8) y tamaño de pesos en un modelo real de 27B.
- Inferencia de bajo consumo en el borde: con 67 W en decodificación y 8,7 tok/s en tg128, encaja en escenarios de generación de texto con requisitos de eficiencia energética, aunque el throughput es bajo para cargas interactivas.
- Validación de portabilidad de modelos: sirve como referencia para portar otros modelos Qwen a Tensix, reutilizando el flujo de `pack_tensix.py` y la configuración de precisión `baseline`.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), carpeta BFP8, batch 1, decodificación sin MTP, relojes de fábrica, media de 3 ejecuciones:

| Métrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 1.165 |
| Primer token con prompt de 512 tokens (ms) | 439,5 |
| Decodificación tg128 (tok/s) | 8,7 |
| Decodificación a profundidad 4096 (tok/s) | 8,6 |
| Potencia en decodificación (W) | 67,0 |

Calidad de cuantización (KL medio frente a BF16 sobre 16.240 posiciones):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL medio |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b / bfloat8_b | 17,596 | 0,03640 |
| Xylolabs BFP8 | bfloat8_b | 30,963 | 0,00082 |

Verificación en dispositivo: 32 tokens greedy coinciden con transformers sobre los mismos pesos; las capas 0, 32 y 63 alcanzan PCC ≥ 0,99999.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/NPU: la carpeta BFP4 requiere 17,596 GB empaquetados; la BFP8, 30,963 GB. El repo completo ocupa 106 GB.
- Hardware validado: un chip Blackhole de una placa p300c (TT-QuietBox 2), con TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- GPU convencional: no se documenta ejecución en GPU; la carga con transformers usa `device_map="auto"` en bf16, lo que para un modelo de 27B exigiría del orden de 54 GB de VRAM, no disponible en GPU de consumo.
- Despliegue: TT-NN y TT-Forge para Tensix; transformers para generación de texto de referencia; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Throughput: 1.165 tok/s en prefill pp512 y 8,7 tok/s en decodificación tg128; 439,5 ms hasta el primer token con prompt de 512 tokens.
- Consumo: 67,0 W en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix (BFP8) | 27B (base) | no disponible | safetensors BFP8 para Tensix | Apache 2.0 | Hugging Face, 202 descargas |
| BAAI/AREX-2 (base) | 27B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base original) | 27B | no disponible | safetensors bf16 | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo Tensix: solo se validan prompts de texto, pese a que el pipeline declarado es image-text-to-text.
- La decodificación medida es de 8,7 tok/s en tg128, un throughput bajo para aplicaciones interactivas en tiempo real.
- La cuantización BFP4 introduce una divergencia KL de 0,03640 frente a BF16, notablemente superior a la de BFP8 (0,00082); conviene evaluar la calidad por tarea antes de usar BFP4 en producción.
- La evaluación de KL solo cubre inglés y coreano; no hay datos de calidad para otros idiomas, incluido el castellano.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base ni de la variante cuantizada.
- El hardware objetivo es específico de Tenstorrent; el modelo no es directamente desplegable en GPU convencionales sin reconversión de los pesos.
- La licencia Apache 2.0 se hereda del modelo base; los cambios se documentan en `NOTICE`. No se especifican restricciones adicionales para uso comercial.
- El modelo base es un fine-tune de agentes; su comportamiento en tareas fuera del dominio de agentes puede degradarse respecto al Qwen original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de evaluación: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper: arXiv:2609.38288
- Licencia: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/LICENSE
