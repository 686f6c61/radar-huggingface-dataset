# wangsen992/cale-raw32k-3b-reconstruction

## Resumen

Cale Raw32K 2.96B — reconstructed checkpoint es un checkpoint congelado de 2.961.235.520 elementos flotantes (predominantemente BF16) obtenido mediante un estudio independiente de reproducción a partir del modelo base Qwen/Qwen4-35B-A3B (revisión `c93e56b`), publicado por el usuario de Hugging Face wangsen992. No es una release oficial de Qwen ni del proyecto Cale, y no es idéntico byte a byte al checkpoint de 3B publicado por el autor original (parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16).

El artefacto se distribuye como un layout safetensors personalizado denominado Raw32K, con 36 capas, 32K filas de vocabulario retenidas y sin tabla PLE, de modo que la inferencia standalone no requiere los pesos del modelo padre. El propósito declarado es la investigación en compresión de modelos: servir como material reproducible para estudiar métodos de extracción de subredes a partir de un MoE grande.

Su relevancia es acotada y experimental. El propio autor documenta que el checkpoint standalone superó 1 de 6 casos fijos de razonamiento, que una ejecución separada en MLX sobre M3 Pro obtuvo 2 de 6 y que la build con hooks alcanzó 3 de 6 (sin ser standalone). El repositorio solo contiene pesos y manifiesto; el tokenizador y el loader se reparten aparte en el kit `raw32k-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extracción de subred del modelo base Qwen/Qwen4-35B-A3B; layout safetensors Raw32K con 36 capas |
| Parametros totales | 2.961.235.520 elementos flotantes (predominantemente BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre Raw32K se refiere a 32K filas de vocabulario retenidas, no a longitud de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors con layout Raw32K personalizado; no es un checkpoint estándar de Transformers `AutoModel` |

## Arquitectura y entrenamiento

El checkpoint no es fruto de un entrenamiento desde cero, sino de un proceso de extracción y reconstrucción aplicado sobre el modelo padre Qwen/Qwen4-35B-A3B. La metodología adapta el código del repositorio ParkingSoman/Cale_Experimentation (revisión `9cbb4d5`, licencia MIT), empleando un escaneo con conciencia de longitud verificado en CUDA y una exportación Raw32K ajustada a un manifiesto. El resultado conserva 36 capas, 2.961.235.520 elementos flotantes en BF16 y 32K filas de vocabulario, sin tabla PLE.

No se han establecido las entradas de build ni la invocación histórica exactas del autor original. El checkpoint empaquetado reprodujo las 32 generaciones originales token a token en un entorno de referencia CUDA fresco, lo que indica fidelidad de exportación del propio artefacto, no calidad de razonamiento. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de alcance muy limitado: 1 de 6 casos fijos superados en ejecución standalone CUDA de referencia (2 de 6 en MLX sobre M3 Pro).
- No hay evidencia publicada de soporte fiable de tool calling o function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso; el autor lo desaconseja explícitamente.
- Capacidades multilingües: no disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento dedicado.
- Reproducibilidad verificable mediante `SHA256SUMS` y manifiesto de checkpoint.

## Casos de uso

- Reproducción académica de estudios de compresión: el checkpoint permite replicar la extracción Raw32K desde Qwen/Qwen4-35B-A3B fijando la revisión del Hub, con verificación por hash.
- Investigación sobre subredes de modelos MoE: sirve como referencia congelada para comparar métodos de selección de vocabulario y capas frente al checkpoint original de ParkingSoman.
- Validación de kits de herramientas de carga personalizada: al no ser un `AutoModel` estándar, es útil para probar loaders propios con manifiestos y entornos fijados.
- Análisis de fidelidad de exportación: las 32 generaciones reproducidas token a token permiten auditar pipelines de serialización de pesos.
- Experimentos de entorno y backend: comparar comportamiento entre CUDA de referencia y MLX en Apple Silicon (documentado 1/6 frente a 2/6).
- Docencia sobre limites de checkpoints comprimidos: ilustra con datos reales por qué un checkpoint de 2.96B extraído de un MoE de 35B no es apto para producción sin evaluación adicional.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a los casos fijos de razonamiento del estudio de reproducción:

| Configuracion | Casos superados | Notas |
|---|---|---|
| Checkpoint standalone (CUDA, Perlmutter) | 1/6 | Superó la consulta de libro abierto; falló la explicación de la bicicleta |
| Build con hooks | 3/6 | No es una puntuación standalone |
| Checkpoint standalone (M3 Pro / MLX) | 2/6 | Falló el ítem de la bicicleta |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6 GB solo para pesos (2.961.235.520 elementos × 2 bytes), más el overhead de activaciones y contexto.
- Ejecución documentada: CUDA de referencia (clúster Perlmutter) y Apple Silicon M3 Pro mediante MLX.
- Comprobado en GPU de consumidor en la práctica vía MLX en M3 Pro; no hay datos de RTX 4090, A100 ni H100 en la información disponible.
- Opciones de despliegue: no es compatible con vLLM, TGI ni llama.cpp de serie, al no ser un checkpoint Transformers estándar; requiere el kit `raw32k-v1` (loader, tokenizador y entorno fijado, distribuidos aparte).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cale Raw32K 2.96B (esta ficha) | 2,96B (BF16) | no disponible | 1/6 casos fijos (CUDA), 2/6 (MLX) | Apache-2.0 | Hugging Face, solo pesos |
| parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16 | 3B | no disponible | no disponible | no disponible | Hugging Face (checkpoint oficial del autor de Cale) |
| Qwen/Qwen4-35B-A3B (padre) | 35B totales (MoE) | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La diferencia clave frente al checkpoint oficial de Cale es que este es una reconstrucción independiente no idéntica byte a byte, y frente al modelo padre, que prescinde completamente de sus pesos para la inferencia.

## Limitaciones y advertencias

- No es una release oficial de Qwen ni del proyecto Cale; procede de un estudio de reproducción independiente.
- El rendimiento observado (1/6 y 2/6) no respalda razonamiento general, uso de herramientas ni uso en producción.
- No es un checkpoint `AutoModel` estándar: sin el kit `raw32k-v1` (tokenizador y loader) no se puede cargar.
- El repositorio del Hub solo contiene el checkpoint y el manifiesto; no incluye loader ni tokenizador.
- Las entradas de build y la invocación del autor original no se han establecido, lo que limita la comparabilidad exacta.
- Riesgo de alucinación alto por la degradación observada en pruebas de razonamiento; sin datos de sesgos publicados.
- Idiomas soportados no documentados; no asumir multilingüismo.
- Licencia Apache-2.0 heredada del padre, con código MIT del estudio original; mantener las atribuciones y archivos de licencia.
- Fijar la revisión del Hub para reproducibilidad a largo plazo; verificar hashes con `SHA256SUMS` y `reference/checkpoint.sha256`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wangsen992/cale-raw32k-3b-reconstruction
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Checkpoint oficial de Cale: https://huggingface.co/parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16
- Repositorio de experimentos de Cale: https://github.com/ParkingSoman/Cale_Experimentation
- Revisión del código usado: https://github.com/ParkingSoman/Cale_Experimentation/tree/9cbb4d55336d643b2e4296bfda7d57e421fe6206
