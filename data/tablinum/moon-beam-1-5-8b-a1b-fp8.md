# tablinum/Moon-Beam-1.5-8B-A1B-FP8

## Resumen

Moon-Beam 1.5 (8B-A1B) es un modelo de lenguaje de tipo mixture-of-experts (MoE) de pesos abiertos desarrollado por tablinum, publicado como vista previa bajo la etiqueta interna GRPO-R3. Cuenta con 7,89 mil millones de parametros totales y aproximadamente 1.000 millones de parametros activos por token, con una arquitectura hibrida denominada `bailing_hybrid` que combina 18 capas KDA y 6 capas MLA, con 128 expertos enrutados (top-8) mas un experto compartido.

Se distribuye en varias precisiones (BF16, FP8 Block-128, GGUF, MLX) y esta orientado a generacion de texto y uso conversacional en ingles. El modelo incorpora mecanismos propios del autor como RalphLoop (razonamiento iterativo) y Adaptive Swarm (generacion multiple con verificacion en navegador y votacion), ademas de una cabeza MTP en la capa 24 para decodificacion especulativa.

Es relevante ahora porque el ecosistema de MoE pequenos con ~1B de parametros activos permite inferencia rapida en GPU de consumo, y esta build FP8 (8,43 GB) replica exactamente el layout de tensores de `inclusionAI/Ling-3.0-tiny-fp8`, facilitando su integracion en stacks que ya soportan ese formato. La licencia MIT y la disponibilidad de GGUF y MLX amplian las opciones de despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida `bailing_hybrid` (18 capas KDA + 6 capas MLA), 128 expertos enrutados top-8 + 1 experto compartido |
| Parametros totales | 7.893.392.800 (~7,89B) |
| Parametros activos | ~1B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 Block-128 (ue8m0); GGUF desde Q8_0 hasta 1-bit LB3-IQ1_S-Ultra-Healed; MLX 4-bit/8-bit g64 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 Block-128, 9.018 tensores cuantizados, 265 mantenidos sin cuantizar) |

## Arquitectura y entrenamiento

El modelo parte de Moon-Beam 1.0 (`merged-r2`) y se reconstruye como una MoE hibrida: 24 capas en total, combinando mecanismos KDA (atención de estado lineal, presumiblemente variante de delta attention) y MLA (multi-head latent attention), con 128 expertos enrutados y top-8 activos mas un experto compartido. Esta configuracion permite ~1B de parametros activos por token sobre 7,89B totales, reduciendo coste de inferencia respecto a un denso de tamaño equivalente.

El entrenamiento incluye una fase de RL con GRPO (etiqueta `GRPO-R3`) orientada a razonamiento y a los modos de uso declarados por el autor: `RalphLoop` (bucle iterativo de razonamiento con auto-verificacion a 2K) y `AdaptiveSwarm` (generacion de multiples candidatos, comprobaciones en navegador y votacion). La build FP8 usa cuantizacion por bloques de 128 con escala ue8m0, manteniendo 265 tensores en precision original para preservar estabilidad numerica. Se ha añadido una cabeza MTP (multi-token prediction) en la capa 24 para decodificacion especulativa (0,55 GB de draft head en GGUF).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y matematicas con modo de razonamiento iterativo (RalphLoop): el autor reporta una mediana de 617 tokens por respuesta frente a 894 en Moon-Beam 1.
- Modo Adaptive Swarm: genera varios candidatos, ejecuta comprobaciones y vota para elegir el resultado (evidenciado en la demo de generacion de codigo web de Orbit Editions).
- Generacion de codigo funcional (HTML/JS en la demo) con verificacion automatica en navegador.
- Decodificacion especulativa mediante MTP en capa 24 para reducir latencia.
- Cuantizacion agresiva escalonada (hasta 1-bit "healed") mediante Lite-Beam v3.
- No se documentan capacidades de vision, audio ni tool calling/función calling en la informacion disponible.
- Soporte multilingue limitado al ingles segun metadatos.

## Casos de uso

- Prototipado web asistido: en la demo del autor, Moon-Beam 1.5 genero una pagina de e-commerce funcional (tres productos, navegacion y precios) en 22,6 s con una sola pasada sobre GGUF Q4_K_M en una RTX 4050 Laptop. Es adecuado para tareas de generacion de codigo frontend de alcance medio con verificacion automatizada.
- Generacion de codigo con bucle de verificacion (Adaptive Swarm): ejecutar varios candidatos, comprobarlos en navegador y votar reduce fallos como el crash en el tercer clic observado en la demo. Aplicable a pipelines de CI/CD donde se necesite robustez frente a errores logicos.
- Razonamiento matematico por lotes: con GRPO-R3 y RalphLoop se evalua en MATH-500, AIME 24/26 y GPQA Diamond; util para tareas de resolucion numerica donde se prefiera autoverificacion a una sola pasada.
- Despliegue en portatiles con GPU de 6-8 GB: la build FP8 (8,43 GB) o las variantes GGUF Q4_K_M / MLX 4-bit (~4,93 GB) permiten inferencia local en hardware de consumo, algo relevante para desarrollo sin acceso a GPU de centro de datos.
- Inferencia de baja latencia en produccion ligera: con ~1B activos y decodificacion especulativa MTP, la relacion coste/calidad es favorable en escenarios de generacion corta en ingles.
- Integracion en stacks que ya usan `Ling-3.0-tiny-fp8`: el layout identico de tensores (0 tensores faltantes o extra) permite reutilizar kernels y configuraciones existentes sin adaptar codigo.
- Servicios conversacionales en ingles sobre hardware compacto: por su tamano activo reducido y disponibilidad en MLX y GGUF, encaja en asistentes locales para macOS o entornos con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona la evaluacion en MATH-500, AIME 24/26, GPQA Diamond, RLVR RalphLoop y W2-Hard, pero no incluye cifras; y el unico dato cuantitativo reportado es la reduccion de tokens por respuesta (mediana de 617 frente a 894 en Moon-Beam 1) y tiempos de demo en hardware concreto.

