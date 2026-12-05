# pvelati/Inkling-2-Mini-Uncensored-IQ4R-V4

## Resumen

Inkling-2-Mini-Uncensored-IQ4R-V4 es una cuantización comunitaria del fine-tune abliterado OpenUncensored/Inkling-2-Mini-Uncensored, publicada por el usuario pvelati. El modelo original, Inkling 2 Mini, lo desarrolló Thinking Machines y es un transformer de mezcla de expertos (MoE) con 24 capas en el que las 12 capas centrales se ejecutan tres veces por token, de modo que cada token realiza 48 visitas de capa. La versión aquí descrita elimina los mecanismos de rechazo del modelo base (abliteration) e incorpora una torre de visión de 23 bloques.

El artefacto no se distribuye en safetensors ni GGUF, sino como un contenedor propietario del formato Radiance (`.rad`) de aproximadamente 14,4 GiB, pensado para tarjetas AMD RDNA4 como la Radeon AI PRO R9700 y ejecutable en una sola GPU de 32 GB con `tp: 1`. Incluye además un drafter de decodificación especulativa, DFlash2, de cinco capas, que propone bloques de siete tokens en una pasada.

Su relevancia es doble: por un lado, demuestra una receta de cuantización de cuatro bits bastante agresiva (trellis con 2^16 estados y rotación Hadamard) aplicada a expertos enrutados; por otro, es un ejemplo de despliegue del stack Radiance sobre ROCm y arquitecturas RDNA4, un nicho con poca cobertura frente al ecosistema CUDA. No hay métricas de calidad publicadas para esta build concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (looped MoE), 24 capas, 48 visitas de capa por token |
| Parametros totales | no disponible |
| Parametros activos | no disponible (128 expertos enrutados por capa, todos cuantizados) |
| Longitud de contexto | 262.144 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | IQ4R-V4 (trellis de 4 bits, 2^16 estados, rotacion Hadamard de 128) en expertos y drafter; int8 rotado en proyecciones de atencion; int8 sin rotar en cabeza y embeddings; bf16 en torre de vision |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (con terminos de uso aceptable del modelo base) |
| Formato de pesos | Contenedor Radiance `.rad` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El tronco de texto es Inkling 2 Mini, un MoE con 24 capas donde las 12 intermedias se reejecutan tres veces por token. Cada capa contiene 128 expertos enrutados. En el checkpoint original esos expertos estaban en NVFP4 (capas 0 a 19) y MXFP8 (capas 20 a 23); el conversor los dequantiza de forma exacta antes de ajustar los códigos IQ4R-V4. Cada peso de experto se rota con una transformada de Hadamard no normalizada de 128 dimensiones y se almacena como trellis de cuatro bits con 2^16 estados, con GPTQ ajustando los códigos en orden de activación contra hessianos de calibración.

La calibración usó prompts JSONL; la receta publicada del modelo base empleó unos 538.000 tokens de código, llamadas a herramientas, razonamiento, prosa web y texto alemán y multilingüe. Las proyecciones de atención (q, k, v, r, puerta de salida y o) usan int8 rotado con escala bf16 por fila y por cada 128 elementos de K. El drafter DFlash2 tiene cinco capas, propone un bloque de siete tokens por pasada a partir de cuatro estados ocultos del modelo objetivo y emplea un selector de candidatos sobre los 16 mejores; cada borrador se verifica contra el modelo objetivo. La torre de visión mantiene bf16. No se documenta el número de tokens de preentrenamiento del modelo base ni si hubo RLHF o DPO en su construcción.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión de 23 bloques en bf16.
- Decodificación especulativa integrada con DFlash2 (siete tokens por borrador, verificación contra el objetivo).
- Modo sin censura: responde a solicitudes que el modelo base rechazaría (abliterated).
- Soporte de tool calling y function calling heredado del modelo base (mencionado en la composición del corpus de calibración).
- Capacidad de agente y razonamiento multi-paso, según la misma referencia al corpus.
- Multilingüe limitado: la model card declara únicamente inglés como idioma soportado, aunque el corpus de calibración incluye texto alemán y multilingüe.
- No se documentan capacidades de audio ni un modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Despliegue en hardware AMD RDNA4: el contenedor está optimizado para tarjetas como la Radeon AI PRO R9700 y funciona en una GPU de 32 GB con `tp: 1`, lo que permite montar inferencia local sin depender de CUDA.
- Asistencia conversacional de contexto largo: con 262.144 tokens de ventana se pueden mantener sesiones extensas o procesar documentos completos sin truncar, útil en atención al cliente o análisis de contratos.
- Procesamiento de documentos con imagen: al incluir torre de visión, admite flujos de OCR semántico, extracción de datos de capturas o preguntas sobre diagramas.
- Generación de código en pipelines internos: el soporte de tool calling permite integrarlo en agentes que consultan APIs o ejecutan comandos, aunque la licencia y el carácter abliterado exigen revisión previa.
- Investigación sobre cuantización: sirve como referencia para estudiar el coste de IQ4R-V4 frente a bf16 en un MoE con capas repetidas (KL medio de 0,0066 en el modelo base).
- Experimentación con decodificación especulativa: el drafter DFlash2 y el selector de candidatos permiten medir tasas de aceptación y latencia en ROCm.
- Escenarios de contenido sin restricciones: aplicaciones creativas o de investigación que requieran respuestas no filtradas, siempre con revisión legal y de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible para esta build. La model card solo aporta métricas de fidelidad de cuantización del modelo base (no del checkpoint abliterado), que se reproducen a continuación como referencia del coste del formato IQ4R-V4:

