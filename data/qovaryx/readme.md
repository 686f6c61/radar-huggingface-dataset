# Qovaryx/README

## Resumen

Qovaryx/README no es un modelo de lenguaje en sentido estricto, sino un repositorio índice y documental de la organización Qovaryx (JE Horizon). Su contenido describe un archivo de artefactos de investigación exploratoria: checkpoints compactos de 50M a 3B parámetros orientados a procesamiento de documentos y clasificación de contexto de mercado, junto con bases inicializadas aleatoriamente y checkpoints derivados de Qwen3.5 para visión-lenguaje.

El repositorio actúa como guía de navegación entre las distintas familias publicadas (bases scratch, la serie Q-*-50M-Sovereign, VFAi-X/VPA y Q-Office-Suite) y recopila evaluaciones de conjuntos internos muy pequeños (n entre 30 y 60) con intervalos de confianza exactos de Clopper-Pearson. Es relevante ahora porque documenta explícitamente que ninguno de los pesos publicados se ejecuta en el producto comercial Qovaryx 3.1.22.0, un rebalanceador de ETF determinista y basado en reglas, y advierte de que la clasificación no constituye una señal de trading.

No se dispone de arquitectura, tamaño, contexto ni datos de entrenamiento del repositorio en sí, ya que no contiene pesos de modelo propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio documental; los checkpoints referenciados incluyen transformers y derivados de Qwen3.5) |
| Parametros totales | No disponible para el repositorio; los artefactos referenciados van de 50M a 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; se citan safetensors y loaders Python personalizados en los repositorios hijos) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de modelo propia. La model card enumera familias de artefactos: bases scratch de 50M, 350M, 1B y 3B inicializadas aleatoriamente (n = 0 evaluaciones de tarea, requieren entrenamiento); nueve checkpoints Q-*-50M-Sovereign evaluados en fixtures internos de 30 a 60 filas más una porción de 250 filas de BEIR en Q-RAG; clasificadores internos no publicados (Q-Macro, Q-Pattern, Q-Regime, Q-Volatility, Q-Veto); y checkpoints de visión-lenguaje VFAi-X 3.5 9B y VPA/Franken-B derivados de pesos de terceros (Qwen3.5).

No se documentan número de tokens de entrenamiento, composición del dataset ni métodos de alineación como RLHF o DPO. Los checkpoints Q-*-50M-Sovereign requieren un loader personalizado `bleeding_edge` no incluido en el paquete. La model card advierte de un artefacto de bootstrap de varianza cero que produjo `"ci_lower": 1.0` en fixtures pequeños, y recomienda no citar ese valor como cota inferior de confianza.

## Capacidades

- Procesamiento de documentos en tareas estrechas (extracción de hojas de cálculo, citación documental, facturación) mediante checkpoints de 50M.
- Clasificación de contexto de mercado (macro, patrón, régimen, volatilidad, veto) en clasificadores internos no publicados.
- Recuperación aumentada (Q-RAG) evaluada sobre una porción de BEIR (nfcorpus + scifact).
- Generación de fragmentos de código Python en fixtures internos (Q-Coder-50M-Sovereign).
- Tool calling y seguridad de comandos en fixtures internos (Q-ToolCall, Q-CmdSafe).
- Capacidades de visión-lenguaje en los checkpoints VFAi-X y VPA derivados de Qwen3.5.
- No se documenta soporte multilingüe, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Evaluación de pipelines de extracción documental: los checkpoints Q-SheetExtract y Q-DocCite permiten probar extracción estructurada sobre fixtures propios antes de escalar a modelos mayores.
- Recuperación de información en corpus pequeños: Q-RAG-50M-Sovereign sirve como referencia de recuperación sobre porciones BEIR, aunque rinde por debajo de bge-small-en-v1.5 y e5-small-v2 en la misma porción.
- Clasificación de contexto financiero en investigación: los clasificadores Q-Macro, Q-Pattern y Q-Regime se usan para etiquetar contexto histórico, sin valor de señal de trading.
- Enrutado de especialistas: el paper Cluster Shell describe el enrutado de filas de decisión a especialistas compactos con registro de cada etapa, aplicable a pipelines de decisión auditables.
- Investigación de bases scratch: los checkpoints de 50M a 3B inicializados aleatoriamente sirven como punto de partida para experimentos de entrenamiento desde cero.
- Auditoría de métricas: el repositorio documenta intervalos de confianza exactos de Clopper-Pearson, útil como referencia metodológica para reportar resultados con n pequeño.
- Prototipado de visión-lenguaje: VFAi-X 3.5 9B permite experimentar con checkpoints derivados de Qwen3.5 en tareas de opciones, fuera de producción.

