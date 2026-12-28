# speallmodels/Speall-Qwen2.5-1.5B-Metal-v0.1

## Resumen
Speall-Qwen2.5-1.5B-Metal-v0.1 es una modificación experimental del modelo Qwen2.5-1.5B-Instruct de Alibaba (Qwen), publicada por el usuario speallmodels en Hugging Face. Se trata de una versión cuantizada a 4 bits (afín min/max, grupo 64, escala y offset en FP16) acompañada de una implementación local en CPU/Numpy Accelerate pensada para evaluar inferencia en Apple Silicon (Mac). El checkpoint conserva el tokenizador y la plantilla de chat originales de Qwen2.5 y se distribuye bajo licencia Apache 2.0 como derivado del modelo base.

El problema que aborda es la inferencia local de un LLM de 1.5B parámetros en CPUs Apple sin GPU dedicada y sin descargas remotas durante la ejecución. Su relevancia actual es limitada: el autor la presenta explícitamente como un borrador de ingeniería ("draft for local engineering evaluation only"), parcialmente validado, con la ruta Metal sin validar y las mediciones de rendimiento limitadas a ejecuciones greedy puntuales.

Conviene tratarlo como una pieza técnica de experimentación en cuantización y despliegue local, no como un modelo listo para producción.

## Especificaciones tecnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-1.5B-Instruct (tipo qwen2), pesos cuantizados a 4 bits |
| Parámetros totales | no disponible (el recuento de parámetros del repo está sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine min/max, group 64, FP16 scale/offset, redondeo nearest-even; sin corpus de calibración |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 (código bajo licencia pendiente según el autor) |
| Formato de pesos | safetensors (+ scripts de inferencia Python) |

## Arquitectura y entrenamiento
Deriva directamente de Qwen2.5-1.5B-Instruct (upstream commit `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`), un transformer decoder-only. No hay entrenamiento adicional: se trata de una transformación de pesos a cuantización 4-bit (afín min/max con grupo 64, escalas y offsets en FP16). No se empleó corpus de calibración, por lo que las escalas se derivan directamente de los pesos originales.

El paquete incluye una implementación de inferencia para CPU que expande una proyección cada vez usando NumPy Accelerate con aritmética float32, más una ruta Metal que el autor advierte que sigue sin validar. La decodificación es greedy en los scripts incluidos. No se reporta RLHF, DPO ni ajuste fino posterior: la alineación conversacional proviene íntegramente del modelo Instruct base.

## Capacidades
- Generación de texto y modo conversacional (heredados de Qwen2.5-1.5B-Instruct).
- Instrucciones en inglés (único idioma declarado).
- Ejecución local en CPU sin descargas remotas una vez descomprimido el directorio (scripts `offline.sh`).
- Verificación determinista de IDs greedy y pérdida contra `metrics.json`.
- Limitación práctica observada: 1/3 en tres comprobaciones cortas de instrucciones (máx. 10 tokens); formato y aritmética pueden fallar; las respuestas pueden truncarse.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la model card.

## Casos de uso
- Evaluación de cuantización 4-bit sin calibración: útil para comparar la pérdida de calidad frente al Qwen2.5-1.5B-Instruct original. El autor reporta perplejidad 11.468 frente a 9.804 upstream en 256 objetivos de desarrollo.
- Pruebas de despliegue en Mac Apple Silicon: permite medir latencia y consumo de memoria en CPU sin GPU. Se reporta 0.443 s al primer token y 3.74 tokens/s con lote 1.
- Prototipado offline en entornos air-gapped: los scripts no requieren descargas durante la ejecución, lo que facilita su uso en redes aisladas.
- Investigación sobre formatos de cuantización afín: el reparto de bytes (4-bit indices, scales y biases FP16) es reproducible mediante los scripts del repo.
- Experimento docente sobre cuantización de pesos: el paquete incluye métricas y verificación determinista útiles para aulas o laboratorios.
- Línea base de comparación con otras rutas de inferencia (llama.cpp, Metal, etc.): el modelo sirve como referencia mínima para construir pipelines locales más completos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (ARC, HellaSwag y evaluación final de instrucciones no se han ejecutado según el autor).

Mediciones internas del autor (desarrollo, no comparables con benchmarks públicos):

| Métrica | Valor |
|---|---|
| Perplejidad (256 objetivos) | 11.468 (upstream: 9.804) |
| Elecciones one-token | 8/8 (upstream: 8/8) |
| Comprobaciones de instrucciones cortas | 1/3 aprobadas |
| TTFT (CPU, greedy, 16 tokens) | 0.443 s |
| Velocidad (CPU, greedy) | 3.74 tokens/s |
| Memoria pico del proceso | 1.20 GB |
| Tamaño del repo | 0.9 GB (880.165.546 bytes) |

## Requisitos de hardware
- Repo descomprimido: ~880 MB (`880165546` bytes en disco).
- Inferencia CPU: pico de memoria del proceso ≈ 1.20 GB según medición del autor, ejecutable en Mac Apple Silicon con Python 3.12, uv, NumPy 2.5.5, Transformers 5.27.1 y safetensors 0.8.0.
- GPU: la ruta Metal está incluida pero no validada; no hay requisitos ni cifras para GPUs NVIDIA/AMD.
- Cabe en cualquier ordenador con ≥2 GB de RAM libre (según el pico medido); no se requiere GPU.
- Despliegue: scripts propios (`scripts/offline.sh`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento observado: 0.443 s al primer token y 3.74 tokens/s en greedy batch 1 con 3 hilos de Accelerate; no hay afirmaciones de velocidad sostenida ni en GPU.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Speall-Qwen2.5-1.5B-Metal-v0.1 | no disponible | no disponible | apache-2.0 | Hugging Face (repo público) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B (nominal) | no disponible | apache-2.0 | Hugging Face (modelo base) |
| Qwen2.5-0.5B-Instruct | 0.5B (nominal) | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias
- Borrador de ingeniería: el propio autor indica que es solo para evaluación local; no apto para producción sin validación adicional.
- Pérdida de calidad notable frente al modelo base en perplejidad (11.468 vs 9.804).
- Formato y aritmética pueden fallar y las respuestas pueden truncarse; solo se documentan 3 pruebas de instrucción muy cortas (1/3 correctas).
- Ruta Metal sin validar; no hay benchmarks públicos (ARC, HellaSwag ni evaluación final de instrucciones).
- Riesgo de alucinación y sesgos heredados del Qwen2.5-1.5B-Instruct base; no se ha realizado auditoría específica.
- Idioma declarado: solo inglés.
- Licencia de pesos Apache 2.0, pero el código incluido tiene "licencia pendiente" según el autor: cuidado con reutilización comercial del código.
- Recuento de parámetros sin verificar en el repo; no usar cifras no confirmadas para estimar VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/speallmodels/Speall-Qwen2.5-1.5B-Metal-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Commit upstream citado: `989aa7980e4cf806f80c7fef2b1adb7bc71aa306` (Qwen2.5-1.5B-Instruct)
