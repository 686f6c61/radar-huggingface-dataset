# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una cuantización empaquetada del modelo base Qwen/Qwen3-8B-Base preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole) mediante el formato de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`). El modelo base es un transformer denso de 8.200 millones de parámetros con 36 capas, atención GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens.

El objetivo del proyecto es permitir la inferencia de un modelo de 8B en hardware Tenstorrent con pesos de 4 y 8 bits en bloque, manteniendo una divergencia baja respecto al modelo en BF16 (KL media de 0,04163 para la variante de 4 bits y 0,00161 para la de 8 bits, medidas sobre 8.184 posiciones de texto plano en inglés y coreano). Es relevante porque demuestra que la cuantización de bloques en formato BFP encaja con el modelo de datos de Tensix, abriendo la ejecución de LLMs en placas TT-QuietBox 2 con dos y cuatro chips.

El repositorio ocupa 13,8 GB e incluye dos carpetas empaquetadas: `bfp4-packed/` (6,404 GB) y `bfp8-packed/` (9,877 GB). La ejecución requiere el runtime `tensix-runner` (v0.2.0 o superior) y no está pensada para servir directamente en GPUs con llama.cpp ni vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV, qk layernorm |
| Parámetros totales | 8,2B (6,95B no-embedding) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | `bfloat4_b` (atención y MLP en BFP4, resto BF16) y `bfloat8_b` (atención y MLP en BFP8, resto BF16); empaquetado en bloque |
| Idiomas soportados | No disponible en la ficha del derivado; el entrenamiento de Qwen3 cubre 119 idiomas y el cálculo de KL se hizo sobre inglés y coreano |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors empaquetado en formatos propietarios `bfp4-packed` y `bfp8-packed`; desempaquetable a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B-Base: un transformer causal denso con 36 capas, normalización qk-layernorm en todas ellas y atención con consultas agrupadas (32 cabezas de consulta, 8 de clave/valor). El preentrenamiento se realizó en tres fases sobre 36 billones de tokens y 119 idiomas: la primera fase se centró en modelado general del lenguaje, la segunda reforzó razonamiento STEM, código y lógica, y la tercera extendió la longitud de secuencia hasta 32k tokens para mejorar la comprensión de contexto largo. El ajuste de hiperparámetros (learning rate, batch size) se guió por estudios de scaling law separados para modelos densos y MoE. No consta información sobre etapas de RLHF o DPO en el modelo base, ya que se trata de un modelo de preentrenamiento.

La contribución de este repositorio es la cuantización en bloque en coma flotante sobre el hardware Tensix. Las matrices de atención y MLP se almacenan en `bfloat4_b` o `bfloat8_b` y el resto de tensores permanecen en BF16. Los pesos están empaquetados para el layout de Tensix y requieren el runtime `tensix-runner` para desempaquetar y ejecutar. Según el autor, la decodificación voraz coincide con la de Transformers en 32 de 32 tokens en todas las configuraciones evaluadas, con una PCC mínima por capa de 0,999956.

## Capacidades

- Generación de texto autoregresiva en modo completado (modelo base, no ajustado para instrucciones ni chat).
- Capacidad de razonamiento, matemáticas y código heredada de la segunda fase de preentrenamiento del modelo base.
- Ventana de contexto de 32.768 tokens, adecuada para documentos largos y tareas de contexto extendido.
- Soporte multilingüe amplio según las 119 lenguas del corpus de Qwen3; los benchmarks de cuantización solo se reportaron en inglés y coreano.
- Ejecución nativa sobre Tensix y Blackhole con paralelismo de tensor (TP2 y TP4) mediante `tensix-runner`.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni tool calling: al ser el checkpoint base, las capacidades de agente dependen de un posterior ajuste o de un prompting específico.

## Casos de uso

- Investigación sobre cuantización en bloque: reproducir las métricas de KL (0,04163 en BFP4 y 0,00161 en BFP8) permite comparar esquemas BFP frente a cuantizaciones uniformes en un modelo denso de 8B.
- Despliegue en TT-QuietBox 2 de un solo chip: con `bfp4-packed` se alcanzan 75,26 tokens/s en decodificación (d0) y 81,09 en régimen estable, suficiente para asistentes internos con carga moderada.
- Escalado con paralelismo de tensor: con cuatro chips en BFP8 se obtienen 103,49 tokens/s en estable y 5.619,20 tokens/s en prefill de 512 tokens, apto para pipeline de clasificación y resumen de lotes grandes.
- Inferencia con latencia contenida en contexto largo: con `bfp4-packed` en cuatro chips, la decodificación con 4.096 tokens de contexto cae solo a 89,45 tokens/s, útil para análisis de documentos extensos hasta 32k tokens.
- Evaluación de eficiencia energética: el rendimiento por julio se mide por debajo de 2 J/token en BFP4 a dos chips (1,207 J/token), útil para comparar coste por token en entornos con límite térmico de 180 W TDP.
- Prototipado de pipelines de generación en Python: el comando `tensix-runner run` permite validar completados sobre el checkpoint base antes de integrar un fine-tune propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre MMLU, HumanEval, GSM8K u otras tareas estándar para este derivado cuantizado. La model card únicamente reporta métricas de fidelidad de la cuantización (KL media sobre 8.184 posiciones de texto) y rendimiento de inferencia en hardware Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0).

