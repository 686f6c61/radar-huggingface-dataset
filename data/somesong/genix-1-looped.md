# SomeSong/genix-1-looped

## Resumen
Genix-1.0 Looped (`genix-1-looped`) es un checkpoint de generación de código especializado en Three.js, WebGL, WebGPU y JavaScript publicado por el autor SomeSong. El modelo liberado es en realidad un Qwen2.5-0.5B-Instruct (494M parámetros) adaptado mediante LoRA (r=16, alpha=32) y fusionado en los pesos, entrenado en dos etapas sobre documentación oficial de Three.js y 115 ficheros reales de GitHub etiquetados con anotaciones token a token.

El nombre del repositorio hace referencia a una arquitectura de hoja de ruta, el Looped Hybrid Transformer (LHT-20), con 20 bloques híbridos, 2 bucles con pesos compartidos, halting ACT y ~4.73B parámetros a `d_model=4096`. Esa arquitectura existe como implementación verificada en `looped_hybrid_transformer.py`, pero no ha sido pre-entrenada a escala de 5B, por lo que no forma parte del checkpoint servido.

Su relevancia es limitada y de nicho: se trata de un prototipo pequeño (0.5B) orientado a aprender y prototipar escenas 3D en el navegador, no a producción. La model card incluye benchmarks propios, un corpus etiquetado con fines didácticos y una galería de 20 trabajos interactivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (checkpoint: Qwen2.5-0.5B-Instruct fine-tuned con LoRA fusionado); LHT-20 híbrido en código, no entrenado |
| Parametros totales | ~494M (checkpoint liberado). Arquitectura LHT-20 de la hoja de ruta: ~4.73B a d=4096 (no entrenada) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en safetensors; no se indica formato GGUF) |
| Idiomas soportados | en, id |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json y tokenizer incluidos); código PyTorch del LHT-20 en `looped_hybrid_transformer.py` |

## Arquitectura y entrenamiento

El checkpoint liberado parte de Qwen2.5-0.5B-Instruct (arquitectura Qwen2, transformer decoder-only) al que se aplicó un adaptador LoRA con r=16, alpha=32, dropout=0.05 sobre todas las proyecciones lineales (8,798,208 parámetros entrenables), fusionado posteriormente en los pesos. El entrenamiento tuvo dos fases: la primera, 70 pasos sobre 1,453 pares instrucción/código de Three.js extraídos de `mrdoob/three.js` (val_loss 1.076); la segunda, 40 pasos adicionales con lr 1e-4 sobre 1,568 pares que incluyen 115 ficheros reales de GitHub (val_loss 1.142).

El corpus de documentación oficial suma 3,258,648 tokens sobre 1,795 documentos. El corpus de GitHub comprende 115 ficheros de 34 repositorios, con 3,028 anotaciones token a token y un glosario de 118 términos. No se menciona uso de RLHF ni DPO. La arquitectura LHT-20 de la hoja de ruta consta de 20 bloques dispuestos como `[local, recurrent, local, global] x 5` con dos bucles de pesos compartidos y halting ACT, pero no dispone de pre-entrenamiento a escala 5B; el script `scale_to_5b.sh` estima ~3.0e19 FLOPs para 5B x 1B tokens (~21 h en 1x H100).

## Capacidades
- Generación de código JavaScript especializado en Three.js, WebGL, WebGPU y shaders GLSL.
- Producción de escenas 3D interactivas basadas en el render loop de Three.js (escenas, materiales, luces, geometrías, animaciones).
- Generación de snippets ejecutables en navegador con tres.js 0.188.0.
- Capacidad multilingüe limitada a inglés e indonesio (anotaciones del corpus en indonesio).
- Fine-tuning específico para instrucciones sobre la API de Three.js.
- No se indica soporte de tool calling, function calling, agentes ni modo de razonamiento.

## Casos de uso
- Prototipado rápido de escenas 3D en el navegador: generar snippets de Three.js básicos (escena, cámara, renderer, luces) para iterar sobre prototipos personales sin escribir boilerplate.
- Aprendizaje guiado de la API de Three.js: el modelo fue entrenado sobre documentación oficial y código real etiquetado, por lo que sirve como asistente de estudio para desarrolladores que se inician en WebGL.
- Generación de ejemplos didácticos con shaders GLSL: el corpus incluye shaders (plasma, ripples, aurora), útil para explicar patrones de shader en contextos formativos.
- Inspiración para demos de portafolio: el repositorio incluye 20 trabajos de referencia (galaxia de partículas, ciudad neón, océano, sistema solar, boids, etc.) que sirven como plantillas base para adaptar.
- Asistente en editores locales ligeros: al ser un modelo de 0.5B, puede ejecutarse en CPU o en GPUs modestas para autocompletado de código Three.js en flujos de trabajo no críticos.
- Generación de anotaciones explicativas en indonesio: el corpus incluye 3,028 anotaciones token a token y un glosario de 118 términos, útil para crear material didáctico bilingüe en ese idioma.
- Evaluación de ideas visuales: el modelo puede producir variantes de una escena (cambiar iluminación, añadir partículas, modificar cámara) como primer borrador para revisión humana.

