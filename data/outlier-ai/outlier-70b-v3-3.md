# Outlier-Ai/Outlier-70B-V3.3

## Resumen

Outlier-70B-V3.3 es un checkpoint de investigación publicado por Outlier-Ai bajo licencia Apache 2.0. Se presenta como un modelo de arquitectura de mezcla de expertos (MoE) construido sobre Qwen/Qwen2.5-32B-Instruct mediante un adaptador (relación `adapter` declarada en el frontmatter), con cuantización ternaria y orientado a inferencia local y en dispositivos de borde, en particular Apple Silicon. A pesar del nombre "70B", el modelo base es de 32B parámetros, por lo que la cifra del identificador no coincide con el tamaño real del modelo subyacente.

La relevancia de esta ficha es fundamentalmente documental: el propio autor indica en la model card que el repositorio está superseded (sustituido), que es un artefacto de una línea de producto anterior (previa a la versión v1.8 de la aplicación Outlier) y que no se recomienda como descarga de producción. Las cifras que aparecen en la model card proceden, según el autor, de experimentos internos y no de las pruebas de lanzamiento oficiales.

El modelo declara soporte para 15 idiomas, pipeline de text-generation y etiquetas orientadas a eficiencia energética, sparsity y despliegue en Mac. Su interés práctico actual es limitado; se conserva por reproducibilidad e interés histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) declarada; construida como adaptador sobre Qwen2.5-32B-Instruct (transformer) |
| Parametros totales | No disponible (el nombre indica 70B, pero el modelo base es de 32B; el autor no publica el recuento real) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion ternaria (declarada en tags); variantes adicionales no especificadas |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0.0 GB; no se listan ficheros de pesos en la informacion proporcionada) |

## Arquitectura y entrenamiento

La model card describe el modelo como una mezcla de expertos (MoE) con cuantización ternaria, implementada como un adaptador sobre Qwen/Qwen2.5-32B-Instruct (relación `base_model_relation: adapter`). Las etiquetas incluyen términos como `overlay`, `sparse`, `ternary` y `quantized`, lo que sugiere una superposición de expertos cuantizados sobre el modelo base, pero el autor no detalla la topología de expertos, el número de expertos por capa, el mecanismo de enrutamiento ni el esquema exacto de cuantización ternaria.

No se publica información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones técnicas concretas más allá de la propia propuesta de overlay MoE ternario. El autor advierte explícitamente que cualquier afirmación técnica de revisiones anteriores de la tarjeta debe considerarse provisional.

## Capacidades

- Generación de texto y razonamiento de tipo multi-paso: los ejemplos del widget incluyen problemas de lógica, acertijos verbales y problemas aritméticos con petición de razonamiento paso a paso.
- Razonamiento matemático básico y resolución de problemas verbales (el widget muestra problemas de trenes, máquinas y widgets y cuadrículas lógicas).
- Soporte multilingüe declarado para 15 idiomas, incluidos español, francés, alemán, portugués, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Orientación a despliegue local y en dispositivos de borde, con etiquetas específicas para Apple Silicon y Mac.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso orquestado: no disponible.
- Capacidades de visión o audio: no disponibles (pipeline declarado únicamente text-generation).
- Modo thinking explícito: no disponible.

## Casos de uso

- Reproducción de investigación: el repositorio se conserva para reproducir experimentos de la línea Outlier previa a v1.8; adecuado para equipos que estudien técnicas de overlay MoE ternario sobre modelos Qwen2.5.
- Evaluación de cuantización ternaria en Apple Silicon: permite medir el comportamiento de un adaptador ternario sobre un base de 32B en hardware Mac, comparando calidad frente al modelo base sin cuantizar.
- Prototipado de asistentes locales con requisitos de eficiencia energética: para escenarios de despliegue en dispositivos con recursos limitados donde la huella de memoria importa más que el rendimiento máximo.
- Pruebas de razonamiento verbal y lógico en pipelines de evaluación interna: los ejemplos de widget (problemas de lógica, problemas verbales) sirven como conjunto mínimo de validación cualitativa.
- Experimentos multilingües controlados: al declarar 15 idiomas, puede usarse para comparar degradación de calidad por idioma frente al Qwen2.5-32B-Instruct original.
- Referencia histórica en documentación técnica: útil para trazar la evolución de la familia Outlier y justificar decisiones de migración a los modelos actuales (Nano 4B, Lite 9B, Quick 26B, Core 27B).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados; el autor indica que proceden de experimentos internos y no de las pruebas de lanzamiento):

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| MMLU | Accuracy 5-shot | 83.1 | No |

No se han publicado en la información disponible resultados de HumanEval, GSM8K, MATH, BBH ni otras evaluaciones estándar. Tampoco se aportan comparaciones directas con el modelo base Qwen2.5-32B-Instruct ni con alternativas de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica huella de memoria ni tamaño efectivo de pesos; el repositorio figura con 0.0 GB, por lo que no es posible estimar el footprint a partir de los metadatos.
- GPU recomendadas: no disponible. Las etiquetas apuntan a Apple Silicon y Mac como plataforma objetivo, pero no se detallan modelos concretos de chip ni requisitos mínimos de memoria unificada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code`; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI. Las etiquetas mencionan MLX en los modelos sucesores, pero no en este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark declarado | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-70B-V3.3 | No disponible (base 32B) | No disponible | MMLU 5-shot: 83.1 (no verificado) | Apache 2.0 | Checkpoint de investigación, sustituido |
| Qwen2.5-32B-Instruct (base) | 32B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Modelo base sobre el que se construye el adaptador |
| Outlier Core 27B (sucesor) | 27B | No disponible | No disponible | No disponible | Tier por defecto actual de la familia Outlier |
| Outlier Nano 4B (sucesor) | 4B | No disponible | No disponible | No disponible | Tier de entrada actual de la familia Outlier |

La comparación cuantitativa con alternativas de la misma categoría (MoE ternarios orientados a edge) no está disponible en la información proporcionada. El propio autor recomienda migrar a los modelos sucesores de la línea v1.8.

## Limitaciones y advertencias

- Modelo sustituido: la model card indica explícitamente que el repositorio está superseded y que no es la descarga recomendada; el tier actual está en outlier.host.
- Checkpoint de investigación: el autor advierte que puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final.
- Benchmarks no verificados: el 83.1 en MMLU 5-shot figura con `verified: false` y el autor lo atribuye a experimentos internos, no a pruebas de lanzamiento.
- Discrepancia de nomenclatura: el nombre "70B" no concuerda con el modelo base de 32B; no se aclara si la cifra se refiere a parámetros totales del MoE, a un conteo agregado o a otra métrica.
- Falta de documentación técnica: no se detallan topología MoE, número de expertos, esquema de enrutamiento, volumen de entrenamiento ni proceso de alineación.
- Riesgo de alucinación: no evaluado en la información disponible; sin datos de calibración ni de tasas de error en dominios abiertos.
- Sesgos conocidos: no documentados por el autor.
- Limitaciones de contexto e idioma: la longitud de contexto no se publica; el rendimiento por idioma de los 15 declarados no está medido.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigación sin garantías de calidad, su idoneidad para producción es cuestionable.
- Repositorio sin pesos visibles: el tamaño de 0.0 GB y la ausencia de ficheros listados impiden confirmar la disponibilidad real de los pesos para descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-70B-V3.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Sucesor Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Sucesor Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Sucesor Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Sucesor Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Sucesor Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX-4bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (MLX-4bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
