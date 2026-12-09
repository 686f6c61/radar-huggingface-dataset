# OpenMed/OpenMed-Medical-27B-Preview-03-GGUF

## Resumen

OpenMed Medical 27B Preview 03 GGUF es la versión cuantizada en formato GGUF del modelo experimental OpenMed-Medical-27B-Preview-03, un ajuste fino de dominio médico y clínico construido sobre Qwen3.8-27B. Lo desarrolla OpenMed, un proyecto que publica más de 2.300 modelos abiertos orientados a texto clínico y biomédico, junto con un SDK en Python (Apache-2.0) para desidentificación, NER clínico e interoperabilidad FHIR/HL7. El modelo está pensado para ejecutarse en hardware propio mediante llama.cpp y las aplicaciones construidas sobre él, con una API compatible con OpenAI.

Se trata de la tercera y "más fuertemente ajustada" de las tres previews publicadas por OpenMed, compartida de forma experimental para recabar retroalimentación. El modelo base tiene 27.320.697.856 parámetros (unos 27,3 mil millones) y está licenciado bajo Apache-2.0. Esta versión GGUF incluye únicamente el modelo de lenguaje: los componentes de visión del modelo base no están presentes en estos ficheros.

La relevancia inmediata es práctica: ofrece tres cuantizaciones (Q3_K_M, Q4_K_M y Q8_0) que permiten desplegar un modelo médico de 27B en máquinas de consumo o estaciones de trabajo, con arranque en un solo comando (`llama-server -hf ...`) y un contexto de ejemplo de 16.384 tokens. Al ser una preview experimental, debe tratarse como material de evaluación y no como herramienta clínica validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada en la model card; los ejemplos usan 16.384 tokens (`-c 16384`) |
| Tipos de cuantizacion | Q3_K_M (13,7 GB), Q4_K_M (17,0 GB), Q8_0 (29,0 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.8-27B, el modelo de la familia Qwen publicado por el equipo de Qwen bajo Apache-2.0. La model card no detalla la arquitectura interna más allá de identificarlo como un transformer de 27,3B parámetros; no se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones. Tampoco se documenta el volumen de tokens de entrenamiento, la composición del corpus clínico ni si se aplicaron fases de RLHF o DPO. Lo único que se afirma es que Preview 03 es "el más fuertemente ajustado" de las tres previews.

Esta versión GGUF es una cuantización del modelo base OpenMed-Medical-27B-Preview-03 y conserva solo el componente de lenguaje: los módulos de visión del modelo original no se incluyen. Las cuantizaciones K-quant (Q3_K_M, Q4_K_M) y Q8_0 son las habituales de llama.cpp; Q8_0 mantiene los pesos más próximos a FP16 a costa de 29 GB de fichero. El autor recomienda dejar espacio adicional para el contexto por encima del tamaño del fichero.

## Capacidades

- Generación de texto en inglés con orientación clínica y biomédica.
- Razonamiento médico: el ejemplo de la model card resuelve una interacción farmacológica warfarina-ciprofloxacino con explicación mecanística (inhibición metabólica, desplazamiento de la unión a proteínas) y recomendaciones de monitorización de INR/PT.
- Modo de razonamiento con etiquetas think: Preview 03 a menudo omite el bloque de razonamiento y responde directamente, según advierte el autor.
- Respuestas estructuradas con secciones, listas y énfasis (formato Markdown en la salida).
- Conversación multi-turno mediante plantilla de chat propia (`--jinja`).
- Servidor con API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integración en aplicaciones existentes.
- No incluye capacidades de visión en esta versión GGUF.
- No se documenta soporte de tool calling ni de flujos de agentes multi-paso.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Consulta farmacológica y detección de interacciones: el modelo puede responder preguntas sobre interacciones medicamentosas (como el ejemplo warfarina-ciprofloxacino) con mecanismo, cronología de aparición y monitorización recomendada, útil como apoyo a farmacéuticos y clínicos en entornos con datos que no pueden salir de la infraestructura local.
- Formación médica y simulación de casos: generar explicaciones razonadas de fisiopatología y manejo para estudiantes, ejecutándose en un portátil o estación de trabajo con la cuantización Q4_K_M (17 GB).
- Triage documental y resumen de notas clínicas: procesar historiales y notas en inglés con contexto de hasta 16K tokens para extraer hallazgos relevantes, siempre con revisión humana dado el estado experimental.
- Prototipado de asistentes clínicos internos: gracias al servidor compatible con OpenAI de llama.cpp, se puede conectar a interfaces tipo chat o pipelines existentes sin adaptar el código de cliente.
- Evaluación comparativa de ajustes médicos: al existir tres previews (01, 02 y 03) con versiones GGUF, sirve para comparar el efecto del grado de ajuste fino en la calidad de las respuestas clínicas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse totalmente en local (llama.cpp, sin llamadas a API externa), encaja en escenarios donde los datos de pacientes no pueden enviarse a servicios en la nube.
- Investigación en NLP clínico: banco de pruebas para estudiar el comportamiento del modo de razonamiento (cuándo se omite el bloque think) en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas tipo MMLU, MedQA, HumanEval ni GSM8K, y únicamente muestra una respuesta cualitativa de ejemplo generada con Q4_K_M.

## Requisitos de hardware

- VRAM/memoria estimada: Q3_K_M 13,7 GB, Q4_K_M 17,0 GB, Q8_0 29,0 GB, más el espacio adicional para el contexto (los ejemplos usan 16.384 tokens).
- GPU recomendadas: no especificadas por el autor. Por tamaño, Q4_K_M encaja en GPUs de 24 GB (RTX 4090, RTX 3090, A10G); Q8_0 requiere 32 GB o más (A100 40 GB, H100, o reparto entre varias GPUs); Q3_K_M puede caber en GPUs de 16 GB.
- GPU de consumo: sí, Q3_K_M y Q4_K_M caben en tarjetas de 16-24 GB; Q8_0 queda fuera de la mayoría de GPUs de consumo.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`) con `--jinja` para la plantilla de chat; también cualquier frontend basado en llama.cpp (Ollama, LM Studio, etc.) que acepte GGUF. No se mencionan vLLM ni TGI para este formato.
- Parámetros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-03 (GGUF) | 27,3B | No especificado (ejemplos a 16K) | Apache-2.0 | GGUF | Preview experimental, solo inglés, solo texto |
| Qwen3.8-27B (modelo base) | ~27B | No disponible en la informacion | Apache-2.0 | safetensors, GGUF | Modelo generalista del que deriva; incluye visión en el original |
| OpenMed-Medical-27B-Preview-01 / 02 | 27,3B (presumible) | No disponible | Apache-2.0 | safetensors / GGUF (02) | Previews hermanas con menor grado de ajuste según el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: es una preview compartida para recoger feedback, no un modelo validado para uso clínico. No debe usarse para decisiones diagnósticas o terapéuticas sin supervisión profesional.
- Riesgo de alucinación: como todo modelo generativo en dominio médico, puede producir afirmaciones plausibles pero incorrectas sobre dosis, interacciones o guías clínicas.
- Solo inglés: no soporta castellano ni otros idiomas según la model card.
- Solo texto: la versión GGUF omite los componentes de visión del modelo base.
- Comportamiento de razonamiento inconsistente: Preview 03 a menudo omite el bloque de razonamiento (etiquetas think) y responde directamente, lo que puede reducir la trazabilidad del razonamiento en casos complejos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de validación clínica traslada al desplegador toda la responsabilidad regulatoria (por ejemplo, marcado CE como producto sanitario en la UE).
- Sesgos: no documentados por el autor; cabe esperar los del corpus de ajuste y del modelo base Qwen.
- Contexto no especificado oficialmente: los 16.384 tokens de los ejemplos son una elección de despliegue, no un límite confirmado del modelo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03-GGUF
- Modelo base (safetensors): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Preview 01: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-01
- Preview 02: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Preview 02 GGUF: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02-GGUF
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Cuenta de OpenMed en X: https://x.com/OpenMed_AI
