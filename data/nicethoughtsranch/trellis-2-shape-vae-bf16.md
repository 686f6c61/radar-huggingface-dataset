# NiceThoughtsRanch/trellis-2-shape-vae-bf16

## Resumen

`NiceThoughtsRanch/trellis-2-shape-vae-bf16` es un espejo de preservación del VAE de forma (shape VAE) del modelo TRELLIS.2 de Microsoft, publicado en precisión bf16. No es un modelo generativo de texto ni de imagen completo, sino un componente auxiliar: el autoencoder que codifica y decodifica la geometría (representaciones de forma 3D) dentro del pipeline TRELLIS.2. El repositorio lo sube la cuenta NiceThoughtsRanch el 20 de diciembre de 2026 desde un banco de preservación de ComfyUI, con el archivo `trellis_2_shape_vae_bf16.safetensors` (1.095.844.024 bytes, SHA-256 `de0cb4949a76c59ee5c091a995a69bcc8c51d5aeda939f0c641a50d2a72341f4`).

Su relevancia es práctica para quienes ejecutan TRELLIS.2 en ComfyUI: permite obtener el VAE de forma en bf16 de manera reproducible y verificable por hash, sin depender de la disponibilidad del repositorio original. La licencia declarada es MIT, heredada de la model card de `microsoft/TRELLIS.2-4B`. No hay información en la model card sobre arquitectura interna, número de parámetros, contexto, idiomas ni benchmarks; el tamaño del repo (1,1 GB) es consistente con un VAE en bf16 de aproximadamente 500 millones de parámetros, pero ese dato no está confirmado en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de forma (shape VAE) del pipeline TRELLIS.2; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | bf16 (única precisión publicada en este repo) |
| Idiomas soportados | no disponible (componente no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`trellis_2_shape_vae_bf16.safetensors`, 1.095.844.024 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del VAE de forma: solo indica que pertenece a la familia TRELLIS.2 de Microsoft y que se distribuye en bf16. Por el tipo de componente (shape VAE) y el tamaño del archivo (aproximadamente 1,1 GB en bf16), se trata de un autoencoder orientado a representaciones geométricas 3D, pero no se dispone de datos sobre capas, dimensiones latentes, función de pérdida ni esquema de entrenamiento.

Tampoco hay información sobre el dataset de entrenamiento, número de tokens o muestras, ni sobre técnicas de ajuste (RLHF, DPO u otras). El único dato de procedencia es que el archivo es byte-idéntico al artefacto almacenado en el banco de preservación de ComfyUI del autor (`models/vae/trellis_2_shape_vae_bf16.safetensors`), con el hash SHA-256 indicado arriba.

## Capacidades

- Codificación y decodificación de representaciones de forma 3D dentro del pipeline TRELLIS.2.
- Integración con ComfyUI como nodo o componente de VAE (etiqueta `comfyui`).
- Ejecución en precisión bf16, adecuada para GPUs con soporte nativo de bfloat16.
- Verificación de integridad por hash SHA-256 para pipelines reproducibles.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No consta soporte multilingüe, visión 2D, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de pipelines TRELLIS.2 en ComfyUI: cargar este VAE de forma en bf16 para decodificar latentes geométricos y obtener mallas o representaciones 3D, usando el hash SHA-256 para garantizar que el artefacto coincide con el original.
- Preservación a largo plazo de artefactos de IA: el repositorio actúa como espejo verificable del VAE original, útil para archivos institucionales o bancos de modelos que necesitan trazabilidad byte a byte.
- Despliegue en entornos con GPU Ampere o superiores: al estar en bf16, se evita la conversión desde fp32 y se reduce el uso de VRAM frente a una versión de mayor precisión.
- Integración en flujos de generación 3D condicionada por imagen: el VAE de forma es el componente que traduce entre el espacio latente y la geometría final, por lo que se usa en cualquier pipeline TRELLIS.2 que produzca activos 3D.
- Auditoría de cadena de suministro de modelos: comparar el hash del archivo local con el publicado permite detectar modificaciones o corrupción en entornos de producción.
- Investigación sobre autoencoders geométricos: servir como punto de partida congelado para experimentos que sustituyan o ajusten otras partes del pipeline TRELLIS.2 sin reentrenar el VAE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el archivo pesa aproximadamente 1,1 GB en bf16, por lo que la carga de pesos requiere al menos esa cantidad de memoria, más el overhead del pipeline TRELLIS.2 completo.
- GPU recomendadas: no disponible; por el uso de bf16 se recomiendan GPUs con soporte nativo de bfloat16 (Ampere en adelante, como RTX 30xx/40xx, A100, H100), aunque no hay confirmación en la model card.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del VAE por sí solo es pequeño, pero el pipeline TRELLIS.2 completo (modelo de 4B según la referencia a `microsoft/TRELLIS.2-4B`) exige más VRAM.
- Opciones de despliegue: ComfyUI (etiqueta explícita en el repo). No consta soporte documentado para vLLM, llama.cpp, Ollama o TGI, que además no aplican a un VAE geométrico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. La única referencia en la model card es la familia TRELLIS.2 de Microsoft (`microsoft/TRELLIS.2-4B`), de la que este repositorio es un espejo parcial (solo el shape VAE en bf16). Cualquier comparación con otros VAEs geométricos requeriría datos que no aparecen en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NiceThoughtsRanch/trellis-2-shape-vae-bf16 | no disponible | no aplica | no disponible | MIT | Hugging Face (espejo) |
| microsoft/TRELLIS.2-4B (referencia) | 4B (según nombre del repo) | no disponible | no disponible | MIT | no disponible en la información |
| Alternativas de shape VAE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el resto del pipeline TRELLIS.2 para funcionar; cargarlo aislado no produce resultados útiles.
- La model card no documenta arquitectura, parámetros ni datos de entrenamiento, lo que dificulta evaluar su comportamiento fuera del pipeline previsto.
- El repositorio es un espejo de preservación subido por un tercero (NiceThoughtsRanch), no el repositorio oficial de Microsoft; la confianza depende de la verificación del hash SHA-256 publicado.
- Solo se ofrece bf16; no hay versiones fp16, fp32 ni cuantizadas en este repo, lo que puede ser un problema en hardware sin soporte nativo de bfloat16.
- La licencia MIT se hereda de la model card de `microsoft/TRELLIS.2-4B`; conviene verificar los términos del repositorio original antes de uso comercial.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque el componente no es lingüístico; los riesgos se trasladan al pipeline completo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NiceThoughtsRanch/trellis-2-shape-vae-bf16
- Referencia citada en la model card: `microsoft/TRELLIS.2-4B` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
