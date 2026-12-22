# shadowtalkai/Shadow-Core-1.7B

## Resumen

Shadow-Core-1.7B es un ajuste fino (SFT con LoRA) del modelo LiquidAI/LFM3-1.7B, desarrollado por shadowtalkai. Se presenta como un asistente "on-device" para la plataforma ShadowTalk, entrenado sobre un dataset propio que cubre identidad del asistente, salidas JSON para la función `shadowvisual`, misiones agénticas y RAG con anclaje documental (grounded RAG). El modelo base, LFM3-1.7B de Liquid AI, es un transformer compacto de 1.700 millones de parámetros orientado a ejecución local.

El repositorio incluye los pesos fusionados en bf16 para transformers, el adaptador LoRA original en `adapter/` y cuantizaciones GGUF en `gguf/` compatibles con llama.cpp (requiere una build con soporte para LFM3). El uso previsto es el modo no razonador (`enable_thinking=False` en la plantilla de chat), con un system prompt canónico o sin él (entrenado 70/30), y unos parámetros de muestreo fijos: temperature 0.1, top_k 50 y repetition_penalty 1.1.

Su relevancia es limitada y específica: es un modelo de nicho para un asistente concreto, con 284 descargas y 0 likes en el momento de la consulta, y con la advertencia explícita de que los release gates no se superaron ("Release gates passed: False"). No es un modelo de propósito general ni compite con los grandes modelos abiertos actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI; el modelo base emplea capas de atención lineal híbridas, aunque la model card no detalla la configuración exacta) |
| Parametros totales | 1.7B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados) y cuantizaciones GGUF en `gguf/` (no se detallan los niveles concretos) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), con enlace a https://huggingface.co/LiquidAI/LICENSE |
| Formato de pesos | safetensors (bf16), adaptador LoRA en `adapter/`, GGUF en `gguf/` |

## Arquitectura y entrenamiento

El modelo deriva de LiquidAI/LFM3-1.7B, un transformer de 1.7B parámetros de la familia LFM3 de Liquid AI. Sobre ese modelo base se aplicó un ajuste fino supervisado (SFT) con LoRA sobre el dataset de ShadowTalk, que según la model card incluye identidad del asistente, JSON de `shadowvisual`, misiones agénticas y RAG con anclaje. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

La model card indica que la plantilla de chat debe usarse con `enable_thinking=False` (modo no razonador) y que el modelo se entrenó tanto con el system prompt canónico (`shadowtalk.txt`) como sin él, en proporción 70/30. También señala que la plantilla gestiona de forma nativa un layout de RAG multi-sistema (`Multi-system RAG layout handled natively by the template: True`). No se documentan innovaciones técnicas adicionales propias de este ajuste.

## Capacidades

- Generación de texto conversacional en modo no razonador (`enable_thinking=False`).
- Identidad de asistente ajustada al contrato de ShadowTalk (identity gate 7/8 en la evaluación del autor).
- Producción de salidas JSON para la función `shadowvisual`.
- Ejecución de misiones agénticas (agentic missions) según el dataset de entrenamiento.
- RAG con anclaje documental y layout multi-sistema gestionado por la plantilla de chat.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente; las misiones agénticas del dataset sugieren soporte parcial, pero no se detalla.

## Casos de uso

- Asistente de chat en dispositivo (on-device): el modelo está diseñado para ejecutarse localmente en hardware modesto gracias a sus 1.7B parámetros y a las cuantizaciones GGUF incluidas, lo que permite desplegarlo en portátiles o dispositivos sin GPU dedicada.
- Integración en la plataforma ShadowTalk: es el uso previsto por el autor, con identidad y contrato de comportamiento ajustados específicamente para esa aplicación.
- Generación de JSON estructurado para `shadowvisual`: el ajuste SFT cubre este formato, por lo que puede emplearse para producir payloads JSON de esa función en pipelines internos.
- Flujos agénticos de varios pasos: el dataset incluye misiones agénticas, lo que lo hace adecuado para tareas encadenadas dentro del ecosistema ShadowTalk, siempre que se respete la plantilla de chat entrenada.
- RAG sobre documentos propios: la plantilla gestiona nativamente un layout multi-sistema de RAG, útil para asistentes que combinan contexto recuperado con instrucciones del sistema.
- Prototipado y experimentación con LoRA: el repositorio incluye el adaptador en `adapter/`, lo que facilita continuar el ajuste o inspeccionar el entrenamiento en entornos de investigación.
- Despliegue con llama.cpp: las cuantizaciones GGUF permiten servir el modelo en entornos con CPU o GPU de gama baja mediante llama.cpp (con una build que soporte LFM3).

## Benchmarks y rendimiento

La única evaluación publicada por el autor es interna, con un grader propio del contrato de ShadowTalk sobre un conjunto held-out:

| Metrica | Resultado |
|---|---|
| Pass-rate (grader del contrato ShadowTalk) | 96% |
| Fallos críticos | 0 |
| Identity gate | 7/8 |
| Release gates superados | False |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa para un modelo de 1.7B en bf16, los pesos ocupan aproximadamente 3,4 GB, y en cuantizaciones GGUF de 4 bits alrededor de 1 GB; estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantización 4 bits, aunque no hay datos oficiales.
- Opciones de despliegue: transformers (pesos bf16), llama.cpp (GGUF, requiere build con soporte LFM3), y compatibilidad con endpoints según los tags. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shadow-Core-1.7B | 1.7B | No disponible | LFM Open License v1.0 | Hugging Face (284 descargas, 0 likes) | Ajuste SFT de nicho para ShadowTalk; release gates no superados |
| LiquidAI/LFM3-1.7B | 1.7B | No disponible | LFM Open License v1.0 | Hugging Face (modelo base) | Modelo base oficial de Liquid AI, propósito general |
| Alternativas de ~1.5-2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada para establecer una comparativa cuantitativa |

## Limitaciones y advertencias

- Los release gates del autor no se superaron ("Release gates passed: False"), lo que indica que el modelo no cumple todos los criterios de calidad definidos por el propio desarrollador.
- El identity gate obtuvo 7/8, es decir, existe al menos un caso de identidad no superado en la evaluación interna.
- El modelo está ajustado para un contrato y una plantilla de chat concretos; usarlo fuera de ese formato (otro system prompt, modo razonador activado, otros parámetros de muestreo) puede degradar el comportamiento.
- Riesgo de alucinación: no evaluado con benchmarks estándar; el único dato es el pass-rate del grader propio, que no mide veracidad general.
- Idiomas soportados no disponibles; no hay garantía de buen rendimiento fuera del idioma o idiomas de entrenamiento.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de cualquier distribución comercial, tal como advierte la propia model card.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo.
- El repositorio ocupa 6,5 GB, lo que incluye pesos bf16, adaptador y GGUF; conviene seleccionar solo los artefactos necesarios.
- Las cuantizaciones GGUF requieren una build de llama.cpp con soporte LFM3; no funcionan en versiones sin ese soporte.
- No se documentan sesgos conocidos, pero tampoco se ha publicado ninguna evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LICENSE
