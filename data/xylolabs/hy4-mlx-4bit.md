# Xylolabs/Hy4-MLX-4bit

## Resumen

Hy4 MLX 4-bit es una conversión cuantizada a 4 bits del modelo tencent/Hy4, un transformer de tipo mezcla de expertos (MoE) con 769.907.408.797 parámetros totales y 49.000 millones de parámetros activos, desarrollado originalmente por Tencent. La conversión la firma Xylolabs y está empaquetada en formato MLX para su uso con la librería `mlx-lm` (versión 0.32.2), lo que permite ejecutar el modelo en hardware Apple Silicon con memoria unificada. El repositorio ocupa 456,6 GB, lo que da una idea de la escala: no es un modelo para equipos de consumo convencionales, sino para estaciones de trabajo Mac con 512 GB de memoria unificada.

El modelo resuelve el problema de desplegar un MoE de casi 770.000 millones de parámetros en el ecosistema MLX, algo que hasta ahora requería formatos como GGUF o safetensors en FP16/BF16 con requisitos de VRAM aún mayores. La cuantización a 4 bits reduce el peso a 456,63 GB manteniendo una fidelidad razonable frente a BF16, con una divergencia KL de 0,142528 en WikiText-2 y un acuerdo top-1 del 88,549 %. Existe también una variante de 8 bits de 828,681 GB con mejor fidelidad (KL de 0,038634 y top-1 del 94,118 %).

La relevancia actual radica en que MLX se ha consolidado como el stack de inferencia nativo para Apple Silicon y este tipo de conversiones permite a investigadores y desarrolladores probar modelos de frontera en local sin depender de clústeres de GPU. El modelo conserva la torre de visión y el drafter DFly2 como archivos separados, lo que habilita decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 769.907.408.797 (aproximadamente 770B) |
| Parametros activos | 49B |
| Longitud de contexto | 16K (según la tabla de hardware del model card) |
| Tipos de cuantizacion | 4-bit (este repo) y 8-bit (variante separada) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | MLX safetensors (librería `mlx-lm`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 770.000 millones de parámetros totales de los que se activan 49.000 millones por token, lo que sitúa la ratio de activación en torno al 6,4 %. El modelo base es tencent/Hy4, y esta versión es una cuantización a 4 bits de sus pesos, no un reentrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Tencent y no se reproducen aquí.

La innovación técnica destacable de esta conversión es la inclusión de un drafter DFly2 como archivo separado y de un módulo `speculative_v4` que permite decodificación especulativa en MLX, con estadísticas de aceptación mediante `SpecStats`. El paquete incluye también la torre de visión como archivo independiente, lo que sugiere que el modelo base tiene capacidades multimodales aunque esta conversión se centre en generación de texto. El código `hy_v4.py` incorpora fragmentos de Transformers y de mlx-lm, según se indica en `ORIGINS.md` y `LICENSE.transformers`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-turno con ventana de contexto de 16K tokens.
- Decodificación especulativa mediante el drafter DFly2 incluido, con métricas de aceptación.
- Torre de visión disponible como archivo separado (capacidad multimodal del modelo base, no verificada en esta conversión).
- Servidor compatible con `mlx_lm.server`, lo que permite exponer el modelo vía API.
- Modo chat mediante `mlx_lm.chat`.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Inferencia local en estaciones Mac de gama alta: con 512 GB de memoria unificada y el límite de memoria GPU de macOS elevado, el modelo cabe en un Mac Studio M5 Ultra de 80 núcleos GPU y permite trabajar con un MoE de 770B sin salir del ecosistema Apple.
- Investigación en cuantización: el repositorio publica métricas de divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, chat y held-out), lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización 4-bit en modelos MoE de gran escala.
- Evaluación de decodificación especulativa: el drafter DFly2 y el módulo `speculative_v4` permiten medir tasas de aceptación y ganancia de throughput en MLX, útil para quienes investigan técnicas de aceleración de inferencia.
- Desarrollo de asistentes conversacionales bilingües inglés-chino: el modelo cubre ambos idiomas y mantiene contexto de 16K, adecuado para diálogos multi-turno con historial extenso.
- Prototipado de pipelines de generación de texto en local: mediante `mlx_lm.server` se puede levantar un endpoint compatible con clientes HTTP y probar aplicaciones sin coste de API en la nube.
- Experimentación con modelos multimodales: al incluir la torre de visión como archivo separado, sirve para explorar tareas visión-lenguaje en hardware Apple, aunque la integración no está documentada en detalle.
- Benchmarking de hardware Apple Silicon: la tabla de compatibilidad por memoria unificada (36, 48, 64, 96, 128, 256 y 512 GB) permite planificar despliegues y comparar rendimiento entre configuraciones de Mac Studio.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantización | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 456,63 GB | 0,142528 | 88,549 % | 0,193011 | 90,126 % | 0,066185 | 92,363 % |
| MLX 8-bit | 828,681 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |

