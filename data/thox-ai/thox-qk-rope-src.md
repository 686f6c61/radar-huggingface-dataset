# Thox-ai/thox-qk-rope-src

## Resumen

Thox-qk-rope-src es un repositorio de código fuente de kernel (no un modelo de lenguaje) publicado por Thox-ai en Hugging Face. Implementa dos operaciones de la pila de inferencia de transformers modernos: la normalización RMSNorm de query-key (QK-norm) con promoción al estilo de Qwen3RMSNorm, y la rotación de embeddings posicionales NeoX (RoPE). El problema que resuelve es proporcionar un contrato numérico pequeño y verificable, en float32, para dos llamadas concretas: Qwen3 (QK-norm por cabeza antes de RoPE) y Qwen2.5 (RoPE sin QK-norm).

El repositorio de Hugging Face es una tarjeta de publicación: el código fuente real, los tests y la nota técnica residen en el repositorio git `ttracx/thox-qk-rope` en el commit `de3baa1`. No se ha subido binario al Kernel Hub, de modo que `get_kernel("Thox-ai/thox-qk-rope")` no resolverá hasta que exista una carga con `kernel-builder`. La relevancia actual es acotada: sirve como referencia de contrato numérico para autores de kernels en el ecosistema THOX, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (kernel de operaciones: Qwen3RMSNorm + RoPE NeoX) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (v1 nativo en float32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (código fuente; no hay pesos) |

## Arquitectura y entrenamiento

El kernel implementa el contrato `y = weight * dtype(x)(x * rsqrt(mean(x^2) + eps))` (promoción Qwen3RMSNorm) seguido de `out = rotate_half(y)` con tablas `cos` y `sin` aportadas por el llamador. El llamador posee la tabla de frecuencias (`theta`, ABF, YaRN, rotary parcial); el kernel no genera posiciones. Los layouts admitidos son `[..., D]` con tabla cos/sin broadcastable, o la vista pretranspuesta de Qwen3 `[batch, seq, heads, dim]` con cos/sin `[batch, seq, rotary]`, donde `rotary` es par y puede ser menor que `dim` (la cola se copia tras la normalización).

Los backends declarados en `build.toml` son CUDA y CPU en float32. Metal figura solo como nota de shader, no como backend implementado. No existe entrenamiento asociado: no hay datos, ni RLHF/DPO, ni decodificación especulativa. La nota técnica (`paper/main.tex`) no reporta aceleración y carece de arXiv id.

## Capacidades

- Normalización QK-Norm por cabeza al estilo Qwen3RMSNorm en float32.
- Rotación de embeddings posicionales NeoX (RoPE) con tabla cos/sin externa.
- Soporte de rotary parcial (rotary < dim, con copia de la cola).
- Compatibilidad declarada con dos patrones: Qwen3 (QK-norm antes de RoPE) y Qwen2.5 (RoPE sin QK-norm).
- Tests de contrato numérico: `tests.test_reference` (NumPy) y `tests.test_spec` (especificación C en fp32).
- No incluye generación de texto, tool calling, agentes, visión ni capacidades multilingües: no es un modelo.

## Casos de uso

- Verificación de contratos numéricos en desarrollo de kernels: sirve como referencia fp32 contra la que comparar implementaciones propias de QK-norm y RoPE antes de portar a fp16/bf16.
- Integración en pipelines de inferencia locales (enfoque local-first): el kernel puede compilarse como operación CUDA o CPU en float32 para servir las dos llamadas concretas de Qwen3 y Qwen2.5.
- Base para investigación de kernels: la nota técnica en `paper/main.tex` proporciona la derivación de la promoción Qwen3RMSNorm y puede reutilizarse como plantilla de especificación.
- Comparación de implementaciones: el código en `ttracx/thox-qk-rope` aísla QK-norm y RoPE en un contrato mínimo, útil para auditar discrepancias con `thox-edge-ops` (que cubre también Gemma 3 con `weight_offset=1.0`).
- Evaluación de backends CUDA/CPU: aunque no hay tiempos de dispositivo, la estructura `build.toml` facilita extender a nuevos backends manteniendo el contrato.
- Material didáctico técnico: los dos tests (referencia NumPy y especificación C) permiten explicar cómo se define una promoción de precisión mixta en RMSNorm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los tests son de referencia y que no se ha medido el tiempo en dispositivo ("No device timing").

## Requisitos de hardware

- VRAM estimada: no aplica (no es un modelo desplegable; no hay pesos).
- GPU recomendadas: no disponible; backends declarados CUDA y CPU en float32.
- ¿Cabe en GPU de consumo?: no aplica; el kernel puede compilarse para CUDA y CPU sin requisitos de memoria de modelo.
- Opciones de despliegue: compilación local desde `ttracx/thox-qk-rope` (commit `de3baa1`); integración como kernel CUDA/CPU. El Kernel Hub no resuelve todavía (`get_kernel("Thox-ai/thox-qk-rope")` falla hasta subida con `kernel-builder`).
- Latencia y throughput: no disponibles; no se han medido tiempos de ejecución en dispositivo.

## Comparativa con modelos similares

| Kernel | Autor | Contrato | Precisión | Publicado en Kernel Hub | Backends |
|---|---|---|---|---|---|
| thox-qk-rope-src | Thox-ai | Qwen3RMSNorm + RoPE propio | float32 | No (solo tarjeta) | CUDA, CPU; Metal como nota |
| thox-edge-ops v2 | Thox-ai | `rotary_embedding` y `fused_qk_norm_rope` (Qwen3 offset 0, Gemma 3 offset 1) | float32, float16, bfloat16 | Sí | no disponible |

El repositorio no modifica `thox-edge-ops`; se declara como un contrato separado, más pequeño, que cubre Qwen3 y Qwen2.5 sin QK-norm fusionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece generación de texto, visión, tool calling ni capacidades multilingües.
- Solo existe tarjeta de publicación en Hugging Face; el código está en `ttracx/thox-qk-rope` en el commit `de3baa1`.
- `get_kernel("Thox-ai/thox-qk-rope")` no resolverá hasta que haya una subida con `kernel-builder`.
- Backends implementados solo en float32; Metal no está implementado (solo nota de shader).
- Gemma 3 con `(1 + weight)` quedó fuera de alcance (cubierto por `thox-edge-ops` con `weight_offset=1.0`).
- No hay tiempos de dispositivo ni benchmark publicado; la nota técnica no reporta aceleración ni tiene arXiv id.
- Aunque la licencia es Apache-2.0, cualquier uso en producción debe asumir que el contrato v1 es solo float32 y no está optimizado para throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-qk-rope-src
- Repositorio git: https://github.com/ttracx/thox-qk-rope (commit `de3baa1`)
- Kernel compañero: https://huggingface.co/kernels/Thox-ai/thox-edge-ops
- Programa de desarrolladores THOX: https://www.thox.ai/developers
