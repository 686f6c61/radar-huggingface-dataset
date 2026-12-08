# WolverBEan/SANA-Video-2.5-INT4-ComfyUI

## Resumen

SANA-Video 2.5 INT4 para ComfyUI es una conversión experimental e independiente del modelo oficial SANA-Video 2.5 few-step, publicada por el usuario WolverBEan. Se trata de un transformer de difusión para generación de vídeo con audio (text-to-video con pista de audio estéreo), cuantizado a INT4 en un formato propio y empaquetado junto a un nodo personalizado de ComfyUI y un flujo de trabajo de ejemplo. No es un checkpoint estándar: requiere el nodo incluido y no funciona con los cargadores genéricos de difusión de ComfyUI, GGUF ni NVFP4.

El modelo base es Efficient-Large-Model/SANA-Video_2.5, con arquitectura de difusión few-step (4 pasos en la prueba publicada), un encoder de texto Qwen3-VL-4B, un VAE de vídeo LTX (LTX-2.3-Diffusers) y un VAE de audio MiniMax H3. La conversión INT4 reduce el transformer a aproximadamente 9,76 GiB, frente a los 33,9 GB del checkpoint BF16 original, lo que permite ejecutarlo en GPUs de consumo. El autor probó una generación completa en Windows 11 con una NVIDIA RTX 5060 Ti de 16 GB a 768×448, 5 segundos, 24 FPS y 4 pasos.