## Requisitos de hardware

- VRAM para FP8 Block-128: ~8,43 GB de pesos; con KV cache y overhead de ejecucion, alrededor de 10-11 GB (estimacion orientativa).
- VRAM para GGUF: desde 2,57 GB (Uint1/LB3-IQ1_S-Ultra-Healed) hasta 15,80 GB (Q8_0); Q4_K_M ~4,5-5 GB es la opcion mas equilibrada para GPU de consumo.
- VRAM para MLX: 4,93 GB (4-bit/8-bit mix) o 8,88 GB (8-bit completo), orientado a Apple Silicon.
- GPU recomendadas: A100/H100 para FP8 nativo y mayor throughput; RTX 4090 para FP8/GGUF con holgura; RTX 4050 Laptop validada en la demo con Q4_K_M (verificado por el autor).
- Cabe en consumer GPU: si, en GPUs de 8-12 GB con GGUF Q4/Q5 o FP8 con margen; en Apple Silicon con MLX.
- Despliegue: llama.cpp (b13368 citado en la demo), MLX, y presumiblemente vLLM/TGI para BF16/FP8 (no confirmado en la informacion disponible).
- Latencia: 22,6 s por generacion completa de una pagina en una sola pasada con Q4_K_M, llama.cpp, Q4_0 KV cache y temperatura 1,0 en RTX 4050 Laptop; 103,8 s con Adaptive Swarm (5 candidatos, comprobaciones y votacion). Throughput en tok/s no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Formatos | Rendimiento |
|---|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B (FP8) | 7,89B / ~1B (MoE) | no disponible | MIT | safetensors FP8, GGUF, MLX, BF16 | reducer tokens por respuesta vs Moon-Beam 1; sin cifras de benchmark |
| inclusionAI/Ling-3.0-tiny-fp8 | no disponible | no disponible | no disponible | FP8 Block-128 (layout compartido) | no disponible |
| Moon-Beam 1.0 8B-A1B (`merged-r2`) | 8B / ~1B (MoE, base de la 1.5) | no disponible | no disponible | BF16 | base de partida; 894 tokens medianos vs 617 de 1.5 |
| Moon-Beam 1.5 GGUF (variantes) | mismos que base | no disponible | MIT | GGUF (2,57–15,80 GB) | misma arquitectura, distinta cuantizacion |

## Limitaciones y advertencias

- Es una vista previa (Preview, GRPO-R3): el autor no la presenta como version estable; puede haber cambios de comportamiento y regresiones entre builds.
- Los benchmarks citados en la model card (MATH-500, AIME, GPQA Diamond) no incluyen cifras publicas; no se puede validar su rendimiento frente a modelos equivalentes con datos externos.
- Solo soporta ingles; no se documenta cobertura multilingue.
- No se documenta tool calling, function calling ni capacidades de vision/audio, lo que limita su uso en pipelines agente con herramientas.
- Riesgo de alucinacion: como todo LLM generativo, sin datos de calibracion ni evaluaciones de factualidad publicadas.
- Sesgos: no hay informacion sobre composicion del dataset de entrenamiento ni evaluaciones de sesgo.
- La cuantizacion FP8 exige hardware con soporte FP8 eficiente (H100/B200 o equivalentes) para rendimiento optimo; en GPUs consumer el ahorro es de memoria pero no necesariamente de velocidad.
- Las variantes 1-bit "healed" (LB3-IQ1_S) sacrifican calidad por tamanio; solo validadas con una "public hold test" segun el autor, sin metricas detalladas.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero al ser un modelo de vista previa conviene fijar version por hash de revision antes de produccion.
- El repo esta alojado bajo el espacio tablinum; el estado del proyecto depende de un autor individual, con solo 61 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo (FP8): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Modelo base (BF16): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Modelo GGUF: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Modelo MLX (4b/8b): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Modelo MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Moon-Beam 1.0 (`merged-r2`): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build de referencia Ling-3.0-tiny-fp8: https://huggingface.co/inclusionAI/Ling-3.0-tiny-fp8
- Demo Orbit Editions (MP4): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions.mp4
- CSV de votacion Orbit Editions: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions-votes.csv
