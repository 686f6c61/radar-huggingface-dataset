# plox99/Qwen4-35B-A3B-Russian-Fix-R3

## Resumen

Qwen4-35B-A3B-Russian-Fix-R3 es un adaptador LoRA de rango 1 publicado por el usuario plox99 sobre el modelo base Qwen4-35B-A3B (arquitectura `qwen4exp`, vocabulario de 248.320 tokens y dimensión oculta de 2048). El adaptador original fue desarrollado por 0xHgageface, derivado de LPFchan v3.1 eu_cyrl, y su propósito es reducir la fuga de caracteres CJK, palabras híbridas y texto en inglés en las respuestas generadas en ruso.

No se trata de un modelo completo, sino de un adaptador que actúa exclusivamente sobre la capa de salida (output head) del modelo base, empaquetado en formato GGUF v3 con `general.type=adapter` y `adapter.type=lora`. Su relevancia radica en que aborda un problema concreto y medible: la contaminación lingüística en la generación en ruso, con reducciones documentadas de hasta el 78,2 % en tramos CJK y del 41,6 % en fugas de inglés sobre un conjunto de evaluación de 64K tokens.

El repositorio tiene un tamaño de 0,0 GB (el archivo del adaptador ocupa 501.216 bytes) y se distribuye bajo licencia Apache-2.0. La integración en producción requiere un runtime con soporte específico de LoRA GGUF sobre la capa de salida (verificado con Strata 0.1.75.2), y no se recomienda fusionarlo offline ni se declara compatibilidad con AutoModel/PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre la capa de salida de Qwen4-35B-A3B (`qwen4exp`) |
| Parametros totales | No disponible (el recuento de parámetros del modelo base está sin verificar; el adaptador contiene tensores `output.weight.lora_a` [2048,1] y `output.weight.lora_b` [1,248320] en F16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información del repositorio; las pruebas del autor se realizaron con contexto de 245.760 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en GGUF F16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 (adaptador); la licencia de Qwen se aplica a los pesos base |
| Formato de pesos | GGUF v3 (`adapter.type=lora`, `adapter.lora.alpha=1.0`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 con alpha 1.0 y escala efectiva 1.0 (escala × alpha / rango = 1,0 con escala verificada de 1,0) aplicado únicamente a la capa de salida del modelo Qwen4-35B-A3B. Los tensores son `output.weight.lora_a` de forma [2048, 1] y `output.weight.lora_b` de forma [1, 248320], ambos en F16 según el orden de dimensiones de GGUF. El archivo pesa 501.216 bytes y su hash SHA-256 es `d8d2c8702883a8502660d10b7a076bda4415c3e3a5a9b906ea432ddceae9d62a`.

El adaptador original fue entrenado por 0xHgageface a partir de LPFchan v3.1 eu_cyrl; plox99 (LLMHarness) no lo entrenó ni modificó, y su aportación consiste en la integración en runtime Strata, las pruebas, los benchmarks y las guías de integración. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La innovación técnica destacable es la aplicación selectiva del LoRA solo sobre la capa de salida, lo que permite corregir la deriva lingüística sin alterar la cuantización, el empaquetado, el tokenizador ni el contexto del modelo base.

## Capacidades

- Generación de texto en ruso con reducción de contaminación lingüística (CJK, palabras híbridas y fugas de inglés).
- Corrección de la capa de salida del modelo base sin modificar el resto de sus capacidades.
- Integración en runtime con soporte de LoRA GGUF sobre la capa de salida (verificado con Strata 0.1.75.2, motor `41e35800…`).
- Compatibilidad con el tokenizador y el vocabulario del modelo base (248.320 tokens, dimensión oculta 2048).
- Soporte de contexto largo heredado del modelo base (pruebas realizadas a 245.760 tokens).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento específicas del adaptador.

## Casos de uso

- Atención al cliente en ruso: el adaptador reduce las fugas de CJK y de inglés en las respuestas, lo que mejora la calidad percibida en conversaciones multi-turno con usuarios rusohablantes, siempre que el runtime soporte LoRA GGUF sobre la capa de salida.
- Generación de contenido editorial en ruso: para redacción de artículos, documentación o textos de marketing donde la presencia de caracteres CJK o palabras híbridas resulta inaceptable, el adaptador disminuye esos artefactos en un 78,2 % (tramos CJK) y un 48,5 % (palabras híbridas) según las métricas del autor.
- Traducción y localización al ruso: integrado en un pipeline de traducción automática, el adaptador reduce la fuga de inglés en un 41,6 % sobre el conjunto de evaluación de 64K tokens, lo que disminuye la necesidad de postprocesado.
- Chatbot de dominio técnico en ruso: el adaptador mantiene la terminología en ruso y reduce la mezcla de idiomas en respuestas técnicas, aunque el autor advierte de una regresión en tareas de codificación que debe evaluarse en cada despliegue.
- Evaluación de calidad lingüística: el repositorio incluye `benchmark-summary.json` con métricas canónicas y metodología de bootstrap agrupado (100 clústeres × 2000 réplicas, corrección de Holm), útil como referencia para comparar configuraciones de runtime con y sin LoRA.
- Despliegue en entornos con GPU Pascal: el autor documenta operaciones confirmadas en P5000 (prefill de 430,5 t/s, TTFT de 561,9 s a 241.916 tokens, reutilización en caliente del 99,998 %), aunque advierte de que esas cifras no son transferibles a otras GPU.

## Benchmarks y rendimiento

Los datos provienen de `benchmark-summary.json` del repositorio, sobre un holdout de 64K tokens (etapa 3) con línea base de investigación R0 (motor sin LoRA), medido por cada 1000 palabras visibles:

| Metrica | Stock R0 | R3 | Delta [IC 95 %] |
|---|---:|---:|---|
| Tramos CJK | 2,154 | 0,470 | −1,684 [−1,918, −1,456] (−78,2 %) |
| Caracteres CJK | 4,699 | 1,124 | −3,576 [−4,124, −3,043] (−76,1 %) |
| Palabras hibridas | 8,498 | 4,377 | −4,121 [−5,069, −3,240] (−48,5 %) |
| Hibridas confundibles | 5,894 | 3,247 | −2,647 [−3,278, −2,032] (−44,9 %) |
| Fuga de ingles | 91,855 | 53,675 | −38,180 [−55,728, −19,596] (−41,6 %) |
| Limpio y completo (300 por brazo) | 19,67 % | 29,00 % | +9,33 pp [+5,67, +13,33] |

Solo completados limpios: 24,08 % (n=245) → 35,95 % (n=242).

Rendimiento en codificación de agentes y velocidad (A = producción histórica `764223d4…`, B = investigación `41e35800…` sin LoRA, C = B + R3):

| Experimento | Stock | R3 | Veredicto |
|---|---:|---:|---|
| E2E emparejado 16.12, 20×3 | 53/60 | 50/60 | NI no probado (límite inferior −16,667 pp) |
| Ratio mediano E2E C/A | 1,0 | 1,1486 | Límite superior 1,3254 — fallo puntual |
| Tokens de salida | 78.594 | 90.410 | +15,03 % |
| Decodificación | 64,35 t/s | 64,00 t/s | −0,56 % |
| Aceptación DF2 | 54,28 % | 54,04 % | ≈ −0,44 % relativo |

Operaciones confirmadas (od5, 16–17.12.2026, contexto 245.760): arranque en frío cerca del límite con 241.916 tokens, prefill de 430,5 t/s, TTFT de 561,9 s, recuperación 3/3, reutilización en caliente del 99,998 %, soak de 3604 s con 777/777 comprobaciones, VRAM libre mínima de 596 MiB, sin Xid, OOM, NaN ni reinicios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información del repositorio; depende del modelo base Qwen4-35B-A3B y de su cuantización, que no se documenta.
- GPU recomendadas: no disponible; las pruebas del autor se realizaron en una P5000 (Pascal, SM61) con runtime Strata 0.1.75.2.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Strata 0.1.75.2 (ruta verificada, con soporte de LoRA GGUF sobre la capa de salida); no se declara soporte de AutoModel/PEFT ni se recomienda fusionar el adaptador offline.
- Latencia y throughput estimados: decodificación de 64,00 t/s y prefill de 430,5 t/s en el entorno de pruebas del autor (P5000, contexto 245.760); TTFT de 561,9 s en arranque en frío cerca del límite de contexto.
- Requisito de integración: el runtime debe soportar LoRA GGUF sobre la capa de salida y verificar la geometría de la cabeza objetivo (`qwen4exp`, 248.320/2048) junto con el mapeo completo de IDs de token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Russian-Fix-R3 (este adaptador) | No disponible (LoRA rank 1 sobre output head) | No disponible (pruebas a 245.760) | Reducción de CJK −78,2 %, fuga EN −41,6 %, limpio y completo +9,33 pp | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen4-35B-A3B (modelo base) | No disponible | No disponible | Línea base R0 de los benchmarks anteriores | Licencia Qwen | No disponible en la información |
| 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA (adaptador original) | LoRA rank 1 sobre output head | No disponible | Base del adaptador R3 | Apache-2.0 | Hugging Face (upstream) |
| LPFchan v3.1 eu_cyrl | No disponible | No disponible | Origen del adaptador original | No disponible | No disponible |

## Limitaciones y advertencias

- Regresión en codificación no refutada: la calificación de cualificación falló (35/40), el E2E emparejado queda como no probado y el ratio mediano E2E presenta fallo puntual. Las afirmaciones de "cero degradación" y "compatibilidad garantizada" son falsas.
- No probado: MTP × LoRA, caché de conversación de 2 ranuras × LoRA, límite completo de 245.760, saturación de bytes de 32 GiB, estabilidad multi-día, reinicio, otras cuantizaciones y otras GPU o motores.
- `TOKENIZER_MAPPING_UNVERIFIED`: el acoplamiento universal automático no está autorizado sin un mapa completo de IDs de token propio.
- Los números operativos en Pascal (P5000) no son transferibles a otras GPU.
- El adaptador no debe fusionarse offline; requiere un runtime con soporte específico de LoRA GGUF sobre la capa de salida.
- El recuento de parámetros del modelo base está sin verificar y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación y sesgos: no documentados específicamente para el adaptador; se heredan del modelo base.
- Restricciones de licencia: el adaptador es Apache-2.0, pero la licencia de Qwen se aplica a los pesos base; los parches de Strata son MIT.
- El despliegue en el banco de referencia se realizó por decisión del propietario (`OWNER_OVERRIDE_AGENT_E2E`) con las compuertas de codificación y E2E abiertas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/plox99/Qwen4-35B-A3B-Russian-Fix-R3
- Adaptador original (upstream): https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Documentación incluida en el repositorio: `INTEGRATION_HUMAN.md`, `INTEGRATION_AGENT.md`, `BENCHMARKS.md`, `COMPATIBILITY.md`, `PROVENANCE.md`, `PORTING.md`, `benchmark-summary.json`, `SHA256SUMS.txt`
- Licencias: `LICENSE-ADAPTER` (Apache-2.0), `LICENSE-STRATA-PATCHES` (MIT)
