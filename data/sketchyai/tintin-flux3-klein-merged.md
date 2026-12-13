# SketchyAI/tintin-flux3-klein-merged

## Resumen

Tintin Comic · FLUX 3 Klein · Merged BF16 es un modelo de generación de imágenes texto-a-imagen publicado por SketchyAI. Se trata de un finetune del modelo base black-forest-labs/flux-3-image-klein-base, un diffusion transformer de la familia FLUX 3. La particularidad de esta release es que el adaptador LoRA del proyecto Tintin Comic ya viene fusionado (merged) en el transformer a una fuerza fija de 0.85, de modo que el estilo de ilustración cómic se obtiene en un único fichero de pesos sin necesidad de cargar el adaptador por separado.

El modelo está pensado para reproducir un estilo de cómic de línea negra clara, colores planos y rostros expresivos y simplificados, inspirado en el universo de Tintín, y generalizarlo a personajes, escenas y actividades muy variadas. El repositorio ocupa 11.1 GB y contiene únicamente el diffusion transformer en BF16; el text encoder (Qwen3-VL-4B) y el VAE (FLUX 2 VAE) son componentes separados que deben obtenerse de la distribución del modelo base.

Es relevante ahora porque ofrece una alternativa de estilo fijo y reproducible frente al uso del LoRA ajustable, y porque la propia familia FLUX 3 Klein está orientada a despliegues de generación de imagen con requisitos de hardware moderados. La licencia es la flux-kommunity-license, que impone restricciones específicas de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (familia FLUX 3 Image Klein) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 en este repo; el proyecto publica además Q8_0, Q6_K y Q4_K en el repo GGUF |
| Idiomas soportados | en, fr (según metadatos de la model card) |
| Licencia | flux-kommunity-license (license_name: flux-kommunity-license) |
| Formato de pesos | safetensors (tintin-flux3-klein-merged-bf16.safetensors, transformer únicamente) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer derivado de FLUX 3 Image Klein Base. El proceso de entrenamiento documentado consiste en un LoRA entrenado durante 3.000 updates sobre el modelo base, con un prompt de activación (`tintin_comic`), y posteriormente fusionado en el transformer a fuerza 0.85. No se especifican en la información disponible el número de imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables de forma habitual a modelos de difusión, pero no confirmadas).

El resultado es un fichero de pesos BF16 que contiene solo el transformer de difusión. No es un directorio completo de pipeline de Diffusers: requiere un runtime compatible con FLUX 3 Image Klein Base, junto con el text encoder Qwen3-VL-4B y el VAE FLUX 2 VAE de la distribución del modelo base. La procedencia del merge queda registrada en `merge_info.json`, con SHA-256 del fichero fusionado (`8f867edb085813cd683afc946fef230333ca6c0127f9bdf667f1be5100f3e19e`). La metadata del merge no incluye un resultado de validación de inferencia específico de runtime.

## Capacidades

- Generación de imágenes texto-a-imagen con estilo de cómic: contornos negros claros, colores planos y rostros expresivos y simplificados.
- Generalización de estilo a personajes diversos: distintas edades, tonos de piel, peinados, vestimentas y profesiones.
- Representación de escenas variadas: interiores de taller, paisajes, entornos industriales, escenas de acción y situaciones cotidianas.
- Detalle en primeros planos de herramientas, gestos y expresiones faciales, así como en composiciones de mayor escala.
- Variación de iluminación y atmósfera (escenas diurnas, nocturnas, con antorcha, lluvia, nieve).
- Soporte de prompt de activación `tintin_comic` para inducir el estilo.
- Idiomas de prompt documentados: inglés y francés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking; es un modelo exclusivamente de generación de imagen.

## Casos de uso

