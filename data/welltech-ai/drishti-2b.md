# Welltech-AI/Drishti-2B

## Resumen

Drishti-2B es un modelo de visión-lenguaje (VLM) de 2,21 mil millones de parámetros desarrollado por Welltech AI (Shashank Rathore y Mayank Rathore) y publicado bajo licencia Apache-2.0. Se construye sobre la arquitectura estándar de 24 capas de Qwen3.5-2B, congelando el codificador visual ViT y aplicando una fusión de pesos (weight soup) sobre tres checkpoints entrenados dentro de la misma cuenca lineal. El objetivo declarado es ofrecer capacidades de OCR, VQA documental y grounding de interfaz gráfica en un tamaño que quepa en hardware de consumo.

El modelo se distribuye con cuatro adaptadores LoRA especializados en formato llama.cpp, concebidos como cartuchos intercambiables en caliente sin pérdida de precisión (228 de 228 tensores mapeados, cero capas descartadas). Cubre tareas de reconocimiento de texto en 22 escrituras índicas, matemáticas manuscritas, preguntas sobre documentos y localización de elementos de interfaz.

Su relevancia radica en la relación entre tamaño y rendimiento: con 2,21B parámetros reporta cifras de DocVQA y OCRBench próximas a modelos de 4B a 27B y a APIs propietarias, manteniendo despliegue local en cuantizaciones Q4_K_M de 1,20 GiB. La model card incluye además una sección explícita de limitaciones donde reconoce que modelos mayores siguen liderando en razonamiento STEM general y gráficos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-2B (24 capas), con codificador visual ViT congelado (capas 0..15) y fusión de pesos de tres checkpoints |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,20 GiB) y Q8_0 (1,87 GiB); pesos BF16 en safetensors; LoRA PEFT en BF16 |
| Idiomas soportados | No disponible como lista; incluye OCR para 22 escrituras índicas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp), LoRA PEFT (BF16) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-2B, un transformer de 24 capas, al que se añade un codificador visual ViT que permanece congelado durante el ajuste (capas 0 a 15). El checkpoint final no proviene de un único entrenamiento, sino de una fusión lineal ponderada de tres variantes entrenadas dentro de la misma cuenca: 0,40 × v7-p3 + 0,35 × v7-p2 + 0,25 × v6-p4. Según la model card, esta combinación elimina regresiones en prompts cortos (DocVQA pasa de 91,62% a 95,19%) sin sacrificar razonamiento (MathVista 74,0%, MMStar-ON 69,2%, OCRBench HME 78,0%).

Los cuatro LoRA especializados se entrenaron apuntando exclusivamente a las 114 capas lineales nativas de llama.cpp en el LM (q, k, v, o_proj; gate, up, down_proj; linear_attn.out_proj), evitando capas visuales, de embedding, lm_head y DeltaNet fusionadas que provocan descarte de tensores en la conversión a GGUF. Dos de los adaptadores (doc_mmstar_v7 y tool_bfcl_v7) se destilaron sin entrenamiento mediante SVD de rango 64 sobre vectores de tarea, con cero pasos de gradiente. La model card no detalla el volumen de tokens de entrenamiento ni la composición completa del dataset; sí indica que se excluyó deliberadamente el split de entrenamiento de ChartQA por su licencia GPL-3.0 para preservar la despliegue comercial limpio bajo Apache-2.0.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes.
- OCR documental y de matemáticas manuscritas (OCRBench HME 78,0% base, 83,0% con LoRA).
- OCR en 22 escrituras índicas (Sarvam IndicOCR: 79,12% base, 79,39% con LoRA).
- VQA sobre documentos (DocVQA 95,19% base, 95,69% con LoRA).
- Grounding de interfaz gráfica: localización de elementos en capturas de pantalla (ScreenSpot-v2 88,05%).
- Tool calling / function calling en formato BFCL-v3 (82,0 / 85,0 / 91,5 en simple, múltiple e irrelevante; 87,00% medio con LoRA).
- Flujos de agente local con razonamiento multi-paso y llamadas a herramientas.
- Capacidades multilingües limitadas a lo declarado por el OCR índico; no se detalla cobertura conversacional.
- Modo de razonamiento con etiquetas think (MMStar-ON 69,2% frente a 64,8% OFF).