## Benchmarks y rendimiento

La model card publica una rúbrica determinista sobre 6 prompts de Three.js mantenidos fuera del entrenamiento: `0.70 * (keywords Three.js / 5) + 0.15 * bloque de código + 0.15 * llaves balanceadas`. Los resultados se midieron localmente en CPU (5 núcleos, fp32, 160 tokens nuevos, decodificación greedy):

| Modelo | Puntuación media | Generación media (s) |
|---|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 0.528 | 26.2 |
| Genix-1.0 v1 (LoRA Three.js) | 0.617 | 21.5 |
| genix-1-looped (v2, GitHub etiquetado) | 0.642 | 21.9 |
| Hy 4.1 Flash (auto-evaluación, no API independiente) | 0.977 | n/a |

Advertencia: la fila "Hy 4.1 Flash" es una autoevaluación generada en la misma sesión con la misma rúbrica, no un benchmark independiente. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de ~494M parámetros en fp32, el uso de memoria es de aproximadamente 2 GB para pesos más overhead de activaciones; en fp16/bf16 se reduce a ~1 GB. No se proporciona estimación oficial.
- GPU recomendadas: no especificadas en la model card. Por tamaño, cualquier GPU con >=2 GB de VRAM (incluida RTX 3050 o integradas) debería poder ejecutarlo; se ha validado en CPU con 5 núcleos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050 Ti, RTX 3060, RTX 4090, Apple Silicon M1/M2) gracias a su tamaño reducido.
- Opciones de despliegue: PyTorch estándar (transformers) con el checkpoint safetensors. No se ofrecen pesos GGUF, por lo que llama.cpp u Ollama no son aplicables sin conversión previa. vLLM y TGI son compatibles con modelos Qwen2 de este tamaño.
- Latencia y throughput: en la evaluación publicada, ~21.9 s para generar 160 tokens en CPU de 5 núcleos en fp32. No hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| genix-1-looped | ~494M | no disponible | Three.js / WebGL / WebGPU | MIT | Hugging Face (SomeSong/genix-1-looped) |
| Qwen2.5-0.5B-Instruct | ~494M | no disponible en la ficha | Uso general multilingüe | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |
| Qwen2.5-Coder-0.5B | ~494M | no disponible en la ficha | Código general | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |

Comparativa cualitativa: genix-1-looped parte de Qwen2.5-0.5B-Instruct y hereda su tamaño y su licencia, pero con una licencia MIT propia y un enfoque específico en Three.js. El benchmark propio indica que gana a la base en su dominio (0.642 vs 0.528) con menos tiempo de generación. No hay datos comparativos frente a Qwen2.5-Coder-0.5B en la misma rúbrica.

## Limitaciones y advertencias
- Es un prototipo de 0.5B; la model card advierte explícitamente que no se use en código de producción crítico sin revisión.
- El nombre "looped" hace referencia a una arquitectura (LHT-20, ~4.73B) que no ha sido pre-entrenada; el checkpoint liberado no incorpora esa arquitectura.
- Riesgo de alucinación de API de Three.js: al ser pequeño y entrenado con pocos pasos, puede generar llamadas a métodos inexistentes o parámetros incorrectos.
- Sesgos derivados de los repositorios de GitHub de origen (115 ficheros de 34 repositorios), que pueden no representar la diversidad del ecosistema Three.js.
- Idiomas limitados a inglés e indonesio; no se indica soporte en castellano.
- Algunos ejemplos del corpus usan etiquetas de script locales antiguas; la galería reescribe imports de CDN de Three.js, pero no todos los snippets pueden funcionar sin ajustes.
- No se proporcionan datos de cuantización (GGUF, AWQ, GPTQ) ni resultados de benchmarks estándar, lo que limita la comparación con el resto del ecosistema.
- El resultado del benchmark "Hy 4.1 Flash" es una autoevaluación del propio autor, no un benchmark independiente; no debe tomarse como referencia de rendimiento comparable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SomeSong/genix-1-looped
- Galería interactiva de 20 trabajos Three.js (Space): https://somesong-genix-1-looped-showcase.static.hf.space/gallery.html
- Galería HTML en el repo: https://huggingface.co/SomeSong/genix-1-looped/resolve/main/assets/gallery.html
- Ficheros clave del repo (rutas relativas): `model.safetensors`, `config.json`, `looped_hybrid_transformer.py`, `LOOPED_HYBRID_ARCHITECTURE.md`, `genix_config.yaml`, `scale_to_5b.sh`, `benchmark/benchmark_report.json`, `data/genix_github_labeled.jsonl`, `data/annotated_sample.md`, `data/github_corpus_stats.json`, `assets/showcase.html`
- Repositorio de referencia del corpus principal: https://github.com/mrdoob/three.js
