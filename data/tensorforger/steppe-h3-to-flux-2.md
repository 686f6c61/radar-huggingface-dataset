# TensorForger/Steppe-H3-to-Flux.2

## Resumen

Steppe H3 → FLUX.2 es un traductor de latentes desarrollado por TensorForger que convierte un latente generado por MiniMax-H3-Image en el latente equivalente del VAE de FLUX.2, de modo que este último pueda decodificar la imagen final. No es un modelo generativo de texto ni un modelo de difusión completo: es un adaptador ligero (193M de parámetros) que opera directamente sobre el espacio latente, sin prompt y sin una segunda pasada de muestreo del modelo base. Su propósito es corregir la pérdida de detalle fino (caras pequeñas, texto, texturas) que introducen los decodificadores nativos de H3-Image.

El modelo se apoya en la arquitectura de MiniMax-H3-Image (espacio latente de 24 canales con factor de compresión 16x) y produce latentes compatibles con el VAE de FLUX.2, que actúa como decodificador final. La innovación principal es que realiza la traducción en un solo paso, con un coste declarado de 97 ms para una imagen de 1024 px incluyendo la decodificación pequeña de FLUX.2, lo que supone el doble de velocidad que el decodificador P-H3-Image. Funciona a cualquier resolución y relación de aspecto, con entrenamiento sobre imágenes completas de hasta 4 MP y pruebas hasta 8 MP.

Su relevancia actual radica en que permite reutilizar la cadena de decodificación y reescalado de FLUX.2 (incluyendo Steppe-Flux.2 para un upscale 2x previo a la decodificación) sobre generaciones de MiniMax-H3-Image, mejorando la fidelidad final sin reentrenar el modelo base. Está pensado para el ecosistema ComfyUI mediante los nodos ComfyUI-Steppe (versión 1.2.0 o superior) y se distribuye bajo la licencia comunitaria de MiniMax-H3-Image.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (latent translator) sobre espacio latente VAE; base lineal fija más componente residual, según metadatos del repo |
| Parámetros totales | 193M (`steppe_h3_to_flux_2_200M_1step`); 192M (`steppe_h3_to_flux_2_200M_base`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantización | Pesos en bfloat16; base lineal fija y estadísticas residuales en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | minimax-h3-image-community-license-agreement (licencia comunitaria de MiniMax-H3-Image) |
| Formato de pesos | safetensors (bfloat16), con configuración en los metadatos; `config.json` como catálogo del repo |

## Arquitectura y entrenamiento

Steppe es una familia de modelos generativos pequeños que operan directamente sobre latentes de VAE. En este caso concreto, el modelo es un traductor que toma un latente de MiniMax-H3-Image (24 canales, factor 16x) y lo transforma en el latente correspondiente del VAE de FLUX.2, manteniendo la misma resolución y sin necesidad de prompt ni de un segundo muestreo del modelo base. La arquitectura combina una base lineal fija con un componente residual, cuyos parámetros se almacenan en float32, mientras que los pesos del modelo van en bfloat16.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un traductor de latentes). Sí se indica que el entrenamiento se realizó sobre imágenes completas de hasta 4 MP y que el modelo se probó hasta 8 MP, con soporte para cualquier resolución y relación de aspecto. La innovación técnica destacable es la traducción en un solo paso (1 step) con un coste de 97 ms para 1024 px incluyendo la decodificación pequeña de FLUX.2, lo que lo hace 2x más rápido que el decodificador P-H3-Image. La variante `base` permite entre 1 y 200 pasos (30 recomendados) con CFG sobre `hff` para mayor control e investigación.

## Capacidades

- Traducción de latentes de imagen: convierte un latente de MiniMax-H3-Image en un latente de FLUX.2 decodificable por el VAE de FLUX.2.
- Decodificación de alta fidelidad: preserva detalle fino (caras pequeñas, texto, texturas) que los decodificadores nativos de H3-Image pierden.
- Resolución y relación de aspecto arbitrarias: entrenado con imágenes completas de hasta 4 MP y probado hasta 8 MP.
- Traducción en un solo paso: 97 ms para 1024 px incluyendo la decodificación pequeña de FLUX.2.
- Encadenamiento con upscalers de FLUX.2: el latente resultante es un latente estándar de FLUX.2, por lo que Steppe-Flux.2 puede reescalarlo 2x antes de la decodificación.
- Integración con ComfyUI mediante los nodos ComfyUI-Steppe (1.2.0 o superior), con nodos `Steppe Translate Latent` y `Steppe Translate Latent (Advanced)` (parámetros `negative_hff`, `shift`, `noise_scale`).
- No soporta latentes de vídeo de MiniMax-H3 ni latentes de otros VAE distintos de los indicados.

## Casos de uso

