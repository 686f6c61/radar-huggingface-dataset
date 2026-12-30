# seanlab007/Step-5-Preview

## Resumen

Step 5 Preview es el modelo insignia de StepFun orientado a trabajo agéntico: un Mixture-of-Experts (MoE) disperso de 600B parámetros totales con 27B parámetros activos y una ventana de contexto de hasta 1M tokens. Acepta texto e imágenes como entrada (la model card también menciona vídeo en la introducción) y genera texto, con soporte declarado para razonamiento, uso de herramientas y ejecución de tareas de largo horizonte.

El modelo está diseñado para ingeniería de software a nivel de repositorio, desarrollo frontend y visual, trabajo profesional con documentos largos y tareas financieras que combinan razonamiento cuantitativo con análisis de datos y documentos de soporte. Su relevancia radica en combinar contexto de 1M tokens con un MoE de 27B activos, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.

Esta ficha se basa en el repositorio de Hugging Face `seanlab007/Step-5-Preview` (espejo del modelo de StepFun, con 650,3 GB de pesos en formato safetensors y precisión FP8) y en la model card del autor, que enlaza al repositorio oficial `stepfun-ai/Step-5-Preview`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso |
| Parametros totales | 600B |
| Parametros activos | 27B |
| Longitud de contexto | Hasta 1M tokens (salida máxima también hasta 1M tokens) |
| Tipos de cuantizacion | FP8 (checkpoint del repo) y BF16 (checkpoint alternativo) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | other (con enlace a `LICENSE.txt` en el repo oficial `stepfun-ai/Step-5-Preview`) |
| Formato de pesos | safetensors |

Notas adicionales del repositorio: ID `seanlab007/Step-5-Preview`, tags `step5_vl`, `fp8`, `region:us`, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-30. Tamano del repo: 650,3 GB. El pipeline no está disponible.

## Arquitectura y entrenamiento

Step 5 Preview es un transformer de tipo Mixture-of-Experts disperso con 600B parámetros totales y 27B activos. La activación dispersa implica que solo una fracción de los expertos se ejecuta por token, lo que permite un modelo con capacidad nominal de 600B manteniendo un coste de inferencia próximo a un modelo de ~27B activos. Soporta una ventana de contexto de hasta 1M tokens y hasta 1M tokens de salida, lo que habilita razonamiento sostenido sobre repositorios, documentos y flujos de trabajo largos.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. Sí se menciona la existencia de funcionalidades de decodificación especulativa en el framework de servicio (vLLM/SGLang) y de un ajuste de razonamiento configurable en el que las evaluaciones publicadas usan el nivel «High». El modelo es multimodal en entrada (texto e imagen; la introducción menciona también vídeo) con salida exclusivamente textual. Tampoco se detallan innovaciones de atención lineal ni mecanismos híbridos SSM.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con un ajuste de razonamiento «High» usado en las evaluaciones publicadas.
- Ingeniería de software a nivel de repositorio: navegación de bases de código grandes, coordinación de cambios entre ficheros, ejecución y verificación de código, e iteración sobre resultados.
- Desarrollo frontend y visual, así como programación para dispositivos.
- Ejecución agéntica con múltiples llamadas a herramientas, verificación y revisión, manteniendo información de contexto largo a lo largo del flujo.
- Comprensión multimodal de documentos largos, gráficos, capturas de pantalla, imágenes y vídeo (entrada), para generar informes y análisis estructurados.
- Razonamiento cuantitativo aplicado a tareas financieras y análisis de datos con documentos de soporte.
- Soporte de tool calling y function calling a través de la API compatible con OpenAI servida con vLLM o SGLang.
- Capacidades multilingües: no disponible (no se detalla la lista de idiomas).
- Modo de razonamiento configurable («High» en las evaluaciones oficiales).

## Casos de uso

- Ingeniería de software sobre repositorios grandes: el modelo puede recibir un árbol de código extenso y una tarea de cambio, planificar modificaciones entre varios ficheros, ejecutar pruebas y corregir iterativamente. Los 1M tokens de contexto permiten cargar buena parte del repositorio sin resúmenes agresivos.
- Agentes de CI/CD y reparación automática de errores: integrado como componente de un agente que invoca herramientas (lectura de logs, ejecución de tests, parches), el modelo encadena llamadas repetidas y verifica resultados, algo que exige contexto largo y tool calling estable.
- Desarrollo frontend asistido: a partir de capturas de pantalla o diseños, el modelo combina entrada de imagen y generación de código para producir e iterar componentes visuales.
- Análisis financiero documental: extracción y razonamiento sobre informes, estados financieros y gráficos en PDF o imagen, produciendo análisis estructurados con justificación cuantitativa; es el dominio declarado como fortaleza principal.
- Revisión y análisis de documentos legales o técnicos extensos: con 1M tokens de contexto se pueden procesar contratos o especificaciones completos y responder preguntas con citas del documento, además de generar resúmenes estructurados.
- Atención al cliente y asistentes de conocimiento con contexto largo: conversaciones multi-turno que requieren recordar historial extenso y consultar documentación interna mediante tool calling.
- Procesamiento de vídeo para generación de informes: la entrada de vídeo (mencionada en la introducción, aunque la tabla de especificaciones lista solo texto e imagen) permitiría describir y analizar secuencias, con salida textual estructurada.
- Automatización de tareas de oficina profesional: investigación, análisis de capturas y hojas de cálculo visualizadas como imagen, y producción de informes con estructura definida.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks en las categorías de programación, tareas agénticas, trabajo profesional y finanzas, pero los valores numéricos no están disponibles en formato texto en la información proporcionada. Se citan además las siguientes referencias metodológicas:

