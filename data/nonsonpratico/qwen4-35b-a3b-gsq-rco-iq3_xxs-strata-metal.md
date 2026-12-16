# nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal es un paquete de archivos GGUF pre-divididos con el formato Strata-Metal, derivado del modelo base Qwen/Qwen4-35B-A3B (Apache-2.0). El autor, nonsonpratico, lo prepara específicamente para el motor de inferencia RiccardoTOTI/strata-metal y Open Model Kit (omk), no como un modelo entrenado desde cero sino como una redistribución optimizada para streaming de expertos en hardware con memoria limitada.

El modelo subyacente es un MoE (Mixture of Experts) de 35.037.607.040 parámetros totales con aproximadamente 3B parámetros activos por token, cuantizado en formato IQ3_XXS mediante el método GSQ-RCO de ISTA-DASLab. El paquete incluye el tronco de 40 capas en GGUF, un layout alineado de expertos para lectura única, un perfil de enrutamiento calibrado con REAP y un vocabulario draft de 85k tokens sin CJK para decodificación especulativa DFlash 2.

Es relevante porque demuestra una tendencia creciente en el ecosistema open source: la especialización de artefactos de inferencia por motor y por hardware, separando el modelo de sus formatos de empaquetado para habilitar despliegues MoE en GPUs de consumo con memoria muy restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, tronco de 40 capas |
| Parametros totales | 35.037.607.040 |
| Parametros activos | aproximadamente 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO, ISTA-DASLab) |
| Idiomas soportados | no disponible (el vocabulario draft excluye CJK, sugiere foco en inglés, código y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (trunk40.gguf) + layout STRX de expertos + pack de tablas y tokenizer |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, organizado en un tronco de 40 capas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación de este artefacto concreto no está en el entrenamiento sino en el empaquetado: el tronco se divide en un GGUF de vista de 40 capas (trunk40.gguf) y los expertos se separan en un layout STRX alineado para lectura única (trunk40.gguf.experts). Se incluye además un perfil de enrutamiento calibrado con REAP (expert-profile-en-code-ru.bin) que permite descartar expertos poco usados sin pérdida significativa, y un vocabulario draft de 85.000 tokens sin caracteres CJK (draft_vocab_en_code_ru_85k.bin) para decodificación especulativa DFlash 2. El pack incluye tablas densas, de índice y de expertos más el tokenizer, generado con iq_pack.py en modo --compat-bf16.

## Capacidades

- Generación de texto conversacional (tag "conversational" en los metadatos del Hub).
- Razonamiento y código, inferidos del perfil de enrutamiento calibrado para inglés, código y ruso.
- Decodificación especulativa mediante DFlash 2 con vocabulario draft dedicado de 85k tokens.
- Streaming de expertos en memoria limitada gracias al layout STRX de lectura única.
- Compatible con endpoints (tag "endpoints_compatible").
- Capacidades multilingües: no disponibles en detalle; el vocabulario draft sugiere inglés, código y ruso como idiomas principales.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue de un MoE de 35B en GPUs de consumo con 24 GB o menos: el layout STRX permite cargar solo los expertos activos por token, reduciendo el pico de VRAM frente a un GGUF monolítico de 29 GB.
- Inferencia local con decodificación especulativa: el vocabulario draft de 85k tokens sin CJK acelera la generación en inglés, código y ruso usando DFlash 2 sobre el tronco de 40 capas.
- Servicio conversacional con endpoints compatibles: los tags del Hub indican compatibilidad con endpoints, útil para exponer el modelo tras una API estilo OpenAI en entornos de desarrollo.
- Experimentación con perfilado REAP: el archivo expert-profile-en-code-ru.bin permite reproducir el descarte de expertos y comparar calidad frente al modelo completo en tareas de código y ruso.
- Integración con Open Model Kit (omk): el pack de tablas y tokenizer está pensado para el flujo de trabajo de omk, útil en pipelines de investigación que necesitan reconstruir el modelo a partir de componentes separados.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para comparar Strata-Metal frente a llama.cpp o vLLM en el mismo modelo base cuantizado a IQ3_XXS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 29,0 GB en disco; con cuantización IQ3_XXS de un MoE de 35B y 3B activos, el pico en inferencia depende del motor, pero el streaming de expertos de Strata-Metal está diseñado para mantener residente solo una fracción del total.
- GPUs recomendadas: no disponibles en la información proporcionada; el sufijo "Metal" sugiere soporte para Apple Silicon (Metal), aunque no se confirma.
- Cabe en GPU de consumo: el diseño de streaming de expertos apunta a GPUs de consumo con 16-24 GB, pero no hay cifras oficiales.
- Opciones de despliegue: RiccardoTOTI/strata-metal y Open Model Kit (omk) son los motores previstos; el archivo trunk40.gguf es GGUF estándar y podría cargarse en llama.cpp, aunque sin el layout de expertos separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal | 35B totales, ~3B activos | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache-2.0 | Hugging Face oficial |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales, ~3B activos | no disponible | no disponible | Hugging Face, GGUF monolítico |

La diferencia clave frente al base y al GGUF de alesha-pro es el empaquetado: este artefacto separa tronco y expertos y añade perfil REAP y vocabulario draft, mientras que los otros dos son artefactos monolíticos o sin optimización de streaming.

## Limitaciones y advertencias

- Es un artefacto de cuantización y empaquetado, no un modelo nuevo: la calidad depende del modelo base Qwen4-35B-A3B y de la cuantización IQ3_XXS, que introduce pérdida frente a BF16.
- El perfil REAP descarta expertos; puede degradar el rendimiento en dominios distintos de inglés, código y ruso.
- El vocabulario draft excluye CJK, por lo que la decodificación especulativa no es válida para chino, japonés o coreano.
- Licencia Apache-2.0 heredada del base; permite uso comercial, pero conviene verificar los términos del modelo base y de la cuantización de alesha-pro.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni pruebas publicadas.
- Requiere motores específicos (strata-metal, omk) para aprovechar el layout de expertos; en llama.cpp se pierde esa ventaja.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; son los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/nonsonpratico/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-Metal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización origen: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Motor Strata-Metal: https://github.com/RiccardoTOTI/strata-metal
