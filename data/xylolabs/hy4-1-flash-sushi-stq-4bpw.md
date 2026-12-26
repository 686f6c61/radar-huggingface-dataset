# Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw

## Resumen

Hy4.1-flash-Sushi-STQ-4bpw es un paquete cuantizado a 4 bits por peso (4 bpw) del modelo multimodal Hy4.1-flash de Tencent, publicado por Xylolabs en formato Sushi. El modelo base es un Mixture-of-Experts de 220 000 millones de parámetros totales (155 500 millones excluyendo Engram, ViT y el drafter DFly2.1), con solo 12 000 millones de parámetros activos por token, que acepta entradas de texto e imagen y genera texto con una ventana de contexto de hasta 1 millón de tokens.

La relevancia de esta ficha radica en que reduce el requisito de memoria del modelo original mediante cuantización de 8 bits y pesos de 4 bpw, manteniendo una divergencia KL de 0,0178 frente a los pesos BF16 de Tencent en las respuestas propias. El paquete incluye los pesos de visión y el drafter DFly2.1 para decodificación especulativa, y ocupa 146,0 GB en disco, de los cuales 64,7 GB corresponden a las tablas SSD Engram.

El modelo está orientado a cargas de trabajo de conocimiento cotidiano, desarrollo frontend y uso de ordenador (computer use), con soporte para inglés y chino. Su licencia es la Tencent Hy License, versión 1.0, que impone restricciones de uso comercial que deben revisarse antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida (IndexPool + SWA 1:3), LatentMoE y N-gram embedding (Engram) |
| Parametros totales | 220 000 millones (155 500 millones excluyendo Engram, ViT y DFly2.1) |
| Parametros activos | 12 000 millones por token |
| Longitud de contexto | Hasta 1 000 000 tokens |
| Tipos de cuantizacion | STQ a 4 bits por peso (4 bpw); etiquetado como 8-bit en los tags |
| Idiomas soportados | Inglés y chino |
| Licencia | Tencent Hy License, versión 1.0 (license: other) |
| Formato de pesos | safetensors (pack Sushi) |

## Arquitectura y entrenamiento

El backbone de lenguaje de Hy4.1-flash consta de 42 capas: una capa densa de feed-forward y 41 capas MoE, con Hyper-Connections de identidad (iHC) para el flujo de información entre capas. La atención es híbrida, intercalando atención dispersa (IndexPool) y atención de ventana deslizante (SWA) en proporción 1:3. En LatentMoE, los expertos enrutados operan en un espacio latente de menor dimensión: cada token activa 16 de 512 expertos enrutados, además de un experto compartido. El backbone se complementa con representaciones aprendidas de bigramas y trigramas (Engram), recuperadas mediante búsquedas hash multi-cabeza.

El codificador visual está adaptado de SigLIP2-So400m-Patch16-Res512 y se conecta al backbone mediante un proyector MLP. Además, el modelo incorpora un drafter integrado de 5 capas, DFly2.1 (850 millones de parámetros), que reutiliza la caché KV y los índices dispersos del modelo objetivo para decodificación especulativa de contexto largo a coste constante y bajo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de texto e imagen.
- Soporte de conversaciones multi-turno y modo de razonamiento (etiquetas think), según los benchmarks de KL en la categoría Thinking.
- Desarrollo frontend: el modelo base destaca en tareas de programación de interfaz según la model card.
- Computer use: uso de ordenador y automatización de interacciones con aplicaciones.
- Conocimiento cotidiano para tareas de trabajo de conocimiento (everyday knowledge work).
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante el drafter DFly2.1 integrado.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1 millón de tokens, lo que permite incluir historiales largos o documentación de producto sin truncar.
- Generación de código frontend en producción: el modelo base está optimizado para desarrollo frontend y puede integrarse en pipelines de revisión o generación de componentes.
- Automatización de computer use: tareas que requieren interpretar capturas de pantalla y actuar sobre interfaces, aprovechando la entrada de imagen nativa.
- Análisis de documentos con imágenes: extracción y razonamiento sobre documentos escaneados o gráficos, combinando el codificador SigLIP2 con el backbone de lenguaje.
- Copilotos de conocimiento empresarial: consultas sobre documentación interna en inglés o chino con ventanas de contexto extensas.
- Despliegue en entornos con memoria limitada: la cuantización a 4 bpw permite ejecutar el modelo con 146 GB de almacenamiento y desprender las tablas Engram de 64,7 GB a SSD, reduciendo la VRAM necesaria.
- Razonamiento con decodificación especulativa: cargas de contexto largo donde el drafter DFly2.1 reduce la latencia sin requerir memoria adicional significativa.

