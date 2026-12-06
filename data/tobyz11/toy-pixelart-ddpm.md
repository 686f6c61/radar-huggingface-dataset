# Tobyz11/toy-pixelart-ddpm

## Resumen

Toy Pixel-Art DDPM es un modelo de difusión texto-a-imagen de caracter educativo, desarrollado por Tobyz11 (usuario de GitHub tobp03), que genera sprites de pixel art nativos de 32×32 píxeles en formato RGBA con canal alfa. No es un modelo de propósito general ni un producto listo para producción: es una implementación desde cero, en PyTorch puro, de un DDPM/DDIM entrenado en espacio de píxeles, sin VAE, sin checkpoint de Stable Diffusion y sin pipeline de `diffusers`. El único componente preentrenado es el codificador de texto CLIP ViT-L/14, que permanece congelado.

El modelo resuelve un problema muy acotado: demostrar de forma reproducible cómo se entrena un modelo de difusión condicionado por texto para una tarea visual concreta (iconos y sprites pixel art con transparencia). Su valor es didáctico: el repositorio incluye código, un cuaderno de Colab para inspeccionar la trayectoria de eliminación de ruido paso a paso y notas complementarias que explican el diseño.

La arquitectura es una U-Net convolucional de 24,5 millones de parámetros que opera sobre tensores `[B, 4, 32, 32]` (RGBA) con etapas de resolución 32×32 → 16×16 → 8×8 → 4×4, condicionada por atención cruzada sobre embeddings de CLIP proyectados a 256 dimensiones. Se entrenó sobre 50.000 sprites deduplicados del dataset `azyg0s/pixelart-172k` con un schedule de difusión coseno de 1.000 pasos y pérdida MSE de predicción de épsilon. El repositorio pesa 0,1 GB y las descargas registradas son 96.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net convolucional para DDPM/DDIM en espacio de píxeles, con atención cruzada sobre embeddings de texto CLIP |
| Parámetros totales | 24.514.308 (U-Net de imagen entrenable; el codificador de texto CLIP ViT-L/14 es externo y congelado) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; longitud máxima de texto de 48 tokens (`max_text_length = 48`) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La U-Net de imagen (`TextUNet`) recibe y devuelve tensores de 4 canales (RGBA) a 32×32 píxeles y reduce la resolución en tres etapas hasta 4×4. El condicionamiento textual se inyecta mediante atención cruzada en las etapas de 8×8 y 4×4, usando embeddings del codificador CLIP ViT-L/14 congelado proyectados a 256 dimensiones. El proceso de difusión usa 1.000 pasos con schedule coseno (`cosine_s = 0.008`) y objetivo de predicción de épsilon con pérdida MSE. No hay VAE: todo el proceso ocurre en espacio de píxeles, lo que simplifica el pipeline pero limita la calidad alcanzable con este presupuesto de parámetros.

El entrenamiento se realizó desde pesos aleatorios sobre 50.000 sprites de entrenamiento deduplicados y 512 de validación del dataset `azyg0s/pixelart-172k`. Los pesos publicados corresponden a la mejor EMA validada de la ejecución `rgba-clip-l14-full-v1`, en el paso 39.100, con un MSE de ruido de validación de 0,02018. No se documenta uso de RLHF, DPO ni ajuste por preferencias; las leyendas de entrenamiento provienen de prompts sintéticos, lo que el propio autor señala como fuente de ruido. La inferencia admite muestreo DDIM (por ejemplo, `eta = 0.0`, 50 pasos, CFG 4.0) y funciona en CPU.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución nativa de 32×32 píxeles con canal alfa (RGBA), orientada a sprites e iconos de pixel art.
- Generación de transparencia: el canal alfa se difunde junto con RGB, lo que permite obtener recortes con bordes semitransparentes.
- Condicionamiento por texto en inglés mediante CLIP ViT-L/14 congelado, con prompts cortos (hasta 48 tokens).
- Muestreo configurable: DDPM y DDIM, con control de pasos, escala de guiado libre de clasificador (CFG) y semilla.
- Inspección de la trayectoria de eliminación de ruido paso a paso (composición RGBA, RGB y máscara alfa) mediante el cuaderno de Colab.
- Ejecución en CPU sin GPU dedicada, con descarga automática de los pesos de CLIP en la primera ejecución.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión de entrada, audio ni modo de pensamiento. No es un modelo de lenguaje.

## Casos de uso