No se han publicado resultados de benchmarks de tareas en la información disponible. Tampoco se documentan latencia ni throughput medidos.

## Requisitos de hardware

- VRAM/memoria estimada: 456,63 GB para la variante 4-bit y 828,681 GB para la 8-bit.
- Hardware compatible según la model card: Mac Studio M5 Max (36, 48, 64 y 128 GB de memoria unificada) y Mac Studio M5 Ultra (96, 256 y 512 GB). Solo la configuración de 512 GB con GPU de 80 núcleos puede cargar el archivo de 4 bits, y requiere elevar el límite de memoria GPU de macOS.
- Las configuraciones de 36, 48, 64, 96, 128 y 256 GB aparecen en la tabla sin archivo asignado, es decir, no pueden ejecutar esta conversión.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en Apple Silicon de gama consumer.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code` (comandos `mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFly2 está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Xylolabs/Hy4-MLX-4bit | 770B | 49B | 16K | MLX 4-bit | Tencent Hy License 1.0 | Hugging Face (635 descargas) |
| Xylolabs/Hy4-MLX-8bit | 770B | 49B | 16K | MLX 8-bit | Tencent Hy License 1.0 | Referenciado en la model card |
| tencent/Hy4 (base) | 770B | 49B | no disponible | safetensors (BF16) | Tencent Hy License 1.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~700B con ~50B activos) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay cobertura documentada de castellano ni de otros idiomas.
- La cuantización 4-bit introduce degradación medible: acuerdo top-1 del 88,549 % en WikiText-2 y del 90,126 % en chat frente a BF16, con divergencia KL de hasta 0,193011.
- Requiere hardware muy específico (Mac Studio M5 Ultra de 512 GB) y elevar el límite de memoria GPU de macOS; no es desplegable en GPUs convencionales.
- La licencia Tencent Hy License 1.0 es de tipo "other" y no se detallan aquí sus términos de uso comercial; es imprescindible revisar el archivo `LICENSE` antes de cualquier uso en producción.
- El modelo depende de `--trust-remote-code` y de código personalizado (`hy_v4.py`, `speculative_v4`, `dfly_v4`), lo que implica revisar el código antes de ejecutarlo en entornos sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones específicas de factualidad.
- La torre de visión se distribuye como archivo separado y su integración no está documentada, por lo que las capacidades multimodales no deben darse por garantizadas.
- El repositorio tiene muy poca tracción (1 like, 635 descargas) y fue creado en noviembre de 2026; la comunidad y el soporte son limitados.
- No se documentan salvaguardas, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Licencia: https://huggingface.co/Xylolabs/Hy4-MLX-4bit/blob/main/LICENSE
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfica de divergencia KL: https://huggingface.co/Xylolabs/Hy4-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/Hy4-MLX-4bit/resolve/main/accuracy-top1-dark.png
