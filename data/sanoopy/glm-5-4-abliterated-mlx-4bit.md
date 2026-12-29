# sanoopy/GLM-5.4-abliterated-MLX-4bit

## Resumen

GLM-5.4-abliterated-MLX-4bit es una variante cuantizada en 4 bits para Apple Silicon (formato MLX) del modelo multimodal GLM-5.4 de Z.AI, editada mediante una receta de "abliteration" para reducir los rechazos del modelo. La publica el usuario sanoopy sobre el paquete base de Xylolabs (Xylolabs/GLM-5.4-MLX-4bit) y aplica la receta de yetalabs/GLM-5.4-NVFP4-Abliterated directamente sobre los pesos MLX.

El modelo es de arquitectura MoE (mixture of experts) multimodal con pipeline image-text-to-text y soporte de idiomas inglés y chino. La edición afecta únicamente a 240 tensores de 80 proyecciones de salida del modelo de lenguaje (capas 30-70 en `self_attn.o_proj` y capas 30-68 en `mlp.shared_experts.down_proj`); el resto del checkpoint, incluido el tower de visión, es idéntico al paquete base. No requirió entrenamiento ni fusión de modelos.

Su relevancia radica en ofrecer una versión sin filtros de rechazo (uncensored) ejecutable en hardware Apple Silicon con memoria unificada, con la advertencia de que la abliteración puede degradar capacidades generales y no se han publicado benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados y tower de visión) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit para expertos enrutados y 8-bit affine (group size 64) para las proyecciones editadas; pack con precisión mixta |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | glm-5.4 (other) para los pesos; MIT para el código MLX incluido |
| Formato de pesos | safetensors en formato MLX; 80 shards |

## Arquitectura y entrenamiento

La arquitectura es un modelo MoE multimodal derivado de `zai-org/GLM-5.4-BF16`, cuantizado a 4 bits para MLX en `Xylolabs/GLM-5.4-MLX-4bit`. El pack conserva precisión mixta, con expertos enrutados en 4 bits y las proyecciones editadas en 8-bit affine con grupo de 64. El modelo base incluye un tower de visión cuyos pesos permanecen sin cambios.

