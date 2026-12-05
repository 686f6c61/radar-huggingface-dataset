# zkwr1081/Moss-Image-SFT-GGUF

## Resumen

MOSS-Image-SFT GGUF es una conversión no oficial al formato GGUF del modelo OpenMOSS-Team/MOSS-Image-SFT, un transformer de difusión (DiT) de 5.082 millones de parámetros para generación de imágenes a partir de texto. Lo publica el usuario zkwr1081 y su valor principal es que permite ejecutar el modelo en runtimes de difusión compatibles con GGUF, como stable-diffusion.cpp, sin necesidad de cargar los pesos originales en safetensors.

El modelo base fue desarrollado por OpenMOSS y se presenta como un fine-tuning supervisado (SFT) sobre MOSS-Image-Base. La conversión incluye únicamente el transformer de difusión: para generar imágenes hace falta además un codificador de texto Qwen3.5-9B, el tokenizador oficial de MOSS y el VAE oficial MOSS / FLUX.2. No es un modelo de lenguaje y no funciona en Ollama, LM Studio ni llama.cpp para generación de texto.

La relevancia de esta ficha radica en que ofrece dos niveles de cuantización (Q8_0 y Q4_K_S) con checksums verificables, y en que documenta una ruta de despliegue concreta mediante stable-diffusion.cpp y una ruta experimental en ComfyUI. El repositorio ocupa 9,2 GB y acumula 139 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para text-to-image, fine-tuning SFT de MOSS-Image-Base |
| Parámetros totales | 5.082.308.624 (5,08 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | Q8_0 (5.314 GiB) y Q4_K_S mixta (3.226 GiB) |
| Idiomas soportados | Inglés y chino (inglés con más datos de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3, 463 tensores, `general.architecture=moss_image` |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| Componentes requeridos | Codificador Qwen3.5-9B, tokenizador oficial MOSS, VAE MOSS / FLUX.2 |
| Tamaño del repositorio | 9,2 GB |
| Paper | arXiv:2610.23374 (MOSS-Image Technical Report) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) de 5,08 mil millones de parámetros especializado en generación de imágenes condicionada por texto. Se trata de un fine-tuning supervisado (SFT) sobre MOSS-Image-Base, según indica la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a GGUF preserva la precisión original en varios componentes: en Q8_0 hay 252 tensores Q8_0, 210 BF16 y 1 F32; en Q4_K_S hay 206 Q4_K, 46 Q5_K, 210 BF16 y 1 F32. La cuantización Q4_K_S es de precisión mixta: las 42 matrices `ffn_down` y cuatro matrices de proyección de valores tempranas se mantienen en Q5_K, mientras que el resto de proyecciones principales pasan a Q4_K. Los embedders, la normalización, la modulación, el condicionamiento temporal y los tensores de salida conservan la precisión de origen. El pipeline emplea flow matching con sampler Euler y un shift de 5,0.

## Capacidades

- Generación de imágenes a partir de texto en resolución de aproximadamente 1M, 1,5M o 2M píxeles totales, con dimensiones divisibles por 16.
- Soporte de prompts en lenguaje natural, secuencias de etiquetas y prompts de layout en formato JSON con coordenadas absolutas en píxeles centradas.
- Relación de aspecto arbitraria.
- Generación con guidance de salto de capa en la rama negativa (layer skip en la capa 22, indexada desde cero).
- Soporte multilingüe: inglés y chino, con mayor volumen de datos de entrenamiento en inglés.
- Compatibilidad con stable-diffusion.cpp mediante `sd-cli` y con ComfyUI a través de un puente GGUF experimental.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de imagen, no un LLM.

## Casos de uso

- Generación de ilustraciones arquitectónicas: con prompts descriptivos largos y 50 pasos, el modelo produce imágenes detalladas de interiores y exteriores, como el ejemplo de la model card de una estación Art Déco convertida en jardín botánico.
- Creación de material gráfico para blogs y documentación: la licencia Apache-2.0 permite uso comercial y la cuantización Q4_K_S reduce los requisitos de VRAM, lo que facilita integrar la generación en pipelines editoriales.
- Prototipado rápido en local con stable-diffusion.cpp: el binario `sd-cli` permite lanzar generaciones desde línea de comandos con parámetros reproducibles (seed, sampler, scheduler), útil para experimentación y pruebas automatizadas.
- Composición con layout controlado: los prompts JSON con coordenadas absolutas permiten colocar elementos en posiciones concretas, adecuado para maquetas de interfaz o escenas con distribución definida.
- Flujos de trabajo en ComfyUI: mediante el plugin experimental ComfyUI-MOSS-GGUF se puede encadenar el transformer con el codificador Qwen3.5 y el VAE oficial para construir grafos de generación por nodos.
- Generación bilingüe inglés-chino: útil para equipos que producen contenido gráfico en ambos idiomas sin cambiar de modelo.
- Experimentación académica con cuantizaciones GGUF: los checksums SHA-256 publicados y la comparación controlada con el transformer BF16 original permiten reproducir experimentos de calidad frente a precisión.

## Benchmarks y rendimiento

La model card documenta una validación controlada de cinco comparaciones a 1024×1024 en una NVIDIA RTX PRO 6000 Blackwell Max-Q, con el mismo codificador Qwen3.5 BF16, VAE FP32, 30 pasos, CFG 3, Euler, scheduler discreto, flow shift 5, seed 42 y RNG en CPU. Solo cambiaron los pesos del transformer. La tabla de resultados (memoria del DiT, tiempo medio de muestreo y tiempo medio extremo a extremo) aparece truncada en la información disponible, por lo que no se pueden reproducir las cifras.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo de generación de imágenes.

## Requisitos de hardware

- VRAM estimada: el transformer Q8_0 ocupa 5.314 GiB y el Q4_K_S 3.226 GiB; a ello hay que sumar el codificador Qwen3.5-9B (en Q4_K_M, varios GB) y el VAE.
- GPU recomendadas: la validación oficial se realizó en una NVIDIA RTX PRO 6000 Blackwell Max-Q; para el codificador de 9B se recomienda al menos una GPU con 16-24 GB de VRAM.
- En GPU de consumo: la combinación Q4_K_S más Qwen3.5-9B Q4_K_M puede caber en tarjetas de 16 GB o más, aunque la model card sugiere usar `--offload-to-cpu` si la VRAM es limitada.
- Opciones de despliegue: stable-diffusion.cpp (soporte documentado en `docs/moss_image.md`), ComfyUI con el plugin oficial OpenMOSS más ComfyUI-GGUF y ComfyUI-MOSS-GGUF (ruta experimental).
- Latencia y throughput: la model card reporta tiempos medios de muestreo y extremo a extremo en la validación, pero las cifras están truncadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|
| MOSS-Image-SFT GGUF (esta ficha) | 5,08 mil millones | GGUF (Q8_0, Q4_K_S) | Apache-2.0 | Conversión no oficial; requiere Qwen3.5-9B, tokenizador y VAE externos |
| OpenMOSS-Team/MOSS-Image-SFT | 5,08 mil millones | Safetensors / Diffusers | Apache-2.0 | Modelo original; ruta oficial en ComfyUI mediante plugin de OpenMOSS |
| MOSS-Image-Base | No disponible | No disponible | No disponible | Modelo del que parte el SFT; sin datos adicionales en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de difusión en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor no certifica paridad de calidad con el modelo SFT original ni con todos los niveles de cuantización.
- No es un LLM: no funciona en Ollama, LM Studio ni llama.cpp para generación de texto.
- Requiere componentes externos: sin el codificador Qwen3.5-9B, el tokenizador oficial de MOSS y el VAE MOSS / FLUX.2 no se pueden generar imágenes. El tokenizador debe pasarse explícitamente porque MOSS usa un vocabulario distinto al de los GGUF de Qwen genéricos.
- La ruta ComfyUI con GGUF es experimental y puede no reproducir exactamente los resultados del pipeline oficial.
- Distintos runtimes no producen resultados idénticos píxel a píxel con la misma semilla; el scheduler nativo de ComfyUI no aplica el ajuste de rejilla de entrenamiento del pipeline independiente.
- El inglés concentra la mayor parte de los datos de entrenamiento; el rendimiento en otros idiomas distintos del chino no está documentado.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión; no se documentan evaluaciones de sesgo en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los componentes requeridos (Qwen3.5, VAE) antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zkwr1081/Moss-Image-SFT-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Paper (MOSS-Image Technical Report): https://huggingface.co/papers/2610.23374
- Página del proyecto OpenMOSS AI: https://openmoss.ai/MOSS-Image/
- Guía de usuario oficial: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Plugin oficial de ComfyUI: https://github.com/OpenMOSS/MOSS-Image/tree/main/comfyui
- Documentación de MOSS-Image en stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/moss_image.md
- ComfyUI-MOSS-GGUF: https://github.com/RealRebelAI/ComfyUI-MOSS-GGUF
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Codificador Qwen3.5-9B GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Tokenizador oficial: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/tree/main/tokenizer
- VAE oficial: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/tree/main/vae