- Ilustración de cómic y tiras gráficas: el modelo genera viñetas con línea negra y colores planos de forma consistente, adecuado para bocetos y arte final de publicaciones de estilo franco-belga.
- Creación de personajes para narrativa gráfica: la model card muestra su generalización a personajes de distintas edades, tonos de piel y profesiones, útil para hojas de personaje y pruebas de diseño.
- Storyboarding y previsualización: permite generar escenas de acción, viajes y entornos diversos para explorar composición, iluminación y escala antes de producir arte definitivo.
- Contenido editorial y educativo: ilustraciones de actividades cotidianas (glassblowing, alfarería, piano, fútbol, exploración submarina) para materiales divulgativos.
- Prototipado de estilo para proyectos de animación o videojuegos: sirve como referencia visual fija de un estilo de cómic concreto al estar el LoRA fusionado a 0.85.
- Pruebas de reproducibilidad de estilo: al ser un merge de fuerza fija, es adecuado para comparar resultados estables frente a la versión LoRA ajustable del mismo proyecto.
- Exploración de escenarios fantásticos y de aventura: cuevas de cristal, salas de servidores, globos aerostáticos, entornos lunares y desérticos, según los ejemplos de la galería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los ejemplos de la galería son seleccionados por el autor, no una tasa de éxito medida, y que no se han facilitado prompts por imagen, semillas ni detalles de runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo BF16 ocupa 11.1 GB, por lo que el transformer en BF16 requiere al menos ese orden de magnitud de VRAM, además del text encoder Qwen3-VL-4B y el VAE FLUX 2 VAE.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del transformer BF16 se sitúa en el rango de GPUs de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM.
- ¿Cabe en GPU de consumo? No confirmado. Las variantes cuantizadas Q8_0, Q6_K y Q4_K del repo GGUF del proyecto están pensadas para runtimes compatibles con FLUX 3 y reducen los requisitos frente al BF16.
- Opciones de despliegue: runtime compatible con FLUX 3 Image Klein Base; el proyecto publica exportaciones GGUF para runtimes de imagen compatibles. No se documentan vLLM, TGI ni Ollama para este modelo (son runtimes de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tintin Comic · FLUX 3 Klein · Merged BF16 | no disponible | no aplica (texto-a-imagen) | sin benchmarks publicados | flux-kommunity-license | Hugging Face (SketchyAI) |
| Tintin Comic · FLUX 3 Klein · LoRA | adaptador de ~321.3 MB | no aplica | sin benchmarks publicados | flux-kommunity-license | Hugging Face (SketchyAI) |
| Tintin Comic · FLUX 3 Klein · GGUF | transformer en Q8_0, Q6_K y Q4_K | no aplica | sin benchmarks publicados | flux-kommunity-license | Hugging Face (SketchyAI) |
| FLUX 3 Image Klein Base | no disponible | no aplica | no disponible | licencia del modelo base | Hugging Face (black-forest-labs) |

La comparación más directa es con las otras dos releases del mismo proyecto: el LoRA permite ajustar la fuerza del estilo, mientras que el merge BF16 ofrece una fuerza fija de 0.85 y un único fichero; el GGUF prioriza compatibilidad con runtimes de imagen y menor huella. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de generación de imagen.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un finetune de estilo, puede heredar sesgos del dataset de entrenamiento del LoRA y del modelo base.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir detalles incoherentes, anatomías incorrectas o texto ilegible en las ilustraciones.
- Limitaciones de idioma: los idiomas documentados son inglés y francés; el comportamiento con prompts en castellano no está verificado.
- Restricciones de licencia: la flux-kommunity-license impone condiciones específicas para uso comercial; es necesario revisar `LICENSE.md` antes de cualquier despliegue en producción.
- Propiedad intelectual: la model card advierte explícitamente de que esta release no confiere derechos sobre el universo Tintín ni representa un producto oficial de sus titulares de derechos; el uso del estilo y de personajes reconocibles puede tener implicaciones legales.
- Integridad del pipeline: el fichero contiene solo el diffusion transformer; no es un pipeline autónomo y requiere el text encoder Qwen3-VL-4B y el VAE FLUX 2 VAE del modelo base.
- Reproducibilidad: no se han publicado prompts por imagen, semillas ni detalles de runtime; la metadata del merge no registra una validación de inferencia específica de runtime.
- Aplicar de nuevo el LoRA sobre este merge produciría una modificación adicional; para reproducir esta release debe usarse el modelo fusionado directamente.
- Estado del repositorio: 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SketchyAI/tintin-flux3-klein-merged
- LoRA del proyecto: https://huggingface.co/SketchyAI/tintin-flux3-klein-LoRA
- Exportaciones GGUF: https://huggingface.co/SketchyAI/tintin-flux3-klein-GGUF
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Metadata del merge: https://huggingface.co/SketchyAI/tintin-flux3-klein-merged/blob/main/merge_info.json
- Licencia: https://huggingface.co/SketchyAI/tintin-flux3-klein-merged/blob/main/LICENSE.md
