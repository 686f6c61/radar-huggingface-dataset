# netprojects/Ternary-Bonsai-8B-mlx-1.75bit

## Resumen

Ternary-Bonsai-8B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) de 1,75 bits por peso del modelo ternario prism-ml/Ternary-Bonsai-8B-mlx-2bit de PrismML, distribuido por netprojects para Apple silicon mediante la herramienta mlx-ternary-pack. No es un modelo nuevo ni un reentrenamiento: los pesos empaquetados son exactamente los originales, solo que codificados a 5 pesos por byte en lugar de los códigos de 2 bits del build de PrismML, lo que reduce el tamaño de descarga un 22 % (1,79 GB frente a 2,30 GB).

El modelo subyacente es un transformer ternario de 8B (Qwen3 como arquitectura de referencia según las etiquetas del Hub) en el que cada peso empaquetado toma los valores -1, 0 o +1 multiplicados por una escala por grupo en fp16. La relevancia de este repack es práctica: permite ejecutar un modelo de ~8B en Macs con memoria unificada modesta manteniendo exactamente la calidad del original, con dos modos de ejecución (small y fast) sobre los mismos ficheros.

El repo ocupa 3,6 GB e incluye el runtime mlx_ternary_pack_model.py, de modo que también se puede cargar con mlx-lm 0.32.2 o superior activando trust-remote-code. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3), pesos ternarios (-1, 0, +1) con escala por grupo en fp16 |
| Parametros totales | 1.727.515.072 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte); el original usa codigos de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con runtime Python incluido (mlx_ternary_pack_model.py) y manifiesto trit-manifest.json con SHA-256 por fichero y tensor |

## Arquitectura y entrenamiento

El modelo es un transformer ternario de 8B parámetros construido por PrismML (serie Bonsai) y etiquetado con qwen3 en el Hub. Cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo almacenada en fp16. El build original de PrismML en MLX guarda esos pesos como códigos de 2 bits; este repack los recodifica a 5 pesos por byte (1,75 bits por peso con la escala fp16), afectando a 254 capas empaquetadas, incluida la capa de embedding del token. Las partes no empaquetadas, como las normas, se conservan tal cual.

No se ha realizado ningún re-cuantizado: los pesos empaquetados son bit a bit idénticos a los originales (0 diferencias verificadas capa por capa) y los primeros 32 tokens en decodificación greedy coincidieron con el modelo original en ambos modos. Por tanto, todas las métricas de calidad del modelo de PrismML aplican sin cambios. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

La innovación técnica del repack es el formato de empaquetado ternario de mlx-ternary-pack y sus dos modos de ejecución sobre los mismos ficheros: `small` (por defecto), que mantiene los pesos empaquetados en memoria (menor uso de memoria; 182 tok/s de decodificación en una prueba corta sobre M5 Max) y `fast`, que desempaqueta a 2 bits estándar de MLX al cargar (velocidad y memoria del 2-bit original; 190 tok/s en la misma prueba).

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento y generación de código heredados del modelo base Qwen3/Bonsai, aunque no se documentan métricas específicas en la información disponible.
- Ejecución en Apple silicon mediante MLX, con servidor compatible con la API de OpenAI (`mlx-ternary-pack server`).
- Dos modos de inferencia (small y fast) seleccionables por variable de entorno o flag.
- Verificación de integridad bit a bit mediante `mlx-ternary-pack verify` y manifiesto SHA-256.
- Compatibilidad con mlx-lm 0.32.2 o superior usando trust-remote-code.
- No se documentan tool calling, function calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el repack reduce la descarga a 1,79 GB y, en modo small, mantiene los pesos empaquetados en memoria, lo que permite cargar un modelo de ~8B en equipos Apple silicon de gama media.
- Servidor local compatible con OpenAI: `mlx-ternary-pack server --port 8080` expone una API OpenAI-compatible para integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Pruebas de calidad reproducibles: al ser bit a bit idéntico al original, sirve para validar pipelines de evaluación comparando resultados con el 2-bit de PrismML sin variaciones por recuantización.
- Despliegue en portátiles para prototipado de asistentes conversacionales: los 182-190 tok/s medidos en M5 Max permiten interacción en tiempo real en local sin GPU dedicada.
- Distribución con menor ancho de banda: el 22 % de reducción de tamaño (1,79 GB frente a 2,30 GB) facilita descargas y despliegues en entornos con conectividad limitada.
- Verificación de cadena de suministro de modelos: el manifiesto trit-manifest.json con SHA-256 por fichero y tensor permite auditar la integridad de los pesos descargados en pipelines de CI.
- Integración en flujos mlx-lm existentes: al incluir el runtime en el repo, se puede cargar con `mlx_lm.generate --trust-remote-code` sin instalar paquetes adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad de decodificación en una prueba corta sobre un M5 Max:

| Metrica | Modo small | Modo fast |
|---|---|---|
| Velocidad de decodificacion | 182 tok/s | 190 tok/s |
| Memoria | Pesos empaquetados en memoria (menor) | Desempaquetado a 2-bit MLX al cargar |
| Equivalencia | 32 primeros tokens greedy identicos al original | 32 primeros tokens greedy identicos al original |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 3,6 GB y los ficheros de pesos 1,79 GB; en modo small el modelo cabe holgadamente en equipos Apple silicon con 8-16 GB de memoria unificada (estimación basada en el tamaño de los pesos, no confirmada por el autor).
- GPU recomendadas: Apple silicon exclusivamente (etiqueta apple-silicon, librería mlx); no hay soporte CUDA documentado.
- Cabe en consumer GPU: no aplica en el sentido habitual; está pensado para Macs con memoria unificada.
- Opciones de despliegue: mlx-ternary-pack (generate, chat, server OpenAI-compatible, verify) y mlx-lm 0.32.2+ con trust-remote-code. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 182 tok/s en modo small y 190 tok/s en modo fast en una prueba corta sobre M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Bits por peso | Tamano de pesos | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-8B-mlx-1.75bit | 1.727.515.072 | 1,75 | 1,79 GB | no disponible | Apache 2.0 | Apple silicon (MLX) |
| prism-ml/Ternary-Bonsai-8B-mlx-2bit | no disponible (modelo base) | 2 | 2,30 GB | no disponible | Apache 2.0 | Apple silicon (MLX) |
| Otros modelos ternarios de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es frente al modelo base de PrismML: mismo contenido de pesos, 22 % menos de tamaño y velocidades de decodificación muy similares (182 frente a 190 tok/s en los modos small y fast). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo para Apple silicon con MLX: no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que impide planificar cargas de trabajo con requisitos de ventana larga o multilingüismo.
- El modo fast desempaqueta a 2 bits al cargar, con lo que se pierde la ventaja de memoria del repack (vuelve al consumo del 2-bit original).
- Al requerir trust-remote-code en mlx-lm, se ejecuta código del repositorio; conviene verificar la integridad con el manifiesto SHA-256 antes de desplegar.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base; al ser un repack bit a bit idéntico, hereda íntegramente los riesgos del original.
- Licencia Apache 2.0: permite uso comercial, pero se mantienen las obligaciones de aviso y atribución del modelo base de PrismML.
- El repositorio tiene muy poca tracción (131 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado más allá de la actualización del mismo día.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-8B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-8B-mlx-2bit
- Herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Autor del repack: https://netprojects.com
