# Thox-ai/ThoxImage-Mini

## Resumen

ThoxImage-Mini es un paquete de inferencia de generación de texto-imagen (pipeline Qwen-Image-2.1-Turbo) empaquetado por Thox-ai como variante optimizada para un perfil de dispositivo concreto: el tier ThoxMini (P4, 4 GB). Incluye un denoiser DiT destilado de 7B en formato GGUF (cuantización AD-Q2_K) y un VAE en bf16, y se ejecuta con stable-diffusion.cpp en el cronograma Turbo (8 pasos, CFG 1.0, sampler Euler, lista de sigmas fija). El repositorio total ocupa 3,23 GB.

Es relevante porque documenta un caso de despliegue de difusión por capas (split pipeline) en hardware de baja memoria: el codificador de texto (basado en Qwen3-VL-8B, con ablación de la dirección de rechazo por AtomicChat) no se empaqueta y se sirve desde un nodo de la malla MeshStack. Thox no ha entrenado ni cuantizado los pesos: solo selecciona cuantizaciones, empaqueta y documenta el perfil de ejecución. La model card advierte que la variante es experimental y no está verificada de extremo a extremo en hardware de su clase.

El uso comercial está restringido: el denoiser y el VAE están bajo la Qwen Research License (2026-09-20), solo para fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline text-to-image con denoiser DiT destilado (8 pasos) + VAE + codificador de texto externo Qwen3-VL-8B |
| Parametros totales | 7.115.124.736 (denoiser, segun metadatos del Hub); el VAE suma 675.509.688 B en bf16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | Denoiser AD-Q2_K (GGUF); VAE bf16 (safetensors). Contacto de la cuantizacion: 2.553.333.472 B |
| Idiomas soportados | no disponible (el prompt se procesa via el codificador de texto; la card no enumera idiomas) |
| Licencia | qwen-research (Qwen Research License Agreement 2026-09-20), solo uso no comercial; el codificador de texto es Apache-2.0 segun la card |
| Formato de pesos | GGUF (denoiser) y safetensors (VAE) |

## Arquitectura y entrenamiento

El componente principal es un denoiser Diffusers Transformer (DiT) de 7B destilado en pasos (Turbo), convertido a GGUF por AtomicChat a partir del checkpoint oficial de Qwen. El VAE proviene de Comfy-Org/Qwen-Image-2.1 y se guarda en bf16. El codificador de texto es Qwen3-VL-8B-Instruct con una edición de ablación (proyección fuera de la dirección de rechazo) realizada por AtomicChat; los GGUFs del codificador no están incluidos en este repositorio y se sirven desde variantes ThoxImage-Key o ThoxImage-Clip en la malla.

No hay información sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO). Thox declara explícitamente que no ha entrenado, ajustado ni recuantizado los pesos: su aportación es la selección de cuantización por componente para el límite de memoria del dispositivo, el empaquetado con un perfil de ejecución legible por máquina (`thox-profile.json`) y la documentación. El repositorio no usa LoRA ni requiere runtime Diffusers; la ejecución se realiza con stable-diffusion.cpp (`sd-cli`, build del 2026-10-06 o posterior; validado upstream en 36f1b1a).

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts de texto, mediante el denoiser Turbo y el VAE.
- Cronograma Turbo de 8 pasos con CFG 1.0, sampler Euler y lista de sigmas fija (permite inferencia rápida y determinista).
- Resolución tope de 768x768 por el perfil de dispositivo objetivo.
- El codificador de texto con capacidad visión (mmproj) está disponible upstream, pero los proyectores no se incluyen en este repositorio, por lo que la edición por imagen no está empaquetada aquí.
- Funcionamiento en pipeline dividido: denoiser y VAE en el dispositivo; condicionamiento devuelto por un par MeshStack o host ThoxKey.
- Etiquetado como "uncensored": la pipeline estándar de Qwen-Image no incluye filtro de contenido y el codificador tiene la dirección de rechazo proyectada fuera; la card lo describe con matices.
- No se documentan tool calling, soporte de agentes ni razonamiento multi-paso (no aplica a un modelo de imagen).