- Mejora de la decodificación en pipelines de MiniMax-H3-Image: insertar `Steppe Translate Latent` entre el `KSampler` de H3-Image y el `VAE Decode` de FLUX.2 en ComfyUI para obtener imágenes finales con mayor detalle fino sin cambiar el modelo generador.
- Restauración de detalle en retratos y caras pequeñas: al decodificar con el VAE de FLUX.2 en lugar del decodificador nativo de H3, se recuperan rasgos faciales y texturas que el decodificador original suaviza, según las comparativas publicadas en la model card.
- Generación de texto e imagen con tipografía legible: el modelo está orientado a preservar texto fino en la imagen final, útil en carteles, infografías o mockups generados con H3-Image.
- Flujos de upscale 2x: encadenar `Steppe Translate Latent` con `Steppe Upscale Latent` (modelo Steppe-Flux.2) antes de la decodificación para obtener imágenes de mayor resolución manteniendo la coherencia del latente.
- Investigación sobre traducción de latentes entre VAEs: la variante `base` permite ajustar pasos (1-200), CFG sobre `hff` y otros parámetros, lo que la hace adecuada para estudiar el mapeo entre espacios latentes de distintos modelos.
- Prototipado rápido en ComfyUI: al instalarse vía ComfyUI-Manager y descargar los modelos automáticamente en el primer uso, permite integrar la mejora de decodificación en flujos existentes con cambios mínimos en el grafo.

## Benchmarks y rendimiento

| Métrica | Steppe H3 → FLUX.2 | MiniMax-H3 VAE | P-H3-Image |
|---|---|---|---|
| Patch FID | 1.53 | 2.44 | 2.01 |
| FID | Mejor que MiniMax-H3 VAE (sin cifra) | Referencia | No disponible |
| PSNR | Mejor que MiniMax-H3 VAE (sin cifra) | Referencia | No disponible |
| Color | Mejor que MiniMax-H3 VAE (sin cifra) | Referencia | No disponible |
| Tiempo (1024 px, incl. decode pequeño FLUX.2) | 97 ms | No disponible | 2x más lento que Steppe |

La model card indica que Steppe es mejor que el VAE de MiniMax-H3 en todas las métricas evaluadas (patch FID, FID, PSNR y color) y que obtiene el mayor detalle fino de todos los decodificadores de H3. No se publican cifras concretas de FID, PSNR ni color más allá del patch FID.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,8 GB y los pesos son de 192-193M de parámetros en bfloat16, por lo que la huella del traductor es reducida. A ello hay que sumar la VRAM del VAE de FLUX.2 (small o completo) y la del modelo MiniMax-H3-Image que genera el latente de entrada.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del traductor, cualquier GPU capaz de ejecutar MiniMax-H3-Image y el VAE de FLUX.2 debería poder alojarlo.
- ¿Cabe en GPU de consumo? No disponible como dato explícito; el tamaño del adaptador (0,8 GB de repo) sugiere que sí, pero el requisito real vendrá determinado por el modelo base y el VAE.
- Opciones de despliegue: ComfyUI con los nodos ComfyUI-Steppe (1.2.0 o superior), instalables vía ComfyUI-Manager (`comfy node install steppe`). Los ficheros también pueden colocarse manualmente en `ComfyUI/models/latent_upscale_models`. No se documentan otras opciones (vLLM, llama.cpp, TGI, Ollama) por tratarse de un modelo de imagen.
- Latencia y throughput: 97 ms para una imagen de 1024 px incluyendo la decodificación pequeña de FLUX.2, según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe H3 → FLUX.2 | Traductor de latentes | 192-193M | H3-Image latent → FLUX.2 latent | minimax-h3-image-community-license-agreement | Hugging Face + ComfyUI-Steppe |
| MiniMax-H3 VAE (decodificador nativo) | Decodificador VAE | No disponible | H3 latent → imagen | Ligada a MiniMax-H3-Image | Incluido con el modelo base |
| P-H3-Image VAE | Decodificador VAE | No disponible | H3 latent → imagen | No disponible | Referenciado en la model card |
| Steppe-Flux.2 | Upscaler de latentes | No disponible | Upscale 2x de latentes FLUX.2 | No disponible | Hugging Face |

La comparativa se limita a los decodificadores y adaptadores del ecosistema H3/FLUX.2 mencionados en la información disponible; no se han encontrado alternativas de otros fabricantes con la misma función documentadas en la búsqueda.

## Limitaciones y advertencias

- Solo procesa imágenes: no admite latentes de vídeo de MiniMax-H3.
- Solo es compatible con latentes de MiniMax-H3-Image (VAE `minimax_h3_image_vae`) y, en teoría, con modelos que compartan ese espacio latente (24 canales, 16x), aunque esto último no está probado.
- No soporta latentes de otros VAE distintos de los indicados; para latentes de FLUX.2 debe usarse Steppe-Flux.2 y para Wan 2.1, Steppe-Wan2.1.
- Requiere decodificar con un VAE de FLUX.2 (small decoder recomendado o VAE completo); TAEF2 funciona pero rinde peor que el decodificador nativo de H3.
- El modelo se marca como experimental en la propia model card ("a new kind of Steppe model").
- Licencia comunitaria de MiniMax-H3-Image: es necesario revisar el acuerdo antes de cualquier uso comercial, ya que impone condiciones específicas.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas por tratarse de un traductor de latentes sin componente lingüístico; no disponible.
- La calidad final depende del latente de entrada generado por MiniMax-H3-Image y del VAE de FLUX.2 empleado en la decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-H3-to-Flux.2
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Nodos ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Steppe-Flux.2 (upscaler): https://huggingface.co/TensorForger/Steppe-Flux.2
- Steppe-Wan2.1: https://huggingface.co/TensorForger/Steppe-Wan2.1
- FLUX.2 small decoder: https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- Repositorio de assets del autor: https://github.com/tensorforger/tensorforger
