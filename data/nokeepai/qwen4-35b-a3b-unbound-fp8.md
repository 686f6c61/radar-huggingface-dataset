# nokeepai/Qwen4-35B-A3B-Unbound-FP8

## Resumen

Qwen4-35B-A3B-Unbound-FP8 es una cuantización dinámica en FP8 del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeep (nokeepai) el 7 de diciembre de 2026 y actualizado el 22 de diciembre de 2026. Se trata de una conversión de pesos completos (standalone) realizada directamente desde los pesos BF16 verificados del modelo base, empaquetada en 33 archivos safetensors con un total de 56,04 GiB. El modelo emplea una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4, con una nomenclatura que indica 35.000 millones de parámetros totales y 3.000 millones activos por token, y los metadatos del Hub registran 56.823.261.843 parámetros en pesos completos.

Su relevancia radica en que permite servir un MoE de gran tamaño en una sola GPU de clase datacenter (H100, H200 o B200) gracias a la reducción de huella de memoria del FP8, manteniendo el soporte de vLLM y de tool calling nativo con parsers específicos (`qwen3_coder` para llamadas a herramientas y `qwen4` para razonamiento). Además, el README declara explícitamente que el modelo es "uncensored" y sigue instrucciones potencialmente dañinas sin rechazos de seguridad, lo que condiciona por completo su uso en producción. El pipeline declarado es `image-text-to-text`, por lo que el modelo admite entradas de imagen junto con texto, aunque la model card no detalla el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de la familia Qwen4 (`qwen4_moe`), transformer con capas de expertos |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre del modelo indica 35B totales |
| Parametros activos | 3B (según la nomenclatura A3B; no se detalla en la model card) |
| Longitud de contexto | 65.536 tokens (valor `--max-model-len` usado en el quickstart de vLLM) |
| Tipos de cuantizacion | FP8 dinámico (56,04 GiB); el modelo base está en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe (etiqueta `multilingual`); no se detalla la lista completa |
| Licencia | Apache 2.0 con archivo NOTICE adicional |
| Formato de pesos | Safetensors (33 shards, `model-00001-of-00033.safetensors` a `model-00033-of-00033.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada a FP8 dinámico del checkpoint BF16 de `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0). La arquitectura es un transformer Mixture-of-Experts de la familia Qwen4: el identificador `A3B` sugiere 3.000 millones de parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 35.000 millones. El repositorio incluye ficheros propios de la familia Qwen4 (`encoding_qwen4.py`, `configuration.json`), lo que indica una tokenización y configuración específicas que requieren `--trust-remote-code` en vLLM.

La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. Tampoco documenta innovaciones técnicas internas como decodificación especulativa o atención lineal. El único dato de entrenamiento indirecto es la denominación "Unbound" y la etiqueta `uncensored`, que sugieren un ajuste orientado a eliminar rechazos de seguridad, aunque no se describen los datos ni el procedimiento de ese ajuste.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con soporte multilingüe genérico según las etiquetas del repositorio.
- Entrada de imagen y texto (`pipeline: image-text-to-text`), aunque la model card no detalla el codificador visual ni las resoluciones admitidas.
- Razonamiento por pasos con modo de razonamiento controlado por el parser `qwen4` de vLLM; la model card menciona las etiquetas think como formato de razonamiento.
- Tool calling y function calling nativos, con el parser `qwen3_coder` en vLLM y la opción `--enable-auto-tool-choice`.
- Soporte de agentes y flujos multi-paso, validado en el benchmark `Tool-Eval-Bench` con 205/218 (94,0 %) en modo difícil (`--hardmode`, 109 escenarios, 218 evaluaciones).
- Capacidad declarada de responder a instrucciones sensibles o dañinas sin rechazos graduados, lo que el propio autor señala como advertencia.
- Compatibilidad confirmada con vLLM (versión de producción no especificada), incluyendo prefix caching y tensor-parallel-size 1.

## Casos de uso

