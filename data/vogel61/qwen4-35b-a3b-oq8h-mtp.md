# vogel61/Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-mtp es una cuantización mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario vogel61 el 4 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original de Qwen a un formato optimizado para MLX (el framework de Apple para ejecutar modelos en silicio Apple), realizada con la herramienta oQ de oMLX v0.8.5. El modelo base es un MoE multimodal de tipo image-text-to-text con 33.167 millones de parámetros totales según los safetensors del repo.

La particularidad de esta versión es su esquema de cuantización mixta: no aplica un único ancho de bits, sino que distribuye precisiones distintas por componente (afín 8 bits con grupos de 128 y 64, BF16 para ciertas capas, U32 para un 24,28 % de los pesos y una tabla de embeddings N-gram cuantizada a 8 bits con grupos de 32). El resultado es un checkpoint de 56,855 GiB con un promedio efectivo de 14,725 bits por peso en el conjunto completo, o 23,966 bits por peso excluyendo la tabla N-gram.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de 35B en hardware Apple sin renunciar a la fidelidad del modelo original en las capas críticas. La inclusión de una cabeza MTP (multi-token prediction) de 0,859B parámetros sugiere soporte para decodificación especulativa. La información pública disponible es muy limitada: el autor no ha documentado licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con cabeza MTP; pesos en formato MLX |
| Parametros totales | 33.167.571.603 (33,168B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: afín 8 bits (grupo 128 y grupo 64), BF16, U32, N-gram afín 8 bits (grupo 32); promedio efectivo 14,725 bits/peso (23,966 sin tabla N-gram) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 61,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto, según los tags del repo. Esta versión cuantizada conserva la estructura del checkpoint original y añade una cabeza MTP (multi-token prediction) de 0,859B parámetros, presumiblemente para decodificación especulativa o predicción de múltiples tokens por paso. La distribución de pesos por componente es: modelo de lenguaje 11,382B (33,715 GiB), embeddings N-gram 20,480B (21,458 GiB), visión 0,447B (0,832 GiB) y cabeza MTP 0,859B (0,849 GiB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. La cuantización se realizó con oQ (oMLX v0.8.5), que aplica precisión mixta: mantiene en BF16 un 2,935 % de los pesos (0,973B), usa U32 para un 24,28 % (8,053B), y cuantiza el resto en 8 bits con distintos tamaños de grupo. La tabla de embeddings N-gram, que representa el 61,748 % de los pesos lógicos, se almacena a 9 bits efectivos por peso, lo que explica que el promedio global (14,725 bits) sea mucho menor que el de las capas del transformer.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no hay documentación específica en esta ficha.
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text, por lo que acepta entradas multimodales.
- Predicción multi-token: la presencia de una cabeza MTP sugiere soporte para decodificación especulativa o generación acelerada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el autor no declara idiomas).
- Modo thinking explícito: no disponible.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el formato MLX y la cuantización mixta permiten cargar un MoE de 33B en equipos con memoria unificada alta (64 GB o más), usando la librería mlx y el runtime oMLX.
- Prototipado de aplicaciones multimodales: al ser image-text-to-text, sirve para experimentar con pipelines de visión-lenguaje en local antes de desplegar en servidores.
- Evaluación de esquemas de cuantización mixta: investigadores pueden comparar la fidelidad de esta configuración (14,725 bits/peso promedio) frente a cuantizaciones uniformes del mismo modelo base.
- Generación acelerada con MTP: la cabeza de predicción multi-token permite probar decodificación especulativa en entornos MLX para reducir latencia.
- Desarrollo de asistentes con contexto largo: si el modelo base soporta ventanas amplias, esta versión permite probarlas en hardware de consumo Apple.
- Investigación sobre MoE multimodal: útil para estudiar el comportamiento de mezclas de expertos con embeddings N-gram de gran tamaño en tareas de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 56,855 GiB (61,047 GB) en disco; para inferencia se necesita memoria unificada suficiente para cargar los pesos más el KV cache. Un Mac con 64 GB de memoria unificada es el mínimo realista; 96 GB o 128 GB dan margen para contexto largo.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) por el formato MLX. No es compatible con CUDA sin conversión previa.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 64 GB o superior. No cabe en RTX 4090 (24 GB) ni en GPUs consumer NVIDIA.
- Opciones de despliegue: mlx, oMLX (oQ), mlx-lm. No es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin reconversión de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este) | 33,168B | no disponible | MLX safetensors | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 33,168B (aprox.) | no disponible | safetensors originales | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | GGUF / MLX | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas no documentados: el autor no especifica cobertura lingüística, lo que impide garantizar calidad en castellano u otros idiomas.
- Sin benchmarks: no hay evidencia publicada sobre la degradación de calidad introducida por la cuantización mixta frente al modelo original.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en esta versión.
- Restricción de plataforma: formato MLX, solo ejecutable en Apple Silicon sin conversión.
- Repo con 0 descargas y 0 likes: sin validación comunitaria; el autor no ofrece garantías de integridad del checkpoint.
- La tabla N-gram de 20,48B parámetros cuantizada a 8 bits puede introducir sesgos específicos en la representación de tokens frecuentes.
- Fecha de creación futura (2026-12-04) en los metadatos: conviene verificar la procedencia y autenticidad del repo.

## Enlaces

- Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ8h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