La relevancia de esta ficha es acotada: se trata de una conversión comunitaria con cero descargas y cero likes en el momento de la consulta, con licencia heredada del modelo base (minimax-h3-community-license-agreement) y sin benchmarks publicados. Es útil para quien quiera experimentar con generación de vídeo con audio en hardware modesto dentro de ComfyUI, asumiendo que es un test funcional y no una garantía de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion few-step para texto-a-video con audio (base SANA-Video 2.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico por grupos de 64 valores de entrada, escalas BF16; capas pequeñas, puertas y normas en precision original |
| Idiomas soportados | en, zh |
| Licencia | minimax-h3-community-license-agreement (heredada del modelo base) |
| Formato de pesos | custom-format fragmentado (`manifest.json` + `weights-*.safetensors`), identificador `sana25-group-int4-v1`; no es GGUF ni NVFP4 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo oficial SANA-Video 2.5, un transformer de difusión orientado a generación de vídeo en pocos pasos. Esta conversión no reentrena el modelo: aplica cuantización post-entrenamiento sobre los pesos del checkpoint BF16 de 33,9 GB. El esquema de cuantización almacena en INT4 simétrico determinados pesos de atención y MLP, agrupados por 64 valores de entrada, con escalas en BF16; las capas pequeñas, puertas, normas y otros pesos no seleccionados conservan su precisión de origen.

Un detalle técnico relevante es la gestión de memoria: los bloques del transformer de audio/vídeo cuantizados permanecen en RAM del sistema y se transfiere un bloque emparejado a CUDA cada vez. Además, las matrices se descomprimen a BF16 para las operaciones estándar de PyTorch, es decir, esta implementación no usa kernels nativos de matmul INT4 empaquetado, por lo que la ganancia es principalmente de huella de memoria y no necesariamente de velocidad de cómputo. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución configurable; la prueba publicada usó 768×448.
- Generación de audio sincronizado: el flujo guarda un MP4 con pista de audio estéreo.
- Generación few-step: la prueba funcional usó 4 pasos de muestreo.
- Control de duración y tasa de fotogramas: 5 segundos a 24 FPS en la prueba publicada.
- Integración con ComfyUI mediante nodo personalizado (`ComfyUI-SANA25-Experimental`) y flujo de trabajo de ejemplo (`SANA25_5s_Test.json`).
- Soporte de prompts en inglés y chino (idiomas declarados).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo generativo de vídeo, no un LLM conversacional.

## Casos de uso

- Prototipado rápido de vídeo generativo en hardware de consumo: con un transformer de unos 9,76 GiB en INT4, permite probar prompts de texto-a-vídeo en una GPU de 16 GB como la RTX 5060 Ti usada por el autor, sin necesidad del checkpoint BF16 de 33,9 GB.
- Generación de clips cortos con audio para redes sociales: clips de 5 segundos a 24 FPS con pista de audio estéreo integrada en el MP4, útiles para pruebas de concepto y maquetas de contenido.
- Iteración de prompts dentro de ComfyUI: el flujo de ejemplo conecta el nodo SANA con Create Video y Save Video, lo que facilita ajustar semilla, resolución y pasos de forma iterativa en un entorno visual.
- Experimentación con cuantización INT4 en pipelines de difusión: sirve para estudiar el impacto del esquema `sana25-group-int4-v1` (grupos de 64, escalas BF16, descompresión a BF16) en calidad y uso de memoria.
- Docencia y demostraciones de difusión few-step: permite mostrar en un equipo de gama media cómo un modelo de vídeo con 4 pasos genera clips con audio, con un coste de instalación acotado.
- Investigación sobre transferencia de bloques a CUDA: el diseño que mantiene los bloques cuantizados en RAM y transfiere un bloque emparejado cada vez es un caso práctico para estudiar estrategias de offloading en generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la prueba realizada (768×448, 5 segundos, 24 FPS, 4 pasos, semilla 42, en Windows 11 con RTX 5060 Ti de 16 GB) es un test funcional y no un benchmark, y que no registró tiempo de generación ni memoria GPU pico. Tampoco se evaluó de forma independiente la precisión de las líneas habladas del audio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el transformer INT4 ocupa aproximadamente 9,76 GiB, a lo que hay que sumar el encoder de texto Qwen3-VL-4B, el VAE de vídeo LTX y el VAE de audio MiniMax H3, por lo que se necesita margen adicional sobre esos 9,76 GiB.
- GPU validadas: una NVIDIA RTX 5060 Ti de 16 GB completó una generación en Windows 11 (prueba funcional del autor).
- GPU de consumo: cabe en GPUs de 16 GB según la prueba publicada; no hay datos para GPUs de 8 o 12 GB.
- GPUs de datacenter (A100, H100): no se han publicado pruebas en la informacion disponible.
- Despliegue: exclusivamente mediante el nodo personalizado ComfyUI-SANA25-Experimental; no es compatible con el cargador genérico de difusión de ComfyUI, GGUF ni NVFP4. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Instalación: scripts `1_INSTALL.cmd` (crea un `worker_env` y reutiliza el PyTorch CUDA de ComfyUI) y `2_DOWNLOAD_PREQUANTIZED.cmd` (descarga los shards INT4 y los componentes oficiales). Existe también `2_DOWNLOAD_AND_QUANTIZE.cmd` para reconvertir desde los pesos originales.
- Latencia y throughput: no registrados por el autor; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video 2.5 INT4 (esta ficha) | no disponible | no disponible | INT4 grupo 64, formato propio | minimax-h3-community-license-agreement | Repo Hugging Face, 10,5 GB, requiere nodo ComfyUI |
| SANA-Video 2.5 BF16 (base oficial) | no disponible | no disponible | BF16 (33,9 GB) | minimax-h3-community-license-agreement | Repo oficial Efficient-Large-Model |
| Otros modelos text-to-video con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Conversión comunitaria experimental: cero descargas y cero likes en el momento de la consulta; no es una publicación oficial de Efficient-Large-Model.
- Formato propietario: requiere el nodo ComfyUI-SANA25-Experimental y no funciona con cargadores genéricos, GGUF ni NVFP4; mover los shards a `models/diffusion_models` rompe la carga.
- Sin kernels INT4 nativos: las matrices se descomprimen a BF16 para las operaciones, por lo que la ventaja es de memoria, no necesariamente de velocidad.
- Sin benchmarks: no hay datos de calidad, latencia ni memoria pico; la única prueba es funcional y con una sola GPU.
- Audio no evaluado: la precisión de las líneas habladas no se evaluó de forma independiente.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Licencia heredada `minimax-h3-community-license-agreement`: hay que revisar sus términos antes de cualquier uso comercial; el autor la marca como "other".
- Riesgo de alucinación visual y de artefactos propio de los modelos de difusión; no se documentan sesgos específicos.
- Rutas absolutas: un `assets.json` copiado de otro equipo puede contener rutas de esa máquina; hay que regenerarlo en la instalación propia.
- Dependencia de descargas externas: el encoder Qwen3-VL-4B, el VAE LTX y el VAE de audio MiniMax H3 se descargan de sus repos oficiales, no se incluyen en este repo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/WolverBEan/SANA-Video-2.5-INT4-ComfyUI
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Encoder de texto (Qwen3-VL-4B): https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/tree/main/text_encoder
- VAE de vídeo LTX: https://huggingface.co/Efficient-Large-Model/LTX-2.3-Diffusers/tree/main/vae
- VAE de audio MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/main/audio_vae
