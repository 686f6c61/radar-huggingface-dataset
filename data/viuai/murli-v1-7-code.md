# ViuAI/Murli-V1.7-Code

## Resumen

Murli TTS V1.7 Pro es un modelo de texto a voz (TTS) multihablante en hindi desarrollado por ViuAI, publicado bajo el identificador ViuAI/Murli-V1.7-Code. Se trata de una actualización sustancial respecto a Murli V1.6 (37,75 millones de parámetros y un solo hablante): pasa a 134,42 millones de parámetros y 396 voces, con 140,18 horas de audio a 24 kHz entrenadas íntegramente desde cero sobre el corpus ViuAI/Murli-Hindi-Corpus.

El modelo combina un codificador de texto RoPE con un bloque de predicción de duración, tono (Log-F0) y energía, todo ello condicionado por altavoz mediante FiLM, y un modelo generativo OT-CFM (flow matching óptimo-transporte de flujo continuo) compuesto por 14 bloques híbridos ConvNeXt-V2 y DiT. Emplea un tokenizador G2P/IPA específico de hindi con vocabulario de 128 entradas, que incluye asimilación contextual de anusvara, eliminación de schwa, manejo de nuqta y conjunciones, así como normalización de símbolos monetarios indios, unidades y formatos numéricos.

Su relevancia radica en que ofrece una arquitectura TTS entrenada desde cero para hindi con múltiples hablantes y control fino de prosodia, algo poco común en modelos abiertos de esta lengua. Sin embargo, la información publicada es escasa: no se detalla la licencia ni se han publicado benchmarks objetivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida ConvNeXt-V2 + RoPE DiT con OT-CFM (flow matching); codificador de texto RoPE y predictores de duración, pitch y energía con Speaker-FiLM |
| Parámetros totales | 134,42 millones |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en PyTorch; no se documentan formatos GGUF ni cuantizados) |
| Idiomas soportados | Hindi (código hi) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt según el ejemplo de inferencia) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida para TTS. El codificador de texto es un transformer RoPE de profundidad 8, dimensión 512, 8 cabezas, con QK-Norm y SwiGLU de 2048. Un módulo MAS (auto-compilado en C con fallback NumPy) genera el `prior_mel` mediante una pérdida híbrida Mash MSE más 0,2 veces SmoothL1 para perfiles formánticos nítidos, y alimenta un predictor de duración desacoplado. Los predictores de duración, pitch Log-F0 y energía incorporan modulación FiLM específica por hablante y estilo.

El generador acústico son 14 bloques híbridos ConvNeXt-V2 (kernel 7, GRN) más RoPE DiT (dimensión 640, 10 cabezas, QK-Norm, SwiGLU 1792) con AdaLN-Zero fusionado por hablante y estilo. La generación se realiza por OT-CFM con decodificación ODE ajustada por temperatura y sway (`--temperature 0.75 --cfg 1.5 --sway -1.0`), junto a classifier-free guidance seguro para hablante (`p_uncond=0.15`), pausas de respiración por cláusula y padding de 80 ms y 120 ms.

El entrenamiento se hizo 100 % desde cero sobre el dataset Murli-Hindi-Corpus (140,18 horas, 396 voces, 24 kHz). No se especifican número exacto de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de voz en hindi a partir de texto, con 396 voces diferentes y estilos configurables (por ejemplo, `neutral`).
- Conversión G2P a IPA con reglas contextuales de hindi (asimilación de anusvara, schwa deletion, nuqta, conjunciones).
- Normalización de texto indio: porcentajes, ₹, Rs., INR, रु., $, grados centígrados y Fahrenheit, números negativos, AM/PM, unidades (km, kg, cm, mm, ml, gm), abreviaturas como डॉ. y formatos como 2026में o 10वीं.
- Control prosódico ajustable mediante parámetros de velocidad, pasos de ODE, CFG, temperatura y sway.
- Gestión de pausas de respiración por cláusula.
- No se documenta soporte de tool calling, razonamiento multi-paso, visión, audio de entrada ni agentes.
- Solo hindi; no se indica soporte multilingüe adicional.

