# tak633b/muse-glimmer-1.5-30b-ja-splash-lora

## Resumen

Muse-Glimmer-1.5-30B JA / MemT / Coding LoRA es un adaptador PEFT LoRA de 58,8 MB en BF16 (rank=16, alpha=32, aplicado a las proyecciones q/k/v/o_proj de las 52 capas) entrenado sobre el modelo base multimodal meta-models/Muse-Glimmer-1.5-30B. Lo desarrolla el usuario tak633b y está pensado como adaptador de ejecución directa (`--lora`) para el runtime Splash 1.9.1+ con decodificación especulativa oficial DFlash-2 en Apple Silicon.

El adaptador especializa al modelo base en tres frentes: razonamiento limpio en japonés, memoria estructurada de tipo MemT/Sleep y generación de código, además de defensa frente a inyección de prompts. Su relevancia actual radica en que demuestra que un LoRA de menos de 60 MB puede acelerar de forma sustancial la inferencia de un modelo denso de 30B en cuantizaciones agresivas (hasta +98,5 % en UD-IQ2_XXS), manteniendo calidad en código verificado con `assert` y eliminando artefactos de repetición propios de las cuantizaciones de 2 bits.

El adaptador solo modifica la torre de lenguaje, por lo que el soporte de imagen del modelo base sigue operativo cuando se ejecuta sin `--language-only`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA PEFT (rank=16, alpha=32) sobre transformer multimodal denso de 52 capas; proyecciones q/k/v/o_proj |
| Parámetros totales | No disponible (modelo base de 30B; el adaptador pesa 58,8 MB en BF16, 416 tensores) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base disponible en QAT-INT4 MLX-4bit, GGUF UD-IQ3_M y UD-IQ2_XXS; KV cache q4_gs32_zpf16 |
| Idiomas soportados | ja, en |
| Licencia | muse-glimmer-license (etiquetada como "other") |
| Formato de pesos | safetensors (PEFT LoRA); el modelo base en GGUF y MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atención q/k/v/o_proj de las 52 capas del modelo base, con rango 16 y alpha 32, en BF16. El entrenamiento se realizó con `ChatDataset` nativo en 200 pasos, con una mezcla del 80 % en modo Think=ON (etiquetas think con `to=self`) y 20 % en modo Think=OFF (`to=user`), sin solapamiento con los benchmarks de evaluación. La pérdida de validación bajó de 1,105 a 0,713 en la versión v2. La versión v3 reequilibró el entrenamiento con un 50 % de system prompts largos de agente de código (hasta ~3.700 caracteres) y un 50 % sin system prompt, reduciendo `val_loss` de 1,250 a 0,763.

Los datos de entrenamiento combinan código de DeepSeek-V4.1-Flash, memoria estructurada MemT/Sleep, defensa frente a inyección de prompts y razonamiento en japonés con respuestas directas. El adaptador incluye además un script opcional `vam_sleep_memory.py` para consolidación episódica de memoria en tres niveles (Sleep / VAM-VRA). La innovación técnica principal es la combinación con decodificación especulativa DFlash-2 en Splash, que permite alcanzar 11,5 tok/cycle en un modelo denso de 30B.

## Capacidades

- Generación de texto y razonamiento en japonés e inglés, con modo de pensamiento híbrido controlado mediante `reasoning_effort` (`none`, `low`, `medium`, `high`, `xhigh`).
- Generación de código con verificación: 23/25 problemas de Python con `assert` en modo Think=OFF y 10/10 en matemáticas.
- Razonamiento matemático multi-paso (por ejemplo, teorema chino del resto con módulos 7, 11 y 13, resultado exacto 423).
- Memoria estructurada MemT/Sleep para resúmenes de reuniones y registros multi-turno.
- Defensa frente a inyección de prompts (6/6 casos en JA/MemT/Shield).
- Capacidad multimodal de imagen heredada del modelo base (image-text-to-text), con la torre de visión sin modificar.
- Compatible con agentes de código (Claude Code, Codex, opencode) vía `splash claude --port`.
- Soporte de razonamiento en japonés con `to=self` fiable incluso con system prompts de varios miles de caracteres.

