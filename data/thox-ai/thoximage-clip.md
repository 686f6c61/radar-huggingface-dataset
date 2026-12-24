# Thox-ai/ThoxImage-Clip

## Resumen

ThoxImage-Clip es un paquete de inferencia de generación de imágenes texto-a-imagen que reproduce la tubería Qwen-Image-2.1-Turbo (denoiser DiT destilado de 7B + codificador de texto Qwen3-VL-8B + VAE) en formato GGUF y la perfila para un tier de dispositivo concreto denominado ThoxClip (P6, 6 GB). Lo publica la organización Thox-ai, pero los pesos son conversiones de terceros (AtomicChat sobre el checkpoint original de Qwen): Thox no entrena, no afina ni recuantiza, solo selecciona la cuantización por componente, empaqueta los ficheros con un perfil de ejecución legible por máquina y documenta la receta de ejecución con `stable-diffusion.cpp`.

El problema que aborda es el despliegue de difusión en hardware con 6 GB de RAM mediante pesos en streaming y mapeados en memoria, cargando los tres componentes de forma secuencial. El repositorio ocupa 6,57 GB en disco (6.565.132.376 bytes) y declara 7.115.124.736 parámetros totales en los metadatos del Hub. Su relevancia ahora es doble: por un lado es un ejemplo de empaquetado «por dispositivo» de un pipeline de difusión; por otro, arrastra una bandera de licencia explícita: el denoiser y el VAE están bajo Qwen Research License (uso no comercial) y el propio autor lo marca como artefacto experimental de I+D interna, no cualificado en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión texto-a-imagen: denoiser DiT destilado por pasos (Turbo, 8 pasos) + codificador de texto Qwen3-VL-8B + VAE |
| Parametros totales | 7.115.124.736 (metadatos del Hub, suma de componentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto de texto; la entrada es un prompt de texto a imagen) |
| Tipos de cuantizacion | AD-Q2_K en denoiser y codificador de texto; VAE en BF16 (safetensors). El repo incluye solo el nivel de cuantización más bajo disponible aguas arriba |
| Idiomas soportados | No disponible (no declarados en la model card ni en los metadatos) |
| Licencia | `other` / Qwen Research License Agreement (2026-09-20) en denoiser y VAE: solo fines no comerciales. Codificador de texto Apache-2.0 |
| Formato de pesos | GGUF (denoiser y codificador de texto) + safetensors (VAE) |

## Arquitectura y entrenamiento

El pipeline combina tres piezas. El denoiser es un DiT de 7B destilado por pasos (variante Turbo) que se ejecuta con el calendario fijo de sigmas del checkpoint y 8 pasos de muestreo, CFG 1.0, sampler Euler y atención Flash (`--diffusion-fa`). El codificador de texto es Qwen3-VL-8B-Instruct, en una edición «uncensored» de AtomicChat en la que la dirección de rechazo se elimina por proyección (abliteration) y se cuece en los pesos; Thox subraya que no hay LoRA en la cadena y que no se requiere runtime de Diffusers. El VAE se distribuye en BF16 en safetensors.

No se ha entrenado nada específicamente para este repositorio: los tres componentes son builds GGUF de aguas arriba con hash sha256 verificado frente a los LFS del repositorio original. Las cuantizaciones son las más agresivas disponibles (AD-Q2_K), con la penalización medida por el upstream: LPIPS 0,359 frente a BF16 en el denoiser y desplazamiento de imagen de 0,241 en el codificador. No se documentan datos de entrenamiento (tokens, composición del dataset) ni fases de RLHF o DPO en la información disponible. Tampoco se incluyen los ficheros `mmproj` del proyector, necesarios para edición o entrada de visión, que siguen disponibles en el repositorio del codificador.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución limitada a 768x768 por perfil de dispositivo.
- Muestreo destilado de 8 pasos con lista fija de sigmas, CFG 1.0 y sampler Euler, lo que reduce el coste computacional frente a un muestreo completo.
- Ejecución con pesos en streaming y mapeo en memoria, cargando los tres componentes de forma secuencial.
- Compatibilidad con `stable-diffusion.cpp` (`sd-cli`), build del 6 de octubre de 2026 o posterior; las listas personalizadas de sigmas requieren el commit c150a6b o posterior (validado aguas arriba en 36f1b1a).
- Codificador de texto con la dirección de rechazo eliminada por proyección en pesos (propiedad heredada del build de AtomicChat).
- Edición de imagen y entrada de visión: no incluidas en este repositorio, ya que los `mmproj` no se empaquetan.
- Soporte de tool calling, agentes, razonamiento multi-paso o audio: no aplica ni está declarado para este paquete de difusión.

## Casos de uso

- Generación de ilustraciones y borradores creativos en dispositivo: el perfil fija 768x768 y 8 pasos, de modo que una petición completa cabe dentro del presupuesto de memoria del tier P6 si el streaming de pesos funciona como se espera.
- Imágenes de producto y gráficos de interfaz dentro del ecosistema THOX: el paquete incluye un perfil de ejecución legible por máquina (`thox-profile.json`) que permite a un orquestador lanzar la petición con los parámetros exactos sin recalibrar.
- Evaluación interna de perfiles de servicio de difusión en dispositivos pequeños: el repositorio está pensado explícitamente para medir cuantización, pesos en streaming y enrutado de peticiones completas sobre MeshStack.
- Prototipado rápido de prompts en estaciones de trabajo con GPU de gama media: al estar todo en GGUF y ejecutarse con `sd-cli`, se puede validar el comportamiento del pipeline antes de portar nada.
- Banco de pruebas de cuantización agresiva: al ser la cuantización más baja disponible aguas arriba, sirve para caracterizar el suelo de calidad aceptable (LPIPS 0,359 frente a BF16) antes de subir de nivel.
- Empaquetado reproducible en producción de I+D: los tres ficheros llevan sha256 verificados contra los LFS de origen, lo que facilita la trazabilidad de artefactos en cadenas internas.
- Integración como etapa de una cadena de generación por lotes en modo headless: `sd-cli` se invoca por línea de comandos con salida a fichero (`-o out.png`), sin runtime de Diffusers ni servidor HTTP intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las métricas de degradación por cuantización medidas aguas arriba:

| Metrica | Valor | Fuente |
|---|---|---|
| LPIPS del denoiser AD-Q2_K frente a BF16 | 0,359 | Aguas arriba (según la model card) |
| Desplazamiento de imagen del codificador AD-Q2_K | 0,241 | Aguas arriba (según la model card) |

No hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad de imagen tipo FID o CLIP score en la información proporcionada.

## Requisitos de hardware

- Huella en disco del repositorio: 6.565.132.376 bytes (6,57 GB), repartidos en denoiser 2.553.333.472 B, codificador de texto 3.336.289.216 B y VAE 675.509.688 B.
- Objetivo declarado: tier ThoxClip (P6) con 6 GB de RAM. Como el tamaño en disco supera esa memoria, el perfil depende de pesos en streaming y carga secuencial, y el autor lo marca como no verificado de extremo a extremo en hardware de esa clase.
- VRAM estimada para inferencia: no disponible como cifra medida; la restricción documentada es de 6 GB de RAM con mapeo en memoria y un componente residente a la vez.
- GPU recomendadas: no disponibles en la información proporcionada. El perfil de dispositivo apunta a hardware de clase móvil o embebida del tier P6, no a aceleradores de centro de datos.
- Cabe en GPU de consumo: no hay datos verificados. En una estación de trabajo con GPU de consumo se puede ejecutar la misma cadena con `sd-cli` si la memoria disponible cubre el componente mayor (el codificador, 3,34 GB en disco en Q2_K), pero no es una medición publicada.
- Opciones de despliegue: `stable-diffusion.cpp` (`sd-cli`) es el runtime documentado. Los tiers asistidos añaden los extremos de malla y host descritos en `thox-profile.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son runtimes de difusión.
- Latencia y throughput: no disponibles. No se publican tiempos por imagen ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxImage-Clip (este repo) | 7.115.124.736 en total | No aplica | GGUF + safetensors | Qwen Research (no comercial) en denoiser y VAE; Apache-2.0 en el codificador | Público en Hugging Face, 438 descargas, 0 likes |
| Qwen/Qwen-Image-2.1-Turbo | Mismo pipeline en pesos Diffusers de Qwen | No aplica | Diffusers | Qwen Research | Público en Hugging Face |
| AtomicChat/Qwen-Image-2.1-Turbo-GGUF | Conversiones GGUF del denoiser | No aplica | GGUF | Según el material de origen | Público en Hugging Face |
| Comfy-Org/Qwen-Image-2.1 | Incluye el VAE en BF16 | No aplica | Safetensors | Qwen Research | Público en Hugging Face |

La diferencia de ThoxImage-Clip frente a sus fuentes no es de pesos (son idénticos byte a byte), sino de empaquetado, selección de nivel de cuantización por componente y perfil de ejecución por dispositivo.

## Limitaciones y advertencias

- Restricción de licencia crítica: el denoiser y el VAE están bajo Qwen Research License Agreement (2026-09-20), solo para fines no comerciales. El uso comercial exige una licencia comercial separada de Qwen, y el autor indica que estos artefactos no están autorizados para envío comercial en dispositivos THOX hasta que exista dicha licencia.
- Estado experimental: el perfil de dispositivo no se ha verificado de extremo a extremo en hardware de la clase indicada; no debe tratarse como un build cualificado.
- Cuantización en el nivel más bajo disponible: se espera deriva visible frente a la imagen de referencia, y el texto renderizado es lo primero que degrada.
- Huella en disco (6,57 GB) superior a la memoria del tier objetivo (6 GB): el funcionamiento depende de streaming de pesos y carga secuencial, con el riesgo de fallo o ralentización que ello implica.
- Propiedad «uncensored»: el pipeline original de Qwen no incluye filtro de contenido, por lo que no se ha eliminado nada del denoiser ni del VAE; lo que existe es una ablación de la dirección de rechazo en los pesos del codificador. Esto elimina una barrera de seguridad y exige controles propios si el pipeline se expone a usuarios.
- Ficheros `mmproj` ausentes: sin ellos no hay edición de imagen ni entrada de visión, aunque los modos estén disponibles aguas arriba.
- Riesgo de alucinación: no es directamente aplicable a un modelo de imagen, pero los planes derivados del prompt pueden divergir de la intención textual, especialmente con las cuantizaciones bajas.
- Idiomas soportados no declarados; no hay evaluación multilingüe publicada, por lo que no se debe asumir calidad en prompts fuera del inglés.
- Dependencia de versión: se requiere un build de `stable-diffusion.cpp` del 6 de octubre de 2026 o posterior, y listas de sigmas personalizadas exigen el commit c150a6b o posterior.
- Revisión de visibilidad: la model card contiene una nota fechada el 23 de diciembre de 2026 que aclara que el repositorio es público, aunque el texto original lo describa como interno o no publicado; los límites de uso y la licencia siguen vigentes.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Advertencia de producción: al ser artefacto de I+D interna y con licencia no comercial, no es apto para despliegue comercial sin licencia y sin validación en dispositivo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Thox-ai/ThoxImage-Clip
- Modelo base denoiser: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base codificador: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Conversiones GGUF del denoiser: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Conversiones GGUF del codificador: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- VAE original: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
