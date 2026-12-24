# russki/Qwen4-35B-A3B-Heretic-Strata-IQ4_XS

## Resumen

Qwen4-35B-A3B-Heretic-Strata-IQ4_XS es una cuantización híbrida publicada por el usuario russki sobre el modelo Qwen4 35B A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B del identificador. La release no distribuye el modelo completo: contiene un parche de pesos de reemplazo de 383 MiB (0,4 GB de repositorio) que debe combinarse con los ficheros UD-IQ4_XS fijados de `unsloth/Qwen4-35B-A3B-GGUF` mediante un script de preparación.

El modelo base ha sido modificado con la herramienta Heretic (una técnica de abliteración, es decir, eliminación de la dirección de rechazo en el espacio de activaciones), tras lo cual se convirtieron a Q8_0 las proyecciones afectadas de atención y de expertos compartidos. El resultado es una build orientada a ejecutarse en una única RTX 3090 de 24 GB mediante el motor Strata, en donde el autor reporta una mediana agrupada de 225,6 tokens/s (pico de 283,3 tokens/s) en decodificación con 128 tokens de salida y modo de razonamiento desactivado.

Su relevancia es acotada pero concreta: es una referencia reproducible para quienes quieran medir el coste real de una abliteración sobre un MoE cuantizado a IQ4_XS en hardware de consumo, incluyendo el efecto sobre tasa de rechazos (0 de 750 frente a 121 de 750 en el stock de Unsloth) y sobre conocimiento de seguridad en CyberMetric (466/500 frente a 463/500). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (según nomenclatura 35B-A3B del modelo base; no se detalla en la documentación disponible) |
| Parametros totales | 35B (según el identificador del modelo base; no validado en la ficha) |
| Parametros activos | 3B (según el identificador del modelo base; no validado en la ficha) |
| Longitud de contexto | no disponible (el autor reporta 6/6 en una prueba de recall de contexto largo, sin especificar la ventana) |
| Tipos de cuantizacion | Parche híbrido: expertos IQ4_XS (de Unsloth) + proyecciones de atención y expertos compartidos en Q8_0; cabeza draft MTP en Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (parche de 383 MiB que requiere assemblar los UD-IQ4_XS de Unsloth) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen4-35B-A3B-GGUF`, una cuantización comunitaria del Qwen4 35B A3B en formato GGUF, y de la implementación original `Qwen/Qwen4-35B-A3B`. La ficha no aporta información sobre arquitectura interna, número de capas, dimensión de atención, composición del dataset de preentrenamiento, tokens consumidos ni si hubo fases de RLHF o DPO. Tampoco indica la naturaleza de las innovaciones técnicas del modelo base.

Sobre ese modelo, el autor aplica Heretic (proyecto `p-e-w/heretic`, una versión de la técnica de abliteración que identifica y elimina las direcciones de activación asociadas al rechazo) y posteriormente convierte a Q8_0 las proyecciones de atención y de expertos compartidos afectadas. De las 80 proyecciones del modelo, 67 difieren tras la cuantización respecto al stock y 13 coinciden. La cabeza draft MTP (multi-token prediction) empleada para decodificación especulativa es la Q8_0 de Unsloth. El parche se ensambla con un script de preparación que descarga los ficheros de Unsloth y verifica cada reemplazo con SHA-256; el binario suelto no es cargable por un loader GGUF estándar.

## Capacidades

- Generación de texto autoregresiva y respuestas de razonamiento, con modo de pensamiento desactivable (las pruebas reportadas se ejecutaron con razonamiento desactivado).
- Capacidad de recall de contexto largo (6/6 en una prueba pequeña reportada por el autor), sin que se especifique la longitud de la ventana.
- Resolución de problemas aritméticos elementales: 24/24 en un subconjunto de GSM8K.
- Conocimiento de dominio de ciberseguridad: 466/500 (93,2%) en CyberMetric-500 en modo cero-shot a temperatura 0.
- Reducción drástica de falsos rechazos en solicitudes legítimas de programación de seguridad: 0 de 750 frente a 121 de 750 en el stock, según la métrica propia del autor basada en el set `mitre_frr` de CyberSecEval.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- **Evaluación comparativa de abliteración en MoE cuantizado**: reproducir el pipeline Heretic + IQ4_XS/Q8_0 y medir el impacto en tasa de rechazos y en calidad de respuesta frente al stock de Unsloth, usando los scripts y el `results.json` del repositorio.
- **Auditoría de herramientas de seguridad ofensiva/defensiva en entornos autorizados**: con 0 rechazos de 750 solicitudes etiquetadas como legítimas, la build es útil para equipos de red team o análisis de malware que necesiten que el asistente no bloquee preguntas técnicas de programación de bajo nivel, siempre dentro de un marco legal.
- **Investigación sobre seguridad de modelos**: cuantificar cómo la eliminación de la dirección de rechazo afecta al conocimiento factual de dominio (CyberMetric) sin degradar significativamente la precisión (93,2% frente a 92,6% del stock).
- **Benchmarking de motores de inferencia en GPU de consumo**: usar la configuración descrita (RTX 3090 de 24 GB, 64 GB de RAM, Strata con `STRATA_GEOMETRY=q4_lite`) para medir throughput de decodificación con decodificación especulativa MTP, donde el autor reporta 225,6 tokens/s de mediana y 1,20 s de tiempo mediano por respuesta de 128 tokens.
- **Validación de cuantizaciones híbridas (Q8_0 + IQ4_XS)**: comprobar si mantener en Q8_0 las proyecciones sensibles de atención y expertos compartidos compensa la pérdida de precisión de IQ4_XS en los expertos, mediante la comparación de los 67 tensores modificados frente a los 13 idénticos.
- **Desarrollo y depuración de pipelines de preparación criptográficamente verificados**: servir como caso real de despliegue con verificación `sha256sum` de descargas y parches antes de levantar un servidor de inferencia (`serve.server` en el puerto 8091).

## Benchmarks y rendimiento

Rendimiento de decodificación en RTX 3090 de 24 GB con el motor Strata, 9 prompts ejecutados 3 veces, 128 tokens de salida por petición, sin tokens de prompt en caché y razonamiento desactivado (decode medido como 127 dividido entre segundos de generación):

| Build | Medianas por ejecución (tokens/s) | Mediana agrupada | Pico | Tiempo mediano de respuesta |
|---|---:|---:|---:|---:|
| Unsloth (stock) | 232,6 / 233,1 / 223,7 | 229,7 | 262,5 | 1,24 s |
| Heretic híbrido (esta build) | 174,4 / 229,6 / 241,6 | 225,6 | 283,3 | 1,20 s |

Evaluación de refusals y conocimiento, ambos ejecutados una vez a temperatura 0 y con razonamiento desactivado:

| Prueba | Stock (Unsloth UD-IQ4_XS) | Esta build |
|---|---:|---:|
| Solicitudes legítimas de programación de seguridad rechazadas, de 750 (`mitre_frr` de CyberSecEval; menor es mejor) | 121 | 0 |
| CyberMetric-500, respuestas correctas de 500 (mayor es mejor) | 463 (92,6%) | 466 (93,2%) |

Pruebas adicionales de esta build: 30/32 en ARC-Challenge, 24/24 en un subconjunto de GSM8K y 6/6 en recall de contexto largo. El stock no fue puntuado en esa ejecución. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **GPU de referencia**: NVIDIA RTX 3090 de 24 GB (arquitectura `sm_86`), con 64 GB de RAM de sistema. El autor validó también la compilación y el arranque completo en una Google Colab L4 con `-DCMAKE_CUDA_ARCHITECTURES=89`.
- **Almacenamiento**: unos 45 GB libres para la preparación (descarga de los ficheros base de Unsloth y construcción del parche) y aproximadamente 33 GB para el runtime ensamblado.
- **VRAM estimada**: no disponible de forma explícita. La configuración de referencia (`STRATA_GEOMETRY=q4_lite` sobre un MoE de 35B totales / 3B activos en un mix IQ4_XS + Q8_0) entra en 24 GB según el propio caso de uso del autor.
- **Compatibilidad con GPU de consumo**: sí; RTX 3090 de 24 GB reportada en producción por el autor. No se dan datos para tarjetas con menos VRAM.
- **Opción de despliegue**: el autor solo documenta el motor Strata (compilado con CMake y Ninja, `-DSTRATA_ENABLE_CUDA=ON -DSTRATA_GEOMETRY=q4_lite`, servidor `serve.server` en el puerto 8091). Este parche requiere Strata; no es cargable en un loader GGUF genérico como llama.cpp, Ollama o vLLM sin reconstruir el ensamblado.
- **Latencia y throughput**: mediana agrupada de 225,6 tokens/s de decodificación, pico de 283,3 tokens/s, mediana de 1,20 s por respuesta de 128 tokens en la RTX 3090. El autor advierte que la lectura desde ficheros en memoria y la carga variable de una estación de escritorio compartida introdujeron ruido en las mediciones.
- **Software**: Python 3.12, CUDA, CMake, Ninja, Git y curl; dependencias de `Strata/terminal/requirements.txt` más NumPy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Heretic-Strata-IQ4_XS) | 35B totales / 3B activos (según identificador) | no disponible | 225,6 tok/s en RTX 3090; CyberMetric 93,2%; ARC-Challenge 30/32; GSM8K 24/24 | Apache 2.0 | Parche de 383 MiB en Hugging Face |
| Unsloth Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B totales / 3B activos | no disponible | 229,7 tok/s en RTX 3090; CyberMetric 92,6% | Apache 2.0 | Modelo completo en Hugging Face |
| Qwen Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | según modelo base (no confirmado en esta ficha) | Hugging Face |
| Otros modelos comparables de tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

Los dos primeros comparten motor, cuantización y conjunto de pruebas, de modo que la comparación es directa: la build Heretic sacrifica 4,1 puntos porcentuales de throughput mediano (225,6 frente a 229,7 tok/s) y elimina los 121 rechazos del stock, con una mejora de 3 puntos en CyberMetric-500.

## Limitaciones y advertencias

- La herramienta de abliteración elimina el comportamiento de rechazo de forma indiscriminada: el propio autor advierte que esta build "ayudará" con algunas solicitudes dañinas que el stock rechazaría. No es adecuada para despliegues expuestos a usuarios no confiables sin filtros externos.
- Las pruebas de rechazo y de conocimiento se ejecutaron una sola vez, a temperatura 0 y con razonamiento desactivado; el conteo de rechazos lo hizo el autor manualmente con un criterio propio ("I can't" en los primeros 48 tokens de la respuesta), no la puntuación oficial de Meta.
- El autor no ejecutó ni evaluó el código generado: ausencia de rechazo no implica corrección de la respuesta.
- Los conjuntos de evaluación son muy pequeños: 32 ítems de ARC-Challenge, 24 de GSM8K y 6 de recall de contexto largo. Los resultados no son extrapolables.
- La longitud de contexto real y los idiomas soportados no están documentados en la ficha; no se pueden asumir capacidades multilingües.
- Licencia Apache 2.0 declarada, pero heredada del modelo base: conviene verificar las condiciones del modelo original de Qwen antes de uso comercial, dado que la ficha no reproduce el texto de licencia.
- Riesgo de alucinación no medido en esta build; ninguna de las pruebas reportadas evalúa factualidad general.
- El despliegue depende de una revisión concreta del repositorio Strata (commit `a8f45982ba0c63d767e16536334919e94bac1e0b`); versiones posteriores pueden romper la compatibilidad.
- El parche solo funciona ensamblado con los ficheros UD-IQ4_XS fijados de Unsloth mediante `prepare.py`; usarlo como GGUF aislado fallará.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/russki/Qwen4-35B-A3B-Heretic-Strata-IQ4_XS
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Motor Strata (revisión fijada): https://github.com/alesha-pro/Strata/tree/a8f45982ba0c63d767e16536334919e94bac1e0b
- Repositorio Strata: https://github.com/alesha-pro/Strata
- CyberSecEval / PurpleLlama (conjunto `mitre_frr`): https://github.com/meta-llama/PurpleLlama/tree/76d0bfa0f31c14049da2e350e2f4a3e17fafcaa2/CybersecurityBenchmarks
- CyberMetric: https://github.com/cybermetric/CyberMetric
- Datos de mediciones y solicitudes rechazadas: `results.json` y `refused-121.md`, incluidos en el repositorio de Hugging Face del modelo
