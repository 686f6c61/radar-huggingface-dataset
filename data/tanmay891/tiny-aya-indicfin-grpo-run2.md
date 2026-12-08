# tanmay891/tiny-aya-indicfin-grpo-run2

## Resumen

Tiny Aya IndicFinance Reasoner (E2 run 2) es un adaptador LoRA entrenado sobre el modelo base CohereLabs/tiny-aya-global, desarrollado por el usuario tanmay891 en el contexto del proyecto IndicFinance Reasoner. El objetivo del adaptador es resolver problemas de aritmética financiera india (conversión de divisas, interés compuesto, EMI, cálculos con rupias y lakhs/crores) en inglés, hindi e hinglish, emitiendo una línea `calc:` re-ejecutable y una respuesta final en formato `\boxed{}` o `\boxed{INSUFFICIENT}` cuando el modelo determina que no puede responder con fiabilidad.

Se trata de un checkpoint intermedio de una serie de experimentos de aprendizaje por refuerzo con recompensas verificables (RLVR) y currículo inverso, no del modelo final del proyecto. El autor indica explícitamente que el modelo definitivo es tiny-aya-indicfin-grpo-run3. Este adaptador se entrenó con GRPO (8 generaciones por prompt) añadiendo una recompensa de corrección del cálculo (`calc_correct`) y sobremuestreo de casos EMI/CI. Su relevancia es fundamentalmente metodológica: documenta una técnica de RL con verificadores sobre un modelo pequeño multilingüe, con licencia no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base tiny-aya-global) con adaptador LoRA/QLoRA |
| Parámetros totales | no disponible (adaptador LoRA; el base tiny-aya-global no se detalla en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QLoRA durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | en, hi (la model card menciona además hinglish en la descripción) |
| Licencia | cc-by-nc-4.0 (licencia de Tiny Aya + política de uso aceptable de Cohere) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global, un modelo multilingüe de la familia Aya de Cohere Labs. El entrenamiento parte de una fase previa (E1) y ejecuta tres fases de 30, 40 y 120 pasos con GRPO, generando 8 respuestas por prompt. La innovación principal es el uso de recompensas verificables (RLVR): además de la recompensa por respuesta correcta, se añade una recompensa `calc_correct` que valida que la línea `calc:` del modelo sea re-ejecutable y aritméticamente consistente. Se emplea un esquema de currículo inverso y se sobremuestrean los casos de EMI (cuotas de préstamo) e interés compuesto.

El dataset de entrenamiento es tanmay891/indicfin-data, centrado en matemáticas financieras indias. El adaptador se distribuye como pesos PEFT en safetensors (0,3 GB de repositorio). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de SFT/DPO adicionales más allá del esquema GRPO descrito.

## Capacidades

- Razonamiento aritmético-financiero en inglés, hindi e hinglish: conversiones de divisas, interés simple y compuesto, cálculo de EMI, operaciones con lakhs y crores.
- Emisión de una línea `calc:` re-ejecutable que permite verificar externamente el cálculo con una calculadora.
- Formato de respuesta estructurado con `\boxed{}` para la respuesta final y `\boxed{INSUFFICIENT}` como abstención explícita.
- Capacidad de abstención calibrada (abstain recall del 95,1 % según el autor), útil para evitar respuestas inventadas en problemas no resolubles.
- Generación de texto conversacional y text-generation genérica heredada del modelo base.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de educación financiera en hindi e inglés: el modelo puede explicar paso a paso el cálculo de un EMI o de interés compuesto, mostrando la línea `calc:` para que el estudiante verifique la operación con una calculadora.
- Verificación automatizada de cálculos financieros: la línea `calc:` re-ejecutable permite integrar el modelo en un pipeline que valide la aritmética de forma programática antes de aceptar la respuesta.
- Atención al cliente en banca minorista india: resolución de consultas sobre cuotas de préstamo o conversiones de rupias en conversaciones cortas en hindi o hinglish, con abstención cuando faltan datos.
- Generación de ejercicios de matemáticas financieras: creación de problemas con solución verificable para plataformas de formación, aprovechando el formato `\boxed{}`.
- Detección de consultas no resolubles: el comportamiento de abstención (`\boxed{INSUFFICIENT}`) sirve para derivar a un humano los casos que el modelo no puede resolver con fiabilidad.
- Investigación en RLVR: el adaptador sirve como referencia reproducible para estudiar el efecto de recompensas verificables y currículo inverso sobre modelos pequeños multilingües.
- Prototipado de asistentes financieros de bajo coste: al ser un adaptador sobre un modelo pequeño, permite experimentar en hardware modesto antes de escalar al modelo final (run3).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Métrica | Resultado |
|---|---|
| test_infamily | 22,7 % |
| model + calculator | 84,9 % |
| held-out | 10,7 % |
| abstain recall | 95,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación con modelos similares no está disponible en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un adaptador LoRA sobre un modelo base pequeño, la inferencia cabe previsiblemente en GPUs de consumo, pero no se especifica el tamaño del base.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: probable por el tamaño del adaptador (0,3 GB) y la naturaleza del base, sin confirmación oficial.
- Opciones de despliegue: PEFT con transformers; el adaptador debe cargarse junto al modelo base CohereLabs/tiny-aya-global. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoría (matemáticas financieras multilingües con RLVR), por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor indica que el modelo final es tiny-aya-indicfin-grpo-run3, por lo que este adaptador no debe usarse como referencia de producción.
- Rendimiento limitado en test_infamily (22,7 %) y muy bajo en held-out (10,7 %); la precisión solo alcanza el 84,9 % cuando se combina con calculadora externa.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorización; además se aplica la política de uso aceptable de Cohere.
- No es asesoramiento financiero: el propio autor lo advierte explícitamente en la model card.
- Idiomas limitados a inglés y hindi (con hinglish en la descripción); no se documenta cobertura de otras lenguas de la India.
- Riesgo de alucinación en cálculos no verificados; el diseño mitiga parte del riesgo mediante la línea `calc:` y la abstención, pero no lo elimina.
- Contexto máximo no documentado, lo que dificulta planificar su uso en conversaciones largas.
- Sesgos: no documentados en la información disponible; al entrenarse sobre datos financieros indios, puede presentar sesgos hacia ese dominio y convenciones monetarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanmay891/tiny-aya-indicfin-grpo-run2
- Modelo final (run3): https://huggingface.co/tanmay891/tiny-aya-indicfin-grpo-run3
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset: https://huggingface.co/datasets/tanmay891/indicfin-data
- Repositorio de código: https://github.com/tanmay-srivastav4/indic_finance
