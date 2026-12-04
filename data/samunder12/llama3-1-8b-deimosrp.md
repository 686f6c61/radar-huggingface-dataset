# samunder12/llama3.1-8b-deimosRP

## Resumen

Llama3.1-8b-deimosRP es un ajuste fino (fine-tune) del modelo Llama 3.1 8B Instruct de Meta, desarrollado por el usuario samunder12 y publicado en Hugging Face. Está orientado específicamente a la escritura creativa de tono oscuro, el roleplay (RP) y la generación de personajes y escenas con una voz cínica e irreverente. El modelo parte de un linaje concreto: se entrenó sobre `Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2`, una variante del instruct original de Meta, mediante PEFT con LoRA de rango 32 y las optimizaciones de Unsloth.

La relevancia de este modelo es acotada: no compite en benchmarks de razonamiento o código, sino que cubre un nicho de entretenimiento y escritura creativa. Con 8.030.261.312 parámetros y una ventana de contexto heredada de Llama 3.1 (128.000 tokens), ofrece un equilibrio razonable entre calidad de generación y requisitos de hardware modestos, lo que permite ejecutarlo en GPU de consumo mediante las cuantizaciones GGUF Q4_K_M y Q5_K_M que el autor distribuye.

El modelo se publica bajo licencia Apache 2.0 según la model card, aunque conviene tener en cuenta que el modelo base de Meta arrastra sus propias condiciones de uso. Está pensado para usuarios que despliegan localmente con llama.cpp, LM Studio u Ollama y buscan un modelo de rol con personalidad marcada, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con LoRA (PEFT) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no confirmada explícitamente en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M; adapter LoRA en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, adapter LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.1, con 8.000 millones de parámetros. Sobre el checkpoint `meta-llama/Llama-3.1-8B-Instruct` (vía la variante `Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2`) se aplicó un ajuste fino supervisado con LoRA de rango 32, usando la librería Unsloth para reducir el consumo de memoria y acelerar el entrenamiento. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

La innovación declarada por el autor es de naturaleza estilística más que arquitectónica: el dataset de ajuste se describe como una colección curada de escenarios absurdos e imaginativos (desde taxidermia de mapaches conscientes hasta aplicaciones de citas para criptidos), orientada a producir personajes memorables y escenas de comedia negra o fantasía absurda. El autor recomienda un preset de muestreo concreto: temperatura 0,85-0,9, min-p 0,06-0,08 y penalización de repetición 1,05-1,1. El formato de prompt es la plantilla oficial de Llama 3.1 Instruct (cabeceras `start_header_id`/`end_header_id` con `eot_id`), y se aconseja un system prompt mínimo para dejar hablar al fine-tune.

## Capacidades

- Generación de texto creativo en inglés: relatos cortos, escenas y diálogos con tono oscuro, cínico o absurdo.
- Creación de personajes: biografías con voz propia, rasgos memorables y coherencia de personalidad.
- Roleplay multi-turno: interpretación de personajes o de máster de juego con respuestas impredecibles.
- Escritura de premisas de alto concepto ("story starters") para desbloquear el bloqueo del escritor.
- Brainstorming creativo para guiones, juegos de rol de mesa o narrativa interactiva.
- Conversación general en inglés heredada del instruct base.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; el ajuste fino está orientado a texto y rol.

## Casos de uso

- Motores de rol para juegos de mesa o videojuegos narrativos: el modelo interpreta a un máster o personaje con personalidad cínica y respuestas no repetitivas, adecuado para sesiones de roleplay por su ajuste específico y su ventana de contexto amplia.
- Generación de personajes para narrativa o videojuegos: producir fichas de personaje con voz distintiva y trasfondo absurdo u oscuro, aprovechando el dataset de entrenamiento centrado en arquetipos excéntricos.
- Desbloqueo creativo para guionistas: generar premisas de alto concepto y escenas cortas en tono de comedia negra o fantasía absurda como punto de partida para reescritura humana.
- Prototipado de experiencias conversacionales de entretenimiento: chatbots de personaje para demos o pruebas de concepto desplegados localmente con llama.cpp u Ollama, sin coste de API.
- Escritura de ficción interactiva: generar ramas narrativas y diálogos alternativos en herramientas de ficción ramificada, con el preset de muestreo recomendado por el autor para mantener variedad.
- Experimentación con fine-tuning y PEFT: servir como ejemplo práctico de adaptación LoRA de rango 32 sobre Llama 3.1 8B con Unsloth, útil para investigadores que quieran replicar el pipeline.
- Generación de contenido para campañas de rol de mesa: descripciones de escenarios, PNJ y giros argumentales con estética oscura, ejecutables en hardware de consumo gracias a las cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, aproximadamente 16 GB solo para pesos, más overhead de contexto (del orden de 20-24 GB en la práctica); en GGUF Q5_K_M, en torno a 6 GB; en Q4_K_M, en torno a 5 GB.
- GPU recomendadas: A100 40 GB u H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para Q5_K_M o FP16 con contexto corto.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF Q4_K_M y Q5_K_M en tarjetas de 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otros runners compatibles con GGUF; el adapter LoRA puede servirse con transformers/PEFT; también es compatible con text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samunder12/llama3.1-8b-deimosRP | 8,03 B | 128.000 (heredado) | Roleplay oscuro y escritura creativa absurda | apache-2.0 (con condiciones del base de Meta) | Hugging Face, GGUF |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Asistente generalista | Llama 3.1 Community License | Hugging Face, amplia adopción |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03 B | 128.000 | Rol sin censura, base de este modelo | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de deimosRP frente a estas alternativas; la comparación se limita a parámetros, contexto y enfoque.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación y de deriva narrativa: al estar ajustado para estilos absurdos, puede producir contenido incoherente o fuera de tono si se usa como asistente generalista.
- El ajuste se realizó sobre una variante "uncensored" del base, por lo que puede generar contenido sensible o inapropiado; requiere moderación en entornos de producción orientados al público.
- La licencia declarada es Apache 2.0, pero el modelo base de Meta impone condiciones adicionales (Llama 3.1 Community License) que conviene verificar antes de un uso comercial.
- La model card indica como base `Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2`, mientras que los metadatos del repositorio apuntan a `meta-llama/Llama-3.1-8B-Instruct`; esta discrepancia debe tenerse en cuenta al reproducir el entrenamiento.
- No se documentan datos de entrenamiento, número de tokens ni evaluación cuantitativa, lo que dificulta estimar su calidad frente a alternativas.
- El repositorio tiene un volumen de descargas bajo (392) y ningún "like", señal de escasa validación por parte de la comunidad.
- El preset de muestreo recomendado (temperatura 0,85-0,9, min-p 0,06-0,08) es específico del autor; otros ajustes pueden degradar la calidad del rol.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samunder12/llama3.1-8b-deimosRP
- Modelo base declarado en la model card: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Modelo base en metadatos: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (inferencia GGUF): https://github.com/ggerganov/llama.cpp