- Docencia y aprendizaje de modelos de difusión: el repositorio permite ejecutar un DDPM completo desde cero y visualizar cada paso del proceso de eliminación de ruido, lo que lo hace adecuado para cursos y talleres sobre diffusion models.
- Prototipado rápido de sprites para videojuegos indie: con prompts como "pixel art icon of book" se obtienen iconos de 32×32 con transparencia que pueden servir como borradores o placeholders en fases tempranas de diseño.
- Generación de conjuntos de datos sintéticos de pixel art: útil para aumentar datasets de entrenamiento de clasificadores o detectores en dominios con escasez de datos etiquetados.
- Experimentación con condicionamiento textual: al usar CLIP congelado y atención cruzada a 256 dimensiones, sirve como banco de pruebas para estudiar cómo afecta el texto a la generación en modelos pequeños.
- Investigación sobre difusión en el canal alfa: el modelo difunde RGBA de forma conjunta, lo que permite estudiar artefactos de transparencia y estrategias de post-procesado en un entorno controlado.
- Demostraciones educativas en navegador: el cuaderno de Colab permite mostrar el funcionamiento interno de un modelo generativo sin infraestructura de GPU, algo útil en charlas y material divulgativo.
- Pruebas de integración de pipelines de inferencia: el script `generate.py` y el formato safetensors permiten validar flujos de descarga, carga de pesos y generación en entornos ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es el MSE de ruido de validación de 0,02018 en el paso 39.100, que no es comparable con métricas estándar como FID, CLIP score o MMLU.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,5 millones de parámetros en la U-Net y pesos en FP32, el modelo ocupa del orden de 100 MB, más el codificador CLIP ViT-L/14 congelado (aproximadamente 1,7 GB en FP32). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren; el autor indica que la CPU es suficiente. Cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo mediante el script `generate.py` del repositorio; descarga con `huggingface_hub` (`hf download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este tipo.
- Latencia y throughput estimados: no disponibles. El muestreo DDIM con 50 pasos y CFG 4.0 sobre 32×32 píxeles es ligero, pero no se publican cifras de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto de texto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Toy Pixel-Art DDPM (Tobyz11) | 24,5 M (U-Net) + CLIP ViT-L/14 congelado | 32×32 RGBA | 48 tokens | No disponible | Educativo, desde cero, espacio de píxeles |
| Stable Diffusion 1.5 | 860 M (U-Net) + VAE + CLIP | 512×512 RGB | 77 tokens | CreativeML OpenRAIL-M | Producción, espacio latente |
| PixArt-α | 610 M (transformer) + T5 | 1024×1024 RGB | 120 tokens | OpenRAIL++ | Producción, transformer de difusión |

La comparación con Stable Diffusion 1.5 y PixArt-α es solo orientativa: ambos son modelos de propósito general con VAE o espacio latente, resoluciones mucho mayores y licencias explícitas, mientras que Toy Pixel-Art DDPM es un modelo educativo de 32×32 sin VAE y con licencia no declarada. No se dispone de benchmarks comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La pérdida MSE no impone reglas de pixel art: no hay objetivo explícito para contornos nítidos de 1 píxel ni para paletas de color limitadas, por lo que la salida puede no cumplir criterios estéticos estrictos.
- Artefactos en el canal alfa: al difundirse junto con RGB, pueden aparecer bordes semitransparentes no deseados; la salida es un PNG RGBA sin umbralizar.
- Ruido en el dataset: las leyendas de entrenamiento provienen de prompts sintéticos y pueden no alinearse con los detalles visuales, lo que degrada la fidelidad prompt-imagen.
- Resolución fija de 32×32 píxeles: no admite otras resoluciones ni escalado nativo; cualquier ampliación requiere post-procesado externo.
- Solo inglés: el condicionamiento textual está limitado a prompts en inglés.
- Licencia no disponible: no se declara licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Modelo de carácter educativo y etiquetado como "toy-model": no está pensado para producción, no se han publicado evaluaciones de sesgo, robustez ni seguridad, y el riesgo de alucinación visual (sprites que no corresponden al prompt) es alto.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje y no debe usarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tobyz11/toy-pixelart-ddpm
- Cuaderno de inferencia en Colab: https://colab.research.google.com/drive/10gQ1exCUgDbCgFm3uCMVHjgpYdhDU8o3?usp=sharing
- Repositorio GitHub: https://github.com/tobp03/pixelart-toy-model
- Notas complementarias del autor: https://tobypurbojo.com/notes/Understanding%20Diffusion%20Model%20for%20Pixel%20Art%20Image%20Generator%20416df4fe-71d8-80d3-b3b0-c37605676c19/
- Codificador de texto CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Dataset de entrenamiento: https://huggingface.co/datasets/azyg0s/pixelart-172k
