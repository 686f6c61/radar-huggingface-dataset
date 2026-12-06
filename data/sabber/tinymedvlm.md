# sabber/tinyMedVlm

## Resumen

tinyMedVlm es un modelo de visión-lenguaje (VLM) compacto orientado a preguntas y respuestas sobre imágenes médicas (VQA médica), desarrollado por el usuario sabber. Combina el codificador visual MedSigLIP-448 de Google con el modelo de lenguaje Qwen3-0.6B, unidos mediante un proyector lineal entrenado y adaptadores LoRA sobre las proyecciones de atención del LLM. El resultado es un modelo de muy bajo coste computacional pensado para inferencia en dispositivo (on-device) en tareas de radiología y patología.

El modelo se distribuye como checkpoints de investigación (ficheros `.pt` con el proyector y los tensores LoRA), no como pesos completos en safetensors. El cargador descarga las revisiones originales de MedSigLIP y Qwen3-0.6B y aplica los adaptadores entrenados. El entrenamiento se organizó en tres etapas: alineamiento del proyector sobre ROCOv2, un piloto de grounding con pérdida de margen y un ajuste fino por instrucciones sobre VQA-RAD, SLAKE y PathVQA.

La relevancia del proyecto es metodológica: documenta de forma explícita el efecto del número de tokens visuales (256, 512 y 1.024) y compara variantes de alineamiento. Los resultados publicados son modestos en exact match (37,6% en VQA-RAD, 59,1% en SLAKE inglés, 53,6% en PathVQA), lo que sitúa al modelo como una prueba de concepto para despliegue en dispositivos con memoria limitada más que como un sistema listo para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM compuesto: codificador visual MedSigLIP-448 + proyector lineal + LLM Qwen3-0.6B con LoRA |
| Parametros totales | no disponible (repo de 0,1 GB con proyector y tensores LoRA; los pesos base se descargan aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el LLM base Qwen3-0.6B tiene contexto nativo amplio; el release no especifica el contexto efectivo de inferencia) |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni cuantizados) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible en la ficha de HF; la model card remite a los HAI-DEF Terms of Use y a la licencia upstream de Qwen |
| Formato de pesos | checkpoints PyTorch `.pt` (proyector y tensores LoRA); pesos base en formato original de MedSigLIP y Qwen |

## Arquitectura y entrenamiento

El modelo sigue un diseño de tipo LLaVA simplificado: MedSigLIP-448 procesa la imagen y genera tokens visuales que, tras un pooling configurable, se proyectan linealmente al espacio de embeddings de Qwen3-0.6B. Solo se entrenan el proyector y adaptadores LoRA de rango 16 (alpha 32, dropout 0,05) sobre las proyecciones query, key, value y output de Qwen; tanto MedSigLIP como los pesos base de Qwen permanecen congelados.

El entrenamiento se dividió en tres fases. La fase 1 alineó proyectores independientes para 256, 512 y 1.024 tokens visuales sobre hasta 59.962 captions de entrenamiento de ROCOv2, con AdamW a 1e-4. La fase 2 fue un piloto de grounding sobre 59.962 captions positivos, con una pérdida de margen de `0.25 × max(0, 0.1 + positive_loss − negative_loss)` sobre 607 anclas; las tres variantes alcanzaron un 87,5% de preferencia de imagen correcta en pares de validación. La fase 3 combinó alineamiento conjunto (dos pasadas completas, 119.924 ejemplos, pérdida de validación 2,6203 en el paso 14.992) y SFT por instrucciones sobre 24.589 preguntas (1.688 VQA-RAD, 4.912 SLAKE inglés, 17.989 PathVQA), con mejor pérdida de validación 1.8696 en el paso 2.500 y parada temprana en el paso 2.650.

## Capacidades

- Respuesta a preguntas visuales médicas sobre radiología y patología (VQA).
- Generación de descripciones (captioning) de imágenes médicas mediante el checkpoint `stage3/extend.pt`.
- Grounding visual: localización de regiones asociadas a descripciones, evaluado con pares de imagen correcta frente a imagen permutada.
- Preguntas específicas de lesiones (subconjunto lesion-worded de PathVQA), con 61,7% de exact match.
- Procesamiento de imágenes en inglés; no se documenta soporte multilingüe.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito, visión de vídeo ni audio.

## Casos de uso