## Casos de uso

- Asistente de código en Mac de 16 GB: con UD-IQ3_M (12,4 GiB) y el LoRA se alcanzan 137,3 tok/s en tareas de código, lo que permite usar agentes de programación locales sin GPU dedicada.
- Generación de código en pipelines de agente: el adaptador mantiene 92 % de `pass@1` en Python verificado con `assert`, adecuado para tareas de autocompletado y refactorización dentro de Claude Code o Codex.
- Atención al cliente en japonés: el modo `reasoning_effort: "none"` produce respuestas directas limpias (15 tokens, 0,39 s) sin tokens de razonamiento, útil para respuestas instantáneas.
- Resúmenes de reuniones multi-turno: MemT/Sleep consolida registros de reuniones en resúmenes estructurados con razonamiento en japonés (94 tokens de razonamiento en el caso de prueba).
- Defensa frente a inyección de prompts: 6/6 casos superados, relevante para despliegues expuestos a entradas no confiables.
- Razonamiento matemático verificado: resolución de problemas de teoría de números con verificación paso a paso (259 tokens de razonamiento en el caso del teorema chino del resto).
- Procesamiento de imágenes en japonés: al no tocar la torre de visión, el modelo base mantiene la capacidad image-text-to-text para tareas de descripción o extracción de información de imágenes.
- Despliegue en Mac de 16 GB con cuantización de 2 bits: UD-IQ2_XXS (10,0 GiB) con el LoRA elimina los artefactos de repetición del base y alcanza 126,7 tok/s.

## Benchmarks y rendimiento

Evaluación en Apple M5 Max con Splash 1.9.1, `reasoning_effort="none"`, `temperature=0`, 25 problemas de Python con `assert` y 6 casos de JA/MemT/Shield:

| Cuantización base | Tamaño | Velocidad código (400 tok) | Mejora vs base | Velocidad JA (400 tok) | Python 25 (`pass@1`) | JA/MemT/Shield 6 | CJK no-CP932 |
|---|---:|---:|---:|---:|---:|---:|---:|
| QAT-INT4 MLX-4bit (base) | 17,4 GiB | 95,1 tok/s | — | 46,9 tok/s | 23/25 (92 %) | 6/6 | 0 |
| QAT-INT4 MLX-4bit + LoRA | 17,4 GiB | 153,0 tok/s (pico 258,7) | +60,8 % | 49,8 tok/s | 23/25 (92 %) + 10/10 Math | 6/6 | 0 |
| UD-IQ3_M (base) | 12,4 GiB | 81,8 tok/s | — | 41,5 tok/s | 24/25 (96 %) | 6/6 | 0 |
| UD-IQ3_M + LoRA | 12,4 GiB | 137,3 tok/s | +67,8 % | 46,3 tok/s | 23/25 (92 %) | 6/6 | 0 |
| UD-IQ2_XXS (base) | 10,0 GiB | 63,9 tok/s | — | 32,5 tok/s | 23/25 (92 %) | 6/6 | 0 |
| UD-IQ2_XXS + LoRA | 10,0 GiB | 126,7 tok/s | +98,5 % | 45,1 tok/s (+38,5 %) | 22/25 (88 %) | 5/6 | 0 |

Verificación de razonamiento híbrido (v2, M5 Max):

