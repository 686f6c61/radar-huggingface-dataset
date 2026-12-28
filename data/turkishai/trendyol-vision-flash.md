# turkishai/Trendyol-Vision-Flash

## Resumen
Trendyol-Vision-Flash es un modelo de lenguaje y vision (VLM) afinado por Trendyol a partir de OpenGVLab/InternVL3_5-1B-Instruct, orientado a operaciones de catalogo de comercio electronico: moderacion, deteccion de marca, similitud de productos, extraccion de atributos y generacion de titulos y descripciones. Es la variante ligera ("Flash") de la familia Trendyol-Vision, disenada para servir en produccion con alta carga y baja latencia sobre una sola GPU.

El modelo combina un codificador visual InternViT-300M con un backbone de lenguaje Qwen3-0.6B, lo que da un total de 1.060.897.792 parametros de pesos. Acepta imagenes y texto (hasta 16 imagenes por prompt) y esta entrenado con SFT completo sobre datos multimodales del catalogo de Trendyol. Sus idiomas principales son turco y, de forma secundaria, ingles.

Su relevancia actual radica en que ofrece capacidades multimodales especializadas en e-commerce con un coste de inferencia reducido, publicadas bajo licencia CC BY 4.0, lo que facilita su evaluacion y reutilizacion por parte de desarrolladores e investigadores que necesitan prototipar flujos de calidad de catalogo sin infraestructura de gran escala. Esta ficha corresponde a la copia de turkishai, que conserva los pesos del modelo original de Trendyol.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en InternVL3.5-1B (InternViT-300M + Qwen3-0.6B) |
| Parametros totales | 1.060.897.792 (aproximadamente 1,06 mil millones) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (principal), ingles (secundario) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (con custom_code en transformers; tamano del repo 2,1 GB) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura InternVL3.5-1B, que combina un codificador visual InternViT de 300 millones de parametros con un modelo de lenguaje Qwen3-0.6B. Combina modalidades de imagen y texto y admite hasta 16 imagenes por prompt. El pipeline declarado en el Hub es image-text-to-text y el tipo de modelo es vision-language-model con soporte de custom_code en transformers.

El entrenamiento consistio en un ajuste fino supervisado completo (full SFT) sobre datos multimodales del catalogo de Trendyol. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El modelo base empleado es OpenGVLab/InternVL3_5-1B-Instruct. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades
- Deteccion de marca a partir de imagenes de producto, con contexto de categoria opcional.
- Determinacion de similitud de productos: decidir si dos anuncios (imagenes y titulos) corresponden al mismo SKU.
- Extraccion de atributos estructurados a partir de imagen y titulo o descripcion.
- Generacion de titulos y descripciones (captioning) de productos.
- Moderacion de contenido: deteccion de productos no seguros o que incumplen politicas.
- Procesamiento multimodal de imagen y texto con hasta 16 imagenes por prompt.
- Capacidades multilingues en turco (principal) e ingles (secundario).
- No se especifican en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso
- Deteccion de marca en catalogos masivos: procesar imagenes de producto con contexto de categoria para inferir la marca y completar campos ausentes en fichas de catalogo, aprovechando que el modelo esta afinado especificamente para esa tarea.
- Deduplicacion y agrupacion de SKUs: comparar pares de anuncios (imagenes y titulos) para decidir si representan el mismo producto, lo que permite fusionar listados duplicados o detectar variantes.
- Extraccion de atributos estructurados: obtener tallas, colores, materiales o medidas desde imagen y texto para enriquecer fichas de producto y alimentar filtros de busqueda.
- Generacion automatica de titulos y captions: producir titulos y descripciones de producto para vendedores o para normalizar el catalogo, con un modelo de bajo coste apto para alto trafico.
- Moderacion de contenido en marketplace: evaluar imagenes y textos de anuncios para detectar contenido no permitido o que incumpla politicas antes de su publicacion.
- Enriquecimiento de catalogo en tiempo real: ejecutar estas tareas en una sola GPU con baja latencia dentro de pipelines de produccion de comercio electronico.
- Investigacion y evaluacion: usar el modelo como referencia con licencia CC BY 4.0 para experimentos academicos en comprension de producto y vision-lenguaje aplicada a e-commerce.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con aproximadamente 1,06 mil millones de parametros en fp16, el peso del modelo ronda los 2,1 GB; el pipeline multimodal y las imagenes anadidas requieren memoria adicional. No hay datos publicados de memoria exacta por cuantizacion.
- Cabe en GPU de consumo: dado su tamano, es compatible con GPU consumer actuales, aunque no se proporcionan modelos concretos ni mediciones.
- GPU recomendadas: el modelo esta disenado para servir en una sola GPU; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Opciones de despliegue: transformers con custom_code; no se detallan otros backends (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: orientado a baja latencia en produccion de alto trafico, pero no se publican cifras concretas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Trendyol-Vision-Flash | 1,06 mil millones | No disponible | VLM de catalogo e-commerce (tier ligero) | CC BY 4.0 |
| Trendyol-Vision-Master | No disponible | No disponible | VLM experto para casos dificiles de catalogo | No disponible |
| OpenGVLab/InternVL3_5-1B-Instruct | 1B (misma base) | No disponible | VLM generalista instruct | No disponible |

Trendyol-Vision-Master es la variante mas grande y experta de la misma familia, recomendada para casos criticos como la deteccion de categoria y con mejores capacidades generales. OpenGVLab/InternVL3_5-1B-Instruct es el modelo base generalista del que deriva este ajuste. No se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias
- Riesgo de alucinacion: como todo VLM, puede generar atributos, marcas o titulos incorrectos a partir de imagenes; conviene validar en tareas criticas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Cobertura de idiomas limitada a turco e ingles; puede rendir peor en otros idiomas.
- No esta destinado a deteccion de categoria de nivel Master (para ello se indica Trendyol-Vision-Master), chat generalista, asesoramiento medico o legal ni vigilancia.
- Optimizado para flujos de catalogo de produccion mas que para asistencia general; los resultados son mejores en los patrones de tarea para los que fue afinado.
- Restricciones de licencia: CC BY 4.0 exige atribucion al trabajo original; esta copia de turkishai conserva los pesos originales de Trendyol/Trendyol-Vision-Flash y recomienda citar el trabajo original.
- No se documentan la longitud de contexto ni los tipos de cuantizacion, lo que limita la planificacion precisa de despliegue.

## Enlaces
- Modelo en Hugging Face (copia turkishai): https://huggingface.co/turkishai/Trendyol-Vision-Flash
- Modelo original: https://huggingface.co/Trendyol/Trendyol-Vision-Flash
- Revision fuente de los pesos: https://huggingface.co/Trendyol/Trendyol-Vision-Flash/tree/3520a839f0246a65971428b8989177b4b9f44eaf
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Instruct
- Variante Master: https://huggingface.co/Trendyol/Trendyol-Vision-Master
- Dataset relacionado: https://huggingface.co/datasets/forza61/e-commerce-image-captioning
- Tarjeta de prueba: https://turkishai-blog.static.hf.space/kartlar/trendyol-vision-flash.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/belge-ocr-sablon.html
- Indice de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
