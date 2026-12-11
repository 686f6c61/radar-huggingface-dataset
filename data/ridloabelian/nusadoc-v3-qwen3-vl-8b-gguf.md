# ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf

## Resumen

NusaDoc v3.0 Multimodal GGUF es una cuantización en formato GGUF del modelo NusaDoc v3.0, un ajuste fino (LoRA) sobre Qwen3-VL-8B-Instruct orientado a la extracción estructurada de documentos indonesios (OCR y parsing a JSON). Lo publica el usuario ridloabelian y combina el modelo base multimodal de Alibaba Qwen con el adaptador nusadoc-v3-qwen3-vl-8b-lora, exportado mediante llama.cpp (release b13097).

El paquete incluye dos artefactos: el modelo de lenguaje cuantizado en Q4_K_M (4,68 GB) y el proyector de visión en F16 (mmproj, 1,1 GB), lo que permite inferencia multimodal completa en local a través de Ollama o llama-mtmd-cli. El modelo base cuenta con 8.190.735.360 parámetros, por lo que esta cuantización está pensada para ejecutarse en GPU de consumo con VRAM moderada.

Su relevancia radica en el enfoque de dominio: el autor reporta una mejora sustancial en la extracción exacta de registros sobre un conjunto de evaluación no visto (n = 432) de 12 géneros documentales, pasando de un 3,01 % en el modelo base a un 95,14 % tras el ajuste. Es, por tanto, una herramienta especializada para digitalización de formularios y documentos administrativos en indonesio, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL: modelo de lenguaje + proyector de visión), sin detalles adicionales disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje); F16 (proyector de visión mmproj) |
| Idiomas soportados | no disponible en la model card; orientado a indonesio por el dominio del ajuste |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje + mmproj) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que combina un modelo de lenguaje con un codificador visual y un proyector que alinea las representaciones de imagen con el espacio del texto. Sobre esa base se aplicó un ajuste fino mediante LoRA (adaptador nusadoc-v3-qwen3-vl-8b-lora), cuyo objetivo es la extracción de campos de documentos a JSON. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es el pipeline de cuantización y empaquetado: el modelo de lenguaje se exporta en Q4_K_M y el proyector visual se mantiene en F16 para preservar la calidad de la percepción de imagen, generado con llama.cpp b13097. El autor incluye checksums SHA-256 de cada fichero y un informe de prueba en vivo (gguf_smoke_test.json) con llama-mtmd-cli, lo que facilita la verificación de integridad y la reproducibilidad del despliegue.

## Capacidades

- Extracción de información de documentos a JSON estructurado (OCR y parsing de campos).
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Generación de texto conversacional sobre el modelo base Qwen3-VL.
- Procesamiento de formularios y documentos administrativos en indonesio (dominio del ajuste).
- Ejecución local mediante Ollama y llama.cpp (llama-mtmd-cli).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no detalladas; el ajuste está orientado al indonesio.

## Casos de uso

- Digitalización de formularios manuscritos: el modelo recibe la imagen del formulario y devuelve un único objeto JSON con los campos extraídos, aprovechando el ajuste específico sobre documentos indonesios.
- Automatización de archivo administrativo: procesamiento por lotes de documentos escaneados para poblar bases de datos, con validación de campos mediante el esquema JSON de salida.
- Extracción de datos de facturas y recibos: conversión de documentos contables a registros estructurados para sistemas de gestión, apoyándose en la precisión de campo reportada (99,52 % en el conjunto no visto).
- Integración en pipelines de back office: uso de llama-mtmd-cli o la API de Ollama para incrustar la extracción en flujos ETL existentes sin depender de servicios en la nube.
- Procesamiento en local con requisitos de privacidad: al ejecutarse en GGUF con Ollama, los documentos no salen del equipo, adecuado para datos sensibles.
- Prototipado y evaluación de OCR estructurado: el paquete incluye checksums y un smoke test, lo que permite validar el despliegue antes de escalar.
- Asistencia a la revisión documental: generación de borradores JSON que un operador humano revisa, reduciendo el tiempo de transcripción manual.

## Benchmarks y rendimiento

El autor publica una evaluación sobre un conjunto no visto (n = 432) de 12 géneros documentales, comparando el modelo base con el ajuste:

| Metrica | Modelo base | NusaDoc v3.0 |
|---|---|---|
| Exact record (12 géneros) | 3,01 % | 95,14 % |
| Field accuracy | 70,91 % | 99,52 % |

Prueba en vivo con llama-mtmd-cli (caso test_clean__formulario_tulisan_tangan__0108):

| Metrica | Valor |
|---|---|
| json_valid | 1,0 |
| field_acc | 100,00 % |
| exact_record_ok | 100,00 % |
| Tiempo | 139,12 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,8 GB para los pesos (4,68 GB del modelo Q4_K_M + 1,1 GB del mmproj F16), más overhead de contexto y KV cache; en la práctica, unos 7-8 GB para uso cómodo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en数据中心, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (con contexto moderado); 12 GB o más para margen holgado.
- Opciones de despliegue: Ollama (mediante el Modelfile incluido), llama.cpp (llama-mtmd-cli), y cualquier runtime compatible con GGUF y mmproj.
- Latencia y throughput: el smoke test reporta 139,12 s para una extracción con -n 512 y temperatura 0,0; no se dispone de cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaDoc v3.0 GGUF (este) | 8,19 B | no disponible | OCR/extracción JSON en indonesio | apache-2.0 | GGUF en HF |
| Qwen3-VL-8B-Instruct (base) | 8,19 B | no disponible | multimodal generalista | no disponible en esta ficha | HF |
| Alternativas OCR multimodales de 7-8 B | no disponible | no disponible | OCR general | variable | variable |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización de dominio: el ajuste está orientado a documentos indonesios; su rendimiento fuera de ese idioma o de esos formatos no está documentado.
- Riesgo de alucinación en campos: aunque la precisión de campo reportada es alta, la extracción puede inventar valores en documentos degradados o fuera de distribución; conviene validar contra un esquema.
- Contexto y límites del modelo base: la model card no especifica la longitud de contexto soportada en esta cuantización.
- Cuantización Q4_K_M: puede degradar ligeramente la precisión frente a los pesos originales; el proyector F16 mitiga parte de la pérdida visual.
- Licencia apache-2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3-VL y del adaptador LoRA.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de adopción comunitaria ni validación externa.
- Sin datos de sesgos: no se ha publicado análisis de sesgos en la información disponible.
- Dependencia de la versión de llama.cpp: el export se realizó con b13097; versiones muy distintas pueden requerir reexportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
