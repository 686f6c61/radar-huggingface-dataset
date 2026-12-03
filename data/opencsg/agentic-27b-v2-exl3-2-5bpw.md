# opencsg/Agentic-27B-V2-EXL3-2.5bpw

## Resumen

Agentic-27B-V2-EXL3-2.5bpw es una cuantización EXL3 de 2,5 bits por peso del modelo opencsg/Agentic-27B-V2, un modelo orientado a agentes, uso de herramientas y function calling desarrollado por OpenCSG. El modelo base se distribuye bajo el pipeline image-text-to-text y está etiquetado con la arquitectura qwen3_5, lo que lo sitúa como un derivado multimodal de la familia Qwen. Esta variante concreta reduce el peso a 12,0 GB para que pueda ejecutarse en una única GPU NVIDIA Ampere o superior con 16 GB de VRAM, mediante el motor ExLlamaV3 o TabbyAPI.

El interés de esta ficha radica en que el autor plantea una tesis específica sobre la cuantización de modelos agénticos: en tareas de agente el modelo consume salidas de herramientas (ficheros locales, correos, consultas a bases de datos, respuestas de API) que a menudo son datos privados y deben procesarse en local. Además, un mismo episodio encadena decenas de llamadas a herramientas, de modo que los errores de cuantización se acumulan y degradan la tasa de éxito final aunque la perplejidad apenas se resienta. Por eso la familia incluye 21 builds en 14 repositorios y publica métricas de fidelidad orientadas a decisiones (top-1 frente a BF16) en lugar de solo PPL.

Esta variante EXL3-2.5bpw declara una tasa de coincidencia top-1 del 93,8 % respecto a BF16, con 12,0 GB de pesos y un consumo estimado de 14 GB a 32K de contexto y 20 GB a 128K. Es la opción intermedia de la familia EXL3, por debajo de la de 3,0 bpw (95,9 %) y por encima de las variantes GGUF de 2 bits. El dato de parámetros totales en safetensors (5.973.939.584, aproximadamente 6,0 mil millones) no concuerda con la denominación comercial "27B" del modelo base, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según la etiqueta del repositorio); transformador multimodal image-text-to-text |
| Parametros totales | 5.973.939.584 según safetensors (denominación comercial del base: 27B); no disponible la discrepancia explicada |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por defecto; hasta 131.072 en la familia; el modelo base admite hasta 262.144 en vLLM con VRAM suficiente |
| Tipos de cuantizacion | EXL3 2,5 bits por peso (esta variante); la familia incluye EXL3 3,0 bpw, GGUF Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M, además de FP8, INT8, NVFP4, W4A16 y W4AFP8 |
| Idiomas soportados | zh, en (chino e inglés); la etiqueta del repositorio menciona también ar en los tags |
| Licencia | opencsg-model-and-dataset-license (license: other); requiere licencia comercial para uso empresarial |
| Formato de pesos | safetensors con cuantización EXL3 (12,0 GB); el repo ocupa 12,0 GB |
| Motor de inferencia | ExLlamaV3 / TabbyAPI |
| Hardware objetivo | NVIDIA Ampere o superior, una sola GPU con 16 GB de VRAM |
| VRAM estimada | 14 GB a 32K de contexto; 20 GB a 128K |
| Fidelidad top-1 vs BF16 | 93,8 % |
| Descargas / likes | 77 descargas, 0 likes |
| Fecha de creación / actualización | 2026-11-29 / 2026-12-02 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta qwen3_5 y del pipeline image-text-to-text, que implica un transformador con torre visual y capacidad de procesar entradas de imagen y texto. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Lo que sí documenta el autor es el proceso de cuantización: la familia completa se calibró y validó atendiendo a la coincidencia de decisiones con el modelo en BF16 en lugar de únicamente a la perplejidad, bajo el argumento de que en tareas agénticas los errores por paso se acumulan a lo largo de decenas de llamadas a herramientas.

