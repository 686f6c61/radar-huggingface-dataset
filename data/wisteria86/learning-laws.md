# Wisteria86/learning-laws

## Resumen

`Wisteria86/learning-laws` no es un modelo de lenguaje entrenado, sino un repositorio de código de investigación publicado en Hugging Face por el autor Wisteria86 (Abdulrehman). Contiene el código, las pre-registraciones y los resultados asociados al artículo "How Fast, What, and How Well Small Language Models Learn: Pre-Registered Laws and Impossibility Theorems", disponible como `paper.pdf` y depositado en Zenodo con DOI 10.5281/zenodo.25826454.

El material aborda dinámicas de entrenamiento de modelos de lenguaje pequeños: leyes de escalado (scaling laws), teoría de la información, teoría del aprendizaje singular y experimentos sobre leyes temporales y de generalización. Incluye herramientas de pre-registro con predicciones fijadas por hash, comprobaciones nulas, ajuste de curvas, sondas de dinámica y de estructura, y simulaciones numéricas (por ejemplo, escape de sillas de montar de Adam en la ronda 6 y un contraejemplo al Teorema 2 en la ronda 15).

Es relevante para investigadores que quieran reproducir o auditar experimentos de dinámica de entrenamiento en modelos pequeños, no como un artefacto listo para despliegue en producción: el repositorio tiene 0.0 GB, no contiene pesos, y los ficheros de tokens de FineWeb-Edu (`edu_data/`) no están incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código de investigación, no un modelo entrenado) |
| Parametros totales | No disponible (no se publican pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene código, logs y JSON; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia; agrupa scripts de investigación sobre dinámica de entrenamiento. En `research_all/tools/` se incluyen utilidades como `prereg.py` (predicciones pre-registradas con bloqueo por hash y controles nulos), `datastats.py`, `dynprobe.py`, `statprobe.py`, `curvefit.py`, `structprobe.py`, `opcheck.py`, `ledger.py`, `geomprobe.py` y `ruledata.py`.

Las carpetas `research_all/new_math/roundN/` recogen guiones, registros y resultados JSON de cada ronda experimental: la ronda 6 con simulaciones de escape de sillas de montar de Adam (Proposición 1), la ronda 15 con un contraejemplo al Teorema 2, las rondas 26 a 38 con experimentos de leyes temporales y las rondas 45 a 47 con experimentos de generalización. Algunos scripts requieren GPU CUDA; las comprobaciones teóricas se ejecutan en CPU. Los datos de tokens de FineWeb-Edu no se distribuyen en el repositorio.

## Capacidades

- Reproducción de experimentos sobre leyes de escalado y dinámica de entrenamiento en modelos de lenguaje pequeños.
- Herramientas de pre-registro científico con verificación por hash de predicciones y controles nulos.
- Análisis estadístico y ajuste de curvas de métricas de entrenamiento.
- Sondas de dinámica, estructura y geometría del entrenamiento.
- Simulaciones numéricas de optimización (escape de sillas de montar con Adam).
- Verificación de teoremas y presentación de contraejemplos (Teorema 2).
- No es un modelo generativo: no ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados del artículo: ejecutar los scripts de `research_all/new_math/roundN/` desde la raíz del repositorio para regenerar logs y JSON y contrastarlos con las cifras publicadas en `paper.pdf`.
- Auditoría de pre-registros: usar `prereg.py` para comprobar que las predicciones fijadas por hash coinciden con las registradas antes de ejecutar los experimentos.
- Estudio de leyes temporales de aprendizaje: reutilizar los guiones de las rondas 26 a 38 para ajustar y validar leyes de tiempo sobre nuevas configuraciones de modelos pequeños.
- Análisis de generalización: emplear los experimentos de las rondas 45 a 47 como base para evaluar cómo generalizan modelos pequeños bajo distintos regímenes de entrenamiento.
- Simulación de dinámica de optimizadores: adaptar las simulaciones de escape de sillas de montar (ronda 6) para comparar Adam con otros optimizadores.
- Docencia e investigación metodológica: usar el repositorio como ejemplo de flujo pre-registrado con controles nulos y libros de registro (`ledger.py`) en trabajos empíricos de aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluado con MMLU, HumanEval, GSM8K ni métricas equivalentes; su contenido son resultados experimentales propios del artículo, sin tabla comparativa de benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; no hay pesos ni inferencia de un modelo.
- GPU: algunos scripts requieren GPU con soporte CUDA; las comprobaciones teóricas se ejecutan en CPU.
- GPU de consumo: no disponible (no se especifica modelo mínimo; al tratarse de experimentos con modelos pequeños, cualquier GPU CUDA debería ser suficiente, pero el dato no está confirmado en la información proporcionada).
- Despliegue: no aplica; no es un modelo para servir con vLLM, llama.cpp, Ollama o TGI. La ejecución es mediante scripts de Python desde la raíz del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o repositorios comparables de la misma categoría (código de investigación sobre leyes de escalado y dinámica de entrenamiento).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generación de texto ni para tareas de inferencia.
- El repositorio ocupa 0.0 GB y no incluye pesos ni los ficheros de tokens de FineWeb-Edu (`edu_data/`), por lo que la reproducción completa requiere obtener esos datos por separado.
- La licencia no está especificada en la información disponible; deben aclararse los términos de uso antes de reutilizar el código, especialmente en contextos comerciales.
- El código se comparte tal como se usó para el artículo, sin garantías de mantenimiento ni de compatibilidad con versiones futuras de las dependencias.
- Algunos scripts dependen de GPU CUDA y fallarán en entornos sin GPU.
- Los resultados están vinculados a un pre-registro concreto y a un conjunto de datos específico; extrapolar las leyes a otros dominios o tamaños requiere validación adicional.
- No se dispone de información sobre sesgos, alucinación o cobertura lingüística, ya que no hay un modelo entrenado asociado.

## Enlaces

- Hugging Face: https://huggingface.co/Wisteria86/learning-laws
- Zenodo (DOI): https://doi.org/10.5281/zenodo.25826454
- Artículo: `paper.pdf` incluido en el propio repositorio de Hugging Face
