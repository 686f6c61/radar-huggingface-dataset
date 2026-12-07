# smolnikov/Ameli-4B-GGUF

## Resumen

Ameli-4B es un modelo de lenguaje multimodal y orientado a agentes desarrollado por Kirill Smolnikov (CapyAgent), con prioridad explícita por el ruso y el inglés. Se distribuye aquí en formato GGUF bajo licencia Apache-2.0, con 4.326.350.848 parámetros totales y una ventana de contexto declarada de 262.144 tokens. Su propuesta diferencial no es tanto el tamaño como el enfoque: está afinado mediante LoRA SFT (1.800 pasos) más GRPO (150 pasos, fusionados) para razonamiento en ruso, selección e invocación de herramientas, recuperación tras errores y resistencia a inyección indirecta de prompts.

El repositorio empaqueta varias cuantizaciones (Q4_K_M, Q8_0, IQ4_XS) junto con proyectores de visión independientes en BF16 y Q8_0, además de soporte de Multi-Token Prediction nativo (MTP) con `nextn_predict_layers=1`, pensado para decodificación especulativa en llama.cpp. Incluye una plantilla de chat limpia y está etiquetado como compatible con endpoints, lo que facilita su despliegue en servidores tipo `llama-server`.

Es relevante ahora porque cubre un hueco poco poblado: un modelo de ~4B con contexto muy largo, capacidades de tool calling medidas en BFCL v3, visión integrada y un sesgo claro hacia el ruso, todo ello en un paquete que cabe en GPUs de consumo y portátiles. Para equipos que construyen agentes en ruso o entornos bilingües ru/en con presupuesto de hardware ajustado, es una alternativa directa a modelos generalistas de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con vision projector y Multi-Token Prediction (MTP) nativo (`nextn_predict_layers=1`, `mtp.layers.0`, 15 tensores); detalles de atención no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (declarado en la ficha GGUF) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_XS (imatrix v7); proyectores de visión en BF16 y Q8_0 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en GGUF BF16 y Q8_0; safetensors referenciados en metadatos |

## Arquitectura y entrenamiento

La información disponible confirma una arquitectura transformer con un proyector de visión separado (`mmproj-Ameli-4B-BF16.gguf`, 676 MB; versión Q8_0 de 367 MB) y un módulo de predicción multi-token nativo integrado en el GGUF, con 15 tensores y `nextn_predict_layers=1`. Este MTP se usa como borrador para decodificación especulativa mediante `--spec-type draft-mtp`, lo que en las pruebas del autor reporta aceleraciones de +52,9% en NVIDIA L4 (71,0 a 108,6 tok/s) y +19,9% en T4 (50,5 a 60,5 tok/s) al combinarlo con Flash Attention y KV en q8_0.

El entrenamiento se describe como LoRA SFT de 1.800 pasos seguido de GRPO de 150 pasos, fusionados en los pesos finales. Los objetivos declarados incluyen razonamiento en ruso (con etiquetas think), selección y ejecución de herramientas, recuperación ante errores y robustez frente a inyección indirecta de prompts. No se especifican el número de tokens de preentrenamiento, la composición del dataset ni los detalles del proceso de alineación más allá de lo anterior. La ficha menciona también una limpieza de la plantilla de chat (`chat_template.jinja`) en las exportaciones.

## Capacidades

- Generación de texto conversacional multirretorno con contexto de hasta 262.144 tokens.
- Razonamiento explícito en ruso mediante etiquetas think, con modo "Fast" sin razonamiento (`--reasoning-budget 0`) para tareas rutinarias.
- Tool calling y function calling: puntuación de 80,45% Macro AST y 81,69% Micro AST en BFCL v3 Non-Live, con categorías simple, multiple, parallel, parallel_multiple e irrelevance.
- Comportamiento agéntico multi-paso: selección de herramienta, ejecución en sandbox, recuperación de errores y abstención de invocar herramientas cuando no procede (no_tool_safety).
- Resistencia a inyección indirecta de prompts, según el autor.
- Visión: procesamiento de imágenes mediante el proyector mmproj, validado en 5/5 pruebas tanto en modo normal como con decodificación especulativa MTP.
- Capacidades matemáticas y de código: HumanEval, MBPP, GSM8K, MATH-500 y MGSM-ru evaluados.
- Multilingüe limitado a ruso e inglés; no se declaran otros idiomas.
- Compatibilidad con endpoints y con llama.cpp / llama-server.

## Casos de uso

