# oneiron-dev/Qwen3.5-4B-SoloSpec-MLX

## Resumen

Qwen3.5-4B-SoloSpec-MLX es un adaptador LoRA en formato PEFT (safetensors, BF16, 52,0 MiB) desarrollado por oneiron-dev que acelera la inferencia de Qwen/Qwen3.5-4B mediante decodificación especulativa con el método SoloSpec de NVIDIA. El adaptador actúa como drafter: con el adaptador activado el modelo predice los dos tokens siguientes y, en la misma pasada, verifica las predicciones anteriores con el adaptador desactivado, de modo que no hace falta cargar un segundo modelo en memoria.

El resultado declarado por el autor es un incremento de velocidad de 1,16x de extremo a extremo (de 112,90 a 131,44 tok/s) y 1,19x en fase de decodificación (150,33 tok/s) sobre un Apple M4 Max con el modelo base cuantizado a 4 bits en MLX, en generación greedy de un solo usuario y respuestas de hasta 64 tokens. La relevancia actual es que demuestra una técnica de aceleración sin coste adicional de memoria (0 bytes extra de pesos) sobre hardware Apple Silicon, aunque requiere un runner propio porque mlx-lm, llama.cpp, vLLM y SGLang todavía no soportan SoloSpec para este layout.

El repositorio tiene un tamaño de 0,1 GB, 15 descargas y 0 likes en el momento de la consulta, y se publicó el 22 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; decodificación especulativa SoloSpec |
| Parámetros totales | No disponible (adaptador de 52,0 MiB en BF16; parámetros del modelo base no disponibles) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor solo probó respuestas de hasta 64 tokens) |
| Tipos de cuantización | Modelo base en 4 bits (lmstudio-community/Qwen3.5-4B-MLX-4bit); adaptador en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); requiere MLX para ejecución |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B y utiliza el método SoloSpec de NVIDIA para decodificación especulativa de un solo modelo. En cada pasada de 4 filas, el adaptador se activa para las filas de borrador (draft) y se desactiva para las filas de verificación (verifier), de forma que el mismo modelo base genera dos tokens candidatos y valida las predicciones previas sin necesitar un modelo drafter independiente. El adaptador no debe fusionarse con los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado.

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. El autor indica que el adaptador está entrenado específicamente para Qwen/Qwen3.5-4B emparejado con lmstudio-community/Qwen3.5-4B-MLX-4bit en la revisión c43ee1d65576a5d98de1e8405cac93c371a655c1 y no funciona con otros modelos.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en un solo usuario (batch 1).
- Decodificación especulativa con el método SoloSpec: predicción de dos tokens candidatos y verificación en la misma pasada.
- Aceleración de la inferencia sin memoria adicional de pesos (0 bytes extra de pesos más allá del adaptador de 52,0 MiB).
- Compatibilidad con el modelo base Qwen/Qwen3.5-4B cuantizado a 4 bits en MLX.
- Capacidades heredadas del modelo base (razonamiento, código, matemáticas, tool calling, agentes, multilingüe): no verificadas en esta ficha; el autor solo evaluó 80 prompts de IFEval, 20 de HumanEval y 20 de GSM8K.
- No soporta: sampling, múltiples usuarios simultáneos, contextos largos, modo thinking, imágenes ni hardware distinto de Apple M4 Max según las pruebas del autor.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: el adaptador permite ejecutar Qwen3.5-4B en 4 bits sobre un Apple M4 Max con un 16,4 % más de throughput de extremo a extremo (131,44 tok/s frente a 112,90 tok/s), útil para aplicaciones de escritorio o prototipos en macOS que requieren respuestas rápidas de un solo usuario.
- Evaluación de decodificación especulativa en investigación: sirve como referencia reproducible para estudiar el método SoloSpec de NVIDIA en MLX, con métricas declaradas de accept_len (1,3409 tokens aceptados por ronda) y speedup (1,1642x E2E, 1,1938x decode).
- Generación de código asistida en local: los 20 prompts de HumanEval del panel de evaluación indican uso previsto en tareas de código; el modelo base Qwen3.5-4B puede integrarse en editores o scripts de macOS con respuestas de hasta 64 tokens.
- Tareas de instrucciones cortas (IFEval): los 80 prompts de IFEval del panel sugieren uso en instrucciones estructuradas y de formato, donde la decodificación greedy garantiza salidas deterministas.
- Razonamiento matemático breve (GSM8K): los 20 prompts de GSM8K del panel indican uso en problemas aritméticos de pocos pasos, con la ventaja de la aceleración en respuestas cortas.
- Benchmarking de adaptadores LoRA en MLX: el repositorio incluye un runner propio (engine.py) y un archivo oneiron-release.json con datos estructurados, útil para comparar metodologías de aceleración en Apple Silicon.
- Integración en pipelines de CI/CD para validación de modelos: el panel de 120 prompts y la verificación de 0/120 diferencias respecto a la decodificación sin adaptador permiten usar el runner como test de regresión de calidad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), medidos en Apple M4 Max con MLX, decodificación greedy de un solo usuario, hasta 64 tokens nuevos, sin modo thinking, sobre un panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K):

