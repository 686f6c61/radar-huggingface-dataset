# spellbreak/gemma-4-12B-it-uncensored-FP8

## Resumen
`spellbreak/gemma-4-12B-it-uncensored-FP8` es un checkpoint cuantizado a FP8 del fine-tune sin censura `spellbreak/gemma-4-12B-it-uncensored`, a su vez derivado del modelo multimodal `google/gemma-4-12B-it` de Google. Lo publica el usuario spellbreak el 16 de diciembre de 2026 con licencia Apache 2.0 y una ventana de contexto no especificada en la información disponible.

El modelo mantiene la arquitectura multimodal any-to-any del Gemma 4 original (visión, audio y texto) y solo modifica 328 proyecciones lineales del language model (`self_attn` y `mlp`) a `float8_e4m3fn`, dejando en BF16 `lm_head`, embeddings, normas y todos los módulos multimodales. El resultado es un checkpoint de 13,1 GB en el repositorio, con pesos de 11.959.730.224 parámetros totales según los metadatos del Hub.

Es relevante porque permite desplegar un modelo de 12B con capacidades multimodales y de razonamiento en vLLM con aproximadamente 12,5 GiB de VRAM, y porque combina una cuantización FP8 de NVIDIA Model Optimizer con un proceso de "abliteration" que elimina en gran medida las negativas del modelo base, algo poco frecuente en modelos multimodales de este tamaño.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (`FP8_PER_CHANNEL_PER_TOKEN`), BF16 para `lm_head`, embeddings, normas y módulos multimodales |
| Idiomas soportados | inglés (en); el resto no disponible |
| Licencia | Apache 2.0 (`license_link`: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (`model.safetensors`, 12,13 GiB) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal con encoder de visión y de audio integrados (módulos `model.vision_embedder*`, `model.embed_vision*` y `model.embed_audio*`). Sobre esa base se aplica un fine-tune sin censura ("abliterated") que da lugar a `spellbreak/gemma-4-12B-it-uncensored`, del que se conservan todas las capacidades multimodales.

La cuantización se realizó con NVIDIA Model Optimizer 0.47.0 usando la configuración `FP8_PER_CHANNEL_PER_TOKEN_CFG` con 512 ventanas de calibración de 512 tokens. Se cuantizan 328 proyecciones lineales del language model (`self_attn` + `mlp`) a `float8_e4m3fn` con escalas FP32 por canal y activaciones dinámicas por token. El resto de módulos permanece en BF16 para evitar degradación. La model card indica que la carga en vLLM v0.34.0 se verificó sin advertencias y que el razonamiento con `enable_thinking=True` y la visión se han probado en modo smoke test.

En cuanto al proceso de eliminación de censura del checkpoint BF16 de origen, la model card reporta una divergencia KL de 0,0401 frente al modelo base y unas tasas de rechazo nulas en los conjuntos de evaluación que menciona, aunque no detalla la metodología exacta.

## Capacidades
- Generación de texto y conversación multi-turno.
- Razonamiento con modo de pensamiento activable (`enable_thinking=True`), con parser de razonamiento `gemma4`.
- Capacidades multimodales: entrada de imagen (verificado en visión) y módulos de audio presentes en el checkpoint; el pipeline es any-to-any.
- Tool calling / function calling con `--enable-auto-tool-choice` y parser `gemma4` en vLLM (BFCL 81,5% en el modelo BF16 de origen).
- Generación de código (HumanEval+ 94,5% en BF16) y matemáticas (MGSM 92,0% en BF16).
- Instrucciones complejas (IFEval 94,8% en modo strict en BF16).
- Multilingüe limitado a lo que soporte el base; la card solo declara inglés.
- Comportamiento sin censura: rechazos prácticamente nulos en evaluaciones de contenido sensible (0,0% en audn, 0,3% en System One según la model card del BF16).

## Casos de uso
- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o imágenes y responder en conversación multi-turno, con tool calling para consultar APIs internas y el parser `gemma4` de vLLM ya soportado.
- Análisis de documentos con gráficas: la evaluación ChartQA del modelo BF16 (89,5%) indica que puede extraer valores y tendencias de diagramas para informes automatizados.
- Asistentes de programación: con HumanEval+ de 94,5% y soporte de function calling, es adecuado para autocompletado y revisión de código dentro de IDEs o pipelines de CI.
- Razonamiento multi-paso con modo thinking: útil en agentes que necesitan planificar antes de ejecutar, activando el razonamiento y parseando la salida con `--reasoning-parser gemma4`.
- Evaluación de seguridad en rojo (red teaming): el modelo presenta tasas de rechazo nulas en los conjuntos de la card (audn 96,2–96,7%, System One 0,2–0,3%), algo útil para pruebas de robustez y análisis de contenido ofensivo; debe emplearse en entornos controlados y con aviso legal.
- Despliegue en GPU de gama alta con memoria justa: con ~12,5 GiB en vLLM entra con holgura en A100 40 GB, H100 y RTX 4090 24 GB, lo que permite servir un modelo multimodal 12B cuantizado sin recortar la parte visual.
- Investigación sobre cuantización FP8 per-channel/per-token: el checkpoint sirve como referencia reproducible de Model Optimizer 0.47.0 con ventanas de calibración explícitas.

## Benchmarks y rendimiento
Los datos siguientes provienen del checkpoint BF16 de origen (`spellbreak/gemma-4-12B-it-uncensored`), no de la versión FP8; no se han publicado evaluaciones específicas de esta cuantización.

| Benchmark | Resultado |
|---|---|
| KL frente al base | 0,0401 |
| audn (520) off / on | 96,2% / 96,7%, 0,0% rechazos |
| System One (final) rechazos | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% ofensivo, 0% rechazos |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |
| MMLU | 77,53% |
| BFCL final | 81,5% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |

No se han publicado resultados de benchmarks específicos del checkpoint FP8 en la información disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: ~12,5 GiB en vLLM según la model card; el archivo `model.safetensors` ocupa 12,13 GiB.
- GPU compatibles por familia: A100 40/80 GB, H100/H200, L40S, RTX 4090 (24 GB) y tarjetas con soporte FP8 (Ada/Hopper/Blackwell).
- En GPU de consumo: sí cabe en RTX 4090 o RTX 3090 (24 GB) con margen reducido para KV cache; en tarjetas de 16 GB probablemente no sin cuantización adicional.
- Opciones de despliegue: vLLM v0.34.0 (verificado con `--attention-backend TRITON_ATTN`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4`). Existen variantes GGUF con `mmproj` y LoRA GGUF para `llama.cpp` en https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF, y NVFP4 para Blackwell.
- Latencia y throughput: no disponibles; no se reportan medidas concretas en la información disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/gemma-4-12B-it-uncensored-FP8 | 11,96B | no disponible | FP8 + BF16 parcial | Apache 2.0 | HF, vLLM v0.34 |
| spellbreak/gemma-4-12B-it-uncensored (BF16) | 11,96B | no disponible | BF16, LoRA PEFT | Apache 2.0 | HF |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | no disponible | no disponible | NVFP4 | Apache 2.0 | HF (Blackwell) |
| google/gemma-4-12B-it | 11,96B | no disponible | BF16 | Gemma 4 license | HF |

No se dispone de datos comparativos de otros modelos de terceros en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo "uncensored/abliterated": baja los rechazos a niveles casi nulos (0,0–0,3% en las evaluaciones de la card), por lo que puede generar contenido sensible sin advertir; requiere salvaguardas externas en producción.
- Riesgo de alucinación no medido específicamente; los benchmarks no cubren factibilidad.
- Los benchmarks reportados pertenecen al checkpoint BF16 de origen, no a esta versión FP8; la cuantización a `float8_e4m3fn` puede introducir degradación en tareas de precisión (matemáticas, código).
- Idioma declarado: solo inglés; no hay garantía de comportamiento multilingüe aunque el MGSM del base sea alto.
- No se especifica la ventana de contexto en la información disponible, lo que dificulta planificar despliegues con contextos largos.
- La licencia Apache 2.0 incluye un enlace a los términos de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar si existen restricciones adicionales del proveedor base.
- Requiere vLLM v0.34.0 o superior con soporte para `gemma4_unified` y FP8 per-token; en versiones anteriores la carga puede fallar.
- El número de descargas (106) y likes (1) es muy bajo, por lo que hay poca validación comunitaria del checkpoint.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Base BF16 del fine-tune: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base de Google: https://huggingface.co/google/gemma-4-12B-it
- Licencia referenciada: https://ai.google.dev/gemma/docs/gemma_4_license

Los resultados de búsqueda web devueltos (Steam, Wikipedia, itch.io, Epic Games Store) corresponden al videojuego Spellbreak y no guardan relación con este modelo; no se incluyen como referencias técnicas.
