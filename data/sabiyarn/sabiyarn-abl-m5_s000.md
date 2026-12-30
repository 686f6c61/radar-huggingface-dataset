# sabiyarn/sabiyarn-abl-m5_s000

## Resumen

sabiyarn-abl-m5_s000 es un modelo de lenguaje GPT de 50,87 millones de parámetros desarrollado por sabiyarn (proyecto SabiYarn) dentro de una ablación controlada sobre el uso de texto humano frente a texto traducido en lenguas africanas de bajos recursos. Cubre un único modelo para tres idiomas: suajili (sw), yoruba (yo) y luganda (lg).

El modelo se entrenó durante 1.000 millones de tokens (7.629 pasos de 131.072 tokens) con una semilla fija (seed 0) para inicialización, orden de datos y evaluación. Es la configuración base de la ablación, en la que la composición de la etapa 2 contiene exclusivamente texto humano (0 tokens traducidos en los tres idiomas), lo que permite comparar de forma controlada contra variantes con proporciones crecientes de datos traducidos.

Su relevancia es metodológica y de investigación: no es un modelo destinado a producción, sino un punto de referencia reproducible para estudiar el efecto de los datos traducidos en la modelización de lenguas africanas con un tokenizador BPE de 24.576 piezas entrenado sobre texto humano de los tres idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only), según model card |
| Parámetros totales | 50.868.736 (aprox. 50,87 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los pasos de entrenamiento son de 131.072 tokens, sin especificar la ventana de contexto) |
| Tipos de cuantización | No disponible (pesos en safetensors/PyTorch; compatible con cuantización estándar, pero no documentada) |
| Idiomas soportados | Suajili (sw), yoruba (yo), luganda (lg) |
| Licencia | other (no especificada en detalle; términos de los datos incluidos: FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 –términos no confirmados– y Wikipedia) |
| Formato de pesos | safetensors (librería declarada: pytorch) |

## Arquitectura y entrenamiento

Modelo GPT de 50,87 M de parámetros entrenado sobre 1.000 M de tokens en 7.629 pasos de 131.072 tokens, con semilla 0 fija para inicialización, orden de datos y evaluación. El tokenizador es un BPE a nivel de byte con 24.576 piezas, entrenado sobre el texto humano de los tres idiomas.

La composición de la etapa 2 es íntegramente texto humano: en suajili, 85.975.992 tokens; en yoruba, 144.305.072 tokens; en luganda, 160.313.496 tokens; y 0 tokens traducidos, ya que esta ejecución de la ablación corresponde a la condición de texto solo humano. El texto humano proviene de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia, con descontaminación frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. En las ejecuciones de la ablación con proporción de datos traducidos distinta de cero, el texto traducido se genera con traductores propios ajustados a partir de corpus en inglés (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de historias), sin traducción automática de terceros ni texto generado por otros LLM. No se documenta RLHF ni DPO.

## Capacidades

- Generación y modelización de texto en suajili, yoruba y luganda, los tres idiomas principales del corpus efectivamente presente en esta ejecución.
- Evaluación de perplejidad expresada en bits por byte (BPB) sobre conjuntos de test y dev humanos y de texto traducido.
- Capacidad de investigación reproducible: semilla 0 fijada para inicialización, orden de datos y evaluación.
- Capacidades de código, matemáticas, razonamiento, visión, audio, tool calling, function calling y agentes: no documentadas y poco probables a 50,87 M de parámetros con un corpus de esta naturaleza.
- Capacidades multilingües fuera de sw/yo/lg: no disponibles.

## Casos de uso

- Investigación de ablación sobre datos traducidos: el modelo sirve como condición base (0 tokens traducidos) para comparar frente a ejecuciones con proporciones de datos traducidos y medir el impacto de esos datos mediante BPB en test humano y en test traducido.
- Evaluación de tokenizadores BPE multilingües: con 24.576 piezas entrenadas sobre texto humano de sw, yo y lg, permite analizar la eficiencia de compresión de bytes y comparar frente a tokenizadores más grandes o multilingües generalistas.
- Benchmarking de bajo coste en lenguas africanas: sus 50,87 M de parámetros permiten entrenamientos rápidos con semillas controladas y repetir la comparación con múltiples semillas sin un coste de GPU elevado.
- Línea base de perplejidad en suajili, yoruba y luganda: los valores de BPB en test humano (1,1792, 1,3607 y 2,1002 respectivamente) sirven de referencia para medir el efecto de nuevos corpus o currículums de entrenamiento.
- Estudio de la brecha entre rendimiento en texto humano y texto traducido: los BPB en test traducido (1,1918 en sw, 1,0223 en yo, 1,3140 en lg) permiten cuantificar la desviación de dominio entre datos humanos y traducidos por idioma.
- Reproducción de descontaminación de benchmarks: al estar descontaminado frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze, es adecuado para protocolos experimentales que requieran evaluaciones sin contaminación.
- Docencia o práctica en IA: el tamaño (repo de 0,1 GB) facilita ejecutar y modificar el entrenamiento en hardware modesto para talleres sobre modelización de lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados de bits por byte (menor es mejor) publicados en la model card:

