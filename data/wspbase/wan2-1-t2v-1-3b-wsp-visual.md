# wspbase/wan2.1-t2v-1.3b-wsp-visual

## Resumen

`wspbase/wan2.1-t2v-1.3b-wsp-visual` es un artefacto de investigación publicado en Hugging Face por el usuario WSPBase (perfil `wspbase`). No se trata de un modelo de generación de vídeo entrenado de forma independiente, sino de un espejo ("mirror") de los LoRAs visuales de bajo rango que la autora Efrat Taig publicó originalmente en `efratT/wsp-visual-loras`. El contenido son parches de pesos en formato `safetensors` que codifican actualizaciones de atención para el transformer de difusión del modelo base `Wan-AI/Wan2.1-T2V-1.3B-Diffusers`.

El propósito declarado es servir como artefacto de investigación para leer y auditar actualizaciones de pesos mediante la técnica "weight-space programming" implementada en la librería `wspflow`. No es un producto afinado de generación de vídeo: la model card lo describe explícitamente como material de investigación para inspeccionar cómo se estructuran las actualizaciones de bajo rango en un modelo de difusión de vídeo.

El repositorio ocupa apenas 0,1 GB y contiene tres variantes de parche (rango 1, 4 y 16) sobre 240 matrices de atención del transformer de Wan2.1-T2V-1.3B. Es relevante para quienes investigan interpretabilidad y edición de pesos en modelos generativos de vídeo, no para despliegues de producción de text-to-video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parches de bajo rango (LoRA) sobre transformer de difusión de Wan2.1-T2V-1.3B |
| Parametros totales | No disponible (el artefacto contiene parches, no un modelo completo; el base Wan2.1-T2V-1.3B tiene 1.300 millones según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los parches se distribuyen en `float32`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (parches `wspflow`; el base usa `diffusion_pytorch_model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de cero, sino un conjunto de actualizaciones de pesos de bajo rango (estilo LoRA) aplicables al transformer de difusión del modelo Wan2.1-T2V-1.3B. Cada variante contiene 240 matrices de atención en `float32`, correspondientes a las capas `blocks.0..29.{attn1,attn2}.{to_q,to_k,to_v,to_out.0}.weight`. Los nombres de tensor se verificaron contra el índice de pesos del modelo base.

Las tres variantes corresponden a rangos 1, 4 y 16, con tamaños de parche de 2,91 MB, 11,35 MB y 45,11 MB respectivamente. La model card reporta el error máximo absoluto frente a la reconstrucción `B @ A`: `3.61e-09` (rango 1), `2.07e-08` (rango 4) y `4.37e-08` (rango 16), lo que sugiere que los parches son reconstrucciones prácticamente sin pérdida de las actualizaciones originales. No se detalla en la información disponible el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; el material se presenta como réplica de un experimento ajeno (paso 3.000 del entrenamiento original de Efrat Taig).

La innovación técnica reside en el formato `wspflow`, que permite aplicar los parches directamente sobre un directorio local del transformer del modelo base mediante `wspflow.apply_to_hf_model(...)`, sin necesidad de fusionar manualmente los pesos.

## Capacidades

- Aplicación de actualizaciones de bajo rango sobre el transformer de Wan2.1-T2V-1.3B para experimentación.
- Lectura y auditoría de actualizaciones de pesos ("weight-space reading") para estudiar cómo se organizan los cambios en las matrices de atención.
- Reconstrucción verificable de las actualizaciones originales (error máximo en el orden de 1e-8 a 1e-9).
- Tres niveles de rango (1, 4, 16) para comparar el efecto de la dimensionalidad del parche.
- No incluye tool calling, agentes, visión, audio ni modo de razonamiento: es un artefacto de pesos, no un modelo conversacional.
- Capacidades multilingües: no disponibles (no aplica a un parche de difusión).

## Casos de uso

- Investigación en interpretabilidad de pesos: aplicar los parches y comparar las matrices de atención resultantes frente al modelo base para estudiar qué componentes modifica el ajuste.
- Auditoría de artefactos de terceros: verificar que los nombres de tensor y las reconstrucciones `B @ A` coinciden con lo declarado antes de reutilizar un LoRA ajeno.
- Reproducibilidad de experimentos: replicar el paso 3.000 del entrenamiento original de `efratT/wsp-visual-loras` en un entorno controlado.
- Docencia y formación: usar los tres rangos como ejemplo didáctico de cómo varía el tamaño del parche y el error de reconstrucción con el rango.
- Desarrollo de herramientas: probar la integración de `wspflow` con modelos de difusión de vídeo que almacenan pesos en subcarpetas (`transformer/`).
- Comparación de metodologías de fusión de pesos: contrastar la aplicación vía `wspflow` frente a la fusión manual de LoRAs en el pipeline de Diffusers.
- No se recomienda su uso como generador de vídeo en producción, dado que la model card lo declara artefacto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es el error máximo absoluto de reconstrucción de los parches frente a `B @ A`, mostrado en la tabla siguiente.

| Variante | Rango | Tamano del parche | Error maximo absoluto vs `B @ A` |
|---|---:|---:|---:|
| `patch.safetensors` (por defecto) | 1 | 2,91 MB | 3,61e-09 |
| `variants/pupA_rank4.safetensors` | 4 | 11,35 MB | 2,07e-08 |
| `variants/pupA_rank16.safetensors` | 16 | 45,11 MB | 4,37e-08 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el parche (es un artefacto de 0,1 GB); para ejecutar el modelo base Wan2.1-T2V-1.3B se requiere la VRAM del pipeline de difusión de vídeo, no especificada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base y del pipeline de difusión de vídeo.
- Opciones de despliegue: `wspflow` (aplicación del parche) combinado con el pipeline de Diffusers del modelo base Wan2.1-T2V-1.3B. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wspbase/wan2.1-t2v-1.3b-wsp-visual` | Parches LoRA (mirror) sobre Wan2.1-T2V-1.3B | No aplica (parches) | No disponible | Apache 2.0 | Hugging Face |
| `efratT/wsp-visual-loras` | Release original de los mismos parches | No aplica (parches) | No disponible | Apache 2.0 | Hugging Face |
| `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` | Modelo base text-to-video | 1.300 millones (según nombre) | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de generación de vídeo listo para usar: es un artefacto de investigación para leer y auditar pesos.
- La model card lo declara explícitamente como "research artifact", no como producto afinado.
- Depende del modelo base `Wan-AI/Wan2.1-T2V-1.3B-Diffusers`; sin él, los parches no tienen utilidad.
- Requiere apuntar `wspflow` a la subcarpeta `transformer/` del modelo base, lo que añade un paso de configuración propenso a errores.
- Solo se cubren 240 matrices de atención; no se documenta si el parche afecta a otras capas.
- No hay información sobre sesgos, alucinación ni comportamiento multilingüe, ya que no es un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el uso previsto declarado es investigación; conviene revisar la licencia del modelo base y del release original antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/wspbase/wan2.1-t2v-1.3b-wsp-visual
- Release original: https://huggingface.co/efratT/wsp-visual-loras
- Código y write-up: https://github.com/Efrat-Taig/wsp-visual
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Perfil del mirror: https://huggingface.co/wspbase