| Carpeta | Chips | Prefill 512 tokens (t/s) | Decode d0 (t/s) | Decode d4096 (t/s) | Estable (t/s) | Vatios | J/token | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 | 0,04163 |
| bfp4-packed | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 | 0,04163 |
| bfp4-packed | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 | 0,04163 |
| bfp8-packed | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 | 0,00161 |
| bfp8-packed | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 | 0,00161 |
| bfp8-packed | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 | 0,00161 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole p300c en la configuración TT-QuietBox 2, con 1, 2 o 4 chips. No está soportado en GPU NVIDIA ni en CPU con este formato.
- Tamaño en disco de los pesos empaquetados: 6,404 GB para `bfp4-packed` y 9,877 GB para `bfp8-packed`. El repositorio completo suma 13,8 GB.
- Memoria del dispositivo: la model card no detalla el reparto por chip; el modelo base en BF16 ocupa aproximadamente 16 GB y se reduce a menos de la mitad en BFP4.
- Despliegue: runtime propietario `tensix-runner` v0.2.0 o superior, con soporte de TP2 y TP4. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Utilidades auxiliares: `tensix-bfp-gptq` para desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Consumo energético medido: entre 83,9 W (un chip, BFP4) y 246,0 W (cuatro chips, BFP8).
- Latencia medida: 75,26 tokens/s de decodificación en un chip con BFP4 y hasta 117,57 tokens/s en régimen estable con dos chips; el mejor rendimiento por energía (1,034 J/token) se obtiene con un chip y BFP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato de despliegue | Licencia | Rendimiento |
|---|---:|---:|---|---|---|
| Qwen3-8B-Base-Tenstorrent-Tensix (este) | 8,2B densos | 32.768 | Tensix `bfloat4_b` / `bfloat8_b` | Apache 2.0 | Hasta 117,57 t/s en 2 chips; KL de 0,04163 (BFP4) |
| Qwen/Qwen3-8B-Base (original en BF16) | 8,2B densos | 32.768 | Transformers, vLLM, llama.cpp | Apache 2.0 | Referencia en GPU; rendimiento no disponible |
| Cuantizaciones GGUF Q4_K_M de Qwen3-8B | 8,2B densos | 32.768 | llama.cpp, Ollama | Apache 2.0 | No disponible |
| Cuantizaciones AWQ/GPTQ de Qwen3-8B | 8,2B densos | 32.768 | vLLM, TGI | Apache 2.0 | No disponible |

La diferencia principal frente a otras cuantizaciones es el soporte de hardware: este repositorio solo es funcional en aceleradores Tensix, mientras las alternativas de la comunidad se dirigen a GPU y CPU.

## Limitaciones y advertencias

- Visibilidad muy baja: 25 descargas y ninguna interacción, lo que reduce la validación independiente del formato BFP y del runtime `tensix-runner`.
- Dependencia de un runtime propietario y versionado (`tensix-runner` v0.2.0 o superior), sin ruta de ejecución en GPU con el formato empaquetado.
- Al ser un modelo base, no está ajustado para seguir instrucciones; el texto generado puede ser incoherente con las expectativas de chat sin fine-tuning.
- Divergencia de cuantización: en BFP4 la KL media se multiplica por 26 respecto a BFP8 (0,04163 frente a 0,00161), lo que puede degradar tareas sensibles de precisión.
- El cálculo de KL solo cubre inglés y coreano; no hay evidencia publicada sobre el impacto en español u otros idiomas.
- Riesgo de alucinación inherente a un modelo de 8B sin ajuste de seguridad ni alineación posterior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un proyecto comunitario independiente y no afiliado a Tenstorrent Inc. según el propio autor; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las métricas de rendimiento se obtuvieron con batch 1, decodificación trazada y MTP desactivado; el throughput empeora con paralelismo TP4 por la sobrecarga de comunicación (226,4 W y 1,937 J/token en BFP4 con cuatro chips).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- README del modelo base (versionado): https://huggingface.co/Qwen/Qwen3-8B-Base/blob/49e3418fbbbca6ecbdf9608b4d22e5a407081db4/README.md
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks: ./BENCHMARKS.md (dentro del repositorio)
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe técnico de Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