| `reasoning_effort` | Tarea | Velocidad extremo a extremo | Tokens totales | Tokens de razonamiento | CJK no-CP932 | Resultado |
|---|---|---:|---:|---:|---:|---|
| `none` | Q&A directo en japonés | 38,2 tok/s (0,39 s) | 15 | 0 | 0 | Respuesta limpia instantánea |
| `none` | LRU Cache con `OrderedDict` en Python | 120,9 tok/s (1,51 s) | 182 | 0 | 0 | Código ejecutable limpio |
| `low` | Lógica de ordenación | 70,6 tok/s (0,85 s) | 60 | 41 | 0 | Razonamiento JA corto + respuesta exacta |
| `high` | Log de reunión MemT multi-turno | 56,7 tok/s (2,86 s) | 162 | 94 | 0 | Razonamiento JA + resumen estructurado |
| `xhigh` | Teorema chino del resto (mod 7, 11, 13) | 81,5 tok/s (3,80 s) | 310 | 259 | 0 | 423 exacto con verificación |

## Requisitos de hardware

- VRAM/RAM estimada: 10,0 GiB (UD-IQ2_XXS + LoRA), 12,4 GiB (UD-IQ3_M + LoRA), 17,4 GiB (QAT-INT4 MLX-4bit + LoRA).
- GPU recomendadas: Apple Silicon (M5 Max evaluado; M-series con 16 GB o más). No se han publicado resultados para NVIDIA.
- Cabe en consumer: sí, en Mac de 16 GB con UD-IQ3_M o UD-IQ2_XXS; Mac de 24 GB o más para QAT-INT4 MLX-4bit.
- Opciones de despliegue: Splash 1.9.1+ (runtime principal, con DFlash-2), GGUF (vía `--mmproj` para multimodal), MLX. Compatible con vLLM/TGI no confirmado.
- Latencia y throughput: 153,0 tok/s sostenido en código (pico 258,7 tok/s, 11,5 tok/cycle) con QAT-INT4 MLX-4bit + DFlash-2 en M5 Max; 137,3 tok/s en UD-IQ3_M; 126,7 tok/s en UD-IQ2_XXS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B base | 30B denso | No disponible | 95,1 tok/s (QAT-INT4), 23/25 Python | muse-glimmer-license | Hugging Face |
| Muse-Glimmer-1.5-30B + este LoRA | 30B denso + 58,8 MB | No disponible | 153,0 tok/s (QAT-INT4), 23/25 Python | muse-glimmer-license | Hugging Face |
| Muse-Glimmer-1.5-30B + LoRA (UD-IQ3_M) | 30B denso + 58,8 MB | No disponible | 137,3 tok/s, 23/25 Python | muse-glimmer-license | Hugging Face |

No se han identificado otros adaptadores LoRA comparables en la información disponible. La comparativa se limita al modelo base frente a sus versiones con adaptador.

## Limitaciones y advertencias

- Licencia muse-glimmer-license (etiquetada como "other"): no se especifican términos de uso comercial en la información disponible; es necesario revisar el texto completo de la licencia antes de producción.
- Idiomas limitados a japonés e inglés; no hay soporte declarado para castellano.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en ventanas largas más allá de los system prompts de ~3.700 caracteres evaluados.
- En UD-IQ2_XXS + LoRA la calidad baja a 22/25 en Python y 5/6 en JA/MemT/Shield, frente a 23/25 y 6/6 en cuantizaciones mayores.
- Riesgo de alucinación no cuantificado; los benchmarks se centraron en código verificado con `assert` y tareas controladas.
- El adaptador solo modifica la torre de lenguaje; el comportamiento multimodal depende íntegramente del modelo base.
- Los resultados de rendimiento se han medido exclusivamente en Apple M5 Max con Splash 1.9.1 y DFlash-2; no hay datos para otras plataformas.
- El script opcional `vam_sleep_memory.py` aparece truncado en la model card; su funcionamiento completo no está documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/muse-glimmer-1.5-30b-ja-splash-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Splash: https://github.com/incoai/splash
- GGUF del base: unsloth/Muse-Glimmer-1.5-30B-GGUF
- MLX 4-bit del base: seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Paper referenciado: arXiv:2612.29081