| Métrica | Valor | Notas |
|---|---|---|
| Throughput de extremo a extremo (tok/s) | 131,44 | Incluye prefill |
| Speedup de extremo a extremo | 1,1642x | Frente a decodificación simple (112,90 tok/s) |
| Throughput de decodificación (tok/s) | 150,33 | Fase de decodificación |
| Speedup de decodificación | 1,1938x | Frente a decodificación simple |
| Tokens aceptados medios por ronda (accept_len) | 1,3409 | Media de tokens aceptados por ronda |
| Memoria MLX máxima | 3.269.219.488 bytes | Modelo 4 bits + adaptador |
| Diferencias de salida | 0/120 | Runner con adaptador frente a runner sin adaptador |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son exclusivamente de rendimiento.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3.269.219.488 bytes (aproximadamente 3,05 GiB) de memoria MLX en pico con el modelo base en 4 bits y el adaptador BF16 de 52,0 MiB.
- GPU recomendadas: Apple M4 Max (único chip probado por el autor). No se han probado otros chips Apple Silicon ni GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente para el modelo base en 4 bits (el autor no especifica el mínimo de RAM del sistema).
- Opciones de despliegue: runner propio basado en MLX incluido en el repositorio (engine.py). mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout a fecha de 22 de diciembre de 2026.
- Latencia y throughput: 131,44 tok/s de extremo a extremo y 150,33 tok/s en decodificación sobre Apple M4 Max, batch 1, greedy, hasta 64 tokens nuevos, con cooldown entre chunks excluido.
- Alternativa para llama.cpp: el autor recomienda Qwen3.5-4B-DFlash2-GGUF si se dispone de espacio para un drafter separado; alcanzó 2,15x en una prueba anterior medida por separado, no head to head.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-SoloSpec-MLX | Adaptador LoRA SoloSpec sobre Qwen3.5-4B | Adaptador 52,0 MiB BF16; base no disponible | No disponible | 131,44 tok/s E2E (1,1642x) en M4 Max | Apache 2.0 | Hugging Face (oneiron-dev) |
| Qwen3.5-4B (base sin adaptador) | Modelo base | 4B (según nombre) | No disponible | 112,90 tok/s E2E (referencia) en M4 Max | Apache 2.0 (según base_model) | Hugging Face (Qwen) |
| Qwen3.5-4B-DFlash2-GGUF | Drafter separado para llama.cpp | No disponible | No disponible | 2,15x (prueba anterior, medida por separado) | No disponible | Hugging Face (oneiron-dev) |

No se dispone de datos de otros adaptadores SoloSpec MLX públicos para Qwen/Qwen3.5-4B a fecha de 22 de diciembre de 2026, según indica el autor.

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3.5-4B emparejado con lmstudio-community/Qwen3.5-4B-MLX-4bit en la revisión c43ee1d65576a5d98de1e8405cac93c371a655c1; no es compatible con otros modelos ni cuantizaciones.
- El adaptador nunca debe fusionarse con los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Solo se ha probado con decodificación greedy, batch 1, un usuario, respuestas de hasta 64 tokens y sin modo thinking. No se ha probado sampling, contextos largos, modo thinking ni otros chips Apple Silicon.
- Solo se ha medido en Apple M4 Max; no hay datos para M1, M2, M3 ni hardware NVIDIA o AMD.
- Requiere un runner propio incluido en el repositorio porque mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec para este layout; el autor recomienda migrar a soporte upstream cuando esté disponible.
- La verificación de 0/120 diferencias compara el runner con adaptador frente al mismo runner sin adaptador, no frente a otro programa; no garantiza equivalencia en prompts no probados.
- El panel de evaluación es pequeño (120 prompts) y los resultados están marcados como no verificados (verified: false).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen del modelo base Qwen3.5-4B.
- Idiomas: solo inglés declarado; no hay datos de rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones del modelo base Qwen3.5-4B deben verificarse por separado.
- Repositorio con 15 descargas y 0 likes: proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-SoloSpec-MLX
- Metadatos estructurados: https://huggingface.co/oneiron-dev/Qwen3.5-4B-SoloSpec-MLX/resolve/main/oneiron-release.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización 4 bits MLX: https://huggingface.co/lmstudio-community/Qwen3.5-4B-MLX-4bit
- Alternativa GGUF: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Método SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