## Casos de uso

- Locución de audiolibros en hindi: con 396 voces, el modelo permite asignar voces distintas a personajes y narrar capítulos largos con control de velocidad y prosodia mediante los parámetros de inferencia.
- Sistemas de atención al cliente en hindi: el modelo puede sintetizar respuestas de voz con voces consistentes por agente o estilo, integrable en pipelines de IVR que generen audio a partir de texto de respuesta.
- Generación de contenido para medios y publicidad: producción de locuciones de 24 kHz con control de estilo (`neutral`) y velocidad para anuncios, boletines o podcasts en hindi sin locutor humano.
- Accesibilidad y lectura de pantalla: conversión de texto en hindi a voz natural con normalización de moneda, unidades y números, útil para aplicaciones de lectura asistida.
- Doblaje y producción audiovisual: síntesis de voz para personajes con distintas voces del catálogo, ajustando la temperatura y el sway para variar la expresividad.
- Asistentes de voz embebidos: despliegue local en GPU consumer (por ejemplo, RTX 3090, según el ejemplo de la model card) para prototipos de asistentes en hindi con inferencia desde checkpoint PyTorch.
- Prototipado de investigación en TTS hindi: el código de entrenamiento e inferencia y el corpus asociado permiten reproducir y experimentar con arquitecturas híbridas ConvNeXt-V2/DiT y flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas como MOS, WER ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- El ejemplo de la model card referencia entrenamiento en una Vast.ai RTX 3090, lo que indica que el entrenamiento cabe en una GPU consumer de 24 GB con la configuración indicada.
- VRAM estimada para inferencia: no disponible de forma explícita; con 134,42 millones de parámetros en PyTorch el requisito es reducido, pero no se documenta un valor concreto.
- GPU recomendadas: RTX 3090 es la única mencionada; no se indican alternativas como A100, H100 ni RTX 4090.
- Opciones de despliegue: inferencia mediante `python -m murli.infer` desde el repositorio ViuAI/Murli-V1.7-Code; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato de pesos es PyTorch, no GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de modelos alternativos en la información disponible, por lo que no es posible realizar una comparativa técnica con cifras.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Murli TTS V1.7 Pro | 134,42 M | No disponible | Hindi | No disponible | No disponible |
| Murli V1.6 | 37,75 M | No disponible | Hindi | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite uso comercial; debe verificarse antes de producción.
- Solo soporta hindi; no hay evidencia de cobertura multilingüe.
- No existen benchmarks publicados (MOS, WER, etc.), por lo que la calidad subjetiva y objetiva no está validada de forma independiente.
- El número de descargas y likes es 0, y el modelo se publicó el 24 de diciembre de 2026; es un artefacto muy reciente y sin validación comunitaria.
- El modelo está pensado para texto a voz, no para tareas de comprensión, razonamiento ni generación de texto; no debe usarse fuera de ese dominio.
- Riesgo de artefactos de pronunciación y prosodia en contextos lingüísticos no cubiertos por las reglas G2P/IPA o el corpus de entrenamiento.
- No se documentan sesgos de género, acento o regionalismo en las 396 voces.
- El modelo card menciona que el repositorio anterior ViuAI/Murli-TTS-V3.0-Code está retirado; conviene usar el identificador actual.
- La inferencia requiere el repositorio de código específico (`murli.infer`) y dependencias como vocos, soundfile, num2words y cmudict; no hay integración estándar registrada en pipelines como transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViuAI/Murli-V1.7-Code
- Repositorio de código del modelo (indicado en la model card): https://huggingface.co/ViuAI/Murli-V1.7-Code
- Corpus de entrenamiento: https://huggingface.co/datasets/ViuAI/Murli-Hindi-Corpus
- Repositorio retirado (ViuAI/Murli-TTS-V3.0-Code): no disponible como enlace directo en la información proporcionada
- Paper técnico: no disponible
- Demos: no disponibles