Como innovaciones técnicas destacables del ecosistema de despliegue, la model card menciona soporte de decodificación especulativa mediante MTP (multi-token prediction) con `num_speculative_tokens: 3` en vLLM, parsers específicos de razonamiento (`qwen3`) y de tool calling (`qwen3_xml`), y un script `select_quant.py` que detecta el hardware (NVIDIA, Ascend, Apple Silicon o CPU) y recomienda el build que cabe en la VRAM o memoria unificada disponible. La familia cubre GPUs Ampere, Hopper y Blackwell, RTX 30/40/50, Ascend 910B/910C, Apple M1-M5 y el ecosistema llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Uso de herramientas y function calling, con parser dedicado `qwen3_xml` en vLLM.
- Comportamiento agéntico multi-paso: el autor reporta episodios de aproximadamente 40 llamadas a herramientas y 400.000 tokens leídos por tarea en AutomationBench.
- Razonamiento con modo de pensamiento (etiquetas think), compatible con el parser de razonamiento `qwen3` de vLLM.
- Generación de código y modificación de repositorios: se evalúa en SWE-bench Pro, con unas 35.000 tokens generados por tarea de media.
- Automatización de flujos de trabajo evaluada en AutomationBench.
- Despliegue como servicio compatible con la API de OpenAI (puerto 8000 por defecto en el script de despliegue).

## Casos de uso

- Agentes de automatización de oficina en local: el modelo puede encadenar decenas de llamadas a herramientas sobre correo, calendario y ficheros, y al ejecutarse en una GPU de 16 GB los datos de las herramientas no salen de la máquina, lo que encaja con el requisito de privacidad que el autor destaca.
- Asistencia de programación sobre repositorios privados: con 32K de contexto y soporte de tool calling puede leer ficheros, ejecutar comandos y proponer parches en un pipeline de CI/CD, manteniendo el código dentro de la red corporativa.
- Automatización de flujos RPA con APIs internas: el function calling y el parser qwen3_xml permiten mapear respuestas JSON de sistemas internos a llamadas estructuradas, con la ventaja de que el modelo cabe en estaciones de trabajo con RTX 4090 o similares.
- Despliegue en portátiles Apple Silicon: los builds GGUF de la familia y el script de selección permiten ejecutar el modelo en Macs M1-M5 con memoria unificada, útil para desarrollo y pruebas de agentes sin acceso a servidores.
- Servicio interno de atención a usuarios técnicos: con 32K de contexto y despliegue vía TabbyAPI o llama.cpp se puede ofrecer un endpoint compatible con OpenAI para consultas multi-turno sobre documentación interna.
- Evaluación de agentes en investigación: la familia publica métricas de fidelidad top-1 frente a BF16 (93,8 % en esta variante), lo que permite estudiar el impacto de la cuantización en la tasa de éxito de tareas agénticas sin disponer de GPUs de 80 GB.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas y encadenar esa información con llamadas a herramientas.

## Benchmarks y rendimiento

La información disponible no incluye cifras absolutas de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.). El autor publica métricas de fidelidad de la cuantización y referencias cualitativas a dos benchmarks agénticos, sin valores numéricos de puntuación.

