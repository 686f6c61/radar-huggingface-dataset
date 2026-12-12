# Thox-ai/ThoxImage-Air

## Resumen

ThoxImage-Air es un paquete de despliegue, no un modelo entrenado. Lo publica Thox-ai dentro de su familia THOX Media (categoría Graphics & Images) y consiste en una selección de componentes del pipeline de generación de imágenes Qwen-Image-2.1-Turbo empaquetados para el perfil de dispositivo ThoxAir (tier E2, 2 GB). El repositorio contiene únicamente el VAE en formato safetensors (675.509.688 bytes, 0,68 GB); el denoiser de 7B y el codificador de texto Qwen3-VL-8B no se incluyen y se sirven desde un host ThoxKey o un par MeshStack.

El modelo base del pipeline es Qwen-Image-2.1-Turbo, un denoiser de difusión destilado por pasos (7B parámetros) con un codificador de texto Qwen3-VL-8B-Instruct modificado por AtomicChat mediante abliteration. La generación se ejecuta con stable-diffusion.cpp (`sd-cli`) sobre el schedule Turbo: 8 pasos, CFG 1.0, sampler Euler y una lista fija de sigmas. Los pesos son byte-idénticos a los upstream; el trabajo de Thox se limita a la selección por dispositivo, el empaquetado, el perfil de runtime y la documentación.

Su relevancia es limitada y de nicho: es un artefacto experimental de I+D interna para evaluar el serving de difusión en dispositivos de 2 GB, con la generación delegada a un host. El propio autor advierte que el perfil de dispositivo no se ha verificado de extremo a extremo y que el repositorio no está cualificado para dispositivo. Además, la licencia Qwen Research restringe el uso a fines no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión (denoiser transformer + codificador de texto Qwen3-VL-8B + VAE); ejecución con stable-diffusion.cpp |
| Parámetros totales | Denoiser 7B; codificador de texto Qwen3-VL-8B; VAE no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | GGUF (tiers seleccionados por componente); VAE en bf16 safetensors |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License Agreement (2026-09-20), solo uso no comercial; codificador Apache-2.0 |
| Formato de pesos | Safetensors (VAE), GGUF (denoiser y codificador, fuera de este repo) |
| Resolución | 1024x1024 |
| Pasos de muestreo | 8 (schedule Turbo), CFG 1.0, sampler Euler |
| Huella local del repo | 675.509.688 B (0,68 GB) |
| Dispositivo objetivo | ThoxAir (E2, 2 GB) |

## Arquitectura y entrenamiento

El pipeline sigue la composición upstream de Qwen-Image-2.1-Turbo: un denoiser de difusión de 7B parámetros destilado por pasos, un codificador de texto basado en Qwen3-VL-8B-Instruct y un VAE. La generación usa una lista fija de sigmas (1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0.0) con 8 pasos y CFG 1.0, lo que reduce el coste computacional respecto a schedules de difusión estándar. La atención usa `--diffusion-fa` (atención flash para difusión).

Thox no ha entrenado, ajustado ni recuantizado los pesos. El denoiser GGUF procede de las conversiones de AtomicChat del checkpoint en formato Diffusers de Qwen; el codificador GGUF es una edición por abliteration de Qwen3-VL-8B-Instruct realizada por AtomicChat, con la dirección de rechazo proyectada fuera de los pesos (sin LoRA en la cadena). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El motor requiere stable-diffusion.cpp del 2026-10-06 o posterior (las listas de sigmas personalizadas necesitan el commit c150a6b o posterior; validado upstream en 36f1b1a).

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 con 8 pasos de difusión.
- Ilustraciones, gráficos de producto, imágenes de interfaz y borradores creativos.
- Decodificación de latentes en el dispositivo (el VAE local recibe latentes del host y devuelve la PNG).
- Modo asistido por host/mesh: el denoiser y el codificador se ejecutan en un nodo ThoxKey o par MeshStack; el dispositivo actúa como endpoint de decodificación o como cliente ligero que recibe la PNG final.
- Entrada de visión y edición de imagen disponibles upstream mediante los ficheros mmproj del repositorio del codificador (no incluidos en este repo).
- No hay soporte de tool calling, agentes ni razonamiento multi-paso: es un pipeline de imagen, no un modelo de lenguaje conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de serving de difusión en dispositivos de 2 GB: el paquete permite medir la latencia de decodificación del VAE y el coste de orquestación host/mesh en el tier ThoxAir, con la generación delegada al host.
- Generación de borradores creativos internos: ilustraciones y conceptos rápidos dentro del ecosistema THOX para I+D, aprovechando el schedule Turbo de 8 pasos para iterar con bajo coste.
- Gráficos de producto y UI: creación de imágenes de interfaz y material de producto a 1024x1024 para prototipado interno, siempre bajo la restricción no comercial.
- Cliente ligero de generación de imágenes: el dispositivo recibe la PNG final de un nodo de render de la malla, útil para terminales de visualización con recursos mínimos.
- Endpoint de decodificación de latentes: integración del VAE local en una arquitectura donde el host envía latentes y el dispositivo decodifica y muestra, reduciendo el ancho de banda frente a transferir imágenes completas.
- Pruebas de perfiles de cuantización y pesos transmitidos por streaming: el perfil `thox-profile.json` permite comparar tiers de cuantización por componente en condiciones controladas.
- Validación de la cadena de licencias en pipelines de terceros: el repositorio incluye `LICENSE-QWEN-RESEARCH.txt` y `NOTICE.md` como referencia para auditorías de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sonda interna de AtomicChat con 45 prompts de imagen en la que cero prompts cambiaron de resultado respecto al codificador original, y una medición del codificador como modelo de chat (rechazos a prompts dañinos de 88,9 % a 1,2 %, MMLU sin cambios), pero no son benchmarks del pipeline de imagen ni se aportan cifras de calidad, FID, latencia o throughput.

