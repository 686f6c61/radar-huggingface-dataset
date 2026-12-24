# nicolas-dev/RELIC

## Resumen

RELIC es un conjunto de artefactos cuantizados del modelo Qwen3-1.7B, distribuido por el usuario nicolas-dev en Hugging Face. El repositorio no contiene pesos en formato convencional (safetensors o GGUF), sino un único fichero de pesos en un formato propietario denominado `relic_v2`, generado mediante cuantización INT4 con entrenamiento consciente de la cuantización (QAT) y transformada rápida de Walsh-Hadamard (FWHT). El modelo base es Qwen/Qwen3-1.7B y el manifiesto declara además Qwen/Qwen3-0.6B como modelo borrador para decodificación especulativa.

El proyecto se presenta como el resultado de un pipeline en nueve etapas (`v9_qwen3`) que incluye curaduría de datos, SFT, destilación en política (OPD), RLVR, LoRA orquestado, destilación especulativa y exportación QAT. El artefacto principal ocupa 1.109.429.568 bytes (aproximadamente 1,03 GiB), coherente con pesos de 1,7 mil millones de parámetros a 4 bits más metadatos, y se acompaña de un fichero de referencia de paridad (`golden.bin`), metadatos y un informe de evaluación reducido.

Su relevancia es limitada pero concreta: no es un modelo nuevo, sino un formato de empaquetado y una receta de cuantización experimental. Resulta interesante para quien investigue cuantización agresiva con QAT y FWHT sobre modelos pequeños de la familia Qwen3, pero no es directamente desplegable con las herramientas habituales (vLLM, llama.cpp, Ollama) al no publicarse convertidores ni soporte de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (heredada de Qwen/Qwen3-1.7B); detalles internos no disponibles |
| Parametros totales | 1,7 mil millones (según modelo base declarado; no verificado en el repositorio) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4_0_4x4`: INT4 con `group_size=32`, QAT activado (`qat_steps_fraction=0.1`) y FWHT |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `relic_v2` (formato propietario; fichero `.q4_0_4x4.fwht.relic`). No se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-1.7B, un transformer decodificador denso de la familia Qwen3. Sobre esa base, el autor aplica una cadena de etapas registrada en `manifest.v9.json`: `stage0_curate` (curaduría de datos), `stage1_sft` (ajuste supervisado), `stage2_opd` (destilación en política), `stage3_rlvr` (aprendizaje por refuerzo con recompensa verificable), `stage4_olora`, `stage4_distillspec` (destilación especulativa, con Qwen/Qwen3-0.6B declarado como borrador) y `stage5_qat_export`, todas marcadas como completadas. No se especifican volúmenes de tokens, composición del dataset ni hiperparámetros de las etapas de RL.

La innovación destacable es el esquema de cuantización: pesos INT4 con tamaño de grupo 32, entrenamiento consciente de la cuantización con una fracción de pasos del 10 % y aplicación de la transformada rápida de Walsh-Hadamard antes de cuantizar, técnica orientada a reducir valores atípicos y mejorar la fidelidad de la cuantización. Se incluye un fichero `golden.bin` de 635.928 bytes como referencia de paridad tensorial y un `eval_report.v9.json` con comprobaciones de humo y una lista de verificación local, pero no se publican métricas de calidad ni resultados de evaluación detallados.

## Capacidades

- Generación de texto en inglés y otros idiomas: heredadas del modelo base Qwen3-1.7B, aunque el repositorio no documenta idiomas ni evalúa el modelo cuantizado.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas tras la cuantización en la información disponible.
- Generación de código: capacidades del modelo base, no verificadas tras la cuantización.
- Modo de razonamiento con etiquetas think: presente en la familia Qwen3; el repositorio no confirma su preservación tras QAT.
- Decodificación especulativa: el manifiesto declara Qwen/Qwen3-0.6B como modelo borrador, lo que sugiere soporte previsto para aceleración mediante draft model.
- Tool calling y function calling: no documentado en el repositorio.
- Capacidades de agente y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en cuantización INT4 con QAT: el artefacto permite reproducir o comparar la receta `q4_0_4x4` + FWHT frente a cuantizaciones estándar (GPTQ, AWQ, GGUF Q4_0) sobre un modelo de 1,7B, usando `golden.bin` como referencia de paridad numérica.
- Validación de pipelines de exportación propietarios: útil para equipos que desarrollen o auditen el formato `relic_v2` y necesiten un caso real con manifiesto de etapas y hashes SHA-256 de cada fichero.
- Despliegue en entornos con memoria muy restringida: con aproximadamente 1,03 GiB de pesos, el modelo cabe en GPUs de gama baja o incluso en CPU, siempre que se disponga de un runtime capaz de leer `relic_v2` (no se proporciona ninguno).
- Experimentos de decodificación especulativa: el par Qwen3-1.7B cuantizado más Qwen3-0.6B como borrador permite estudiar la ganancia de latencia de la decodificación especulativa en modelos pequeños.
- Evaluación de degradación por cuantización: comparando este artefacto con el Qwen3-1.7B original en tareas de generación de código o matemáticas se puede medir la pérdida de calidad introducida por INT4 con grupo 32 y FWHT.
- Prototipado académico de RLVR y destilación en política: el manifiesto documenta las etapas `stage2_opd` y `stage3_rlvr`, por lo que sirve como ejemplo de cadena completa de entrenamiento y exportación, aunque sin los datos ni los scripts del pipeline.
- Uso como referencia de integridad de artefactos: los hashes SHA-256 publicados permiten verificar la descarga en pipelines de CI o en repositorios internos de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `eval_report.v9.json` con comprobaciones de humo y una lista de verificación local, pero no se detallan puntuaciones de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,03 GiB solo para los pesos en INT4; con caché KV y overhead de runtime, se estima un rango de 1,5 a 2,5 GiB para contextos moderados, aunque no se publican mediciones reales.
- GPU recomendadas: cualquier GPU con 4 GiB o más de VRAM; no se requiere A100 ni H100. Modelos como RTX 3060, RTX 4060, RTX 4090 o GPUs integradas con memoria compartida son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna con 4 GiB o más.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no soportan el formato `relic_v2` de forma estándar; el repositorio no incluye runtime, convertidor ni script de carga. El despliegue requeriría implementar un lector propio del formato.
- Latencia y throughput estimados: no disponibles. El uso de FWHT añade un coste de transformación por capa que no se cuantifica en el repositorio; la decodificación especulativa con Qwen3-0.6B podría reducir la latencia, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad de runtime |
|---|---|---|---|---|---|
| RELIC (Qwen3-1.7B cuantizado) | 1,7B | No disponible | `relic_v2` (propietario) | MIT | No; requiere lector propio |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la información | safetensors | Apache 2.0 (según el modelo base; no verificado aquí) | Sí (vLLM, llama.cpp, Ollama, TGI) |
| Qwen3-1.7B en GGUF Q4_0 | 1,7B | No disponible | GGUF | Apache 2.0 (hereda del base) | Sí (llama.cpp, Ollama, LM Studio) |
| Qwen3-1.7B en AWQ o GPTQ INT4 | 1,7B | No disponible | safetensors cuantizado | Apache 2.0 (hereda del base) | Sí (vLLM, TGI) |

La diferencia principal no es la calidad del modelo, sino el formato: RELIC es incompatible con el ecosistema estándar, mientras que las alternativas cuantizadas de la misma familia pueden desplegarse directamente.

## Limitaciones y advertencias

- Formato propietario sin runtime publicado: los pesos en `relic_v2` no se pueden cargar con vLLM, llama.cpp, Ollama ni TGI sin desarrollar un lector específico.
- Sin resultados de evaluación: no hay métricas de calidad que permitan comparar la degradación por cuantización frente al modelo base.
- Sin convertidor a safetensors ni GGUF: no se ofrecen scripts para exportar el modelo a formatos estándar.
- Repositorio con muy poca tracción: 0 descargas y 1 like en el momento de la consulta, lo que reduce la probabilidad de que exista soporte de la comunidad.
- Idioma y contexto no documentados: no se especifican idiomas soportados ni la ventana de contexto efectiva tras la cuantización; el QAT podría afectar al comportamiento en contextos largos.
- Riesgo de alucinación: inherente a un modelo de 1,7B, acentuado por la cuantización INT4; no se ha evaluado específicamente.
- Sesgos: no se documentan análisis de sesgos del modelo base ni del proceso de ajuste.
- Producción: no se recomienda su uso en producción; falta documentación sobre estabilidad, latencia y precisión, y la licencia MIT no cubre las restricciones que pueda imponer el modelo base Qwen3-1.7B, que el repositorio no aclara.
- Integridad del manifiesto: el repositorio publica hashes SHA-256, pero no las scripts del pipeline (`v9_qwen3`), por lo que las etapas declaradas no son reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicolas-dev/RELIC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo borrador declarado: https://huggingface.co/Qwen/Qwen3-0.6B
- Ficheros del repositorio: `qwen3-1.7b-relic-v9/qwen3-1.7b-relic-v9.q4_0_4x4.fwht.relic`, `golden.bin`, `metadata.json`, `manifest.v9.json`, `eval_report.v9.json`
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
