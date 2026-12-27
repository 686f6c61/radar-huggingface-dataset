# netprojects/Ternary-Bonsai-4B-mlx-1.75bit

## Resumen

Ternary-Bonsai-4B-mlx-1.75bit es un reempaquetado sin pérdida de los pesos ternarios de prism-ml/Ternary-Bonsai-4B-mlx-2bit (revisión e1374ad6) para Apple Silicon, distribuido por NetProjects y ejecutable con la librería mlx-ternary-pack. Cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo; el modelo original lo almacena en códigos de 2 bits y este reempaquetado guarda 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16), lo que reduce la descarga un 22 % (0,88 GB frente a 1,13 GB) sin recuantizar nada.

El modelo se enmarca dentro de la familia Qwen3 (tag qwen3 en el Hub) y su ficha de Hub declara 848.499.916 parámetros de pesos completos en el repositorio de safetensors, con licencia Apache 2.0 y pipeline text-generation. Es relevante ahora porque permite ejecutar un modelo ternario de 4B en portátiles y equipos Apple Silicon con un consumo de memoria muy contenido, manteniendo bit a bit los pesos originales y ofreciendo tres modos de ejecución (small, fast y stock) según el equilibrio memoria/fidelidad deseado.

La ficha del modelo no documenta detalles de entrenamiento, ventana de contexto ni idiomas; toda la información funcional procede de la model card del repack y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (tag qwen3) con pesos ternarios (-1, 0, +1) y escala por grupo |
| Parametros totales | 848.499.916 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria a 1,75 bits por peso (5 pesos por byte, mas escala fp16 por grupo); empaquetado mlx-ternary-pack sobre el build 2-bit de PrismML; 8-bit en tags del Hub |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 253 capas empaquetadas incluyendo la token embedding, archivos de pesos de 0,88 GB (repositorio de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3 cuyos pesos han sido cuantizados a valores ternarios: cada peso empaquetado toma el valor -1, 0 o +1 multiplicado por una escala específica de grupo. El build original de PrismML almacena esos pesos como códigos de 2 bits en MLX; este repack aplica el formato de empaquetado de mlx-ternary-pack, que almacena 5 pesos por byte (1,75 bits por peso contando la escala fp16 del grupo). El repack no recuantiza: las capas empaquetadas (253, incluida la token embedding) son exactamente las del modelo original y se verificaron bit a bit sin diferencias; los demás componentes, como las capas de normalización, se conservan tal cual.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procedimientos de RLHF o DPO en la ficha disponible. Las innovaciones técnicas documentadas son propias del formato de ejecución: empaquetado ternario de 1,75 bits, tres modos de carga (small mantiene los pesos empaquetados en memoria; fast desempaqueta a 2 bits sin offset y usa kernels propios; stock emplea las capas 2-bit nativas de MLX para reproducir exactamente la salida del build original) y verificación mediante un manifiesto SHA-256 de archivos y tensores (trit-manifest.json).

## Capacidades

- Generación de texto y conversación en pipeline text-generation, con el tag conversational en el Hub.
- Ejecución en modo generación, chat y servidor con API compatible con OpenAI mediante mlx-ternary-pack.
- Tres modos de ejecución intercambiables sobre los mismos archivos: small (mínima memoria), fast (memoria comparable al build 2-bit) y stock (salida idéntica al build 2-bit de MLX).
- Compatibilidad con mlx-lm 0.32.2 o superior permitiendo código del checkpoint (--trust-remote-code), ya que el repositorio incluye mlx_ternary_pack_model.py.
- Verificación de integridad del descargado bit a bit frente al original con mlx-ternary-pack verify.
- Capacidades avanzadas (razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo ocupa 0,88 GB de pesos, por lo que puede ejecutarse en portátiles Mac con memoria unificada estándar mediante mlx-lm o mlx-ternary-pack, sin necesidad de GPU dedicada.
- Servidor de chat compatible con OpenAI en local: `mlx-ternary-pack server --port 8080` expone una API OpenAI-compatible para integrar el modelo en aplicaciones de escritorio o prototipos que ya consuman ese formato de API.
- Pruebas de ingeniería de modelos ternarios: el repack permite evaluar el impacto del empaquetado a 1,75 bits frente al build 2-bit de PrismML usando el modo stock como referencia exacta y los modos small/fast para medir el ahorro de memoria.
- Prototipado de aplicaciones conversacionales offline: con el modo chat de mlx-ternary-pack se pueden construir asistentes locales para entornos sin conexión o con requisitos de privacidad donde los datos no deben salir del equipo.
- Verificación de integridad en pipelines de distribución: el manifiesto trit-manifest.json con SHA-256 por archivo y tensor y el comando verify permiten auditar la reproducibilidad del modelo tras la descarga o el espejado en infraestructura interna.
- Benchmarking de decodificación en hardware de Apple: comparando los modos small, fast y stock se puede medir el compromiso entre consumo de memoria, velocidad y fidelidad numérica del kernel ternario propietario frente a las capas 2-bit nativas de MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la calidad es idéntica a la del modelo original prism-ml/Ternary-Bonsai-4B-mlx-2bit, ya que el empaquetado no recuantiza los pesos, y que los primeros 32 tokens greedy coincidieron con el original en la comprobación realizada; no se aportan cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 0,88 GB en disco y en el modo small se mantienen empaquetados en memoria, por lo que es el modo con menor requisito de memoria; el modo fast usa aproximadamente la memoria del build 2-bit (1,13 GB de pesos en disco).
- GPU recomendadas: exclusivamente Apple Silicon, ya que el formato utiliza MLX y el kernel mlx-ternary-pack; no disponibilidad documentada para GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada, al ocupar menos de 1 GB en pesos; no está documentado para GPUs de consumo como las RTX.
- Opciones de despliegue: mlx-lm 0.32.2 o superior con --trust-remote-code, mlx-ternary-pack (comandos generate, chat, server y verify) y servidor OpenAI-compatible integrado en mlx-ternary-pack.
- Latencia y throughput: no disponibles; la model card advierte que los modos small y fast suman en distinto orden que las capas 2-bit de MLX y pueden elegir otra palabra cuando dos están prácticamente empatadas en respuestas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-4B-mlx-1.75bit | 848.499.916 (pesos completos en metadatos) | no disponible | MLX safetensors, 1,75 bits ternario | Apache 2.0 | Hugging Face, 141 descargas, 1 like |
| prism-ml/Ternary-Bonsai-4B-mlx-2bit | no disponible | no disponible | MLX safetensors, 2 bits ternario | Apache 2.0 (heredada; el repack conserva licencia y avisos originales) | Hugging Face, revision e1374ad6 |

Solo se dispone de datos del modelo base directo; no hay información sobre otras alternativas comparables en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de calidad propias del repack.
- Fidelidad numérica: los modos small y fast reordenan las sumas respecto a las capas 2-bit de MLX, por lo que en respuestas largas pueden elegir una palabra distinta cuando dos candidatas están casi empatadas; para salida bit a bit idéntica al build original debe usarse el modo stock.
- Dependencia de plataforma: el formato está ligado a Apple Silicon y MLX; no hay soporte documentado para otras arquiteturas de GPU.
- Carga con código del repositorio: usar mlx-lm requiere la opción --trust-remote-code, ya que el runtime viaja como mlx_ternary_pack_model.py dentro del repositorio.
- Idiomas y contexto: los idiomas soportados y la longitud de contexto no están disponibles, lo que impide garantizar un comportamiento multilingüe o ventanas largas sin verificar contra el modelo base.
- Licencia: Apache 2.0 declarada en el Hub; al ser un derivado, se conservan los archivos de licencia y aviso originales de PrismML, cuyo cumplimiento debe verificarse en despliegues comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-4B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-4B-mlx-2bit
- Repositorio de la herramienta: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico (Zenodo, DOI): https://doi.org/10.5281/zenodo.25680871
- Sitio del autor: https://netprojects.com