| Metrica | IQ4R-V4 | BF16 release |
|---|---:|---:|
| KL medio | 0,0066 | 0 |
| KL mediana | 0,00083 | 0 |
| KL p99 | 0,073 | 0 |
| Acuerdo top-1 | 97,6% | 100% |
| Perplejidad | 2,896 | 2,884 |

## Requisitos de hardware

- VRAM estimada: contenedor de unos 14,4 GiB; con caché KV en int8 y contexto de 262.144 tokens se recomienda una GPU de 32 GB para `tp: 1`.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4) como objetivo principal; cualquier tarjeta AMD RDNA4 con 32 GB. Para dos tarjetas, `tp: 2`.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el formato Radiance y los kernels ROCm apuntan a hardware profesional RDNA4.
- Despliegue: exclusivamente mediante Radiance 2.3.0 o superior (runtime propio, no vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; la model card indica que no se han publicado mediciones de throughput para esta build. El drafter DFlash2 puede reducir la latencia efectiva, pero la tasa de aceptación podría ser menor que en el modelo base al tratarse de un fine-tune abliterado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-IQ4R-V4 | no disponible (MoE, 128 expertos/capa) | 262.144 | Radiance `.rad` | Apache 2.0 | Cuantizado IQ4R-V4, visión, drafter DFlash2, ROCm/RDNA4 |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | safetensors (presumible) | Apache 2.0 | Fine-tune abliterado sin cuantizar, base de esta build |
| incoai/Inkling-2-Mini-DFlash2 | no disponible (5 capas) | no disponible | no disponible | no disponible | Drafter de decodificación especulativa para Inkling 2 Mini |
| Inkling 2 Mini (Thinking Machines) | no disponible | no disponible | bf16 | Apache 2.0 | Modelo base original, sin abliteration |

No se dispone de datos suficientes para comparar rendimiento en tareas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo abliterado: elimina los rechazos del modelo base y puede generar contenido dañino, ilegal o inseguro; requiere moderación externa en producción.
- Sin métricas de calidad propias: no hay KL, perplejidad ni benchmarks publicados para esta build; las cifras de la tabla pertenecen al modelo base.
- Tasa de aceptación del drafter potencialmente reducida: DFlash2 se entrenó sobre el modelo base, no sobre el fine-tune abliterado.
- Idioma: solo se declara inglés; el rendimiento en castellano no está verificado.
- Formato propietario: no es compatible con el ecosistema estándar (safetensors, GGUF) ni con vLLM, llama.cpp u Ollama; obliga a usar Radiance.
- Dependencia de hardware: diseñado para RDNA4/ROCm; no hay garantías en CUDA ni en GPUs de consumo.
- Calibración sensible al corpus: usar un corpus distinto al publicado puede alterar los hessianos y degradar la calidad.
- Licencia Apache 2.0, pero los términos de uso aceptable del modelo base siguen aplicándose; revisar antes de uso comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluaciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/pvelati/Inkling-2-Mini-Uncensored-IQ4R-V4
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Workspace de construcción: https://github.com/pvelati/radiance-model-build-workspace
