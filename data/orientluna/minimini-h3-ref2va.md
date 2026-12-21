# OrientLuna/MiniMini-H3-Ref2VA

## Resumen

MiniMini-H3-Ref2VA es una derivación cuantizada y compacta del modelo MiniMax-H3 Ref2VA de MiniMaxAI, publicada por el usuario OrientLuna. Se trata de un modelo de generación de vídeo y audio condicionado por referencias multimodales (imágenes, vídeo y audio de referencia) que produce clips de 1024×576 píxeles con 124 fotogramas y audio estéreo a 32 kHz. Su propósito es hacer viable la inferencia de un modelo de gran tamaño en GPU de consumo de 16 GB, y en configuraciones ajustadas en tan solo 12 GB de VRAM.

La versión v1.1 emplea un formato de cuantización SVDQuant de ancho completo con precisión mixta W3A8/W4A8 y un ancho de FFN de 14336 en los 50 bloques del transformer de difusión, lo que elimina las discrepancias de forma que existían en la versión v1.0 podada. El checkpoint resultante ocupa 9,29 GiB y mantiene compatibilidad total con LoRA de la comunidad y con los adaptadores de destilación en 4 pasos de Lakonik/pi-H3. Es relevante ahora porque demuestra que modelos de generación audiovisual de referencia, originalmente pensados para hardware de centro de datos, pueden ejecutarse en equipos de consumo mediante cuantización agresiva combinada con motores de carga especializados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de MiniMax-H3, con cuantización SVDQuant W3A8/W4A8 de ancho completo (FFN 14336 en 50 bloques) |
| Parámetros totales | No disponible (checkpoint cuantizado de 9,29 GiB; el modelo base MiniMax-H3 no especifica cifra en la información proporcionada) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de difusión vídeo/audio, sin ventana de contexto textual propia) |
| Tipos de cuantización | SVDQuant con precisión mixta W3A8/W4A8 (pesos de 3 y 4 bits, activaciones de 8 bits) |
| Idiomas soportados | No disponible (soporta diálogo hablado; se menciona inglés y mandarín en la documentación de prompting) |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (`minimini-h3-ref2va-fullwidth-svdq-v1.1.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del transformer de difusión MiniMax-H3 Ref2VA. La cuantización SVDQuant de ancho completo mantiene el ancho de FFN de 14336 en los 50 bloques, a diferencia de la versión v1.0 podada (8,8 GiB con anchos [8960, 14336]), lo que según el autor elimina los desajustes de forma de FFN y reduce a cero las capas omitidas al aplicar LoRA de la comunidad y adaptadores pi-H3. La precisión mixta W3A8/W4A8 combina pesos de 3 y 4 bits con activaciones de 8 bits.

El pipeline completo requiere modelos complementarios del repositorio Comfy-Org/MiniMax-H3: un codificador de texto Qwen3VL de 32B (en versión NVFP4 AWQ), un VAE de vídeo en FP16 (o la variante rápida no causal de 24 capas en BF16) y un VAE de audio en FP32. Existe una alternativa de codificador de texto ligero, Plato's Key (Alissonerdx/TE-PK-Minimax-H3 con Qwen3.5-9B INT8 o 2B), que permite comprimir el pipeline completo en 12 GB de VRAM a costa de menor calidad en voz en mandarín. No se dispone de datos sobre el número de tokens o la composición del dataset de entrenamiento original.

## Capacidades

- Generación de vídeo condicionada por referencias multimodales: acepta múltiples imágenes de referencia (`<Picture i>`), vídeos (`<Video k>`) y audio (`<Audio j>`) como condicionamiento.
- Generación de audio sincronizado: produce audio estéreo a 32 kHz junto con el vídeo, incluyendo diálogo hablado con sincronización labial.
- Generación de vídeo a vídeo (V2V) con referencia de vídeo y audio mediante `--ref-video` y `--ref-audio`.
- Control de diálogo hablado: permite especificar líneas exactas entrecomilladas en el prompt para forzar habla, o describir el paisaje sonoro para evitar activación no deseada de habla.
- Compatibilidad con LoRA de la comunidad y adaptadores de destilación en 4 pasos (Lakonik/pi-H3) sin capas omitidas.
- Salida de vídeo a 1024×576 con 124 fotogramas.
- Capacidad multilingüe limitada al diálogo hablado; el autor recomienda el codificador de 32B para voz nítida en mandarín y el ligero para inglés.

## Casos de uso

- Generación de vídeo publicitario con personajes consistentes: se aportan imágenes de referencia del personaje y del escenario (`<Picture 1>`, `<Picture 2>`) y el modelo genera un plano con el personaje integrado en la escena, manteniendo coherencia visual entre tomas.
- Creación de diálogo hablado con sincronización labial: para vídeos de formación, avatares o doblaje, se introduce la línea exacta en el prompt y el modelo genera el vídeo con movimiento de boca sincronizado y audio estéreo a 32 kHz.
- Vídeo a vídeo con transferencia de estilo o audio: mediante `--ref-video` y `--ref-audio` se puede reestilizar un vídeo existente o sincronizar el resultado con una pista de audio de referencia, con alineación exacta de duración.
- Prototipado rápido en equipos de consumo: al caber en GPU de 16 GB (y en 12 GB con el codificador ligero), permite a estudios pequeños y desarrolladores individuales iterar sobre ideas audiovisuales sin acceso a clústeres.
- Generación de paisajes sonoros y efectos de sonido: describiendo explícitamente el ambiente (por ejemplo, café lluvioso) se obtienen vídeos con audio ambiental coherente sin activar habla.
- Investigación sobre cuantización de modelos de difusión: el checkpoint sirve como caso de estudio reproducible de SVDQuant W3A8/W4A8 de ancho completo y de su impacto en la fidelidad audiovisual (el autor reporta una reducción del 27,0 % de deriva L2 relativa en audio frente a la base predestilada).
- Integración en pipelines de ComfyUI: los flujos de trabajo JSON incluidos permiten montar generación multimodal de referencia dentro de la interfaz de ComfyUI con nodos dedicados de carga y aplicación de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de fidelidad: una reducción del 27,0 % de deriva L2 relativa en audio respecto a la base predestilada de v1.1, y cero capas omitidas (`zero_skipped_lora: true`) al aplicar LoRA de la comunidad.

## Requisitos de hardware

- VRAM estimada: 16 GB para el pipeline completo con el codificador de texto de 32B; 12 GB para el pipeline completo usando el codificador ligero Plato's Key (requiere al menos 24 GB de RAM del sistema).
- GPU recomendadas: GPU NVIDIA con CUDA; el autor apunta a GPU de consumo de 16 GB (no especifica modelos concretos) y configuración de 12 GB con el flujo alternativo.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB y, con el codificador ligero, en tarjetas de 12 GB.
- Opciones de despliegue: ComfyUI con la extensión OrientLuna/ComfyUI-OrbitX2V (>= 0.5.2, recomendado >= 0.5.5) y comfy-kitchen >= 0.2.42; CLI orbit-x2v (>= 0.5.2, recomendado >= 0.5.5). No es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.
- Latencia y throughput: no disponibles. Se menciona compatibilidad con destilación en 4 pasos (pi-H3) y con 20 pasos para diálogo hablado verificado, pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMini-H3-Ref2VA v1.1 | Derivado cuantizado SVDQuant de MiniMax-H3 Ref2VA | 9,29 GiB | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| MiniMini-H3-Ref2VA v1.0 | Derivado podado (FFN [8960, 14336]) | 8,8 GiB | minimax-h3-community-license-agreement | Versión anterior del mismo repositorio |
| MiniMax-H3 Ref2VA (base) | Modelo original de MiniMaxAI | No disponible | minimax-h3-community-license-agreement | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros del modelo base en la información proporcionada, por lo que la comparativa se limita a tamaño de checkpoint, licencia y disponibilidad. La ventaja concreta de la versión v1.1 frente a v1.0 es la eliminación de los desajustes de forma de FFN, que restaura la fidelidad audiovisual y la compatibilidad total con LoRA.

## Limitaciones y advertencias

- Requiere un runtime específico: no funciona con el nodo estándar de ComfyUI; necesita ComfyUI-OrbitX2V u orbit-x2v en versiones concretas (>= 0.5.2, recomendado >= 0.5.5) y comfy-kitchen >= 0.2.42.
- La cuantización W3A8/W4A8 introduce pérdida de fidelidad respecto al modelo original; el autor reporta una deriva L2 relativa en audio del 27,0 % frente a la base predestilada.
- El uso del codificador de texto ligero Plato's Key (para 12 GB) degrada la calidad, especialmente en voz en mandarín; el autor recomienda el codificador de 32B para ese caso.
- Riesgo de activación no deseada de habla si no se formula el prompt con cuidado: para audio ambiental sin diálogo hay que omitir líneas entrecomilladas y describir explícitamente el paisaje sonoro.
- Licencia comunitaria (minimax-h3-community-license-agreement) con condiciones específicas que deben revisarse antes de uso comercial; no es una licencia permisiva estándar.
- No hay información sobre sesgos del modelo, idiomas soportados de forma oficial ni límites de longitud de prompt.
- El modelo está orientado a generación audiovisual; no es un modelo de lenguaje y no ofrece ventana de contexto textual ni razonamiento general.
- La fecha de creación del repositorio (2026) y el estado reciente de las versiones del motor implican que el ecosistema de herramientas puede cambiar con rapidez.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Ref2VA
- Extensión ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Motor CLI: https://github.com/OrientLuna/OrbitX2V
- Codificador ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelos complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
- Notas de versión: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA/blob/main/RELEASE_NOTES.md
- README en chino: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA/blob/main/README_zh.md
