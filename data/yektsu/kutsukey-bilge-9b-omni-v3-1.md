# Yektsu/Kutsukey-Bilge-9B-Omni-v3.1

## Resumen

Kutsukey-Bilge-9B-Omni-v3.1 es un ajuste fino (fine-tune) en precisión completa BF16 del modelo base turco BILGEM-AI/Bilge-9B-base, desarrollado por el usuario Yektsu como trabajo comunitario independiente sin vínculo oficial con TÜBİTAK BİLGEM. Su objetivo es unificar en un único modelo tres modos de operación seleccionables mediante system prompt: respuesta directa (Direct), razonamiento paso a paso con etiquetas think (Reasoning) y llamada a herramientas con bloques JSON etiquetados como tool_call (Tool Calling).

El modelo cuenta con 9.031.693.312 parámetros (aproximadamente 9B) y está orientado a los idiomas turco e inglés (tr, en). Se distribuye bajo la licencia bilge-community-license-1.0, con pesos en safetensors (BF16) en el repositorio principal y versiones cuantizadas GGUF (Q4_K_M, Q5_K_M, Q8_0) en un repositorio separado. El repositorio principal ocupa 18,1 GB.

Su relevancia radica en ser una de las pocas alternativas afinadas específicamente para turco con soporte estructurado de tool calling y modo de razonamiento, aunque su techo de preentrenamiento (250B tokens según la model card) lo sitúa por debajo de modelos generalistas de mayor escala en tareas de código y matemáticas avanzadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags del Hub; detalles de capas y cabezas no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M, Q5_K_M y Q8_0 (repo GGUF) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-license-1.0 (Bilge Community License Agreement 1.0) |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un modelo de ~9B parámetros con arquitectura tipo transformer etiquetado como qwen3 en el Hub. Sobre esa base se aplicó un pipeline de ajuste en dos fases documentado en la model card:

1. Fase 1 (v3): LoRA puro en BF16 con r=32 y alpha=32 sobre un conjunto de datos v3 de 20,5K ejemplos. En esta fase se enseñaron quirúrgicamente las etiquetas de tool_call en dos ranuras de tokens especiales no utilizadas del tokenizer (id=6 e id=7).
2. Fase 2 (patch_v3_1): segundo LoRA (r=16, alpha=32, lr=1.5e-5) sobre un conjunto de 1,9K ejemplos sin truncar (<=896 tokens), destinado a eliminar fugas de HTML/emojis y bucles de razonamiento excesivamente largos.

La model card no documenta el uso de RLHF, DPO ni datos de entrenamiento adicionales más allá de los conjuntos citados. Un detalle operativo relevante es que el modelo espera add_bos_token=True (bos_token_id=0, eos_token_id=1); la advertencia de "double BOS" en llama.cpp se describe como comportamiento esperado que no debe desactivarse. Los parámetros de inferencia recomendados son temperature=0.6, top_p=0.95 y repetition_penalty=1.03.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Modo de razonamiento paso a paso mediante etiquetas think, activable por system prompt.
- Modo de respuesta directa (Direct) sin cadena de razonamiento, también por system prompt.
- Tool calling estructurado: el modelo emite llamadas a herramientas en bloques etiquetados como tool_call con JSON `{"name": "...", "arguments": {...}}`.
- Razonamiento multi-paso orientado a agentes gracias al modo Reasoning combinado con tool calling.
- Capacidad multilingüe limitada a turco e inglés.
- No se documentan capacidades de visión, audio ni modalidades adicionales pese al sufijo "Omni" del nombre.

## Casos de uso

