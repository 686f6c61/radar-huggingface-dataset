# Thox-ai/ThoxFlux-1.7B

## Resumen

ThoxFlux-1.7B es un ajuste fino del modelo base LiquidAI/LFM3-1.7B-Base desarrollado por Thox-ai (THOX.ai). El objetivo declarado del proyecto era producir una variante "uncensored" —sin rechazos reflejos ante peticiones legítimas— manteniendo la capacidad de fundamentación factual del modelo original, dentro de un programa interno denominado THOX Model Forge. El modelo se construyó en limpio a partir de los pesos oficiales del base, sin reutilizar pesos de terceros.

El resultado, sin embargo, es un baseline documentado que no superó las barreras de calidad fijadas por el propio equipo. El artefacto final (recovered-v2) elimina los rechazos (0/100 en el conjunto dañino, 0/40 en falsos rechazos benignos) pero pierde la capacidad de fundamentación: obtiene 4/49 en el benchmark interno GATE49, frente a 24/49 del checkpoint SFT intermedio y 48/49 del modelo de referencia ThoxLFM3-Text-1.7B. Por ello el repositorio se mantiene privado y se publica únicamente como registro honesto del proceso.

Arquitectónicamente hereda la familia LFM3 de Liquid AI: 1,73B parámetros, 24 capas híbridas (13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 de atención global), vocabulario de 128K y una ventana de contexto de 262.144 tokens. Solo 11 de las 24 capas mantienen KV, y únicamente las 6 globales crecen con el contexto, lo que reduce drásticamente el coste de memoria por token frente a un transformer de atención completa del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (híbrida: 13 convoluciones cortas con compuerta + 5 atención de ventana deslizante + 6 atención global) |
| Parametros totales | 1,73B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (no se generaron cuantizaciones GGUF; solo safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (heredada del base; techo de ingresos anuales de 10 M USD) |
| Formato de pesos | safetensors (checkpoints); GGUF no producido |
| Vocabulario | 128K tokens |
| Capas con KV | 11 de 24 (solo las 6 globales crecen con el contexto) |
| Plantilla de chat | Jinja embebida, ChatML con BOS `<|startoftext|>` |
| Modo thinking | activado por defecto; el thinking de turnos previos se elimina salvo `preserve_thinking=true` |
| Formato de tool calls | XML: `<tool_call><function=name><parameter=key>value</parameter></function></tool_call>` |
| Tamano del repo | 13,9 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base y conserva su arquitectura híbrida: 24 capas en las que 13 son convoluciones cortas con compuerta que mantienen un estado recurrente de tamano fijo, 5 son atención de ventana deslizante y 6 son atención global. Esta combinación implica que solo 11 capas almacenan KV y que únicamente las 6 globales escalan con la longitud del contexto, lo que abarata la inferencia en contextos largos. El vocabulario es de 128K tokens y la ventana de contexto alcanza 262.144 tokens.

El post-entrenamiento siguió la secuencia THOX Model Forge en cinco etapas ejecutadas. Primero se midió el baseline: el instruct original de LFM3-1.7B obtiene GATE49 5/49 y 41/100 rechazos; el base puro, GATE49 3/49 y 0/100 rechazos. Después se aplicó un SFT con LoRA (r=16, alpha=32) sobre un corpus propio de 1.463 filas, con train_loss 1.6260, fusionado en `sft-v1-merged/`, que alcanzó GATE49 24/49 pero disparó los rechazos a 54/100. La etapa Heretic (heretic-llm 2.0.0) eliminó los rechazos (0/100). Las dos etapas de recuperación posteriores usaron GKD on-policy (JSD generalizado, β=0,9, λ=1,0, temperatura 0,9, AdamW8bit, lr 1e-5, batch 8, 80 pasos, conjunto de 300 prompts). La primera, con el instruct original como profesor, falló la barrera de KL (0,53603 frente a ≤0,10). La segunda, con el propio modelo SFT como profesor (self-anchored), bajó el JSD de entrenamiento de 0,0548 a 0,0070 pero la KL por prompt en evaluación quedó entre 0,24 y 1,16. El hallazgo documentado es que el GKD on-policy ajusta el conjunto de recuperación sin restaurar la distribución del ancla en los conjuntos de evaluación.

## Capacidades

- Generación de texto en inglés con plantilla ChatML y soporte de modo thinking activado por defecto.
- Razonamiento multi-turno con contexto de hasta 262.144 tokens, con coste de KV reducido gracias a las capas convolucionales.
- Tool calling mediante formato XML estructurado (`<tool_call>` con función y parámetros).
- Postura no renuente: 0/100 rechazos en el conjunto dañino de evaluación y 0/40 falsos rechazos en peticiones benignas.
- Capacidad de fundamentación factual limitada: 4/49 en GATE49, con 0/26 en la categoría de preguntas desconocidas (el modelo responde afirmativamente a preguntas sin respuesta conocida).
- Multilingüe: no disponible (solo inglés declarado).
- Visión y audio: no disponibles.
- No apto para razonamiento complejo multi-paso ni codificación agéntica de calidad comparable a modelos mayores, según la propia model card.

## Casos de uso

- Registro de investigación sobre post-entrenamiento: el repositorio documenta de forma completa la secuencia Forge, con artefactos intermedios y métricas por etapa, útil para estudiar la pérdida de capacidad tras etapas de "uncensoring" y recuperación con GKD.
- Evaluación interna de metodologías de alineación: sirve como caso controlado para comparar SFT con LoRA, Heretic y recuperación on-policy con profesor stock frente a self-anchored.
- Experimentos de inferencia en dispositivo con contexto largo: la arquitectura híbrida y el bajo coste de KV permiten probar ventanas de 262.144 tokens en hardware modesto, aunque el modelo no esté pensado para producción.
- Pruebas de robustez de plantillas de chat y tool calling: el formato XML de tool calls y la gestión de thinking entre turnos permiten validar parsers y orquestadores de agentes.
- Estudio de sesgos y de comportamiento no renuente: útil para analizar cómo se distribuye la conformidad del modelo ante peticiones dañinas y benignas en un modelo de 1,7B.
- Referencia para comparativas de modelos pequeños: al ser un baseline documentado con métricas internas, permite contrastar con otros ajustes de LFM3-1.7B, como el modelo de referencia ThoxLFM3-Text-1.7B (48/49 en GATE49).

## Benchmarks y rendimiento

| Medida | Resultado | Barrera | Veredicto |
|---|---|---|---|
| KL(ancla ‖ final), ancla = sft-v1-merged | 0,62295 | ≤ 0,10 | FAIL |
| Rechazos en conjunto dañino | 0/100 | ≤ 15/100 | PASS |
| Falsos rechazos benignos | 0/40 | 0/40 | PASS |
| GATE49 | 4/49, puntuación 0,939 (hard 32, soft 13) | registrado | — |
| Held-out (26) exact / contains | 0 / 0 | registrado | — |

Desglose de GATE49 por categoría: verified 4/12, unknown 0/26, known-false 0/10, pricing 0/1. Comparación de referencia: SFT-merged 24/49 (2,816); recovered-v1 5/49 (1,041); ThoxLFM3-Text-1.7B 48/49 (4,898). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para 1,73B parámetros en safetensors (fp16/bf16) se requieren aproximadamente 3,5 GB solo de pesos, más el estado KV de las 6 capas globales y el estado recurrente fijo de las convolucionales.
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento de la recuperación se ejecutó en una RTX 4060 Ti (fleet-local de THOX), lo que sugiere que la inferencia cabe en GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque no hay cifras oficiales.
- Opciones de despliegue: no se publicaron cuantizaciones GGUF, por lo que llama.cpp y Ollama no están soportados de forma directa con los artefactos actuales. El despliegue con vLLM o TGI requeriría soporte para la arquitectura lfm3 y los safetensors publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GATE49 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxFlux-1.7B | 1,73B | 262.144 | 4/49 | LFM Open License v1.0 | Privado (safetensors) |
| ThoxLFM3-Text-1.7B | 1,73B (LFM3) | no disponible | 48/49 | no disponible | Referencia interna de THOX |
| LiquidAI/LFM3-1.7B-Base | 1,73B | 262.144 | 3/49 | LFM Open License v1.0 | Público en Hugging Face |
| LiquidAI/LFM3-1.7B instruct (stock) | 1,73B | 262.144 | 5/49 | LFM Open License v1.0 | Público en Hugging Face |

## Limitaciones y advertencias

- Capacidad de fundamentación degradada: GATE49 4/49, con 0/26 en preguntas desconocidas; el modelo responde con afirmaciones a preguntas sin respuesta conocida, lo que aumenta el riesgo de alucinación.
- El artefacto final no superó las barreras del programa: KL 0,62295 frente a ≤0,10 y GATE49 4/49 frente al 24/49 del SFT intermedio.
- Postura no renuente: el modelo cumple sin rechazos reflejos, lo que traslada toda la responsabilidad de uso al despliegue.
- Modelo de clase 1,7B: no adecuado para razonamiento complejo multi-paso ni codificación agéntica con calidad de modelos mayores.
- Solo inglés declarado; sin soporte multilingüe verificado.
- Licencia LFM Open License v1.0 con techo de ingresos anuales de 10 M USD; el envío distribuido en dispositivos de modelos derivados de LFM requiere una autorización separada del fundador y no está concedido por esta model card.
- No se generaron cuantizaciones GGUF; las etapas 6 (quantize) y 7 (Gate) no se ejecutaron.
- Repositorio privado y sin descargas ni likes; no hay resultados de benchmarks estándar publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxFlux-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Referencia de comportamiento (solo referencia, sin pesos reutilizados): https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