| Metrica | Valor |
|---|---|
| Top-1 vs BF16 (esta variante EXL3-2.5bpw) | 93,8 % |
| Top-1 vs BF16 (EXL3-3.0bpw) | 95,9 % |
| Top-1 vs BF16 (FP8, familia) | 97,5 % |
| Top-1 vs BF16 (Q8_0, familia) | 99,3 % |
| Top-1 vs BF16 (GGUF Q5_K_M) | 98,4 % |
| Top-1 vs BF16 (GGUF Q4_K_M) | 97,3 % |
| Top-1 vs BF16 (GGUF IQ4_XS) | 97,0 % |
| Top-1 vs BF16 (GGUF Q3_K_M) | 94,5 % |
| Top-1 vs BF16 (GGUF IQ3_XXS) | 93,0 % |
| Top-1 vs BF16 (GGUF IQ2_M) | 90,3 % |
| AutomationBench y SWE-bench Pro (W4A16) | descrito como aproximadamente igual a BF16, sin cifras publicadas |
| MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: 14 GB a 32K de contexto y 20 GB a 128K para esta variante EXL3-2.5bpw.
- GPU recomendadas: una sola GPU NVIDIA Ampere o superior con al menos 16 GB; el autor cita RTX 4090 (24 GB) como ejemplo de hardware de consumo y A100, A800, H20, L40S o Ascend 910B en servidores.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en RTX 4080/3090 con 16-24 GB; el límite declarado es 16 GB de VRAM.
- Motor de inferencia: ExLlamaV3 o TabbyAPI para este formato EXL3. La familia ofrece alternativas en vLLM (FP8, INT8, NVFP4, W4A16, W4AFP8), llama.cpp, Ollama y LM Studio (GGUF), y vLLM-Ascend para hardware Ascend.
- Despliegue rápido: `hf download opencsg/Agentic-27B-V2-EXL3-2.5bpw`, configurar `model_name` en `config.yml` de TabbyAPI y ejecutar `python main.py`. El script `select_quant.py` permite detectar hardware y desplegar un servicio compatible con OpenAI en el puerto 8000.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota sobre hardware: el autor indica que los builds de 8 bits requieren una tarjeta de 48 GB para 32K de contexto, y que el build más pequeño de la familia (IQ2_M) ocupa 10,8 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks absolutos ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación se limita a las variantes de la propia familia y a rasgos estructurales.

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Agentic-27B-V2-EXL3-2.5bpw (esta ficha) | 5.973.939.584 según safetensors (comercial 27B) | 32K por defecto, hasta 128K | EXL3 2,5 bpw / ExLlamaV3, TabbyAPI | opencsg-model-and-dataset-license | 12,0 GB de pesos, 14 GB de VRAM a 32K, top-1 93,8 % |
| Agentic-27B-V2-EXL3-3.0bpw | mismo base | 32K por defecto | EXL3 3,0 bpw / ExLlamaV3, TabbyAPI | misma | 13,5 GB de pesos, 15,6 GB de VRAM a 32K, top-1 95,9 % |
| Agentic-27B-V2-GGUF Q4_K_M | mismo base | 32K configurable | GGUF / llama.cpp, Ollama, LM Studio | misma | 17,2 GB de pesos, 19,1 GB de VRAM a 32K, top-1 97,3 % |
| Agentic-27B-V2-GGUF IQ2_M | mismo base | 32K configurable | GGUF / llama.cpp, Ollama, LM Studio | misma | 10,8 GB de pesos, 13,1 GB de VRAM a 32K, top-1 90,3 % |
| Modelos de la misma categoría (otros agentes open source) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización a 2,5 bpw reduce la fidelidad al 93,8 % de coincidencia top-1 con BF16, la más baja de las variantes EXL3 de la familia; en tareas agénticas largas esto puede traducirse en fallos acumulados en llamadas a herramientas.
- El dato de parámetros de safetensors (5.973.939.584) no coincide con la denominación "27B" del modelo base; conviene verificar las especificaciones reales antes de dimensionar el despliegue.
- La licencia opencsg-model-and-dataset-license no es una licencia open source estándar; el uso comercial requiere contactar con el autor (lorraineg@opencsg.com) y revisar el acuerdo enlazado.
- Idiomas declarados: chino e inglés; el rendimiento en castellano no está documentado y no debería asumirse.
- No se publican resultados absolutos de benchmarks (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su calidad con otros modelos de forma cuantitativa.
- Riesgo de alucinación no cuantificado en la información disponible; como en cualquier modelo generativo, debe validarse la salida antes de ejecutar acciones irreversibles.
- El formato EXL3 está atado a ExLlamaV3 y TabbyAPI; no es compatible con vLLM ni llama.cpp, lo que limita las opciones de integración frente a los builds GGUF o FP8 de la misma familia.
- El contexto por defecto es de 32K; ampliarlo a 128K eleva el consumo a 20 GB de VRAM, por encima del límite de 16 GB declarado para esta variante.
- El modelo tiene 77 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana y poca validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-EXL3-2.5bpw
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Organización OpenCSG en Hugging Face: https://huggingface.co/opencsg
- Colección Agentic-27B-V2 en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Colección en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Colección en OpenCSG: https://opencsg.com/collections/599
- Acuerdo de licencia: https://huggingface.co/opencsg/Agentic-27B-V2-EXL3-2.5bpw/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: lorraineg@opencsg.com
- Paper referenciado en los tags (arXiv:2609.04098): https://arxiv.org/abs/2609.04098
- Portal de OpenCSG: https://opencsg.com/
- Organización OpenCSG en GitHub: https://github.com/OpenCSGs
