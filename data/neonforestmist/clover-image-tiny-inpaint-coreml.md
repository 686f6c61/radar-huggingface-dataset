# neonforestmist/Clover-Image-Tiny-Inpaint-CoreML

## Resumen

Clover Image Tiny Inpaint Core ML es la conversión a formato Core ML del modelo de inpainting `neonforestmist/Clover-Image-Tiny-Inpaint`, desarrollado por el autor independiente neonforestmist. Su propósito es ejecutar inpainting de imágenes de 512 × 512 de forma completamente local en iPhone e iPad, sin depender de servidores externos ni de conexión a internet una vez instalados los recursos.

El modelo mantiene los mismos pesos entrenados que la versión Diffusers (un checkpoint de inpainting de nueve canales); Core ML solo cambia el formato de ejecución. Se distribuye como un pipeline de dos etapas en FP16 de 1,79 GB que requiere iOS 18 o superior y se integra con la aplicación `Clover-Image-Tiny-iOS`, que descarga, verifica e instala los recursos automáticamente.

Es relevante porque demuestra un flujo de producción completo para Stable Diffusion en dispositivos Apple: conversión a Core ML, verificación por SHA-256, prueba de humo en macOS y validación en un iPhone 15 físico. La licencia CreativeML Open RAIL-M permite uso comercial con restricciones de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion (U-Net de 9 canales para inpainting), pipeline de dos etapas en Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto: Float16 [1, 768, 1, 77]) |
| Tipos de cuantizacion | FP16 (pipeline de producción); artefactos comprimidos y stateful de investigación retenidos en el repo |
| Idiomas soportados | no disponible (el prompt de texto se procesa con el tokenizador y el text encoder del runtime Clover) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M) |
| Formato de pesos | Core ML (`.mlmodelc`), manifiesto JSON con checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo es un U-Net de difusión para inpainting con nueve canales de entrada: latente ruidoso (4 canales), máscara (1 canal) y latente de la imagen enmascarada (4 canales). El pipeline de producción consta de dos etapas: `pipeline-v1/UnetPipeline.mlmodelc` (U-Net completo en FP16, 1,72 GB) y `VAEEncoder.mlmodelc` (68,5 MB), con el handoff entre etapas gestionado por Core ML para reducir la vida útil de los tensores intermedios grandes sin alterar el cálculo del U-Net. El runtime Clover (aproximadamente 994,9 MB) aporta el tokenizador, el text encoder y el VAE decoder, de modo que este repositorio no duplica esos componentes.

La entrada del U-Net es Float16 `[1, 9, 64, 64]`, el timestep Float16 `[1]`, el texto Float16 `[1, 768, 1, 77]` y la salida de predicción de ruido Float32 `[1, 4, 64, 64]`. La máscara sigue la semántica blanco = regenerar, negro = conservar. La región fuente seleccionada se sustituye por gris neutro antes de la codificación VAE (que se convierte en cero tras normalizar a `[-1, 1]`). Para máscaras pequeñas, el runtime iOS usa un recorte enfocado de 512 × 512 con contexto circundante y compone el resultado a través de la máscara exacta del usuario; los píxeles fuera de la máscara se copian directamente de la imagen original. El scheduler recomendado es DPM-Solver++ multistep con 20 pasos y guidance scale 6,0.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los LoRA creados para el modelo Clover Create (U-Net de cuatro canales) no son aplicables directamente a este U-Net de nueve canales; para distribuir un estilo de inpainting hay que entrenarlo o adaptarlo al checkpoint de inpainting y fusionarlo antes de la conversión a Core ML.

## Capacidades

