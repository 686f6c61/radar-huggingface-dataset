# Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-8bit es una cuantización de 8 bits para Apple Silicon (formato MLX) del modelo base adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs. El modelo base es un transformer de tipo qwen3 con 4.022.468.096 parámetros (aproximadamente 4B), orientado a generación de texto y conversación. Esta versión concreta no es un modelo nuevo: es una conversión de pesos a 8 bits con calibración afinada para el runtime MLX de Apple, pensada para ejecutarse en Macs con memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B en hardware de consumo Apple (desde 16 GB de memoria unificada) manteniendo una fidelidad muy alta respecto al modelo de referencia en BF16: según la model card, la divergencia KL media frente a la referencia es de 0,001425 en WikiText-2 y la coincidencia top-1 es del 97,81 %. El contexto declarado en la tabla de hardware es de 32K tokens.

La licencia es Apache 2.0 y el repositorio ocupa 4,3 GB. Se publica junto a una variante de 4 bits mixta (4/6/8 bits con calibración OBS) del mismo autor. No hay información publicada sobre idiomas soportados, datos de entrenamiento ni benchmarks de tareas en la información disponible; esta ficha se limita a lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo qwen3 (según tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afín con grupo de tamaño 64 (g=64), normas/escalas/sesgos en BF16; existe variante 4 bits mixta 4/6/8 bits con OBS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia qwen3, según la etiqueta `qwen3` del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco consta si incorpora innovaciones como decodificación especulativa o atención lineal.

Lo que sí está documentado es el proceso de cuantización: la versión de 8 bits usa cuantización afín de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. La model card menciona además que la variante de 4 bits emplea calibración Hessian OBS (4/6/8 bits mixtos), y que la evaluación de fidelidad se hizo comparando la divergencia KL media y la coincidencia top-1 frente a la referencia en BF16 sobre WikiText-2 y prosa reservada. No se detalla el procedimiento de calibración de la versión de 8 bits más allá de esos parámetros.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`.
- Razonamiento y código: no hay información específica en la model card; las capacidades heredadas del modelo base qwen3 no están documentadas en esta ficha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local en Apple Silicon: capacidad operativa destacada, con binario `mlx_lm` y contexto de 32K.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 16 GB o más de memoria unificada, sin depender de servicios en la nube y con licencia Apache 2.0.
- Prototipado rápido en portátiles Apple: con `mlx_lm.generate` se puede lanzar el modelo en un MacBook Air o Mac mini de 16 GB, lo que facilita iterar sobre prompts y flujos conversacionales antes de pasar a producción.
- Generación de texto en aplicaciones de escritorio: integrable en apps macOS mediante la librería MLX, con un peso de 4,27 GB que cabe en el disco y en memoria de equipos de gama media.
- Privacidad de datos en entornos sensibles: al ejecutarse íntegramente en local, es adecuado para procesar texto que no puede salir del dispositivo (documentación interna, borradores, notas).
- Evaluación de cuantizaciones: sirve como referencia práctica para comparar la fidelidad de 8 bits frente a la variante de 4 bits del mismo autor (KL de 0,0014 frente a 0,0503 en WikiText-2) en un pipeline real.
- Base para fine-tuning o experimentación: al estar en safetensors y con licencia permisiva, puede servir como punto de partida para adaptaciones ligeras en MLX, aunque no se documenta soporte oficial de entrenamiento.
- Despliegue en estaciones de trabajo Mac Studio: con 64 GB o más se puede mantener el modelo cargado junto a otras herramientas, con contexto completo de 32K.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de la cuantización frente a la referencia en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (8-bit affine g=64, BF16 normas/escalas/sesgos) | 4,27 GB | 0,001425 | 97,81 % | 0,001437 | 98,25 % |
| MLX 4-bit OBS (4/6/8-bit mixto affine g=64, BF16 normas/escalas/sesgos) | 2,32 GB | 0,050297 | 88,89 % | 0,055977 | 89,49 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 4,3 GB y la model card indica que la variante de 8 bits cabe desde 16 GB de memoria unificada en MacBook Air o Mac mini.
- GPU recomendadas: no aplica GPU discreta; el runtime es MLX sobre Apple Silicon (M-series). La model card lista MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- Cabe en hardware de consumo: sí, en cualquier Mac Apple Silicon con al menos 16 GB de memoria unificada, con contexto de 32K según la tabla del autor.
- Opciones de despliegue: `mlx_lm.generate` (comando documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser formato MLX, el despliegue está ligado al ecosistema Apple.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-8bit | 4,02B | 32K | MLX safetensors 8-bit | Apache 2.0 | Fidelidad KL 0,0014 frente a BF16 |
| Sophon-Realtime-4B-Flash-MLX-4bit (mismo autor) | 4,02B | 32K | MLX safetensors 4/6/8-bit mixto | Apache 2.0 | 2,32 GB; KL 0,0503, top-1 88,89 % |
| adventists-ai/Sophon-Realtime-4B-Flash (base) | 4,02B | No disponible | safetensors (BF16) | Apache 2.0 | Referencia de fidelidad; sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al no publicarse la composición del dataset de entrenamiento, no se puede evaluar el sesgo del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de veracidad para este modelo.
- Limitaciones de contexto o idioma: el contexto declarado es de 32K, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales antes de redistribuir.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA ni a CPU genérica sin conversión.
- Fidelidad de la cuantización: aunque la coincidencia top-1 es del 97,81 % en WikiText-2, existe una divergencia residual frente a BF16 que puede acumularse en generaciones largas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye información sobre evaluación en tareas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