- Asistentes en turco para atención al cliente: el modelo gestiona conversaciones multi-turno en turco con respuestas directas o razonadas según el system prompt, adecuado para sectores donde el turco es el idioma principal y se requiere control del estilo de respuesta.
- Agentes con llamada a herramientas: integración en pipelines donde el modelo debe decidir qué función invocar y emitir argumentos JSON en bloques tool_call, por ejemplo para consultar APIs internas o bases de datos.
- Automatización de flujos con razonamiento explícito: activando el modo Reasoning, el modelo expone su cadena de pensamiento en etiquetas think, útil para depurar decisiones en agentes multi-paso o para tareas de clasificación con justificación.
- Generación de contenido en turco: redacción de textos, resúmenes y respuestas en turco con control de concisión mediante el modo Direct.
- Despliegue local en hardware de consumo: las versiones GGUF Q4_K_M (5,2 GB) y Q5_K_M (6,1 GB) permiten ejecutar el modelo en GPUs de consumo con llama.cpp u Ollama, con PPL de calibración de 3,9397 (60 chunks).
- Prototipado de asistentes bilingües tr/en: el soporte de ambos idiomas permite construir asistentes que alternan entre turco e inglés en el mismo flujo conversacional.
- Evaluación de técnicas de ajuste LoRA en dos fases: el repositorio documenta el pipeline (LoRA r=32 + patch LoRA r=16) como referencia reproducible para investigadores que trabajan con modelos base turcos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica numérica documentada es la perplejidad de calibración de las cuantizaciones GGUF: PPL 3,9397 sobre 60 chunks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos, por lo que se recomienda al menos 24 GB de VRAM para cargar el modelo completo con margen para el contexto.
- VRAM estimada con GGUF: Q4_K_M (5,2 GB) requiere ~6-8 GB de VRAM; Q5_K_M (6,1 GB) requiere ~7-9 GB; Q8_0 (9,0 GB) requiere ~10-12 GB.
- GPU recomendadas: A100, H100 o L40S para BF16 en producción; RTX 4090 (24 GB) para BF16 en un solo dispositivo; RTX 3090/4080 o superiores para cuantizaciones Q5/Q8.
- Cabe en GPU de consumo: sí, en configuraciones cuantizadas Q4_K_M y Q5_K_M en GPUs de 8-12 GB; Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama con los GGUF del repositorio Yektsu/Kutsukey-Bilge-9B-Omni-v3.1-GGUF. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.
- Nota operativa: en llama.cpp debe mantenerse add_bos_token=True; la advertencia de double BOS es esperada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kutsukey-Bilge-9B-Omni-v3.1 | ~9B | No disponible | tr, en | bilge-community-license-1.0 | Fine-tune comunitario con modos Direct/Reasoning/Tool Calling |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | tr, en | No disponible en esta ficha | Modelo base oficial de TÜBİTAK BİLGEM; techo de preentrenamiento de 250B tokens |
| Alternativas generalistas de ~9B (p. ej. familia Qwen3) | ~9B | No disponible | Multilingüe amplio | Variable | Mayor cobertura idiomática y de código, pero sin ajuste específico para turco |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Techo de preentrenamiento: la model card advierte que el modelo base tiene un límite de 250B tokens de preentrenamiento, por lo que no compite con modelos más grandes o entrenados con billones de tokens en ingeniería de software compleja, programación o matemáticas avanzadas.
- Alucinación: los autores advierten de que las salidas pueden contener información errónea o incompleta por su naturaleza estadística y requieren verificación en dominios críticos.
- Sin alineación de seguridad: este fine-tune comunitario no incluye alineación adicional de seguridad/refusal; la integración de filtros y controles en aplicaciones finales es responsabilidad de quien despliega el modelo.
- Licencia restrictiva: la bilge-community-license-1.0 prohíbe usos ilegales, dañinos, de odio, violencia, terrorismo, malware y violaciones de propiedad intelectual o datos personales; deben revisarse LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- Privacidad: no deben enviarse datos confidenciales ni personales sin autorización al modelo.
- Supervisión humana obligatoria en flujos críticos (legal, salud, finanzas, seguridad).
- Cobertura idiomática limitada a turco e inglés.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- El nombre "Omni" no implica capacidades multimodales; no se documentan visión ni audio.
- El modelo es un trabajo comunitario independiente sin respaldo, certificación ni vínculo oficial con TÜBİTAK o TÜBİTAK BİLGEM.

## Enlaces

- Repositorio BF16 en Hugging Face: https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1
- Repositorio GGUF/IMATRIX: https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
