# VandelayVisuals/z-image-turbo-xsp-zimage-refit

## Resumen

z-image-turbo-xsp-zimage-refit es un checkpoint derivado de Tongyi-MAI/Z-Image-Turbo, un modelo de difusion texto-a-imagen desarrollado por el equipo Tongyi de Alibaba. El autor del checkpoint, VandelayVisuals, ha aplicado una compression combinada con reconstruccion por minimos cuadrados de estilo XSP sobre los pesos originales, manteniendo 15 cabezas de atencion por bloque principal y 3840 canales SwiGLU alineados, y factorizando la capa adaLN linear a rango 32. El resultado es un unico fichero safetensors de aproximadamente 2.950 millones de parametros y 5,9 GB.

El modelo se publica bajo la libreria diffusers y esta pensado para ser cargado como sustituto del checkpoint base Z-Image-Turbo, no como un modelo nuevo entrenado desde cero. No hay destilacion ni reentrenamiento: la model card indica explicitamente que no se ha ejecutado la salvaguarda de Replicate. La relevancia de esta ficha es acotada: se trata de un refit de compresion de pesos con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni licencia especificada.

La informacion disponible es muy limitada: no se documentan datos de entrenamiento, benchmarks, idiomas ni condiciones de licencia. Todo lo que sigue se basa en la model card del autor y en los metadatos de Hugging Face, y los campos no cubiertos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (ZImageTransformerBlock) con atencion multi-cabeza y SwiGLU, capas adaLN |
| Parametros totales | 2.954.507.328 (aprox. 2,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16 por el tamano de 5,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El checkpoint deriva de Z-Image-Turbo, un modelo de difusion para generacion de imagenes. La model card describe la intervencion aplicada: una compresion combinada con reconstruccion por minimos cuadrados de estilo XSP. Cada bloque principal conserva 15 cabezas de atencion y 3840 canales SwiGLU alineados; las proyecciones attention.to_out y feed_forward.w2 se reajustan mediante una pasada de calibracion P02, y la capa adaLN linear se factoriza a rango 32. Los refinadores de contexto y de ruido no se modifican.

No se ha realizado destilacion ni entrenamiento adicional segun el autor. Un caveat tecnico relevante que el propio autor senala es que la clase estandar ZImageTransformerBlock no reconstruye la adaLN factorizada, lo que implica que la carga con el codigo de diffusers sin adaptaciones puede no reproducir el comportamiento previsto. No se documentan tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de imagenes a partir de prompts de texto, heredada del modelo base Z-Image-Turbo.
- Compresion de pesos con reconstruccion por minimos cuadrados, orientada a reducir el tamano del checkpoint manteniendo la fidelidad de las proyecciones.
- Factorizacion de adaLN a rango 32, que reduce el coste de esa capa concreta.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre compresion de modelos de difusion: el checkpoint sirve para estudiar el impacto de la factorizacion adaLN a rango 32 y del refit de proyecciones to_out y w2 en la calidad de generacion.
- Evaluacion de tecnicas XSP: permite comparar la reconstruccion por minimos cuadrados frente a otros metodos de compresion sobre el mismo modelo base.
- Pruebas de compatibilidad con diffusers: util para verificar que adaptaciones requiere ZImageTransformerBlock para reconstruir la adaLN factorizada antes de desplegar en produccion.
- Reproduccion de pipelines de imagen con checkpoints comprimidos: adecuado en entornos de laboratorio donde se prioriza el tamano del fichero (5,9 GB) sobre la garantia de calidad.
- Analisis de fidelidad de pesos: comparar las salidas del refit con las del Z-Image-Turbo original para cuantificar la degradacion introducida por la compresion.
- Base para experimentos de ajuste fino: al ser un checkpoint safetensors compatible con diffusers, puede servir como punto de partida en estudios de post-entrenamiento, siempre que se valide primero la reconstruccion de la adaLN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,95 mil millones de parametros, en fp16 el peso ocupa unos 5,9 GB, por lo que se requiere al menos una GPU con 8-12 GB de VRAM para inferencia basica, sin contar activaciones ni el resto del pipeline de difusion.
- GPU recomendadas: no disponible; por tamano, cabria en RTX 3090, RTX 4090, A100 y H100, pero no hay validacion publicada.
- Cabe en GPU de consumo: probablemente si en GPUs con 12 GB o mas, aunque no esta verificado por el autor.
- Opciones de despliegue: diffusers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| z-image-turbo-xsp-zimage-refit | 2,95 mil millones | no disponible | no disponible | Hugging Face, 0 descargas |
| Tongyi-MAI/Z-Image-Turbo (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo de referencia) |
| Otros refits de compresion de Z-Image | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La clase estandar ZImageTransformerBlock de diffusers no reconstruye la adaLN factorizada; cargar el checkpoint sin adaptar el codigo puede producir resultados incorrectos.
- No se ha ejecutado la salvaguarda de Replicate, segun el autor, por lo que no hay garantia de filtrado de contenido.
- No hay destilacion ni validacion de calidad publicada: se desconoce la degradacion respecto al modelo base.
- Cero descargas y cero likes en el momento de la consulta: sin evidencia de uso ni de validacion por la comunidad.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no documentados.
- Riesgo de sesgos y alucinacion inherente a los modelos de difusion, sin evaluacion publicada para este checkpoint.
- No recomendado para produccion sin una evaluacion previa de fidelidad frente al Z-Image-Turbo original.

## Enlaces

- Hugging Face: https://huggingface.co/VandelayVisuals/z-image-turbo-xsp-zimage-refit
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
