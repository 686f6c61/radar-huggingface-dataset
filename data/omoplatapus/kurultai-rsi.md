# omoplatapus/kurultai-rsi

## Resumen

`kurultai-rsi` es un conjunto de adaptadores LoRA de rango 8 entrenados sobre el modelo base `Qwen/Qwen3.5-4B-Base` (4.000 millones de parametros) dentro de RSI Lab, un experimento de autoaprendizaje tipo Absolute Zero pre-registrado. El autor, `omoplatapus`, publica unicamente los adaptadores (0,3 GB), no los pesos completos, y el modelo esta pensado para ejecutarse con la libreria MLX (Apple Silicon) sobre una conversion local en 4 bits del modelo base.

El objetivo del experimento es mejorar razonamiento logico y de programa en Python sin etiquetas humanas ni modelo profesor: el propio modelo propone puzles, los resuelve por deduccion, abduction e induccion, y un interprete Python aislado actua como unico evaluador. El resultado principal (RSI-LAB-001) es un aumento de pass@16 en CRUXEval de 0,609 (base) a 0,827 (ronda 4) sobre 256 problemas con n=64 muestras.

Es relevante ahora como ejemplo reproducible de mejora por self-play con un gate de aceptacion pre-registrado y un registro encadenado por hash (23.030 entradas), ademas de mostrar la diferencia entre rendimiento en pass@k y en pass@1 (que sube de 0,209 a 0,5303 en cinco rondas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B-Base) + adaptadores LoRA de rango 8 |
| Parametros totales | 4.000 millones (modelo base); los adaptadores LoRA son una fraccion, no cuantificada en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX), generada con `mlx_lm.convert -q --q-bits 4` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores LoRA en formato MLX (`round-01` a `round-05`); el modelo base se convierte aparte |

## Arquitectura y entrenamiento

El modelo es un Qwen3.5-4B-Base con adaptadores LoRA de rango 8 entrenados sobre una conversion local en 4 bits. El entrenamiento es un bucle de self-play: el modelo genera puzles Python y sus soluciones (deduccion, abduction, induccion), y un interprete Python sandbox evalua el resultado. No hay etiquetas humanas ni profesor mas fuerte. Cada ronda pasa por un gate de aceptacion; solo se publican las rondas aceptadas (1 a 5), y la ronda 6 fue rechazada.

La evaluacion rutinaria usa 128 problemas reservados de CRUXEval con n=8 y temperatura 1,0. El pre-registro de RSI-LAB-001 define dos hipotesis: H1 (mejora de main frente a base y frente a un control con recompensas barajadas) queda respaldada; H2 (poder de ensenanza) queda falsificada con pendiente -0,0019/ronda, aunque el autor la considera no informativa porque el alumno sonda apenas se movio. Se entreno con una sola semilla por brazo, por lo que los intervalos solo reflejan ruido de evaluacion. El control de recompensas barajadas fue detenido tras dos rondas rechazadas y conserva su checkpoint de ronda 0.

## Capacidades

- Generacion de texto y razonamiento sobre problemas de Python: prediccion de salidas de codigo (CRUXEval) y ejercicios de deduccion, abduction e induccion.
- Razonamiento multi-paso implicito mediante self-play; no hay modo "thinking" explicito declarado.
- Capacidad de resolver puzles Python generados por el propio modelo dentro de un bucle de autoentrenamiento.
- Mejora en pass@k: pass@16 en CRUXEval de 0,609 (base) a 0,827 (ronda 4) sobre 256 problemas.
- Soporte de tool calling: no disponible.
- Capacidad de agentes: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en self-play y RL sin supervisio humana: usar los adaptadores para reproducir el bucle RSI Lab y comparar con el modelo base en CRUXEval, con la ventaja de un registro verificable por hash (23.030 registros, cabeza `c6fe11bfae610beb`).
- Evaluacion de metodos de cuantizacion: la combinacion de base 4 bits MLX + LoRA de rango 8 sirve para medir cuanto se degrada la capacidad de razonamiento con cuantizacion agresiva.
- Prototipado local en Apple Silicon: los adaptadores se cargan con `mlx_lm.generate --adapter-path round-04` sobre una conversion 4 bits de 0,3 GB, lo que permite experimentos en un portatil con memoria unificada.
- Pruebas de rigor experimental: el diseno pre-registrado con gate de aceptacion y control de recompensas barajadas sirve como plantilla para disenar pipelines de evaluacion de tecnicas de RL.
- Tareas de prediccion de salida de codigo: el incremento en CRUXEval pass@16 lo hace adecuado para generar multiples candidatos y seleccionar por ejecucion, no para uso en un solo intento (pass@1 0,5303).
- Auditoria de trazabilidad de modelos: el ledger encadenado por hash por cada checkpoint (adaptadores + optimizador + config LoRA) facilita verificar la procedencia de cada ronda publicada.