## Casos de uso

- Digitalización de documentos administrativos en India: el modelo procesa formularios y documentos escaneados en 22 escrituras índicas con un 79,39% en Sarvam IndicOCR, adecuado para pipelines de extracción por lotes en entornos con conectividad limitada.
- Extracción de datos de facturas y recibos: con DocVQA al 95,69% y solo 1,20 GiB en Q4_K_M, puede ejecutarse en un portátil para preprocesar documentos antes de enviarlos a un sistema contable.
- Corrección de matemáticas manuscritas: el LoRA formula_hme_v7 eleva OCRBench HME del 78,0% al 83,0%, útil en herramientas educativas que digitalizan ejercicios resueltos a mano.
- Automatización de interfaz gráfica (GUI agents): con ScreenSpot-v2 al 88,05%, permite construir agentes que localizan botones y campos en capturas de pantalla para RPA local sin enviar imágenes a la nube.
- Asistente de escritorio con tool calling: el LoRA tool_bfcl_v7 alcanza 87,00% medio en BFCL-v3, suficiente para encadenar llamadas a funciones locales (sistema de archivos, calculadora, APIs internas) en un asistente de escritorio.
- Despliegue en dispositivos sin GPU dedicada: la cuantización Q4_K_M de 1,20 GiB permite inferencia en CPU vía llama.cpp con los LoRA intercambiables en caliente, útil para aplicaciones de campo o kioscos.
- Procesamiento de documentación técnica con fórmulas: la combinación de OCR de fórmulas y VQA documental sirve para extraer ecuaciones de papers escaneados y responder preguntas sobre ellas.

## Benchmarks y rendimiento

Datos tomados de la model card. Las entradas marcadas como "our" se midieron con el mismo harness y hardware del autor; las marcadas como "card" provienen de la model card oficial del modelo comparado.

| Benchmark | Drishti-2B base | Drishti-2B + LoRA | Qwen3.5-2B | Qwen3.5-4B (our/card) | InternVL3.5-4B (card) | Qwen2.5-VL-7B (card) | GPT-4o (card) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sarvam IndicOCR (587, 22 scripts) | 79,12% | 79,39% | 43,1% | — | — | — | — |
| DocVQA (250, ANLS %) | 95,19% | 95,69% | 93,0% | 95,2% / 97,1% | 90,9% | 95,7% | 92,8% |
| OCRBench_full (1.000) | 85,5% | 86,1% | 85,8% | 81,8% / 85,0% | 83,5% | 86,4% | 73,6% |
| OCRBench HME (100) | 78,0% | 83,0% | 81,0% | — | — | — | — |
| MathVista (testmini 1.000) | 74,00% | — | 70,0% | 77,1% / 85,1% | 72,7% | 68,2% | 63,8% |
| ScreenSpot-v2 (318) | 88,05% | — | 81,8% | 88,6% / 91,2% | 84,1% | 84,7% | — |
| MMStar Core (250) | 69,20% ON (64,8% OFF) | — | 71,5% card | 78,3% card | 65,3% | 63,9% | 63,9% |
| BFCL-v3 Tools (200×3: S/M/I) | 82,0 / 85,0 / 91,5 (86,17%) | 83,0 / 87,0 / 91,0 (87,00%) | 73,5 / 86,0 / 83,0 | 87,5 / 93,5 / 92,0 | — | — | — |
| Pi Coding + Vision local (Q8_0, 6 tareas) | 94,4% (5/6, 30,2 s) | doc 1,0 / hme 1,0 | — | — | — | — | — |