## Benchmarks y rendimiento

| Checkpoint | Fixture y metrica | Aciertos / n | Puntuacion | IC 95% Clopper-Pearson |
|---|---|---|---|---|
| Q-RAG-50M-Sovereign | holdout_eval.json (exact_match) | 30 / 30 | 1.000 | [0.884, 1.000] |
| Q-RAG-50M-Sovereign | benchmark_beir.json (nfcorpus + scifact) | 224 / 250 | 0.896 (~167.9 ms/fila) | [0.851, 0.931] |
| Q-SheetExtract-50M-Sovereign | release.json (json_content) | 37 / 37 | 1.000 | [0.905, 1.000] |
| Q-Coder-50M-Sovereign | release.json (exact_match) | 53 / 53 | 1.000 | [0.933, 1.000] |
| Q-Triage, Q-DocCite, Q-Invoice, Q-ToolCall, Q-Meeting, Q-FinCite, Q-CmdSafe | release.json (metrica de tarea) | 60 / 60 cada uno | 1.000 | [0.940, 1.000] |

En la porción BEIR, ocho sistemas obtuvieron puntuaciones superiores y seis de ellos fueron más rápidos; Q-RAG queda por detrás de bge-small-en-v1.5 (accuracy_oracle 0.932 a 37.6 ms) y e5-small-v2 (accuracy_oracle 0.920 a 36.8 ms).

## Requisitos de hardware

- VRAM estimada: no disponible para el repositorio; los checkpoints de 50M caben en CPU y GPU consumer, mientras que VFAi-X 3.5 9B requiere GPU con al menos 18-24 GB en cuantización de 4-8 bits (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: los checkpoints de 50M son aptos para CPU y GPU de gama baja; los de 9B requieren GPU de gama alta.
- Opciones de despliegue: los checkpoints Q-*-50M-Sovereign requieren un loader personalizado `bleeding_edge` no incluido; Q-Office-Suite es un wrapper HTTP en Windows con Nuitka. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: Q-RAG reporta ~167.9 ms por fila en la porción BEIR; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en porcion BEIR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-RAG-50M-Sovereign | 50M | No disponible | accuracy_oracle 0.896, ~167.9 ms/fila | cc-by-4.0 | Pesos publicados, loader personalizado |
| bge-small-en-v1.5 | No disponible | No disponible | accuracy_oracle 0.932, 37.6 ms/fila | No disponible | Público |
| e5-small-v2 | No disponible | No disponible | accuracy_oracle 0.920, 36.8 ms/fila | No disponible | Público |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es un índice documental.
- Las bases scratch de 50M a 3B están inicializadas aleatoriamente y no realizan ninguna tarea sin entrenamiento previo.
- Las evaluaciones se hicieron sobre fixtures internos muy pequeños (n de 30 a 60); no generalizan a esquemas o documentos arbitrarios.
- La independencia entre holdout, entrenamiento y selección de modelo no está verificada.
- Los valores `"ci_lower": 1.0` registrados en `release.json` y `holdout_eval.json` son un artefacto de bootstrap de varianza cero y no deben citarse como cota inferior.
- La clasificación no constituye una señal de trading ni evidencia de valor esperado positivo tras comisiones, impuestos y spreads.
- Ninguno de los pesos publicados en Hugging Face se ejecuta en la aplicación comercial Qovaryx 3.1.22.0.
- El sistema de trading autónomo con IA local y el runtime Q-Office están pausados y archivados como investigación exploratoria, sin instalador público.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero los checkpoints VFAi-X y VPA derivan de pesos de terceros (Qwen3.5) cuyas condiciones propias aplican.
- No se documentan sesgos conocidos, riesgo de alucinación ni cobertura idiomática.

## Enlaces

- Repositorio: https://huggingface.co/Qovaryx/README
- Aplicación Qovaryx: https://jehorizon.com/qovaryx/
- Metodología: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Papers de investigación: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Colección en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Paper Cluster Shell: https://jehorizon.com/research/cluster-shell/
- Bases scratch: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base, https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base, https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base, https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Q-RAG: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- VFAi-X: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options
- VPA / Franken-B: https://huggingface.co/tjarvis91/vfaix-vpa-options-trader
- Q-Office-Suite: https://huggingface.co/Qovaryx/q-office-suite-runtime
