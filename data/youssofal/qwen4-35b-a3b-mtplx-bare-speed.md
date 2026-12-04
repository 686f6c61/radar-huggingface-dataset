# Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed

## Resumen

Qwen4-35B-A3B-MTPLX-Bare-Speed es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario Youssofal para su uso con MTPLX v3, un runtime de inferencia nativo para Apple Silicon. El modelo base es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, ventana de contexto nativa de 1.048.576 tokens y torre de vision multimodal completa. Esta variante concreta prioriza velocidad y huella de memoria minima: cuantiza los expertos enrutados a 4 bits (grupo 64) y mantiene en 8 bits las rutas criticas para la precision (embeddings, LM head, atencion QSA, routers, expertos compartidos), con la torre de vision intacta en BF16.

El empaquetado incluye ademas una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla n-gram de 20.000 millones de parametros (11,92 GiB) que se transmite desde SSD en Macs de 24-48 GB o reside en GPU en equipos de 64 GB o mas. El objetivo declarado es ejecutar Qwen 4 en Macs de 32 GB o superiores con la mayor velocidad posible, aceptando una divergencia KL media de 0,04495 frente al BF16 original y un 94,53% de coincidencia top-1 en modo greedy.

Es relevante porque ejemplifica una tendencia practica: la cuantizacion agresiva selectiva combinada con decodificacion especulativa y offloading a SSD para hacer viable un modelo MoE de 35B con vision y contexto de 1M en hardware de consumo Apple. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion QSA (Qwen Sparse Attention), GDN y cabeza MTP especulativa; vision encoder multimodal |
| Parametros totales | 35.000 millones (nominal); 6.441.882.003 tensores reales en safetensors del repo cuantizado |
| Parametros activos | 3.000 millones (8 de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4-bit affine g64 (expertos enrutados, proyecciones GDN), 8-bit affine g64 (embeddings, LM head, QSA q/k/v/o, routers, expertos compartidos), BF16 (torre de vision, normas, hiperconexiones, recurrencia GDN), 4-bit g32 (cabeza MTP y tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-vision.safetensors, mtp.safetensors, ngram-table.safetensors), libreria mtplx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados de los que se activan 8 por token, lo que da 3.000 millones de parametros activos sobre 35.000 millones totales. Incorpora Qwen Sparse Attention (QSA) con indexadores dedicados, proyecciones GDN (probablemente una variante de atencion lineal o recurrente) y una cabeza nativa de prediccion multi-token (MTP) de 2.000 millones de parametros para decodificacion especulativa. La ventana de contexto nativa es de 1.048.576 tokens y el modelo incluye un encoder de vision completo para tareas image-text-to-text.

El empaquetado de Youssofal no reentrena el modelo: aplica cuantizacion selectiva por capas. Los expertos enrutados y las proyecciones de entrada GDN van a 4 bits affine con grupo 64; las rutas sensibles a la precision (embed_tokens, lm_head, proyecciones q/k/v/o de QSA, salida GDN, expertos compartidos, routers e indexadores QSA) se promueven a 8 bits g64; y las normas, hiperconexiones y los 333 tensores de la torre de vision permanecen en BF16. La cabeza MTP se cuantiza a 4 bits g32. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Comprension de imagenes y respuesta image-text-to-text mediante la torre de vision BF16 completa (333 tensores verificados).
- Decodificacion especulativa nativa con cabeza MTP, con una tasa de aceptacion medida del 44,3% (temperature=1.0, top_p=0.95, top_k=20) y del 42,8% en greedy.
- Razonamiento de codigo: la model card cita una tarea de codigo de 768 tokens como referencia de la aceptacion MTP.
- Capacidades MoE con 8 expertos activos de 256, lo que permite throughput alto con coste computacional por token reducido.
- Integracion con el runtime MTPLX v3 (servidor local `mtplx serve`), pensado para agentes y asistentes locales.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en Mac: con 3.000 millones de parametros activos y decodificacion especulativa MTP, el modelo puede autocompletar y razonar sobre fragmentos de codigo en un MacBook Pro de 32 GB sin conexion, manteniendo el contexto del repositorio gracias a la ventana de 1M tokens.
- Analisis de documentos largos con imagenes: la combinacion de contexto de 1M tokens y torre de vision BF16 permite procesar informes, facturas escaneadas o capturas de pantalla junto con su texto en una sola pasada, util para extraccion de datos y resumenes.
- Agente de escritorio automatizado: el runtime MTPLX v3 y la cabeza MTP estan orientados a servir modelos locales para agentes (etiquetas del repo: opencode, pi, hermes), lo que encaja con tareas de automatizacion de escritorio y edicion de archivos.
- Chat de atencion al cliente en local: conversaciones multi-turno con historial largo (hasta 1M tokens) sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado de pipelines multimodales: investigadores pueden validar flujos image-text-to-text en Apple Silicon antes de escalar a GPUs, con la ventaja de que la torre de vision no esta cuantizada.
- Inferencia en Mac Studio de 128 GB: la tabla n-gram de 20B reside en GPU automaticamente, lo que maximiza la velocidad de decodificacion especulativa para cargas de generacion sostenida.
- Educacion y demos offline: el modelo cabe en Macs de 32 GB con 21 GiB de pesos residentes, lo que permite talleres y demos sin infraestructura cloud.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Solo reporta metricas de fidelidad de cuantizacion y de aceptacion especulativa:

| Metrica | Resultado |
|---|---|
| KL media (BF16 vs cuantizado) | 0,04495 |
| KL mediana | 0,000115 |
| Coincidencia top-1 (greedy) | 94,53% |
| Aceptacion MTP (temperature=1.0, top_p=0.95, top_k=20) | 44,3% (417/941) |
| Aceptacion MTP (greedy, temperature=0.0) | 42,8% (416/972) |
| Verificacion torre de vision | PASS (333/333 tensores BF16) |
| Contexto nativo | 1.048.576 tokens |

Comparativa interna de packs (misma base, distinta cuantizacion):

| Pack | Pesos residentes | KL media | Top-1 |
|---|---|---|---|
| Bare Speed (este) | 21,0 GiB (+11,9 GiB PLE) | 0,04495 | 94,53% |
| Optimized Speed | 22,9 GiB (+11,9 GiB PLE) | 0,02937 | 96,48% |
| Optimized Quality | 36,7 GiB (+11,9 GiB PLE) | 0,01542 | 97,27% |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o superior; 128 GB o mas ejecuta la tabla n-gram de 20B en GPU de forma automatica.
- Pesos residentes: 21,00 GiB (19,64 GiB cuerpo + 0,83 GiB vision + 0,53 GiB MTP); la tabla n-gram (11,92 GiB) se transmite desde SSD en Macs de 24-48 GB.
- Descarga total: 32,95 GiB.
- GPU: exclusivamente Apple Silicon (M3, M4, M5, M5 Max, MacBook Pro, Mac Studio) segun los tags y la model card; no se menciona soporte para NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo Apple: si, en Macs de 32 GB o mas.
- Despliegue: runtime MTPLX v3 (`pip install -U mtplx`, `mtplx serve --model ...`) o la app de Mac de mtplx.com. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que los benchmarks finales de velocidad se publicaran con el lanzamiento de MTPLX v3. Las mediciones existentes se hicieron en un M5 Max de 128 GB con ventiladores al maximo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Bare-Speed (este) | 35B (MoE) | 3B | 1M | Apache 2.0 | Hugging Face, runtime MTPLX v3 |
| Qwen4-35B-A3B Optimized Speed (mismo autor) | 35B (MoE) | 3B | 1M | Apache 2.0 | Hugging Face, MTPLX v3 |
| Qwen4-35B-A3B Optimized Quality (mismo autor) | 35B (MoE) | 3B | 1M | Apache 2.0 | Hugging Face, MTPLX v3 |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B (MoE) | 3B | 1M | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros fabricantes con caracteristicas equivalentes (MoE 35B/3B activos, contexto 1M, vision) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad respecto al BF16: 94,53% de coincidencia top-1 y KL media de 0,04495; puede afectar a tareas sensibles a la precision como matematicas o codigo complejo.
- Dependencia exclusiva del runtime MTPLX v3, aun no lanzado en el momento de publicacion del repo (la model card indica "Coming in MTPLX v3"); no hay soporte para vLLM, llama.cpp ni Ollama.
- Limitado a Apple Silicon; no se puede desplegar en GPUs NVIDIA o AMD segun la informacion disponible.
- La tabla n-gram de 20B requiere streaming desde SSD en Macs de 24-48 GB, lo que puede introducir latencia adicional y desgaste del almacenamiento.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a los modelos generativos.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un empaquetado de terceros, no oficial de Qwen, por lo que la garantia de mantenimiento es limitada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la model card upstream (`README-upstream-qwen.md`) para condiciones adicionales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Pack hermano Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Runtime MTPLX: https://mtplx.com