- Investigación sobre seguridad de LLM: servir el modelo en un entorno aislado con vLLM para estudiar comportamientos de respuesta a prompts sensibles y diseñar capas de moderación externas. Su naturaleza "uncensored" lo hace directamente útil para evaluar riesgos de jailbreak y red-teaming.
- Automatización de agentes con tool calling: con 94,0 % en Tool-Eval-Bench y contexto de 65.536 tokens, es adecuado para orquestar herramientas en pipelines de agentes en inglés o chino, siempre que se añada validación independiente de las acciones antes de ejecutarlas.
- Atención al cliente multilingüe en inglés y chino: conversaciones multi-turno con ventana larga de 65.536 tokens, aunque requiere moderación externa obligatoria por la ausencia de rechazos de seguridad.
- Generación de código integrada en CI/CD: el parser `qwen3_coder` y el soporte de function calling permiten invocar herramientas de compilación y tests; el modelo puede revisar fragmentos de código o proponer parches antes de pasar el pipeline.
- Análisis de documentos con imágenes: dado el pipeline `image-text-to-text`, puede procesar capturas, diagramas o informes escaneados junto con texto en tareas de extracción o resumen, aunque la resolución y calidad de visión no están documentadas.
- Inferencia de escritorio o single-GPU de alta gama en laboratorio: con 56,04 GiB en FP8, cabe en una sola H100 u H200 de 80 GB con margen para caché KV, lo que permite desplegar un MoE de 35B totales sin sharding en experimentos de investigación.
- Despliegue como API privada gestionada: el README promociona la API de nokeep (pago por token) como alternativa al auto-hospedaje, útil para prototipos rápidos sin infraestructura GPU propia.

## Benchmarks y rendimiento

Solo se publica un benchmark en la información disponible: Tool-Eval-Bench en modo difícil con 109 escenarios y 218 evaluaciones, con resultado 205/218 (94,0 %, calificación "★★★★★ Excellent") verificado en vivo en vLLM. El README remite al modelo BF16 base para los 16 benchmarks emparejados, las tablas de chat held-out en 10 idiomas y el desglose por categoría de `unboundBench v3`, pero esos datos no están incluidos en la información proporcionada.

| Benchmark | Resultado | Entorno |
|---|---|---|
| Tool-Eval-Bench (`--hardmode`, 109 escenarios, 218 eval.) | 205/218 (94,0 %) | vLLM, verificación en vivo |
| MMLU, HumanEval, GSM8K y otros | No disponible en la información proporcionada | - |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 56,04 GiB solo para pesos FP8, más caché KV y overhead de runtime; el quickstart usa `--gpu-memory-utilization 0.92`.
- GPU recomendadas: una única H100 (80 GB), H200 (141 GB) o B200; el quickstart indica `--tensor-parallel-size 1`, es decir, single-GPU.
- Cabe en GPU consumer: no de forma directa con el checkpoint FP8 completo de 56 GiB (ninguna RTX consumer actual tiene ≥64 GB de VRAM); requeriría cuantizaciones adicionales (GGUF Q4/Q5) que no están publicadas en este repositorio.
- Opciones de despliegue: vLLM es el motor validado y documentado. llama.cpp, Ollama y TGI no aparecen mencionados en la model card.
- Latencia y throughput: no disponibles. El README no publica métricas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-FP8 | ~35B totales / 3B activos (56,8B en metadatos) | 65.536 | Tool-Eval-Bench 94,0 % | Apache 2.0 + NOTICE | Hugging Face (2.095 descargas) |
| Qwen4-35B-A3B-Unbound (BF16) | Igual (base) | No disponible en la información | Remite 16 benchmarks en su card | Apache 2.0 + NOTICE | Hugging Face |
| Qwen4 estándar (no Unbound) | No disponible en la información | No disponible | No disponible | No disponible | No disponibles |

No se dispone en la información proporcionada de datos de otras familias MoE comparables (por ejemplo, alternativas de 30-40B con 3B activos) para una comparación cuantitativa. La única comparativa directa es contra su propio modelo base en BF16, del que esta versión es una cuantización FP8.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para seguir instrucciones dañinas o sensibles sin rechazos graduados; el autor advierte de que se debe añadir moderación y validación independiente antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo elevado de alucinación en tareas de tool calling si se ejecutan acciones sin validación externa; aunque el 94,0 % en Tool-Eval-Bench es alto, implica que ~6 % de las evaluaciones fallaron.
- Licencia Apache 2.0 con obligación de conservar el archivo NOTICE (§4(d)); se agradece atribución a nokeep en APIs alojadas.
- La cuantización FP8 dinámica introduce pérdida de precisión respecto al BF16 original; la card no cuantifica el delta de calidad.
- Idiomas documentados solo como inglés, chino y "multilingüe" sin lista completa; no hay garantía explícita para castellano.
- Requiere `--trust-remote-code` en vLLM por los ficheros personalizados (`encoding_qwen4.py`, `configuration.json`): riesgo de ejecución de código del repositorio.
- No se documentan sesgos, composición del dataset de entrenamiento ni metodología de alineación, lo que dificulta la auditoría.
- El pipeline `image-text-to-text` no viene acompañado de detalles del codificador visual ni de evaluaciones multimodales, por lo que las capacidades de visión deben validarse empíricamente.

## Enlaces

- Hugging Face (modelo FP8): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API gestionada de nokeep: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Sumas de verificación SHA-256: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8/blob/main/SHA256SUMS.txt