## Casos de uso

- Ilustración y borradores creativos en dispositivos Thox: generación de imágenes a partir de texto con el perfil Turbo de 8 pasos y resolución limitada a 768x768, adecuada para prototipos visuales.
- Gráficos de producto y UI: creación de imágenes de apoyo para interfaces y materiales internos dentro del ecosistema THOX, manteniendo el uso dentro de la licencia de investigación.
- Evaluación de perfiles de serving de difusión en hardware pequeño: medir el impacto de cuantización Q2_K, carga de pesos por streaming y enrutamiento de la petición completa vía MeshStack.
- Investigación sobre separación cliente/servidor de pipelines generativos: el ejemplo de denoiser local + codificador remoto sirve para estudiar latencias y ancho de banda en despliegues de malla.
- Pruebas de integración con stable-diffusion.cpp: validación de listas de sigmas personalizadas y parámetros `--diffusion-fa` en entornos de desarrollo.
- Uso interno de I+D no comercial: generación de material visual para pruebas internas, con la salvedad de que la card no considera el build apto para envío comercial en dispositivos THOX sin una licencia de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Footprint local del repositorio: 3,23 GB (denoiser AD-Q2_K de ~2,55 GB + VAE de ~0,68 GB).
- Objetivo declarado: ThoxMini (P4, 4 GB); la card califica la verificación como experimental y no realizada en hardware de esta clase.
- El pipeline completo no cabe en 4 GB: el menor build del codificador de texto mide 3,34 GB y el conjunto completo mínimo ocupa 6,57 GB.
- Requiere el codificador de texto fuera del dispositivo (ThoxImage-Key o ThoxImage-Clip en un par MeshStack o host ThoxKey).
- Motor: stable-diffusion.cpp (`sd-cli`), build del 2026-10-06 o posterior; lista de sigmas personalizada desde el commit c150a6b; validado upstream en 36f1b1a.
- GPU recomendadas, latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible en la información proporcionada; el más cercano por origen es el propio Qwen/Qwen-Image-2.1-Turbo (checkpoint base) y AtomicChat/Qwen-Image-2.1-Turbo-GGUF (conversiones), pero no hay datos de rendimiento comparativos en la información disponible.

## Limitaciones y advertencias

- Licencia: los materiales de Qwen-Image-2.1 (denoiser y VAE) están bajo la Qwen Research License Agreement (2026-09-20), solo para fines no comerciales. El uso comercial exige una licencia comercial de Qwen. La card señala que estas variantes no están autorizadas para envío comercial en dispositivos THOX hasta disponer de esa licencia.
- Estado experimental: el perfil de dispositivo no está verificado de extremo a extremo; la card pide no tratarlo como build cualificado para el dispositivo.
- Dependencia de la malla: el comando de ejemplo no renderiza sin `--llm` con el codificador de texto servido desde una variante ThoxImage-Clip o ThoxImage-Key.
- Ablación del codificador: la dirección de rechazo fue proyectada fuera por AtomicChat; el código de la card termina de forma truncada en esa sección (la frase "In AtomicChat's own" queda cortada), por lo que se desconoce si esa edición afecta al seguimiento de instrucciones o al contenido generado.
- Determinismo y calidad: la cuantización AD-Q2_K del denoiser es agresiva; no hay evaluación de calidad perceptual ni comparativas frente al checkpoint original.
- Capacidad de contexto y multilingüe: no documentadas; el idioma y la longitud del prompt dependen del codificador externo.
- Sin filtro de contenido: la pipeline estándar de Qwen-Image no trae filtro, por lo que la moderación en producción debe añadirse externamente.
- La nota de visibilidad del 2026-12-23 indica que agradece al repositorio contrastar los estados descritos en la card original; los términos de licencia y evaluación siguen vigentes.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Mini
- Licencia de la base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Codificador de texto base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Conversión GGUF del denoiser: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Perfil de ejecución: archivo `thox-profile.json` en el propio repositorio
