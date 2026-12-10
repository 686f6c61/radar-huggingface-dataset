# netdur/Qwen-Image-2.1-QIPACK

## Resumen

Qwen-Image-2.1-QIPACK es una conversión de los pesos del transformer de Qwen-Image-2.1 a un formato propietario denominado QIPACK1, empaquetado por el usuario netdur para el runtime nativo `qwen-image-cplus`. No se trata de un modelo nuevo: es una redistribución optimizada de los pesos de Qwen/Qwen-Image-2.1, Qwen/Qwen-Image-2.1-Turbo y el fine-tune Viggle/Qwen-Image-2.1-viggle-turbo, con el objetivo de ejecutar generación texto-a-imagen en Apple Silicon (Metal) y en GPUs NVIDIA bajo Linux (CUDA) sin depender de PyTorch ni de la pila de diffusers en tiempo de inferencia.

El transformer contiene 7.115.124.736 parámetros (7B) distribuidos en 297 tensores, y se ofrece en cuatro variantes FP16 (base a 40 pasos, Viggle v0.1 a 4 pasos, Viggle v0.2.1 con LoRA a 6 pasos y Turbo oficial a 8 pasos) más dos variantes cuantizadas a 4 bits exclusivas para CUDA (W4A4 y W4A16). El repositorio pesa 85,3 GB e incluye además el text encoder, el VAE y el procesador compartidos, sin modificar respecto al snapshot upstream.

La relevancia de este paquete es práctica: reduce el coste de despliegue de un modelo de difusión de 7B a aproximadamente 23 GB de almacenamiento en NVIDIA (pack de 4 GB más 18,89 GB de ficheros compartidos) y habilita inferencia nativa en Apple Silicon con FP16. Es un artefacto de infraestructura, no un modelo con benchmarks propios publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (text-to-image), pesos en formato QIPACK1 v1 |
| Parametros totales | 7.115.124.736 (transformer); 297 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el contexto lo determina el text encoder) |
| Tipos de cuantizacion | FP16 (Apple Silicon), W4A4 con Hadamard de 256 puntos y clipping por grupo de 64, W4A16 con grupo de 64 (NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | QIPACK1 v1 (contenedor propietario), LoRA en safetensors; VAE y text encoder en safetensors |
| Pasos de muestreo | 40 (base), 4 (Viggle v0.1), 6 (Viggle v0.2.1 LoRA), 8 (Turbo oficial) |
| Tamano del repositorio | 85,3 GB |
| Almacenamiento minimo por setup | ~33,12 GB (pack FP16 de 14,23 GB + 18,89 GB compartidos); ~34,48 GB con LoRA; ~23 GB en NVIDIA con pack de 4 bits |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen-Image-2.1, un transformer de difusión para generación de imágenes condicionada por texto, desarrollado por Qwen (Alibaba). Este repositorio no entrena nada: convierte los pesos originales a QIPACK1, un contenedor con metadatos little-endian fijos y checksums por tensor y por payload. En los packs FP16, las 224 matrices de los bloques del transformer se almacenan como FP16, mientras que los vectores y los nueve tensores globales permanecen en BF16. Los packs base, de 4 pasos y de 8 pasos superaron verificación de ida y vuelta exacta contra los tensores de origen.

Las variantes de pocos pasos proceden de destilación o fine-tune: el pack de 8 pasos es el transformer oficial de Qwen-Image-2.1-Turbo, con sus propias sigmas de muestreo aplicadas sin desplazamiento a cualquier resolución; el pack de 4 pasos es el transformer completo de Viggle v0.1 (no un LoRA); y el pack de 6 pasos contiene el transformer base de Qwen con metadatos que seleccionan el LoRA Viggle v0.2.1 de rango 256. El scheduler lo aporta el runtime, no los pesos. Los packs de 4 bits sustituyen únicamente las 224 matrices por códigos de 4 bits con una escala FP16 por grupo de 64 entradas, manteniendo vectores y tensores globales intactos.

## Capacidades

- Generación de imágenes a partir de prompts de texto, con cuatro políticas de muestreo distintas (40, 8, 6 y 4 pasos).
- Renderizado fiable de texto dentro de la imagen: en la comparativa medida a 512x512 y 4 pasos, tanto W4A4 como W4A16 reproducen exactamente el texto del póster de referencia.
- Ejecución nativa en Apple Silicon mediante Metal, sin CUDA ni PyTorch en inferencia.
- Ejecución en GPUs NVIDIA Turing (RTX 20xx) o superiores bajo Linux x86_64 con CUDA.
- Caché de pasos opcional (TaylorSeer) en el pack base de 40 pasos para acelerar la sampling.
- Aplicación de LoRA externo en safetensors (Viggle v0.2.1, rango 256) junto al pack de 6 pasos.
- No soporta tool calling, agentes, visión de entrada ni audio: es exclusivamente texto-a-imagen.

## Casos de uso

- Despliegue en estaciones de trabajo Apple Silicon: el pack FP16 permite generar imágenes en un Mac con macOS 14 o superior usando Metal, sin GPU dedicada, integrando el runtime `qwen-image-cplus` en herramientas creativas locales.
- Generación rápida en producción con NVIDIA: el pack W4A4 de 4 pasos ocupa unos 4 GB y, con los ficheros compartidos, requiere unos 23 GB de disco; es adecuado para servicios de generación de imágenes donde la latencia importa y se acepta una fidelidad algo menor (19,0 dB PSNR frente a FP16).
- Flujos donde la fidelidad compositiva es prioritaria: el pack W4A16 mantiene 21,2 dB PSNR frente a FP16 con solo 4 pasos, útil para previsualizaciones y borradores de alta calidad antes de un render final más costoso.
- Generación de carteles y material gráfico con texto legible: la capacidad medida de reproducir texto exacto en la imagen lo hace apto para mockups, banners y pruebas de concepto tipográficas.
- Prototipado de pipelines de difusión en C++: al ser un runtime nativo con formato de pesos verificado por checksums, encaja en entornos embebidos o aplicaciones de escritorio que no quieren arrastrar la pila de Python.
- Evaluación comparativa de cuantizaciones: los pares W4A4/W4A16 sobre el mismo checkpoint permiten medir el compromiso velocidad-fidelidad en hardware NVIDIA concreto antes de fijar una configuración.
- Iteración creativa por lotes con pocos pasos: el pack Turbo de 8 pasos o el de 4 pasos reducen el coste por imagen en comparación con los 40 pasos del pack base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, GenEval, etc.) en la información disponible. El autor sí reporta una comparación interna de las cuantizaciones a 512x512 y 4 pasos:

| Configuracion | PSNR frente a FP16 | Velocidad relativa | Texto del poster |
|---|---|---|---|
| W4A16 (g64) | 21,2 dB | referencia | exacto |
| W4A4 (h256, g64, clip) | 19,0 dB | 1,4-1,6x mas rapido | exacto |

## Requisitos de hardware

- Apple Silicon: macOS 14 o superior; packs FP16; el pack de 6 pasos requiere una build de `qwen-image-cplus` con soporte Viggle v0.2.1 y el de 8 pasos requiere v0.2.5 o superior.
- NVIDIA: Linux x86_64, GPU Turing (RTX 20xx) o más reciente, mínimo 6 GB de VRAM indicado en la model card (el texto disponible se corta en ese punto).
- Almacenamiento: ~33,12 GB para un pack FP16 con ficheros compartidos; ~34,48 GB si se añade el LoRA; ~23 GB para un setup NVIDIA con pack de 4 bits.
- Despliegue: exclusivamente mediante el runtime `qwen-image-cplus` (C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles más allá del factor 1,4-1,6x de W4A4 sobre W4A16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Pasos | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1 (upstream) | 7B (transformer) | safetensors / diffusers | 40 | qwen-research | Pesos originales; requiere pila Python |
| Qwen-Image-2.1-Turbo | 7B (transformer) | safetensors | 8 | qwen-research | Destilado oficial de pocos pasos |
| Viggle/Qwen-Image-2.1-viggle-turbo | 7B (transformer) | safetensors + LoRA | 4 y 6 | no disponible | Fine-tune de Viggle incluido aquí como pack |
| Este repositorio (QIPACK) | 7B (transformer) | QIPACK1 | 4, 6, 8, 40 | qwen-research | Mismos pesos, runtime C++ nativo y cuantización 4 bits |

No se dispone de datos de benchmarks que permitan comparar calidad frente a otros modelos de difusión de tamaño similar.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial; hay que revisar el fichero LICENSE antes de cualquier despliegue en producción.
- Los packs de 4 bits son exclusivos de CUDA y no los usa el runtime de Apple Silicon.
- El pack de 6 pasos depende de un LoRA externo en safetensors que debe colocarse junto al QIPACK; sin él no funciona según lo previsto.
- El pack de 8 pasos exige `qwen-image-cplus` v0.2.5 o superior; versiones anteriores no lo cargarán.
- La cuantización W4A4 pierde fidelidad medible (19,0 dB PSNR frente a FP16) aunque mantiene el texto legible; para composiciones complejas conviene W4A16 o FP16.
- El formato QIPACK1 es propietario y solo lo lee `qwen-image-cplus`; no es interoperable con diffusers, ComfyUI ni otras herramientas estándar.
- El repositorio tiene 85,3 GB y muy poca tracción (17 descargas, 0 likes en el momento de la consulta); es un artefacto de un tercero, no una publicación oficial de Qwen.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación visual; al ser texto-a-imagen, el riesgo principal es la fidelidad prompt-imagen y la reproducción de estereotipos del dataset de entrenamiento original.
- El mínimo de VRAM indicado (6 GB) aparece truncado en la información disponible; verificar en la model card completa antes de aprovisionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netdur/Qwen-Image-2.1-QIPACK
- Runtime qwen-image-cplus: https://github.com/netdur/qwen-image-cplus
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Fine-tune Viggle: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