## Benchmarks y rendimiento

Resultados publicados por el autor (CRUXEval, evaluacion rutinaria sobre 128 problemas reservados, n=8, T=1,0):

| Ronda | pass@1 | pass@8 |
|---|---|---|
| 0 (base sin entrenar) | 0,2090 | 0,5312 |
| 1 | 0,2588 | 0,5391 |
| 2 | 0,4541 | 0,7031 |
| 3 | 0,4658 | 0,6953 |
| 4 | 0,5186 | 0,7734 |
| 5 | 0,5303 | 0,7500 |

Resultado principal de RSI-LAB-001 (CRUXEval reservado, 256 problemas, n=64, pass@16 en ronda 4):

| Comparacion | Valor |
|---|---|
| main (ronda 4) | 0,827 |
| base | 0,609 |
| main - base | +0,183 (cota inferior unilateral al 95 %) |
| main - control | +0,183 (cota inferior unilateral al 95 %) |

## Requisitos de hardware

- VRAM estimada: el modelo base de 4.000 millones en 4 bits ocupa aproximadamente 2,0-2,3 GB de pesos; los adaptadores son de rango 8 y ocupan una fraccion minima. El repo completo (adaptadores) ocupa 0,3 GB.
- GPU recomendadas: Apple Silicon con suficiente memoria unificada (M1 16 GB, M2/M3 16-24 GB) es el destino oficial por usar MLX. No se reportan pruebas en GPUs NVIDIA.
- Consumer GPU: cabe en portatiles con 8 GB de memoria unificada en 4 bits; no hay datos de ejecucion en GPU discretas.
- Opciones de despliegue: MLX (`mlx_lm.generate --model ... --adapter-path round-04`), tras convertir el base con `mlx_lm.convert -q --q-bits 4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para el formato de adaptadores publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kurultai-rsi` (ronda 4) | 4B base + LoRA rango 8 | No disponible | CRUXEval pass@16 0,827 | Apache-2.0 | Adaptadores LoRA MLX |
| `Qwen/Qwen3.5-4B-Base` | 4B | No disponible | CRUXEval pass@16 0,609 | Apache-2.0 | Pesos completos |
| RSI Lab control (recompensa barajada) | 4B base + LoRA rango 8 | No disponible | Ronda 0 (base sin entrenar) | Apache-2.0 | Adaptadores MLX |

No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Una sola semilla de entrenamiento por brazo: los intervalos de confianza solo reflejan ruido de evaluacion, no variabilidad del entrenamiento.
- El control con recompensa barajada se detuvo tras dos rondas rechazadas y conserva su checkpoint de ronda 0 (el base sin entrenar), lo que limita interpretar la comparacion frente al control.
- H2 (poder de ensenanza) queda falsificada segun la regla pre-registrada, aunque el autor la considera no informativa porque el alumno sonda apenas se movio.
- La ronda 6 fue rechazada por el gate y no se publica; el comportamiento de esa configuracion se desconoce.
- Solo se publican los adaptadores: los pesos base deben obtenerse por separado y convertirse a 4 bits, por lo que el resultado depende de la exactitud de esa conversion.
- El estado del optimizador y del RNG no se publica, lo que impide continuar el entrenamiento exactamente desde el ultimo checkpoint.
- Pass@1 en ronda 5 es 0,5303 frente a pass@16 de 0,827 (ronda 4): el modelo rinde mucho mejor con multiples muestras que en un solo intento, lo que condiciona el uso en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base debe cumplir tambien su propia licencia.
- No se declaran idiomas soportados ni ventana de contexto; no hay garantia de comportamiento multilingue.
- Riesgo de alucinacion en generacion de codigo no evaluado: la evaluacion se limita a CRUXEval con un interprete Python sandbox.
- Procedencia: codigo en commit `aab1eea`; la version del conjunto de adaptadores se verifico contra el ledger antes de publicar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omoplatapus/kurultai-rsi
- Repositorio RSI Lab: https://github.com/Danservfinn/rsi-lab
- Resultados RSI-LAB-001: https://github.com/Danservfinn/rsi-lab/blob/main/results/RSI-LAB-001-results.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
