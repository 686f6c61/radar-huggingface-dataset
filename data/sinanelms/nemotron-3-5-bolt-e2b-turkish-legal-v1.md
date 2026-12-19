# sinanelms/Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1

## Resumen

Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1 es un ajuste fino (fine-tune) de tipo instructivo y conversacional del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, especializado en dominio juridico en turco (etiquetas `legal` y `hukuk`). Lo desarrolla el usuario sinanelms y se distribuye bajo licencia OpenMDW-1.1 en Hugging Face. El objetivo es resolver consultas legales en turco con un modelo compacto, combinando entrenamiento supervisado enmascarado (SFT) sobre 19.098 filas y una etapa posterior de DPO con 3.450 pares de correcciones reales.

El modelo se presenta como una pieza orientada a sistemas de recuperacion aumentada (RAG): la model card reporta una puntuacion global del 66,34 % y un 69,67 % con su configuracion "Hybrid RAG v5", frente a un 63,02 % sin RAG. La arquitectura declarada en los metadatos es `gemma4` con pipeline `image-text-to-text`, aunque la model card lo describe como `text-generation`; esta discrepancia entre tags y documentacion debe tenerse en cuenta al integrarlo.

Su relevancia actual radica en el nicho: modelos legales en turco de tamano reducido y con cuantizacion GGUF disponible son escasos, y el autor publica un desglose detallado de evaluacion en nueve conjuntos (incluyendo HMK, TRLawBench y MMLU Hukuk), lo que facilita la evaluacion critica por parte de desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` segun metadatos del repo; la model card declara pipeline `text-generation` (no se detalla si es transformer denso o hibrido) |
| Parametros totales | No disponible (el nombre incluye "E2B", pero el recuento de parametros figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`sinanelms/Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | Turco (`tr`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (libreria `transformers`); GGUF en repo aparte |

## Arquitectura y entrenamiento

El ajuste parte del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` en precision BF16. El proceso de entrenamiento consta de dos fases documentadas: una SFT denominada "Turkish Legal Arena Full Assistant-Only Masked SFT" con 19.098 filas y rango LoRA `r=64`, seguida de una fase de DPO ("Real-Correction DPO") con 3.450 pares y `r=32`. El enmascaramiento "assistant-only" indica que la perdida se calcula unicamente sobre los turnos del asistente, lo cual es coherente con un uso conversacional y con RAG.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, la arquitectura interna (atencion, capas, atencion lineal, decodificacion especulativa) ni si hubo etapas adicionales de RLHF. La model card menciona una evaluacion denominada "Hybrid RAG v5", lo que sugiere que el modelo fue optimizado para funcionar con recuperacion de documentos legales, pero no se describe el pipeline de RAG empleado.

## Capacidades

- Generacion de texto conversacional en turco con orientacion a dominio juridico.
- Razonamiento y respuesta sobre cuestiones legales turcas (etiquetas `legal` y `hukuk`).
- Funcionamiento en modo RAG: la model card reporta mejoras significativas al aportar contexto recuperado (por ejemplo, OpenQA pasa de 71,48 % sin RAG a 84,49 % con Hybrid RAG v5).
- Capacidad de rechazo de casos fabricados en contexto RAG: la metrica "Adversarial Catch Rate RAG" reporta 100,00 %, con 9 casos fabricados en total.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco segun el campo `language: tr`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. Los tags `image-text-to-text` y `gemma4` aparecen en metadatos, pero la model card no documenta capacidades de vision.

## Casos de uso

- Asistencia juridica en turco con RAG: el modelo esta disenado para responder consultas legales apoyandose en documentos recuperados. La mejora de OpenQA (71,48 % a 84,49 %) y de Master Strat200 (72,65 % a 75,04 %) con Hybrid RAG v5 lo hace adecuado para sistemas de consulta sobre legislacion y jurisprudencia turca.
- Clasificacion y analisis de textos legales: la metrica "Ticari Legal-NLI 150" (67,33 %) indica capacidad para tareas de inferencia de lenguaje natural en ambito comercial-legal, util en revision de contratos y extraccion de obligaciones.
- Preparacion de examenes y formacion juridica: los resultados en "Enes Bilgi 100" (71,00 %) y "MMLU Hukuk 227" (64,76 %) sugieren utilidad como tutor de conceptos legales, siempre con supervision humana.
- Analisis de casos (case analysis): "Enes Vaka 100" (46,00 %) muestra capacidad moderada para resolver supuestos practicos; puede usarse como borrador inicial en despachos, no como dictamen final.
- Filtrado de alucinaciones en pipelines RAG: el "Adversarial Catch Rate RAG" del 100,00 % lo hace candidato para detectar contextos manipulados o preguntas trampa en sistemas de recuperacion documental.
- Atencion al ciudadano en portales legales: con cuantizacion GGUF y tamano reducido, puede desplegarse en infraestructura modesta para responder preguntas frecuentes sobre procedimientos (HMK, etc.), aunque los resultados en HMK 72 (11,00 % sin RAG, 29,28 % con RAG) son bajos y exigen validacion.
- Generacion de resumenes y reescritura de documentos juridicos: el ajuste conversacional y el enmascaramiento assistant-only favorecen tareas de redaccion asistida en turco.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Resultado |
|---|---:|
| Overall Score | 66,34 % |
| Hybrid RAG v5 | 69,67 % |
| No-RAG Composite | 63,02 % |
| Val BPB | 0,5620 |
| Turkish Fertility (tok/100ch) | 31,09 |
| 649 Non-OSYM Overall | 52,02 % |
| Enes Bilgi 100 | 71,00 % |
| Enes Vaka 100 | 46,00 % |
| Ticari Legal-NLI 150 | 67,33 % |
| MMLU Hukuk 227 | 64,76 % |
| HMK 72 No-RAG | 11,00 % |
| HMK 72 Hybrid RAG v5 | 29,28 % |
| TRLawBench 97 OSYM | 18,56 % |
| OpenQA No-RAG | 71,48 % |
| OpenQA Hybrid RAG v5 | 84,49 % |
| Master Strat200 No-RAG | 72,65 % |
| Master Strat200 Hybrid RAG v5 | 75,04 % |
| Adversarial Catch Rate RAG | 100,00 % |
| Fabricated Cases (total) | 9 |

No se han publicado en la informacion disponible resultados de benchmarks estandar comparables (MMLU general, HumanEval, GSM8K) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 10,2 GB, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; existe un repositorio GGUF que sugiere viabilidad en hardware de consumo, pero no se especifican niveles de cuantizacion ni requisitos.
- Opciones de despliegue: `transformers` (formato safetensors) y llama.cpp/Ollama mediante el repositorio GGUF publicado por el autor. vLLM y TGI no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con alternativas de la misma categoria (modelos legales en turco o modelos del mismo tamano), por lo que la comparativa se marca como no disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en turco; no se documenta rendimiento en otros idiomas.
- Los resultados en tareas de aplicacion practica de codigo procesal (HMK 72: 11,00 % sin RAG, 29,28 % con RAG) y en TRLawBench (18,56 %) son bajos, lo que limita su uso sin recuperacion documental y supervision humana.
- Riesgo de alucinacion: la model card reporta 9 casos fabricados en la evaluacion, aunque el "Adversarial Catch Rate RAG" es del 100,00 %. No debe usarse como fuente de verdad juridica sin verificacion.
- La discrepancia entre los tags (`gemma4`, `image-text-to-text`) y la model card (`text-generation`) genera incertidumbre sobre la arquitectura real y las capacidades multimodales; conviene validar el comportamiento antes de integrarlo.
- Licencia OpenMDW-1.1: deben revisarse sus terminos para uso comercial y redistribucion antes de desplegarlo en produccion.
- El recuento de parametros no esta verificado y el tamano del repo (10,2 GB) no debe tomarse como indicador fiable de requisitos de memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin evidencia externa de validacion por la comunidad.
- No se documentan politicas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/sinanelms/Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1
- Repositorio GGUF: https://huggingface.co/sinanelms/Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
