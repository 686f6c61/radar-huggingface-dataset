# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

Gemma 4 E2B Tensix BFP4 MLP es una versión cuantizada del modelo google/gemma-4-E2B, publicada por Xylolabs y optimizada específicamente para su ejecución sobre NPUs de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en formato de pesos empaquetados como tiles de Tensix, listos para cargarse con la herramienta tensix-runner. No se trata de un modelo nuevo, sino de un artefacto de despliegue: el interés radica en que demuestra la viabilidad de ejecutar un modelo multimodal de la familia Gemma 4 sobre aceleradores no convencionales con pérdidas de calidad medibles y controladas.

La cuantización aplicada es de tipo block floating point: las capas MLP se almacenan en bfloat4_b y las de atención en bfloat8_b, mientras que el resto de componentes permanece en bf16. El repositorio ofrece dos carpetas empaquetadas, una BFP4 (8,585 GB) y otra BFP8 (9,364 GB), con una divergencia media de KL frente a BF16 de 0,03708 y 0,00151 respectivamente, evaluada sobre 8.176 posiciones de texto en inglés y coreano.

El modelo es relevante para quienes trabajan en inferencia eficiente sobre hardware alternativo a GPU: los datos publicados muestran 8.024 tok/s de prefill y 45,1 tok/s de decodificación en una sola chip Blackhole con 48,6 W de consumo. La limitación principal es que la torre de visión todavía no se ejecuta en el dispositivo, por lo que el pipeline any-to-any queda restringido a texto en la práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-E2B); pesos almacenados como tiles Tensix |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: MLP bfloat4_b, atención bfloat8_b, resto bf16. BFP8: atención y MLP bfloat8_b, resto bf16 |
| Idiomas soportados | no disponibles (la evaluación KL cubre inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); conversión a bf16 vía tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, un transformer multimodal de la familia Gemma 4 descrita en el informe técnico arXiv:2607.02770. Xylolabs no reentrena el modelo: aplica un proceso de cuantización post-entrenamiento denominado tensix-bfp-gptq, que convierte los pesos a block floating point con granularidad de bloque y los reorganiza en el layout de tiles que esperan las NPUs Tensix. Las capas MLP reciben la cuantización más agresiva (bfloat4_b) y las de atención se mantienen en bfloat8_b, una decisión coherente con la mayor sensibilidad de la atención a la pérdida de precisión.

La evaluación de calidad se realiza mediante divergencia KL frente al checkpoint BF16 sobre 8.176 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de tolerancia de 1,5 veces la referencia Q4_K_M. Además, la model card reporta que 32 tokens greedy generados en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 17 y 34 presentan un PCC de al menos 0,99996, lo que respalda que la tabla de precisión se sostiene en hardware Blackhole. No se detallan el volumen de tokens de entrenamiento ni la composición del dataset del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Gemma 4 E2B.
- Procesamiento multimodal declarado en el pipeline any-to-any, aunque la torre de visión no se ejecuta en la NPU según la model card.
- Inferencia de baja latencia en dispositivo: 63,8 ms hasta el primer token con un prompt de 512 tokens en la variante BFP4.
- Decodificación sostenida a profundidad de contexto: 43,9 tok/s a profundidad 4.096 en BFP4.
- Conversión a bf16 para su uso con transformers cuando se requiere compatibilidad con el ecosistema estándar.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponibles; la evaluación cubre inglés y coreano.

## Casos de uso

- Despliegue en appliances con NPU Tenstorrent: el modelo permite servir un Gemma 4 en placas Wormhole o Blackhole sin GPU, con un consumo medido de 48,6 W en decodificación, adecuado para entornos con restricciones térmicas o de potencia.
- Inferencia de borde en inglés y coreano: la evaluación KL sobre WikiText-2 y Wikipedia coreana respalda su uso en asistentes locales para estos dos idiomas.
- Prototipado de pipelines any-to-any con salida solo texto: útil para validar la integración de tensix-runner antes de que la torre de visión esté soportada en dispositivo.
- Investigación en cuantización block floating point: las dos carpetas BFP4 y BFP8 con sus KL asociados sirven como referencia reproducible para estudiar el compromiso precisión-velocidad en silicio Tensix.
- Servicio de chat de baja concurrencia con prompts largos: el prefill de 8.024 tok/s en BFP4 reduce el tiempo hasta el primer token en consultas con contexto extenso.
- Generación por lotes en batch 1 con latencia predecible: la decodificación trazada y las métricas de potencia publicadas facilitan la planificación de capacidad en despliegues pequeños.
- Conversión y validación en CI: el flujo de unpack a bf16 permite comparar salidas del dispositivo contra transformers en pruebas automatizadas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), una chip de placa p300c, batch 1, decodificación simple sin MTP, relojes de fábrica, media de 3 ejecuciones:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 | 8.024 | 63,8 | 45,1 | 43,9 | 48,6 |
| BFP8 | 7.747 | 66,1 | 42,4 | 41,4 | 54,0 |

Calidad de cuantización:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 8,585 | 0,03708 |
| BFP8 | Atención y MLP bfloat8_b; resto bf16 | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las métricas publicadas corresponden a una chip Blackhole de una placa p300c.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de la NPU. El tamaño empaquetado es de 8,585 GB (BFP4) y 9,364 GB (BFP8).
- GPU: no es el destino del artefacto; para uso en GPU habría que desempaquetar a bf16 y cargar con transformers, sin métricas publicadas en ese modo.
- Cabe en GPU de consumo solo tras el unpack a bf16, sujeto al tamaño real del checkpoint, que no está disponible.
- Despliegue: tensix-runner e4361257 o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). Para unpack, el módulo tensix_bfp.packed de tensix-bfp-gptq.
- Latencia y throughput: 63,8 ms hasta el primer token y 45,1 tok/s de decodificación en BFP4; 66,1 ms y 42,4 tok/s en BFP8.
- Consumo: 48,6 W (BFP4) y 54,0 W (BFP8) en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Tensix BFP4 MLP (este) | no disponible | no disponible | KL 0,03708 a BF16 | Apache 2.0 | Hugging Face, requiere NPU Tenstorrent |
| Gemma 4 E2B Tensix BFP8 | no disponible | no disponible | KL 0,00151 a BF16 | Apache 2.0 | Hugging Face, 42,4 tok/s en Blackhole |
| google/gemma-4-E2B (BF16) | no disponible | no disponible | referencia | Apache 2.0 | Hugging Face, transformers |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | límite KL 1,5× | no disponible | no disponible |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo: el pipeline any-to-any queda limitado a texto en la práctica, pese a la etiqueta del repositorio.
- Dependencia estricta de hardware Tenstorrent y de la versión de tensix-runner (e4361257 o posterior); no es un artefacto portable a GPU sin conversión previa.
- La cuantización BFP4 introduce una divergencia KL de 0,03708, unas 24 veces superior a la de BFP8; para tareas sensibles a la precisión conviene evaluar BFP8.
- Los pesos empaquetados no son cargables directamente por transformers; requieren unpack a bf16, lo que duplica el espacio en disco durante el proceso.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada; se heredan los de Gemma 4 E2B.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas: solo hay evaluación de calidad en inglés y coreano; el resto de idiomas no está verificado.
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se documentan en NOTICE. No se indican restricciones adicionales.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