- Triaje preliminar de radiografías en entornos con hardware limitado: el modelo cabe en el repositorio de 0,1 GB más los pesos base, por lo que puede ejecutarse en dispositivos de memoria reducida para responder preguntas básicas sobre órganos o hallazgos visibles.
- Asistencia a la anotación de datasets de patología: con el checkpoint de captioning (`stage3/extend.pt`) se pueden generar descripciones automáticas de imágenes histológicas para preetiquetar y acelerar la revisión humana.
- Búsqueda y recuperación de imágenes médicas: las representaciones del proyector alineado permiten emparejar descripciones textuales con imágenes, útil para construir índices de ROCOv2 o datasets similares.
- Educación y demostraciones de VLM médico: el modelo sirve como ejemplo reproducible de pipeline MedSigLIP + LLM con LoRA, con código de reproducción publicado en GitHub.
- Evaluación comparativa de especialización frente a modelos generalistas: el release incluye puntuaciones del especialista para comparar contra un VLM de propósito general en las mismas particiones y prompts.
- Investigación sobre tokens visuales: las tres variantes de proyector (256, 512, 1.024 tokens) permiten estudiar el compromiso entre detalle visual y coste computacional en tareas de grounding y captioning.
- Prototipado de asistentes clínicos de bajo coste: integrable mediante la API `TinyMedVLM().answer(imagen, pregunta)` para validar flujos de pregunta-respuesta antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de held-out del checkpoint Stage 3B, decodificación greedy con límite de 64 tokens y exact match insensible a mayúsculas:

| Conjunto de test | Preguntas | Imagen correcta | Imagen permutada |
|---|---:|---:|---:|
| VQA-RAD | 375 | 141/375 (37,6%) | 127/375 (33,9%) |
| SLAKE inglés | 1.061 | 627/1.061 (59,1%) | 416/1.061 (39,2%) |
| PathVQA | 6.111 | 3.277/6.111 (53,6%) | 2.716/6.111 (44,4%) |
| PathVQA subconjunto de lesiones | 541 | 334/541 (61,7%) | 317/541 (58,6%) |

No se han publicado comparaciones head-to-head con modelos generalistas en la información disponible; la model card indica que esa comparación sigue pendiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un LLM de 0,6B parámetros y MedSigLIP-448, la inferencia en precisión completa debería situarse en el rango de pocos GB, pero el autor no publica cifras de memoria pico.
- GPU recomendadas: no especificadas; el objetivo declarado es despliegue on-device, por lo que se apunta a hardware de gama baja más que a A100/H100.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del LLM base (0,6B) y el codificador visual, aunque no se confirma con mediciones.
- Opciones de despliegue: el release oficial es el paquete `tinymedvlm` (`pip install git+https://github.com/msahamed/tinyMedVlm.git`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en el dispositivo objetivo según la model card; queda como trabajo pendiente.

## Comparativa con modelos similares

| Modelo | Parametros LLM | Contexto | Rendimiento VQA médico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyMedVlm | Qwen3-0.6B + MedSigLIP-448 | no disponible | 37,6% VQA-RAD; 59,1% SLAKE; 53,6% PathVQA (exact match) | HAI-DEF + Qwen upstream | Checkpoints `.pt` en HF |
| Modelos VLM médicos de mayor escala (p. ej. basados en LLaVA-Med) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Resultados de exact match modestos: 37,6% en VQA-RAD y 53,6% en PathVQA, insuficientes para uso clínico autónomo.
- La diferencia entre imagen correcta y permutada es pequeña en VQA-RAD (37,6% frente a 33,9%) y en el subconjunto de lesiones de PathVQA (61,7% frente a 58,6%), lo que sugiere dependencia parcial del texto de la pregunta más que de la imagen.
- Solo inglés; no se documenta soporte de otros idiomas.
- Restricciones de licencia: sujeta a los HAI-DEF Terms of Use, incluida la Sección 3.2 y la Prohibited Use Policy; el uso comercial debe verificarse contra esos términos, que no se detallan en la ficha.
- Requiere aceptar los términos de Google para acceder a MedSigLIP, lo que añade una dependencia externa al despliegue.
- Checkpoints de investigación evaluados sobre datasets retrospectivos; no validados prospectivamente ni revisados por clínicos.
- Riesgo de alucinación en respuestas médicas no cuantificado en la documentación.
- No se publican mediciones de latencia ni de memoria pico en el dispositivo objetivo.
- El efecto del número de tokens visuales sobre la precisión final de VQA queda abierto: solo la configuración de 256 tokens avanzó al ajuste por instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabber/tinyMedVlm
- Código y reproducción: https://github.com/msahamed/tinyMedVlm
- MedSigLIP-448: https://huggingface.co/google/medsiglip-448
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset ROCOv2-radiology: https://huggingface.co/datasets/eltorio/ROCOv2-radiology
- Dataset VQA-RAD: https://huggingface.co/datasets/flaviagiammarino/vqa-rad
- Dataset SLAKE-vqa-english: https://huggingface.co/datasets/thienvok4/SLAKE-vqa-english
- Dataset PathVQA: https://huggingface.co/datasets/flaviagiammarino/path-vqa