- Inpainting de imágenes de 512 × 512 con máscara definida por el usuario (blanco regenera, negro conserva).
- Generación de contenido nuevo dentro de la región enmascarada a partir de un prompt de texto.
- Composición exacta: los píxeles fuera de la máscara se copian de la imagen original sin alteración.
- Recorte enfocado con contexto circundante para máscaras pequeñas.
- Ejecución completamente local en dispositivo tras la instalación, sin llamadas a red.
- Compatibilidad con el runtime Clover para tokenización, codificación de texto y decodificación VAE.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Edición fotográfica en iOS: eliminar objetos no deseados de una foto seleccionando una máscara; el modelo regenera la zona con contexto circundante y conserva intacto el resto de la imagen gracias a la composición exacta por máscara.
- Retoque de producto en comercio electrónico: sustituir fondos o elementos de una imagen de producto en 512 × 512 directamente en el dispositivo, sin subir imágenes a un servidor, lo que reduce riesgos de privacidad y costes de infraestructura.
- Creación de contenido para redes sociales: rellenar zonas vacías o corregir imperfecciones en capturas y fotografías antes de publicarlas, con un flujo de 20 pasos y guidance 6,0 recomendado.
- Aplicaciones de privacidad: difuminar o regenerar regiones sensibles (rostros, matrículas, documentos) en la propia aplicación iOS, ya que la inferencia no sale del dispositivo.
- Herramientas de diseño y maquetación: completar áreas de una imagen base con un prompt de texto para prototipar variaciones visuales rápidas en iPad.
- Restauración de imágenes antiguas o dañadas: regenerar zonas con rasguños o manchas seleccionadas por máscara, manteniendo el resto de la fotografía original.
- Integración en apps de terceros: el pipeline Core ML y el manifiesto con checksums SHA-256 permiten empaquetar y verificar los recursos de forma reproducible en una app iOS 18+.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única medida de rendimiento documentada es una prueba de humo en un iPhone 15 físico con iOS 26.6 y una edición enmascarada de 30 pasos, que completó en aproximadamente 73 segundos en el entorno de validación XCTest/debug. El autor indica explícitamente que no es un benchmark formal y que la compilación inicial de Core ML y el estado térmico del dispositivo pueden alterar materialmente la latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el pipeline de producción ocupa 1,79 GB en disco (U-Net FP16 de 1,72 GB y VAEEncoder de 68,5 MB) más aproximadamente 994,9 MB del runtime Clover.
- GPU recomendadas: no se especifican GPU de escritorio; el destino es Apple Silicon en iPhone e iPad con iOS 18 o superior.
- Cabe en consumer GPU: no aplica; el formato Core ML está orientado a dispositivos Apple.
- Opciones de despliegue: Core ML en iOS 18+ mediante la app `Clover-Image-Tiny-iOS` y el manifiesto `manifest-pipeline.json`; para la versión Diffusers del modelo base se usaría el ecosistema Diffusers, no documentado en esta ficha.
- Latencia y throughput estimados: aproximadamente 73 segundos para una edición de 30 pasos en un iPhone 15 físico en entorno de depuración; no es un benchmark formal.
- Requisitos de runtime: entrada del U-Net Float16 `[1, 9, 64, 64]`, timestep Float16 `[1]`, texto Float16 `[1, 768, 1, 77]`, salida Float32 `[1, 4, 64, 64]`.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover Image Tiny Inpaint Core ML | Inpainting SD, 9 canales | 512 × 512 | Core ML (FP16) | CreativeML Open RAIL-M | Hugging Face, app iOS |
| Clover Image Tiny Inpaint | Inpainting SD, 9 canales (mismos pesos) | 512 × 512 | Diffusers | CreativeML Open RAIL-M | Hugging Face |
| Clover Create | SD de 4 canales (no inpainting) | no disponible | Diffusers | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros totales para comparar el rendimiento numérico con alternativas. La diferencia clave frente a Clover Image Tiny Inpaint es el formato de ejecución (Core ML frente a Diffusers), no los pesos aprendidos. Frente a Clover Create, el U-Net de nueve canales no acepta LoRA de cuatro canales sin adaptación previa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Stable Diffusion, hereda los sesgos del modelo base, no detallados en la información disponible.
- Riesgo de alucinación: como modelo generativo de imágenes, puede producir contenido incoherente o no fiel al prompt dentro de la región enmascarada.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; la entrada de texto está limitada a 77 tokens (forma `[1, 768, 1, 77]`).
- Restricciones de licencia: CreativeML Open RAIL-M permite uso comercial pero impone restricciones de uso responsable; hay que revisar sus cláusulas antes de distribuir en producción.
- Compatibilidad de LoRA: los LoRA de Clover Create (cuatro canales) no se pueden aplicar directamente al U-Net de inpainting de nueve canales; deben entrenarse o adaptarse y fusionarse antes de la conversión a Core ML.
- Requisito de plataforma: mínimo iOS 18; el pipeline de producción usa `manifest-pipeline.json`, no el antiguo `manifest.json`.
- Dependencia externa: requiere la instalación separada del runtime Clover (aproximadamente 994,9 MB) para tokenizador, text encoder y VAE decoder.
- Latencia: la prueba de humo de 73 segundos en iPhone 15 no es un benchmark formal; la compilación inicial de Core ML y el estado térmico del dispositivo pueden cambiar los tiempos.
- Artefactos de investigación: el repositorio conserva artefactos comprimidos y stateful que no son el punto de entrada de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neonforestmist/Clover-Image-Tiny-Inpaint-CoreML
- Modelo base (Diffusers): https://huggingface.co/neonforestmist/Clover-Image-Tiny-Inpaint
- Aplicación iOS: https://github.com/neonforestmist/Clover-Image-Tiny-iOS
- Manifiesto de producción: manifest-pipeline.json (dentro del repositorio de Hugging Face)
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