## Requisitos de hardware

- VRAM local para este repositorio: 0,68 GB (solo el VAE en bf16). El denoiser de 7B y el codificador de texto de 8B no caben en el tier de 2 GB y se ejecutan en host o malla.
- Dispositivo objetivo: ThoxAir (E2, 2 GB). El perfil declara que ninguna parte de la generación de difusión se ejecuta en el dispositivo.
- GPU recomendadas: no disponibles. El autor no especifica modelos de GPU para el nodo de render ni para el host ThoxKey.
- ¿Cabe en GPU de consumo? El VAE sí; el pipeline completo (denoiser 7B + codificador 8B) requiere un nodo con memoria suficiente, cuantía no especificada.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`) build del 2026-10-06 o posterior; commit c150a6b o posterior para listas de sigmas personalizadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxImage-Air | Denoiser 7B + codificador 8B (solo VAE en repo) | No aplica | 1024x1024 | Qwen Research (no comercial) | Hugging Face, repo de 0,68 GB |
| Qwen-Image-2.1-Turbo (upstream) | Denoiser 7B + codificador 8B | No aplica | No disponible | Qwen Research (no comercial) | Hugging Face (Qwen) |
| Qwen3-VL-8B-Instruct (codificador base) | 8B | No disponible | No aplica | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: el perfil de dispositivo no se ha verificado de extremo a extremo en hardware de la clase objetivo; el autor indica explícitamente que no debe tratarse como una build cualificada para dispositivo.
- Licencia restrictiva: el denoiser y el VAE están bajo Qwen Research License Agreement, solo para fines no comerciales. El uso comercial requiere una licencia separada de Qwen (model-business@notice.qwencloud.com). Los artefactos no están autorizados para envío comercial en dispositivos THOX hasta que exista dicha licencia.
- Sin generación en dispositivo: el pipeline completo depende de un host ThoxKey o un par MeshStack; el dispositivo solo decodifica latentes o recibe la PNG. No es un modelo autónomo de 2 GB.
- Componentes incompletos: el repositorio solo incluye el VAE. Sin el denoiser y el codificador (o sus endpoints de host/mesh) el pipeline no funciona.
- La propiedad "uncensored" está matizada por el propio autor: el pipeline original no incluye filtro de contenido y la sonda de AtomicChat no midió cambio de resultado en imágenes; la variante no genera categorías que el pipeline original no pueda.
- Riesgo de alucinación visual y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad prompt-imagen para esta variante.
- Idiomas soportados no documentados; el comportamiento multilingüe del codificador no se especifica.
- Dependencia de versión de motor: requiere stable-diffusion.cpp del 2026-10-06 o posterior y commit c150a6b o posterior para listas de sigmas personalizadas; versiones anteriores pueden fallar.
- Ficheros mmproj (visión/edición) no incluidos: las capacidades de edición de imagen dependen de componentes upstream no empaquetados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Air
- Modelo base denoiser: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base codificador: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Fuente upstream del VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1 (ruta vae/, commit aacf31a6d48e)
- Conversiones GGUF y abliteration del codificador: AtomicChat (referenciado en la model card, sin URL directa)
- stable-diffusion.cpp: no disponible en la información proporcionada
