# VandelayVisuals/z-image-turbo-xsp-zimage-wider26

## Resumen

z-image-turbo-xsp-zimage-wider26 es una compresión del modelo de difusión Tongyi-MAI/Z-Image-Turbo publicada por el usuario VandelayVisuals en Hugging Face. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: aplica una reconstrucción por mínimos cuadrados de estilo XSP sobre los bloques principales del transformer original, conservando 26 cabezas de atención y 8192 canales SwiGLU alineados por bloque, y factorizando la proyección lineal adaLN a rango 32. El resultado es una variante más "suave" que el corte wider previamente registrado (22 cabezas / 6144 canales).

El modelo se distribuye en formato diffusers con pesos safetensors y un total de 5.107.364.928 parámetros (aproximadamente 5,1 mil millones), con un repositorio de 10,2 GB. La model card indica explícitamente que no hubo destilación y que la salvaguarda de Replicate no se ejecutó, lo que deja abiertas cuestiones de evaluación de seguridad.

Su relevancia es acotada: se trata de un experimento de compresión de un modelo de generación de imágenes, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Es útil para quien quiera estudiar técnicas de factorización y refit de pesos sobre arquitecturas DiT, pero no constituye una opción recomendable para producción sin una evaluación previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) derivado de Z-Image-Turbo, con bloques ZImageTransformerBlock; compresión XSP con refit por mínimos cuadrados |
| Parametros totales | 5.107.364.928 (~5,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/FP8) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo parte de Tongyi-MAI/Z-Image-Turbo, un transformer de difusión para generación de imágenes. Sobre esa base, el autor aplica una compresión de estilo XSP con reconstrucción por mínimos cuadrados: cada bloque principal mantiene 26 cabezas de atención y 8192 canales SwiGLU alineados, y se reajustan (refit) las proyecciones `attention.to_out` y `feed_forward.w2` mediante una pasada de calibración P02. Además, la proyección lineal adaLN de cada bloque se factoriza a rango 32. Los módulos de refinamiento de contexto y de ruido se dejan intactos.

No se realizó destilación ni un entrenamiento adicional documentado; el proceso es puramente de compresión y reconstrucción de pesos sobre el checkpoint original. La model card advierte de un problema de compatibilidad relevante: la clase estándar `ZImageTransformerBlock` de diffusers no reconstruye la adaLN factorizada, por lo que la carga con el pipeline convencional puede no reproducir el comportamiento previsto sin código adicional. Tampoco se ejecutó la salvaguarda de Replicate, de modo que no hay verificación de seguridad asociada.

## Capacidades

- Generación de imágenes texto-a-imagen, heredada del modelo base Z-Image-Turbo.
- Compresión de pesos con preservación de la topología de atención (26 cabezas) y de la anchura SwiGLU (8192 canales).
- Factorización de adaLN a rango 32, orientada a reducir el coste de almacenamiento y cómputo de esas proyecciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- No se documentan capacidades multilingües ni modos especiales (thinking, etc.).
- Compatibilidad con la librería diffusers declarada por los tags, sujeta al caveat de la adaLN factorizada.

## Casos de uso

- Investigación sobre compresión de modelos de difusión: sirve como caso de estudio para medir el impacto de la reconstrucción por mínimos cuadrados y del refit de proyecciones de salida en la calidad de imagen generada.
- Comparación de variantes de compresión: al existir un corte previo "wider" (22 cabezas / 6144 canales), permite contrastar ambas configuraciones sobre el mismo calibrador P02 y el mismo modelo base.
- Experimentación con factorización adaLN: útil para quien investigue reducción de rango en mecanismos de modulación y quiera reproducir el setup a rango 32.
- Reproducción de pipelines DiT en diffusers: válido para probar la carga de checkpoints derivados y detectar incompatibilidades con clases estándar como `ZImageTransformerBlock`.
- Base para fine-tuning ligero: al ser un checkpoint de 5,1 B en safetensors, puede servir de punto de partida para ajustes posteriores, siempre que se valide la corrección de la adaLN factorizada.
- Docencia y divulgación técnica: ilustra de forma concreta cómo se aplica una compresión XSP y qué compromisos introduce frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score, etc.), ni comparaciones cuantitativas con el modelo base o con el corte wider previo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un checkpoint de ~5,1 B parámetros en precisión de 16 bits requiere del orden de 10-11 GB solo para los pesos, a lo que hay que sumar activaciones y buffers del pipeline de difusión; en fp32 se duplicaría. Estas cifras son estimaciones de orden de magnitud, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar viabilidad en GPUs de 24 GB (RTX 4090, A10G, L4 en cuantización) y holgura en A100/H100, pero no hay validación publicada.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con cuantización, aunque no está verificado ni documentado.
- Opciones de despliegue: diffusers es la librería declarada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusión). Para difusión serían aplicables diffusers, ComfyUI o pipelines propios, sin confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| z-image-turbo-xsp-zimage-wider26 | ~5,1 B | No disponible | No disponible | Hugging Face, 0 descargas | Compresión XSP, 26 cabezas / 8192 canales, adaLN rango 32 |
| Tongyi-MAI/Z-Image-Turbo (base) | No disponible en la informacion | No disponible | No disponible | Hugging Face | Modelo original sin comprimir |
| Corte "wider" previo del autor (22/6144) | No disponible | No disponible | No disponible | Referenciado en la model card | Configuración más agresiva de compresión |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estas variantes.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial ni condiciones de redistribución; debe consultarse al autor antes de cualquier uso en producción.
- Incompatibilidad conocida: la clase estándar `ZImageTransformerBlock` de diffusers no reconstruye la adaLN factorizada, por lo que la carga con el pipeline por defecto puede producir resultados incorrectos.
- Salvaguarda de seguridad no ejecutada: el autor indica que no se pasó el filtro de Replicate, de modo que no hay verificación de contenido asociada.
- Cero tracción verificable: 0 descargas y 0 likes en el momento de la consulta, sin evaluación independiente publicada.
- Sin benchmarks: no hay métricas de calidad de imagen que permitan estimar la degradación frente al modelo base.
- Riesgo de sesgos y alucinación visual: al derivar de un modelo de difusión no evaluado, pueden persistir sesgos del dataset original y generación de contenido no fiel a la instrucción.
- Idiomas no especificados: se desconoce si las instrucciones en castellano funcionan correctamente.
- Naturaleza experimental: es un artefacto de compresión, no un modelo validado para despliegue; requiere verificación propia antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/VandelayVisuals/z-image-turbo-xsp-zimage-wider26
- Modelo base referenciado: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