Referencias adicionales citadas en la model card: Qwen3.8-27B obtiene 49,6% en IndicOCR (12× mayor), LFM3-VL-2B 24,65% en IndicOCR, Pixtral-12B 90,7% en DocVQA, Gemma 3 27B 86,6% en DocVQA y 67,6% en MathVista, InternVL3.5-8B 84,0% en OCRBench y 69,3% en MMStar, Claude 3.5 Sonnet 78,8% en OCRBench. ChartQA se reporta en 78,8% OFF / 76,8% ON.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GiB en Q4_K_M, 1,9 GiB en Q8_0 y alrededor de 4,4 GiB en BF16 para los pesos del LM; a ello hay que sumar el codificador visual y el coste de activaciones.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB y cualquier iGPU con suficiente memoria unificada en cuantizaciones GGUF bajas.
- GPU de datacenter (A100, H100) no necesarias para inferencia individual; útiles para servir lotes concurrentes con vLLM o TGI en BF16.
- Despliegue soportado: transformers (pesos safetensors), llama.cpp (GGUF con los cuatro LoRA intercambiables en caliente), Ollama como envoltorio de llama.cpp, y vLLM/TGI para el checkpoint BF16. La model card menciona compatibilidad con endpoints.
- Latencia y throughput: la model card reporta 30,2 s para las 6 tareas del test local Pi Coding + Vision en Q8_0; no se publican cifras de tokens por segundo ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DocVQA | OCRBench | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Drishti-2B | 2,21B | no disponible | 95,19% (95,69% +LoRA) | 85,5% (86,1% +LoRA) | Apache-2.0 | HF, GGUF, LoRA, demo |
| Qwen3.5-2B | ~2B | no disponible | 93,0% | 85,8% | no disponible en la informacion | HF |
| Qwen3.5-4B | ~4B | no disponible | 95,2% our / 97,1% card | 81,8% our / 85,0% card | no disponible en la informacion | HF |
| InternVL3.5-4B | ~4B | no disponible | 90,9% | 83,5% | no disponible en la informacion | HF |
| Qwen2.5-VL-7B | ~7B | no disponible | 95,7% | 86,4% | no disponible en la informacion | HF |

Drishti-2B compite directamente con Qwen3.5-2B (su base) y con VLMs de 4B como Qwen3.5-4B e InternVL3.5-4B. Frente a su base gana en DocVQA, MathVista y ScreenSpot-v2; frente a Qwen3.5-4B queda por debajo en MathVista (74,0% frente a 77,1% our) y MMStar (69,2% frente a 78,3%). Su ventaja diferencial es el OCR índico en 22 escrituras y el tamaño reducido con licencia Apache-2.0 limpia.

## Limitaciones y advertencias

- Modelos de 4B a 9B siguen superándolo en razonamiento STEM general, gráficos densos y tareas multi-imagen de contexto largo; la propia model card lo reconoce.
- ChartQA se mantiene conservador (78,8% OFF) por la exclusión deliberada del split de entrenamiento GPL-3.0; no es adecuado como referencia en análisis de gráficos complejos.
- Riesgo de alucinación inherente a los VLM de este tamaño, especialmente en documentos con baja resolución o escrituras poco representadas.
- La lista de idiomas conversacionales no está publicada; el soporte multilingüe documentado se limita al OCR índico.
- La longitud de contexto no se especifica, lo que impide planificar pipelines con documentos muy extensos o muchas imágenes por consulta.
- Los LoRA están diseñados para llama.cpp y apuntan solo a capas lineales del LM; su uso en otros runners puede no reproducir los resultados reportados.
- Las cifras de benchmarks provienen del harness del propio autor; las comparaciones con modelos de terceros mezclan mediciones "our" y "card", por lo que no son estrictamente homogéneas.
- El modelo es muy reciente (publicado el 30 de noviembre de 2026) y cuenta con 25 descargas y 0 likes, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Welltech-AI/Drishti-2B
- GGUF + bundle LoRA: https://huggingface.co/Welltech-AI/Drishti-2B-GGUF
- LoRA especializados (PEFT BF16): https://huggingface.co/Welltech-AI/Drishti-2B-LoRAs
- Demo interactiva: https://huggingface.co/spaces/Welltech-AI/Drishti-2B-Demo
- Repositorio GitHub (código, scripts e informe técnico): https://github.com/Welltech-AI/Drishti-2B
- Colección de la release: https://huggingface.co/collections/Welltech-AI/drishti-2b-welltech-ai-6b0dd0d45fbfa1be10e41592
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