- GDPval-AA v2.1: resultados obtenidos de Artificial Analysis a fecha de 20 de septiembre de 2026.
- DeepSWE v1.1: evaluado con el harness SWE-agent, con `temperature=1.0` y `top_p=0.95`.
- Ajustes recomendados de inferencia: `temperature=1.0`, `top_p=0.95`, `top_k=0`.
- Las puntuaciones publicadas corresponden al nivel de razonamiento «High».

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 650,3 GB en safetensors FP8, lo que da una cota inferior del almacenamiento necesario para los pesos en esa precisión.
- Configuraciones de despliegue documentadas por el autor:
  - vLLM, FP8: un nodo B300 con 4 GPU (TP4, TEP4 o DEP4) o un nodo H200 con 8 GPU (TP8, TEP8 o DEP8), sirviendo API compatible con OpenAI.
  - vLLM, BF16: un nodo B300 con 8 GPU (TP8/TEP8/DEP8) o dos nodos H200 con 16 GPU (TP16/TEP16/DEP16).
  - Transformers, FP8: un nodo H200 con 8 GPU (TP8/EP8) para generación offline.
  - Transformers, BF16: dos nodos H200 con 16 GPU (TP16/EP16), con una nota de validación en la model card.
  - SGLang, FP8: un nodo B300 con 4 GPU (TP4/EP4) o un nodo H200 con 8 GPU (el resto de la configuración está truncado en la información disponible).
- No cabe en GPU de consumo (RTX 4090 o similares): el tamaño de pesos y las configuraciones mínimas documentadas exigen aceleradores de centro de datos tipo H200 o B300.
- Frameworks soportados: vLLM y SGLang (API compatible con OpenAI) y Transformers (generación offline). Se requiere una build del framework que incluya soporte de Step 5 Preview, incluidas las funciones de razonamiento, tool-call y decodificación especulativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con datos verificables de parámetros, contexto, rendimiento y licencia. Se indica «no disponible». Como referencia, el propio autor comercializa el modelo mediante su plataforma de API (platform.stepfun.ai), por lo que la comparación de coste debería hacerse contra el servicio alojado, pero no hay datos numéricos disponibles.

## Limitaciones y advertencias

- Licencia «other»: es imprescindible revisar `LICENSE.txt` del repositorio oficial antes de cualquier uso comercial; no se especifican en la ficha las condiciones exactas.
- El repositorio consultado (`seanlab007/Step-5-Preview`) es un espejo de terceros con 0 descargas y 0 likes; para producción conviene usar los checkpoints oficiales `stepfun-ai/Step-5-Preview` (FP8) y `stepfun-ai/Step-5-Preview-BF16`.
- Los benchmarks publicados son imágenes dentro de la model card; sin valores numéricos verificables en texto, las afirmaciones de rendimiento «frontera» no son auditables directamente.
- No se documenta la lista de idiomas soportados ni el comportamiento en castellano.
- La introducción menciona entrada de vídeo, pero la tabla de especificaciones solo lista texto e imagen: existe una discrepancia que conviene verificar con la documentación oficial.
- Riesgo de alucinación y sesgos: no disponible (el autor no publica análisis de sesgos ni tasas de alucinación).
- El despliegue de BF16 en Transformers sobre 16 GPU H200 incluye una «nota de validación» en la model card cuyo contenido no está disponible; conviene revisarla antes de usar esa configuración.
- El tamaño de 650,3 GB en FP8 implica requisitos de memoria distribuida y de red (paralelismo TP/EP en varios nodos) que elevan la complejidad operativa frente a modelos densos más pequeños.
- Al ser un «Preview», la API y el comportamiento del modelo pueden cambiar sin garantías de estabilidad.

## Enlaces

- Repositorio en Hugging Face (espejo consultado): https://huggingface.co/seanlab007/Step-5-Preview
- Repositorio oficial FP8: https://huggingface.co/stepfun-ai/Step-5-Preview
- Repositorio oficial BF16: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16
- ModelScope FP8: https://modelscope.ai/models/stepfun-ai/Step-5-Preview
- ModelScope BF16: https://modelscope.ai/models/stepfun-ai/Step-5-Preview-BF16
- Página del modelo: https://www.stepfun.com/step-5-preview
- Documentación: https://platform.stepfun.ai/docs/en/guides/models/step-5-preview
- Plataforma de API: https://platform.stepfun.ai/
- Licencia: https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE.txt
- Harness de evaluación SWE-agent: https://github.com/SWE-agent/SWE-agent
- Artificial Analysis: https://artificialanalysis.ai/
