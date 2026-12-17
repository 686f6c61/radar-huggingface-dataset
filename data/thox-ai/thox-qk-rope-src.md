# Thox-ai/thox-qk-rope-src

## Resumen

Thox-ai/thox-qk-rope-src es la tarjeta de publicacion del codigo fuente de un kernel de inferencia denominado thox-qk-rope, desarrollado por THOX.ai LLC (autores Craig Ross y Tommy Xaypanya). No es un modelo de lenguaje: es codigo fuente de un kernel que implementa Query-Key RMSNorm (promocion Qwen3RMSNorm) seguido de rotary embedding en estilo NeoX, pensado para decodificacion local en float32.

El kernel resuelve dos llamadas concretas: Qwen3 (QK-norm por cabeza antes de RoPE) y Qwen2.5 (RoPE sin QK-norm). El llamante es propietario de la tabla de frecuencias (theta, ABF, YaRN, rotary parcial); el kernel no genera posiciones por si mismo. Su relevancia es acotada: se trata de una especificacion numerica de referencia y codigo fuente, no de un binario listo para produccion.

El repositorio de Hugging Face actua unicamente como tarjeta de release; el codigo, los tests y la nota tecnica (`paper/main.pdf`) residen en el arbol git externo `ttracx/thox-qk-rope` en el commit `de3baa1`. No se ha subido ningun binario al Kernel Hub, por lo que `get_kernel("Thox-ai/thox-qk-rope")` no resuelve todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (kernel de operadores: QK RMSNorm + RoPE estilo NeoX) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el kernel opera en float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (Copyright 2026 THOX.ai LLC) |
| Formato de pesos | No aplica; se distribuye codigo fuente (git), no safetensors ni GGUF |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino un kernel de inferencia. Su contrato numerico es:

```text
y = weight * dtype(x)(x * rsqrt(mean(x^2) + eps))     # Qwen3RMSNorm promotion
out = rotate_half(y) with the caller-supplied cos, sin
```

Soporta dos disposiciones de tensor: `[..., D]` con una tabla cos/sin broadcastable, o la vista pre-transpuesta de Qwen3 `[batch, seq, heads, dim]` con cos/sin `[batch, seq, rotary]`. La dimension `rotary` debe ser par y puede ser menor que `dim`; la cola se copia despues de la normalizacion. Los backends declarados en `build.toml` son CUDA y CPU en float32; Metal aparece solo como nota de shader.

La normalizacion de Gemma (`1 + weight`) queda fuera del alcance de este kernel y se cubre en el kernel companero `Thox-ai/thox-edge-ops` con `weight_offset=1.0`. Este ultimo ya publica `rotary_embedding` y un `fused_qk_norm_rope` en float32, float16 y bfloat16, y este repositorio no lo modifica. No hay datos de entrenamiento, RLHF ni DPO porque no existe entrenamiento.

## Capacidades

- Implementacion de referencia de QK RMSNorm con promocion Qwen3RMSNorm en float32.
- Rotary embedding estilo NeoX con tabla cos/sin proporcionada por el llamante.
- Soporte de rotary parcial (`rotary` par menor que `dim`, con copia de la cola).
- Soporte de dos disposiciones de tensor: generica `[..., D]` y vista Qwen3 `[batch, seq, heads, dim]`.
- Backends CUDA y CPU en float32; Metal solo documentado como nota de shader.
- Tests de contrato numerico en NumPy y especificacion C en fp32 (`python3 -m unittest tests.test_reference tests.test_spec -v`).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo.

## Casos de uso

- Integracion en motores de inferencia para Qwen3: el kernel aplica QK-norm por cabeza antes de RoPE en float32, que es exactamente el orden de operaciones de Qwen3, por lo que sirve como referencia numerica al implementar o validar un backend de decodificacion local.
- Validacion de motores para Qwen2.5: cubre la ruta RoPE sin QK-norm, util para comparar la salida de un motor propio contra el contrato de referencia en tests de regresion.
- Implementacion de RoPE con rotary parcial: al aceptar `rotary` par menor que `dim` y copiar la cola tras la normalizacion, permite reproducir configuraciones de rotary parcial sin reescribir el kernel.
- Pruebas de conformidad numerica en CI: los tests de NumPy y la especificacion C en fp32 permiten fijar un contrato de tolerancia numerica frente al que validar kernels propios en CUDA o CPU.
- Base para kernels fusionados: el contrato separa la promocion RMSNorm de la rotacion con tabla cos/sin del llamante, lo que facilita construir variantes fusionadas (el kernel companero `thox-edge-ops` ya ofrece `fused_qk_norm_rope`).
- Evaluacion de portabilidad de backends: al declarar CUDA y CPU en `build.toml` con Metal solo como nota, sirve para decidir que backend implementar primero en un despliegue local-first.
- Referencia para implementar tablas de frecuencias personalizadas: el llamante controla theta, ABF, YaRN y rotary parcial, de modo que el kernel no impone una politica de posiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han medido tiempos en dispositivo ("device timing: not measured") y que la nota tecnica `paper/main.tex` no reporta aceleraciones ("It reports no speedup"). Tampoco hay identificador de arXiv.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo con pesos); el kernel opera en float32 sobre tensores de activacion.
- GPU recomendadas: no disponibles; los backends declarados son CUDA y CPU en float32.
- Compatibilidad con GPU de consumo: no disponible; no se han publicado mediciones en dispositivo.
- Opciones de despliegue: no hay binario en el Kernel Hub (`get_kernel("Thox-ai/thox-qk-rope")` no resuelve hasta que se suba con `kernel-builder`). El codigo fuente esta en el repositorio git `ttracx/thox-qk-rope` en el commit `de3baa1`.
- Latencia y throughput estimados: no disponibles; no se han medido tiempos en dispositivo.
- Requisitos de compilacion: `build.toml` declara CUDA y CPU en float32; Metal solo como nota de shader.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos o kernels comparables con datos de parametros, contexto, rendimiento o disponibilidad. El unico elemento relacionado citado es el kernel companero `Thox-ai/thox-edge-ops` (RMSNorm, residual RMSNorm, activaciones con puerta, RoPE y `fused_qk_norm_rope` en v2, en float32, float16 y bfloat16), que cubre un contrato distinto y mas amplio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no tiene capacidades de codigo, vision ni tool calling.
- Solo float32 en los kernels nativos de la v1; no hay rutas float16 ni bfloat16 en este repositorio.
- La normalizacion de Gemma (`1 + weight`) queda fuera del alcance; debe usarse `thox-edge-ops` con `weight_offset=1.0`.
- Metal solo esta documentado como nota de shader; no hay backend Metal declarado en `build.toml`.
- No hay binario en el Kernel Hub: `get_kernel("Thox-ai/thox-qk-rope")` no resuelve hasta que se publique una carga con `kernel-builder`.
- Los tests son de referencia (contrato NumPy y especificacion C en fp32); no hay mediciones en dispositivo ni datos de rendimiento.
- La nota tecnica no reporta aceleraciones y no tiene identificador de arXiv.
- El llamante asume la responsabilidad de la tabla de frecuencias (theta, ABF, YaRN, rotary parcial); el kernel no genera posiciones.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio de Hugging Face es solo una tarjeta de release; el codigo y los tests residen en un arbol git externo, lo que anade una dependencia de disponibilidad fuera del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-qk-rope-src
- Codigo fuente (git): https://github.com/ttracx/thox-qk-rope (commit `de3baa1`)
- Kernel companero: https://huggingface.co/kernels/Thox-ai/thox-edge-ops
- Programa de desarrolladores: https://www.thox.ai/developers
