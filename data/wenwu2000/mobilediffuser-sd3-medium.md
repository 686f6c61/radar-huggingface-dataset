# Wenwu2000/MobileDiffuser-SD3-medium

## Resumen

MobileDiffuser-SD3-medium es un repositorio de recursos Core ML compilados para ejecutar modelos de difusion texto-a-imagen completamente en dispositivos iPhone, aprovechando el Apple Neural Engine (ANE). Lo mantiene el desarrollador Wenwu2000 como backend de la aplicacion iOS de codigo abierto MobileDiffuser, y agrupa dos familias de modelos: Stable Diffusion 3 Medium (destilado a 2 y 4 pasos, con el student ReSeed) y FLUX.2 Klein 4B (destilado a 4 pasos). El nombre del repositorio responde a razones historicas y ya no refleja todo su contenido.

El problema que resuelve es la inferencia local de difusion de alta calidad sin depender de servidores: los pesos se convierten a etapas Core ML con cuantizacion INT8 y se dividen por bloques del transformer para que quepan y se ejecuten en el ANE de un telefono. La app descarga los recursos desde este mismo repositorio, por lo que actua como distribucion de artefactos mas que como un modelo unico entrenado por el autor.

Es relevante porque demuestra generacion de imagenes de 1024 x 1024 en un iPhone 15 Pro en torno a 41-45 segundos con FLUX.2 Klein y unos 31 segundos con SD3 Medium, con un consumo de memoria de app de 230 MB y 146 MB respectivamente. La licencia es mixta y remite a la model card; los pesos derivan de modelos base con condiciones propias que hay que revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (MMDiT en SD3 Medium; denoiser FLUX.2 Klein con bloques Double/Single), compilado a etapas Core ML con atencion query-chunked exacta en 1024 |
| Parametros totales | SD3 Medium: no disponible en la informacion; FLUX.2 Klein: 4B (segun el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; prompts de 256 tokens en FLUX.2 Klein, sin dato para SD3 Medium |
| Tipos de cuantizacion | INT8 lineal simetrico en el denoiser; pesos MLX 4-bit en el checkpoint auxiliar `sd3-medium-4step-mlx-4bit`; tablas RoPE y embeddings en f16 |
| Idiomas soportados | no disponible (prompts en lenguaje natural; sin desglose por idioma) |
| Licencia | mixta, ver model card (`license: other`, `mixed-see-model-card`) |
| Formato de pesos | Core ML compilado (`.mlmodelc`), safetensors en `checkpoints/`, MLX 4-bit en carpeta auxiliar |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: convierte y destila checkpoints existentes. Por un lado incluye Stable Diffusion 3 Medium en dos variantes destiladas: un student de 2 pasos y un student de 4 pasos ReSeed (con `ReSeedBiases.json` y un bloque transformer por etapa, Stage0 a Stage24). La fuerza ReSeed 0 corresponde al student plano, de modo que un unico conjunto de pesos sirve para ambos modos. Por otro lado incluye FLUX.2 Klein 4B destilado a 4 pasos, con el denoiser dividido en `Embed`, `Double0..4`, `Single0..19` y `Final`, y un encoder de texto basado en las primeras 27 capas de Qwen3-4B mas su tabla de embeddings.

La innovacion tecnica esta en la conversion para ANE: shapes fijos, ejecucion en `cpuAndNeuralEngine`, atencion exacta por chunks de query en las carpetas de 1024, decodificacion VAE por mosaicos de 3 x 3 (el VAE de 512 se reutiliza para 1024) y separacion del denoiser en etapas compilables. Una actualizacion del 15 de noviembre de 2026 sustituyo las etapas del denoiser de Klein y las tablas RoPE por una disposicion de memoria distinta y proyecciones fusionadas divididas en lineales mas estrechas, lo que redujo el tiempo de denoising entre un 40 y un 50 por ciento en el Neural Engine. Todos los modelos estan destilados en pasos y en guidance, por lo que debe usarse escala de guidance 1.0.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 y 1024 pixeles con SD3 Medium y FLUX.2 Klein.
- Generacion en 2 pasos (SD3 Medium) y en 4 pasos (SD3 Medium ReSeed y FLUX.2 Klein), con modo rapido de Klein que hace 3 pasos a 512 y 1 a 1024.
- Ejecucion completamente local en iPhone sobre el Apple Neural Engine, sin conexion a servidores.
- Prompt de hasta 256 tokens en FLUX.2 Klein mediante el encoder Qwen3-4B truncado.
- Seleccion de fuerza ReSeed en el student de SD3 Medium (0 equivale al student plano).
- Decodificacion VAE por mosaicos para salida a 1024 con el VAE de 512.
- No soporta tool calling, agentes, vision de entrada, audio ni modos de razonamiento: es exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de imagenes offline en apps iOS: el modelo se integra como etapas Core ML en una app Swift y produce imagenes de 512 o 1024 sin red, util para entornos sin conectividad o con requisitos de privacidad estrictos.
- Prototipado rapido de conceptos visuales en movilidad: con SD3 Medium a 2 pasos y unos 5,6 segundos por imagen a 512, sirve para iterar bocetos en el propio telefono durante una reunion o sesion de diseno.
- Ilustracion de contenido para apps de notas o mensajeria: FLUX.2 Klein a 1024 en 41-45 segundos permite generar una imagen de portada aceptable sin salir del dispositivo.
- Demos y pruebas de aceptacion de pipelines de difusion en ANE: el repositorio incluye scripts de reproduccion (`docs/REPRODUCING_MODELS.md`, `docs/ANE_1024.md`, `docs/RESEED.md`, `docs/FLUX2_KLEIN.md`) para validar conversiones y medir latencias.
- Modo rapido en dispositivos con poca memoria: el flujo de 3 pasos a 512 y 1 a 1024 de Klein tarda unos 22,5 segundos y consume 225 MB, adecuado para sesiones interactivas en primer plano.
- Investigacion sobre destilacion de pasos en difusion: los checkpoints fuente en `checkpoints/` (16,7 GB en safetensors) y los pesos MLX 4-bit permiten estudiar el student ReSeed y comparar variantes de cuantizacion.
- Distribucion de artefactos para equipos de desarrollo iOS: la app descarga los recursos directamente del repositorio, lo que simplifica el despliegue de builds de prueba sin empaquetar 54,9 GB en el binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, MMLU u otros) en la informacion disponible. Los unicos datos medidos son de latencia y memoria en iPhone 15 Pro con iOS 18.5 y `cpuAndNeuralEngine`, en ejecuciones en caliente:

| Modelo | Resolucion | Tiempo total | Memoria de app |
|---|---:|---:|---:|
| SD3 Medium 2 pasos | 512 | ~5,6 s | ~86 MB |
| SD3 Medium 4 pasos (+ ReSeed) | 512 | ~9,4 s | ~58 MB |
| SD3 Medium 4 pasos (+ ReSeed) | 1024 | ~31 s | ~146 MB |
| FLUX.2 Klein 4 pasos | 512 | ~12,5 s | ~110 MB |
| FLUX.2 Klein 4 pasos, resolucion completa | 1024 | ~41-45 s | ~230 MB |
| FLUX.2 Klein 4 pasos, modo rapido | 1024 | ~22,5 s | ~225 MB |

La primera generacion tras la instalacion compila las etapas en el telefono: unos 45 segundos para SD3 Medium a 1024 y varios minutos para FLUX.2 Klein.

## Requisitos de hardware

- Plataforma objetivo: iPhone con Apple Neural Engine; las medidas de referencia son de un iPhone 15 Pro con iOS 18.5.
- Memoria de app observada: entre 58 MB y 230 MB segun modelo y resolucion, muy por debajo de lo que exigiria ejecutar los pesos completos en GPU de escritorio.
- Almacenamiento: el repositorio ocupa 54,9 GB; las carpetas individuales van de 1,3 GB (MLX 4-bit) a 16,7 GB (`checkpoints/`), pasando por 2,9 GB por carpeta de SD3 Medium y 3,9-7,5 GB para las de FLUX.2 Klein.
- GPU de escritorio: no disponible; no se documentan requisitos para A100, H100 ni RTX 4090 porque el formato Core ML esta pensado para el ANE. La generacion del collage de ejemplo se renderizo en un Mac, sin especificar hardware.
- Opciones de despliegue: app MobileDiffuser (rama `MCL`), colocacion manual de carpetas en `Application Support/MobileDiffuserModels/` o empaquetado en el target de la app; descarga mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Los recursos estan compilados para shapes fijos y no deben mezclarse archivos antiguos y nuevos de las carpetas de Klein.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileDiffuser-SD3-medium (este) | SD3 Medium y FLUX.2 Klein 4B | 512 y 1024 | Local en iPhone (ANE), 5,6-45 s | Mixta, ver model card | Hugging Face, 0 descargas, 0 likes |
| stabilityai/stable-diffusion-3-medium | No disponible en la informacion | No disponible | GPU de escritorio o servidor | Stability AI Community License (segun modelo base) | Hugging Face |
| black-forest-labs/FLUX.2-klein-4B | 4B | No disponible | GPU de escritorio o servidor | Segun modelo base | Hugging Face |

La comparativa de calidad frente a los modelos base no puede establecerse con los datos disponibles: no hay benchmarks publicados en la informacion proporcionada y los pesos estan destilados y cuantizados a INT8, lo que introduce diferencias respecto a los originales.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al derivar de SD3 Medium y FLUX.2 Klein hereda los sesgos de sus datasets de entrenamiento, no descritos aqui.
- Alucinacion y fidelidad: los modelos estan destilados en pasos y guidance (escala 1.0 obligatoria) y el denoiser esta cuantizado a INT8; la calidad puede diferir de los checkpoints originales y de las versiones previas del repositorio.
- Compatibilidad: los archivos antiguos y nuevos de las carpetas de Klein no deben mezclarse; si se descargo una carpeta el 15 de noviembre de 2026 o antes, hay que volver a descargarla.
- Dependencia de hardware: shapes fijos y ejecucion en `cpuAndNeuralEngine`; no esta pensado para GPU de escritorio ni para otros runtimes.
- Memoria y compilacion: la primera generacion compila las etapas en el dispositivo (hasta varios minutos con Klein), lo que afecta a la experiencia de primer uso.
- Idiomas: no hay desglose de idiomas soportados; el encoder de texto de Klein usa 256 tokens, lo que limita prompts largos.
- Licencia: mixta y remitida a la model card; es imprescindible revisar las condiciones de SD3 Medium y FLUX.2 Klein antes de cualquier uso comercial.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y su nombre no refleja su contenido actual, lo que puede confundir a quien lo integre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wenwu2000/MobileDiffuser-SD3-medium
- Codigo de la app (rama MCL): https://github.com/TWWinde/MobileDiffuser/tree/MCL
- Documentacion de la app: https://github.com/TWWinde/MobileDiffuser/tree/MCL/docs
- Pagina del proyecto: https://twwinde.github.io/mobilediffuser-project-page/
- Pagina del proyecto ReSeed: https://twwinde.github.io/reseed-project-page/
- Modelo base SD3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia (seccion de la model card): https://huggingface.co/Wenwu2000/MobileDiffuser-SD3-medium#licenses