## Benchmarks y rendimiento

La model card publica una tabla de divergencia KL frente a los pesos BF16 de Tencent (menor es mejor) para packs de 4 bpw de 146,0 GB:

| Pack | Tamaño | KL, propias respuestas | KL, WikiText-2 | KL, held-out | KL, thinking | Top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4 bpw | 146,0 GB | 0,0178 | 0,0337 | 0,0330 | 0,0178 | 95,74 |
| beamster 4 bpw | 146,0 GB | **0,0157** | **0,0282** | **0,0305** | **0,0144** | **95,95** |
| ashe-wb 4 bpw | 146,0 GB | 0,0273 | 0,0381 | 0,0391 | 0,0261 | 95,10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 146,0 GB para el pack completo, de los cuales 64,7 GB corresponden a las tablas SSD Engram.
- VRAM estimada: no disponible; los parámetros activos de 12 000 millones sugieren un perfil de inferencia MoE, pero la información proporcionada advierte de que el recuento de parámetros no está verificado y no permite inferir el tamaño de los pesos ni la VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el tamaño del pack de 146 GB excede la VRAM de tarjetas de consumo habituales, aunque las tablas Engram pueden residir en SSD.
- Opciones de despliegue: Sushi v2.0.0-preview2 (runtime propio del pack); el modelo base soporta vLLM, SGLang y Transformers según su model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño del pack | Parámetros | Contexto | KL frente a BF16 | Licencia |
|---|---:|---|---:|---:|---|
| Xylolabs Hy4.1-flash 4 bpw | 146,0 GB | 220B totales / 12B activos | 1M | 0,0178 (propias respuestas) | Tencent Hy License 1.0 |
| beamster Hy4.1-flash 4 bpw | 146,0 GB | 220B totales / 12B activos | 1M | 0,0157 (propias respuestas) | Tencent Hy License 1.0 |
| ashe-wb Hy4.1-flash 4 bpw | 146,0 GB | 220B totales / 12B activos | 1M | 0,0273 (propias respuestas) | Tencent Hy License 1.0 |

Los tres modelos comparados son packs cuantizados del mismo modelo base, por lo que las diferencias se limitan a la fidelidad de la cuantización. En esta comparativa, el pack de beamster obtiene la mejor KL media, seguido de Xylolabs y, en último lugar, ashe-wb.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el pack cuantizadose desvía de los pesos BF16 (KL media de 0,0178 en respuestas propias), por lo que puede introducir errores adicionales respecto al modelo original.
- Idiomas: solo inglés y chino; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Licencia: la Tencent Hy License, versión 1.0, impone restricciones que deben revisarse antes de uso comercial; el pack añade el NOTICE del autor.
- Producción: el runtime Sushi v2.0.0-preview2 está en versión previa, por lo que no se recomienda su uso en entornos de producción sin validación previa.
- El recuento de parámetros de la información proporcionada está sin verificar; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- El pack requiere 146,0 GB de almacenamiento y utiliza 64,7 GB en tablas SSD Engram, lo que condiciona el despliegue en máquinas con almacenamiento rápido.

## Enlaces

- [Hugging Face: Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw](https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Repositorio GitHub de Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Sushi v2.0.0-preview2](https://github.com/beamivalice/sushi/releases/tag/v2.0.0-preview2)
- [Documentación de Sushi: Engram settings](https://github.com/beamivalice/sushi/blob/6be1b1a7e1c108a7e3c2ab96357de63ccc53f5b2/docs/usage.md#engram-settings)
- [Web oficial de Hy4.1-flash](https://hy.tencent.ai/research/hy4-flash)
- [GitHub de Tencent Hunyuan Hy4.1-flash](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- [README en chino del modelo base](https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md)
- [ModelScope del modelo base](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)
- [AtomGit del modelo base](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash)
