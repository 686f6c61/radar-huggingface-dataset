# rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4

## Resumen

SANA-Video_2.5-nunchaku-lite-nvfp4 es una versión cuantizada en NVFP4 del transformer de SANA-Video 2.5, un modelo de generación de vídeo a partir de texto con audio estéreo sincronizado, publicado por el usuario rootonchair sobre el modelo base de Efficient-Large-Model. El modelo base tiene 16,9B de parámetros y genera vídeo de hasta 1344×768 con sonido sincronizado; esta variante reduce el transformer de 33,9 GB a 10,5 GB mediante SVDQuant sin datos de calibración.

La cuantización emplea suavizado de rango de pesos (weight-span smoothing), una rama de bajo rango de rango 32 y grupos NVFP4 de 16 elementos. Incluye dos variantes: el modelo base (30 pasos con CFG) en la raíz del repositorio y un modelo de pocos pasos (8 o 4 pasos sin CFG) en la carpeta `fewstep/`. Solo se cuantiza el transformer; el codificador de texto y ambos VAE se descargan de sus repositorios originales en el primer uso.

Es relevante porque permite ejecutar un modelo de vídeo-audio de 16,9B en GPUs Blackwell con un huella de memoria tres veces menor, aunque requiere el runtime nunchaku-lite (no es compatible con Diffusers) y no funciona en GPUs anteriores a Blackwell. El repositorio está marcado como subida en curso: faltan la raíz y `fewstep/` en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto-a-video y audio (SanaVideo25) |
| Parametros totales | 16,9B (modelo base); tamaño exacto de esta variante cuantizada no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (grupos de 16), con SVDQuant: weight-span smoothing y rama low-rank de rango 32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint cuantizado en NVFP4) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del transformer SANA-Video 2.5 de Efficient-Large-Model, un modelo de 16,9B parámetros para generación de vídeo con audio estéreo sincronizado a 1344×768. La cuantización aplicada es SVDQuant con formato NVFP4: descomposición de bajo rango (rango 32) más una rama cuantizada con grupos de 16 y suavizado de rango de pesos, realizada sin datos de calibración. El resultado reduce el transformer de 33,9 GB a 10,5 GB.

Se distribuyen dos checkpoints: uno base de 30 pasos con CFG y uno de pocos pasos (8 o 4 pasos sin CFG). No se dispone de detalles sobre los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre innovaciones concretas de entrenamiento en la información proporcionada. La generación sigue un formato de prompt estructurado con campos como `integrated_multimodal_description`, `overall_soundscape` y `non_diegetic_music`.

## Capacidades

- Generación de vídeo a partir de texto con resolución de 1344×768.
- Generación de audio estéreo sincronizado con el vídeo (vídeo y sonido en un único modelo).
- Generación de diálogo hablado con etiquetas de hablante y de idioma en el prompt (por ejemplo, etiquetas `d` con identificador de idioma).
- Control de duración, altura, anchura, pasos y semilla mediante argumentos del script `generate.py`.
- Dos modos de inferencia: base (30 pasos con CFG) y pocos pasos (8 o 4 pasos sin CFG).
- Soporte multilingüe limitado a inglés y chino.
- No se menciona soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Generación de vídeo publicitario con audio: el modelo produce simultáneamente vídeo y sonido sincronizado, lo que evita pipelines separados de vídeo y audio para anuncios cortos.
- Creación de clips con diálogo hablado: el prompt estructurado permite especificar hablantes e idioma, útil para prototipos de escenas conversacionales en inglés o chino.
- Previsualización rápida de ideas mediante el checkpoint de pocos pasos: con 4 u 8 pasos sin CFG se obtienen borradores de forma más económica antes de renderizar con el modelo base de 30 pasos.
- Generación de contenido para redes sociales en resolución 1344×768: la cuantización NVFP4 reduce el requisito de VRAM, lo que permite desplegar el modelo en estaciones con GPU Blackwell.
- Investigación en cuantización de modelos de difusión: la variante sirve para comparar la calidad del modelo bf16 frente a NVFP4 con la misma semilla, como evidencian los ejemplos emparejados del repositorio.
- Evaluación de pipelines de vídeo-audio en entornos con memoria limitada: el transformer cuantizado de 10,5 GB facilita pruebas en GPUs de gama alta con menos de 24 GB frente a los 33,9 GB del original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye comparaciones cualitativas de vídeo y audio entre el modelo original en bf16 y la versión NVFP4 con el mismo prompt y semilla.

## Requisitos de hardware

- GPU Blackwell obligatoria para NVFP4: RTX 50 series o RTX PRO Blackwell. Para otras GPUs se indica la variante `rootonchair/SANA-Video_2.5-nunchaku-lite-int4`.
- Tamaño del transformer cuantizado: 10,5 GB (frente a 33,9 GB en el modelo original). La VRAM total debe sumar el codificador de texto y ambos VAE, que se descargan de sus repositorios originales.
- No cabe en GPUs consumer anteriores a Blackwell con NVFP4; para ellas existe la variante int4.
- Despliegue: no compatible con Diffusers (no existe clase de modelo SANA-Video 2.5 en Diffusers). Requiere SANA (NVlabs) y nunchaku-lite instalado desde GitHub; la versión 0.6.1 de PyPI no ejecuta este modelo.
- El script de ejemplo usa `torch.autocast("cuda", dtype=torch.bfloat16)` y carga el transformer sin memoria inicial (`init_empty_weights`) antes de aplicar `_patch_component`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Resolucion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| SANA-Video_2.5-nunchaku-lite-nvfp4 | 16,9B (base) | NVFP4 (SVDQuant) | 1344×768 + audio | Apache-2.0 | GPU Blackwell, nunchaku-lite |
| SANA-Video_2.5 (original) | 16,9B | bf16 (33,9 GB transformer) | 1344×768 + audio | Apache-2.0 (no confirmado en la informacion) | GPUs mas amplias |
| SANA-Video_2.5-nunchaku-lite-int4 | 16,9B (base) | int4 (SVDQuant) | 1344×768 + audio | Apache-2.0 | GPUs no Blackwell, nunchaku-lite |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- NVFP4 solo funciona en GPUs Blackwell (RTX 50 series o RTX PRO Blackwell); no se ejecuta en GPUs anteriores.
- Los checkpoints solo cargan con nunchaku-lite desde GitHub; no son compatibles con Diffusers y la versión 0.6.1 de PyPI no funciona con este modelo.
- El repositorio indica "Upload in progress": faltan la raíz y la carpeta `fewstep/` en el momento de la consulta.
- Solo se cuantiza el transformer; el codificador de texto y los VAE requieren descargas adicionales de sus repositorios originales.
- Idiomas limitados a inglés y chino.
- No se han publicado benchmarks cuantitativos; solo hay comparaciones cualitativas de ejemplos.
- El modelo es de generación de vídeo y audio: todos los vídeos de ejemplo, incluido el sonido, son generados por IA.
- Riesgo de alucinación visual y de contenido no fiel al prompt no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Variante int4: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-int4
- SANA (NVlabs): https://github.com/NVlabs/Sana#getting-started
- nunchaku-lite: https://github.com/rootonchair/nunchaku-lite@main