| Conjunto | swh | yor | lug |
|---|---|---|---|
| Test humano retenido | 1,1792 | 1,3607 | 2,1002 |
| Dev humano retenido | 1,0494 | 1,2793 | 1,2742 |
| Test traducido retenido | 1,1918 | 1,0223 | 1,3140 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 50,87 M de parámetros, en FP32 los pesos ocupan aproximadamente 203 MB; en FP16/BF16 unos 102 MB; en INT8 unos 51 MB. No se documentan cuantizaciones oficiales, pero la memoria es muy reducida en cualquier precisión.
- GPU recomendadas: no es necesario hardware de datacenter. Cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) puede alojar el modelo con comodidad; A100 o H100 solo tendrían sentido para el entrenamiento o para ejecutar muchas réplicas en paralelo.
- Cabe en GPU consumer: sí, prácticamente en cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: al estar en PyTorch/safetensors, la vía natural es cargar los pesos con PyTorch o marcos como Transformers si se dispone de la arquitectura; llama.cpp, vLLM u Ollama requerirían conversión a GGUF o integración no documentada.
- Latencia y throughput estimados: no disponibles. A este tamaño y con pasos de 131.072 tokens en entrenamiento, la inferencia en GPU consumer será del orden de milisegundos por pocos cientos de tokens, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han encontrado comparativas publicadas específicas de esta ablación en la información disponible. Como orientación del tipo de modelo, se compara con otros modelos pequeños multilingües o enfocados en lenguas africanas:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabiyarn-abl-m5_s000 | 50,87 M | No disponible | sw, yo, lg | other | Hugging Face (sabiyarn) |
| Modelos GPT pequeños tipo GPT-2 small | 124 M | 1.024 | Inglés | MIT | Abierto, ampliamente disponible |
| Modelos de ablación del mismo proyecto SabiYarn | 50,87 M | No disponible | sw, yo, lg | other | Ejecuciones hermanas de la misma ablación |
| Otros modelos africanos de tamaño pequeño, p. ej. AfroLM | 77 M (aproximado, no confirmado en esta ficha) | No disponible | Varias lenguas africanas | No disponible | Público, distinto corpus de entrenamiento |

Los datos de modelos comparables no están verificados en la documentación disponible; se ofrecen solo como referencia de categoría.

## Limitaciones y advertencias

- Es un modelo de 50,87 M de parámetros entrenado con 1.000 M de tokens y tres idiomas; su calidad queda muy lejos de modelos instruidos o más grandes, y sus BPB en luganda (2,1002 en test humano) indican un rendimiento bajo en ese idioma.
- No se documentan capacidades de instrucción, diálogo ni tool calling: es un modelo de lenguaje base.
- Riesgo de alucinación implícito en cualquier modelo de este tamaño, con baja cobertura factual en sw, yo y lg.
- Los términos de la licencia "other" no están detallados; además, los datos de entrenamiento incluyen MADLAD-400 con términos no confirmados, lo que puede afectar a la reutilización comercial.
- El modelo está descontaminado frente a varios benchmarks, pero no se han publicado métricas de evaluación en esos benchmarks, solo BPB.
- La longitud de contexto no está especificada, por lo que no se recomienda usarlo en tareas que requieran ventanas largas.
- Al ser una ejecución de ablación con semilla 0, las conclusiones sobre el efecto de los datos traducidos requieren compararlo con las ejecuciones hermanas y con múltiples semillas; un resultado aislado no es concluyente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl-m5_s000
- Diseño de la ablación citado en la model card: `cpt_2026-11/translation_ablation/DESIGN.md` (ruta del repositorio del autor, no se ha encontrado URL pública en la información disponible)
- Corpus y benchmarks mencionados (sin URL directa proporcionada): FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400, Wikipedia, FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA, XStoryCloze.
