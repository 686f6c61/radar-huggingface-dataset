# reverie-studio/Qwen3.5-9B-4bit

## Resumen

Qwen3.5-9B-4bit es una conversión a MLX de 4 bits del modelo Qwen/Qwen3.5-9B, distribuida por reverie-studio como réplica de los pesos publicados por mlx-community. La model card indica que los archivos son idénticos a los de mlx-community/Qwen3.5-9B-4bit (commit `8b2b98c00a6b4d291155e4890773ca8f769aee53`), sin modificaciones adicionales por parte de reverie-studio: solo se incluyen los archivos que consume la app Reverie Studio (herramienta Focus), con el fin de que la aplicación pueda descargarlos sin requerir cuenta de Hugging Face.

Se trata de un modelo de la familia Qwen3.5 con 9B de parámetros nominales, cuantizado a 4 bits en el formato MLX para ejecutarse en Apple Silicon. Su relevancia es operativa más que de investigación: es un espejo de conveniencia para distribuir una cuantización ya existente a una app de escritorio, no una conversión nueva ni un entrenamiento propio.

La información pública de esta ficha procede únicamente de la metadata de Hugging Face y de la model card del repositorio; no se han publicado datos de arquitectura, entrenamiento, benchmarks ni idiomas en esta fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es de la familia Qwen3.5; la model card de este repo no describe la arquitectura) |
| Parametros totales | 9B nominales según el nombre del modelo base (`Qwen/Qwen3.5-9B`); recuento no verificado en esta fuente |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato MLX |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 6,0 GB |
| Libreria | mlx |
| Plataforma objetivo | Apple Silicon |
| Modelo base | Qwen/Qwen3.5-9B |
| Cuantizacion upstream | mlx-community/Qwen3.5-9B-4bit (commit `8b2b98c00a6b4d291155e4890773ca8f769aee53`) |

## Arquitectura y entrenamiento

La model card de este repositorio no proporciona descripción de la arquitectura, los datos de entrenamiento ni el proceso de cuantización más allá de indicar que se trata de la conversión a MLX de `Qwen/Qwen3.5-9B` realizada por mlx-community y cuantizada a 4 bits. No se especifican número de tokens de entrenamiento, composición del dataset, ni técnicas de alineación (RLHF, DPO u otras).

La contribución de reverie-studio es de empaquetado: los archivos son idénticos a los de mlx-community (mismas tallas y SHA-256 según declara el autor), con un subconjunto de archivos orientado a la app que los consume, y con `SHA256SUMS` y `LICENSE` incluidos. El README original de upstream se conserva como `ORIGINAL_README.md`. Para detalles de arquitectura y entrenamiento del modelo subyacente habría que consultar la model card de Qwen/Qwen3.5-9B o la de mlx-community/Qwen3.5-9B-4bit.

## Capacidades

- No hay capacidades documentadas en la model card de este repositorio.
- Se infiere únicamente lo que el nombre y los metadatos sugieren: generación de texto mediante un modelo de lengu-jets de 9B cuantizado a 4 bits en MLX, ejecutable en Apple Silicon.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento (thinking): no indicado en la información proporcionada.

## Casos de uso

- Uso integrado en Reverie Studio: las capacidades detectadas y cuantizado a 4 bits para Apple Silicon, permitiendo que la app de escritorio ejecute el modelo en el equipo del usuario sin depender de servicios en la nube.
- Inferencia local en Mac con Apple Silicon: el formato MLX está pensado para aprovechar el framework MLX de Apple, de modo que el modelo puede cargarse y ejecutarse en el propio hardware sin infraestructura externa.
- Distribución reproducible sin cuenta de Hugging Face: al tratarse de un espejo con `SHA256SUMS`, un integrador puede incluir la descarga en su pipeline o instalador y verificar la integridad de los archivos.
- Verificación de integridad en pipelines de despliegue: los checksums publicados permiten comprobar que los pesos descargados coinciden con el origen antes de cargarlos en producción.
- Prototipado de asistentes de productividad en escritorio: por su tamaño nominal de 9B y cuantización de 4 bits, encaja en equipos de consumo Apple para tareas de asistencia de texto en local (la calidad y el alcance exacto no están documentados en esta fuente).
- Referencia para auditoría de cadena de custodia: el repositorio documenta el commit exacto de mlx-community del que proceden los fich-eros, lo que facilita trazar el origen del modelo en revisiones de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: no disponible. El tamaño del repositorio es de 6,0 GB, pero el autor advierte que el recuento de parámetros no está verificado y que no se infieran tamaños de pesos ni de VRAM a partir de él.
- GPU recomendadas: no disponible. El modelo está orientado a Apple Silicon (etiqueta `apple-silicon`, librería `mlx`); no se indican modelos concretos de Apple ni GPU CUDA.
- Cabe en GPU de consumo: parcialmente documentado: al ser un formato MLX, el objetivo es Apple Silicon, no GPU NVIDIA/AMD.
- Opciones de despliegue: MLX (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser pesos MLX, el despliegue natural es mediante MLX o `mlx-lm`, aunque no se documenta en esta fuente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no se puede establec-er una comparativa cuantitativa. Como referencia estructural de la cadena de origen y distribución:

| Modelo | Parámetros | Cuantización | Formato | Licencia | Rol |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B | 9B nominales | original (sin cuantizar indicado) | no disponible | apache-2.0 | Modelo base |
| mlx-community/Qwen3.5-9B-4bit | 9B nominales | 4 bits | MLX / safetensors | apache-2.0 | Conversión upstream |
| Este repositorio (reverie-studio) | 9B nominales | 4 bits | MLX / safetensors | apache-2.0 | Espejo de la conversión upstream |

Rendimiento, contexto e idiomas de los tres: no disponibles en esta fuente.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: los pesos son idénticos a los de mlx-community/Qwen3.5-9B-4bit (según declara el autor). Cualquier limitación de la cuantización de 4 bits se hereda; no se documentan en esta ficha.
- Ausencia de información: no se publican arquitectura, contexto, idiomas, benchmarks, ni requisitos de hardware. No hay evidencia en esta fuente para recomendar el modelo en producción más allá de su uso como dependencia de Reverie Studio.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; al ser un modelo cuantizado a 4 bits, conviene validar calidad empíricamente antes de usarlo.
- Dependencia de plataforma: formato MLX y etiqueta `apple-silicon`; no está pensado para entornos CUDA.
- Licencia: Apache-2.0, permisiva para uso comercial; el autor indica que conserva la licencia del modelo original y adjunta `LICENSE`. Debe verificarse el cumplimiento de avisos y atribución al redistribuir (Qwen team y mlx-community).
- Cadena de custodia: el repositorio no es afiliado ni está respaldado por Qwen ni por mlx-community; conviene usar `SHA256SUMS` para verificar integridad.
- Recuento de parámetros sin verificar: el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio: https://huggingface.co/reverie-studio/Qwen3.5-9B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversión MLX upstream: https://huggingface.co/mlx-community/Qwen3.5-9B-4bit (commit `8b2b98c00a6b4d291155e4890773ca8f769aee53`)
- README original de upstream: `ORIGINAL_README.md` en el repositorio
- Checksums: `SHA256SUMS` en el repositorio
- Licencia: `LICENSE` en el repositorio (Apache-2.0)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