- Agentes de atención al cliente en ruso: el modelo mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite arrastrar historiales largos y documentación de producto sin truncar; su sesgo hacia el ruso y su resistencia a inyección de prompts lo hacen adecuado para entornos expuestos a entradas no confiables.
- Automatización de operaciones con herramientas: con BFCL v3 en torno al 80-92% en categorías simple y multiple, puede encadenar llamadas a APIs internas, consultar bases de datos y ejecutar comandos en sandbox dentro de pipelines de soporte o backoffice.
- Generación de código en producción: HumanEval+ al 75,0% y MBPP+ al 56,1% permiten integrarlo en asistentes de código o en tareas de generación de tests y scripts, con validación automática en CI/CD.
- Asistencia matemática y educativa en ruso: GSM8K al 86,13% y MGSM-ru al 71,20% lo sitúan como tutor o resolutor de problemas de nivel escolar y universitario básico, con razonamiento visible en etiquetas think.
- Procesamiento de documentos con imágenes: el proyector de visión permite extraer información de capturas, formularios o diagramas combinándolo con el contexto largo para tareas de digitalización y resumen.
- Despliegue en portátiles y estaciones de trabajo modestas: la variante IQ4_XS más mmproj Q8_0 ocupa 3,08 GB en total y mantiene 92,5% en el test Agent80, lo que habilita asistentes locales sin conexión.
- Moderación y salvaguardas: las pruebas de identidad (20/20, sin fugas ni salidas en CJK) y de seguridad en modo Fast sugieren uso en filtros de contenido y verificación de respuestas.

## Benchmarks y rendimiento

Resultados declarados por el autor para `Ameli-4B-Q4_K_M.gguf` con `llama-server` en NVIDIA L4, slots=8, ctx=65536, KV f16, `--reasoning-format deepseek`, temperature=0.0 y max_tokens=4096. No verificados de forma independiente.

| Benchmark | Split / volumen | Metrica | Resultado |
|---|---|---|---|
| IFEval | 541 prompts | Prompt Strict / Inst Strict | 61,18% / 70,02% (Loose 65,06% / 73,62%) |
| HumanEval / HumanEval+ | 164 tareas | pass@1 Base / Plus | 79,3% / 75,0% |
| MBPP / MBPP+ | 378 tareas | pass@1 Base / Plus | 66,9% / 56,1% |
| GSM8K | 1.319 test | Accuracy | 86,13% (1136/1319) |
| MATH-500 | 500 tareas | Accuracy | 49,6% (248/500) |
| MGSM-ru | 250 tareas (ru) | Accuracy | 71,20% (178/250) |
| BFCL v3 Non-Live | 1.240 casos | Macro / Micro AST | 80,45% / 81,69% |

Desglose adicional declarado:

| Categoria | Resultado |
|---|---|
| MATH-500 L1 | 79,07% |
| MATH-500 L2 | 73,33% |
| MATH-500 L3 | 49,52% |
| MATH-500 L4 | 48,44% |
| MATH-500 L5 | 25,37% |
| BFCL simple | 91,50% (366/400) |
| BFCL multiple | 92,00% (184/200) |
| BFCL parallel | 71,50% (143/200) |
| BFCL parallel_multiple | 83,50% (167/200) |
| BFCL irrelevance | 63,75% (153/240) |

Pruebas internas del autor: Agent80 en Q4_K_M 75/80 (93,8%), en IQ4_XS 74/80 (92,5%); identidad 20/20; visión + MTP 5/5; modo Fast 6/6 con TTFT de 137 ms y respuesta completa en 996 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3 GB para IQ4_XS (2,72 GB de pesos) más el proyector de visión Q8_0 (367 MB); unos 3,1-4 GB para Q4_K_M (2,88 GB); aproximadamente 5 GB para Q8_0 (4,61 GB).
- GPU recomendadas: NVIDIA L4 y T4 son las plataformas donde el autor ha medido el rendimiento; A100 y H100 no están documentadas en la información disponible.
- Cabe en GPU de consumo: sí, cualquier tarjeta con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M e IQ4_XS; con 8 GB se puede usar Q8_0.
- Opciones de despliegue: llama.cpp y `llama-server` (probado por el autor), con soporte de `--spec-type draft-mtp` para decodificación especulativa, Flash Attention y KV en q8_0. Compatible con endpoints. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Rendimiento medido: 108,6 tok/s en L4 y 60,5 tok/s en T4 con MTP + Flash Attention + KV q8_0; TTFT de 137 ms en modo Fast. Con contexto de 262.144 tokens, el consumo de KV puede crecer de forma significativa y requerir ajustes.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia estructural, los modelos de ~4B con tool calling y contexto largo de la misma categoría (por ejemplo, variantes pequeñas de Qwen o Llama) presentan ventanas de contexto habitualmente inferiores y no están específicamente optimizados para ruso; sin embargo, no se dispone de datos verificables para establecer una comparación numérica rigurosa.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ameli-4B | 4,33B | 262.144 | Apache-2.0 | Agentes, ruso, visión, MTP |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El soporte multilingüe se limita a ruso e inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Se documentan truncamientos por longitud en cadenas de razonamiento largas: 69 cortes en MATH-500 y casos de contenido vacío (60) con max_tokens=4096, lo que exige presupuestos de tokens generosos en producción.
- El rendimiento en tareas de razonamiento complejo cae con la dificultad (MATH-500 nivel 5 al 25,37%), por lo que no es adecuado para matemáticas avanzadas sin verificación externa.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece compromisos de soporte.
- El contexto de 262.144 tokens puede implicar un consumo de memoria KV elevado; conviene validar la configuración real de despliegue.
- El soporte de visión depende de cargar el proyector mmproj por separado; sin él, las capacidades multimodales no están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Colección de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Benchmarks públicos (JSON): [benchmarks_public.json](./benchmarks_public.json)
