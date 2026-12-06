# Yey467/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video desarrollado por Wan-AI (equipo asociado a Alibaba), publicado el 28 de julio de 2025. Forma parte de la familia Wan2.2 y se presenta como un modelo hibrido texto-a-video e imagen-a-video (TI2V) capaz de generar clips a 720P y 24 fps en una unica GPU de consumo como la RTX 4090. El repositorio aquí referenciado (Yey467/Wan2.2-TI2V-5B) es una copia espejo del checkpoint oficial Wan-AI/Wan2.2-TI2V-5B.

La innovacion principal de esta variante de 5B parametros es el uso del Wan2.2-VAE con una relacion de compresion de 16x16x4, que reduce drasticamente el coste computacional del proceso de difusion y permite generar video en alta definicion en hardware asequible. Frente a la variante MoE A14B de la misma familia, esta version prioriza la eficiencia y la facilidad de despliegue.

El modelo se distribuye bajo licencia Apache 2.0, con soporte para los idiomas ingles y chino, e integracion en Diffusers y ComfyUI. Es relevante porque acerca la generacion de video de calidad cinematografica a entornos academicos y de produccion con presupuesto limitado, sin depender de infraestructura de multiples GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (modelo de video generativo) con VAE de alta compresion Wan2.2-VAE (16x16x4) |
| Parametros totales | 5B (variante TI2V-5B) |
| Parametros activos | no disponible (esta variante no es MoE; la familia Wan2.2 incluye variantes MoE A14B aparte) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; la longitud de video generado no se especifica en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers / wan2.2) |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion para video construido sobre el VAE propietario Wan2.2-VAE, que alcanza una relacion de compresion espacial y temporal de 16x16x4. Esta compresion agresiva reduce el numero de tokens latentes que el modelo debe procesar, lo que explica que la variante de 5B parametros pueda generar 720P a 24 fps en una sola GPU de consumo. A diferencia de las variantes A14B de la familia, que emplean una arquitectura Mixture-of-Experts (MoE) para separar el proceso de denoising por timesteps, esta variante TI2V-5B no es MoE segun la informacion disponible.

En cuanto a los datos de entrenamiento, la model card indica que Wan2.2 se entreno con un 65,6% mas de imagenes y un 83,2% mas de videos que Wan2.1, e incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para permitir un control cinematografico preciso. No se especifica el numero exacto de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de un VAE de alta compresion con un unico modelo capaz de realizar tanto texto-a-video como imagen-a-video.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720P y 24 fps.
- Generacion de video a partir de una imagen inicial (image-to-video) a 720P y 24 fps.
- Generacion hibrida TI2V: combina prompt de texto e imagen de referencia en una misma inferencia.
- Control de estetica cinematografica: iluminacion, composicion, contraste y tono de color ajustables mediante prompt.
- Generacion de movimiento complejo y semantica mejorada respecto a Wan2.1, gracias al mayor volumen de datos de entrenamiento.
- Soporte multilingue de prompts en ingles y chino.
- Integracion con Diffusers, ComfyUI y codigo de inferencia multi-GPU.
- No se documenta soporte de tool calling, function calling ni modo agente (no aplica a un modelo de difusion de video).

## Casos de uso

- Prototipado de anuncios y contenido de marketing: generar clips de 720P a 24 fps a partir de un prompt o una imagen de producto, con control de iluminacion y tono, en una unica RTX 4090.
- Previsualizacion de storyboards en cine y animacion: convertir bocetos o frames clave en video animado para validar secuencias antes de la produccion final.
- Generacion de material para redes sociales: crear videos cortos verticales u horizontales a partir de texto, con estilos visuales ajustables mediante etiquetas esteticas.
- Investigacion academica en generacion de video: el modelo es desplegable en un solo GPU de consumo, lo que facilita experimentos reproducibles con licencia Apache 2.0.
- Creacion de contenido para e-commerce: animar imagenes de catalogo (image-to-video) para mostrar productos en movimiento con calidad 720P.
- Educacion y divulgacion: generar visualizaciones animadas de conceptos a partir de descripciones textuales, con prompts en ingles o chino.
- Integracion en pipelines de ComfyUI o Diffusers: automatizar la generacion por lotes de clips dentro de flujos de postproduccion existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma alcanzar "TOP performance among all open-sourced and closed-sourced models" y ser "one of the fastest 720P@24fps models currently available", pero no se proporcionan tablas numericas de metricas como FVD, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que el modelo puede ejecutarse en una unica GPU de consumo como la RTX 4090 (24 GB de VRAM).
- GPU recomendadas: RTX 4090 para inferencia en consumo; el codigo de inferencia oficial soporta multi-GPU, por lo que tambien es viable en A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, segun la model card, en una RTX 4090.
- Opciones de despliegue: Diffusers, ComfyUI y el repositorio oficial Wan2.2 (GitHub Wan-Video/Wan2.2) con scripts de inferencia; requiere torch >= 2.4.0.
- Latencia y throughput: no se proporcionan cifras concretas; solo se afirma que es uno de los modelos 720P@24fps mas rapidos disponibles.
- Tamano del repositorio: 34,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P @ 24 fps, T2V + I2V | No disponible (metricas) | apache-2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P, solo T2V | No disponible (metricas) | apache-2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | 480P y 720P, solo I2V | No disponible (metricas) | apache-2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Base de la generacion anterior | no disponible en la informacion | GitHub Wan-Video/Wan2.1 |

La comparativa se limita a la propia familia Wan2.2 y Wan2.1, ya que la informacion proporcionada no incluye datos de modelos competidores de otros desarrolladores ni metricas cuantitativas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos web y esteticos curados, es previsible que herede sesgos de representacion, pero no se detalla.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede producir contenido fisicamente inconsistente o artefactos en movimientos complejos; no se cuantifica.
- Limitaciones de idioma: prompts soportados en ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento y de las dependencias (torch, diffusers) antes de produccion.
- El repositorio referenciado (Yey467/Wan2.2-TI2V-5B) es una copia espejo con 0 descargas y 0 likes; para produccion se recomienda usar el checkpoint oficial Wan-AI/Wan2.2-TI2V-5B.
- La longitud y resolucion exactas del video generado no se especifican mas alla de 720P y 24 fps.
- No se proporcionan metricas de benchmarks ni latencias medidas, lo que dificulta la evaluacion objetiva previa al despliegue.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Yey467/Wan2.2-TI2V-5B
- Hugging Face oficial: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- GitHub Wan2.1: https://github.com/Wan-Video/Wan2.1
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web: https://wan.video
- Blog: https://wan.video/welcome
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