La edición de abliteración se aplica como transformación de pesos, no como entrenamiento: para cada una de las 80 proyecciones afectadas, se desquantizaba el peso MLX a FP32 y se restaba `s0 * q0 @ (q0.T @ W) + s1 * q1 @ (q1.T @ W)`, usando direcciones por capa y coeficientes definidos en `abliteration-edit.npz`. Las proyecciones editadas son `self_attn.o_proj` en las capas 30-70 (41 proyecciones) y `mlp.shared_experts.down_proj` en las capas 30-68 (39 proyecciones). El resto de los 3.466 tensores coincide por SHA-256 con el paquete base, incluidos los routers y las normas. No se ha publicado información sobre el número de tokens de entrenamiento, composición del dataset ni técnicas como RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Procesamiento multimodal image-text-to-text (entrada de imágenes y texto).
- Mezcla de expertos (MoE) para escalar capacidad sin activar todos los parámetros.
- Modo conversacional (`conversational`) según el pipeline declarado.
- Reducción de rechazos mediante abliteración (uncensored), orientada a respuestas más directas.
- Ejecución en Apple Silicon mediante MLX y mlx-vlm.
- No se documentan capacidades específicas de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Procesamiento de documentos con imágenes en macOS: integración en flujos locales que extraen texto y razonan sobre capturas o escaneos, aprovechando el soporte image-text-to-text ejecutado íntegramente en Apple Silicon.
- Despliegue local sin filtros en entornos de investigación: útiles para estudiar comportamientos de modelos sin mecanismos de rechazo, siempre con revisión ética interna.
- Inferencia conversacional en estaciones de trabajo macOS con memoria unificada de alta capacidad (512 GiB probados), para generar texto y mantener diálogos largos localmente.
- Prototipado de producto multimodal en bilingüe inglés-chino, donde el soporte nativo de ambos idiomas evita postprocesado de traducción.
- Experimentos de ablación y evaluación de seguridad: la edición está documentada con manifiesto y hashes (`PATCH_MANIFEST.json`), lo que permite reproducir o invertir cambios en investigación.
- Servidor HTTP local compatible con API estilo OpenAI (`/v1/chat/completions`) vía `mlx_vlm.server`, útil para pruebas internas de integración antes de mover cargas a infraestructura mayor.
- Comparación con la versión sin abliterar para investigar el impacto de la eliminación de direcciones en capacidad general y tasas de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han medido tasas de rechazo, capacidad general ni rendimiento con entradas de imagen. Se reporta únicamente la integridad tensorial: error relativo Frobenius medio del 0,82 % respecto a la edición prevista (máximo 0,87 %) en las 80 proyecciones.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan aproximadamente 422 GB según la model card, sin contar contexto ni runtime.
- Hardware probado: Apple Silicon con 512 GiB de memoria unificada, MLX 0.33.0 y mlx-vlm 0.8.6.
- No cabe en GPU de consumo (RTX 4090, etc.) ni en MacBooks con memoria unificada habitual (64-192 GB) si se requiere cargar el checkpoint completo.
- Despliegue: exclusivamente MLX (mlx-vlm) en Apple Silicon; no está pensado para vLLM, llama.cpp, Ollama ni TGI (formato MLX, no GGUF).
- Instalación: `pip install "mlx-vlm==0.8.6" "mlx==0.33.0"` y `hf download`.
- Servidor local: `python -m mlx_vlm.server --model ... --trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion / plataforma | Licencia | Notas |
|---|---|---|---|
| sanoopy/GLM-5.4-abliterated-MLX-4bit | MLX 4-bit, Apple Silicon | glm-5.4 (+ MIT en código) | Objeto de esta ficha; abliterado |
| Xylolabs/GLM-5.4-MLX-4bit | MLX 4-bit, Apple Silicon | glm-5.4 | Paquete base sin edición de abliteración |
| yetalabs/GLM-5.4-NVFP4-Abliterated | NVFP4 (NVIDIA) | glm-5.4 | Aporta la receta de abliteración; plataforma distinta |
| zai-org/GLM-5.4-BF16 | BF16 completo | glm-5.4 | Modelo de origen sin cuantizar |

## Limitaciones y advertencias

- La abliteración puede degradar capacidades generales; no hay evaluaciones publicadas de capacidad ni de tasas de rechazo.
- No se han probado entradas de imagen más allá de la verificación de integridad y generación de texto.
- Riesgo de alucinación no cuantificado.
- Longitud de contexto no documentada.
- Soporte de idiomas limitado a inglés y chino según la model card.
- Licencia `glm-5.4` (other) impuesta por Z.AI; hay que revisar `LICENSE` antes de uso comercial.
- Requiere `--trust-remote-code` para cargar la arquitectura incluida (`glm_loop.py`), lo que implica ejecutar código del repositorio; revisarlo antes.
- Huella de memoria enorme (aproximadamente 422 GB de pesos): inviable fuera de equipos Apple Silicon con memoria unificada muy alta.
- Número de descargas y likes cero en el momento de la ficha; modelo reciente y sin validación de la comunidad.
- El recuento de parámetros no está verificado y no debe inferirse de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sanoopy/GLM-5.4-abliterated-MLX-4bit
- Modelo base (pack MLX 4-bit): https://huggingface.co/Xylolabs/GLM-5.4-MLX-4bit
- Modelo de origen: https://huggingface.co/zai-org/GLM-5.4-BF16
- Receta de abliteración: https://huggingface.co/yetalabs/GLM-5.4-NVFP4-Abliterated
- Manifiesto de edición: ./PATCH_MANIFEST.json (en el repositorio)
- Código de arquitectura: ./glm_loop.py (en el repositorio)
- Licencia del modelo: ./LICENSE (en el repositorio)
- Licencia del código MLX: ./LICENSE-MLX (en el repositorio)
- Aviso de atribución: ./NOTICE (en el repositorio)
