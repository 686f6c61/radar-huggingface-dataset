# takemehome/gemma4-e2b-ko-ja-lora-GGUF

## Resumen

`takemehome/gemma4-e2b-ko-ja-lora-GGUF` es un modelo de traducción conversacional derivado de `google/gemma-4-E2B-it` mediante un ajuste fino con LoRA (r=16, 1 época, ~19.500 pares) orientado a la traducción entre coreano, japonés e inglés. El adaptador se ha fusionado con el modelo base y se distribuye cuantizado en un único archivo GGUF Q4_K_M de aproximadamente 3,2 GB, pensado para ejecutarse en llama.cpp y llama.rn en dispositivos móviles.

El objetivo declarado por el autor es servir como traductor offline para teléfonos, con especial énfasis en el par coreano-japonés en contextos conversacionales y de viaje. La evaluación reportada sobre 300 frases de viaje con la métrica chrF muestra mejoras de 55,5 a 58,0 en JA→KO y de 53,8 a 57,7 en KO→JA frente al modelo base en la misma cuantización Q4_K_M.

Su relevancia radica en que empaqueta un ajuste específico de traducción en un formato listo para inferencia local sin GPU dedicada, con licencia Apache-2.0 y soporte de tres idiomas (ko, ja, en), lo que facilita su integración en aplicaciones móviles sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E2B-it`); adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Coreano (ko), japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de ~3,2 GB; tamaño del repo 3,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 en su variante instruct. Sobre él se aplicó un ajuste fino con LoRA de rango 16 durante una época, entrenado con Unsloth sobre aproximadamente 19.500 pares de traducción y utilizando el system prompt propio de la aplicación del autor. Posteriormente, el adaptador se fusionó con los pesos base y el resultado se convirtió a GGUF con llama.cpp (build b13151) en cuantización Q4_K_M.

Los datos de entrenamiento combinan frases fuente de Tatoeba (licencia CC BY 2.0 FR) y de la Wikipedia en japonés (CC BY-SA 4.0). Las traducciones de referencia se generaron con Gemini, y el conjunto de jerga y ambigüedad fue revisado manualmente. No se especifica el número total de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO más allá del ajuste instruct heredado del modelo base.

## Capacidades

- Traducción conversacional entre coreano y japonés, con inglés como idioma adicional.
- Generación de texto en modo conversacional (etiqueta `conversational` en el repo).
- Ejecución offline en dispositivos móviles mediante llama.cpp y llama.rn.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Procesamiento línea por línea recomendado para textos largos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traductor de viaje offline en móvil: el modelo se integra en una app con llama.rn y traduce frases sueltas coreano-japonés sin conexión, aprovechando el tamaño reducido del GGUF Q4_K_M (~3,2 GB) y las mejoras medidas en chrF sobre el modelo base.
- Atención en comercios y transporte en Corea y Japón: traducción bidireccional de diálogos breves entre cliente y personal, con el inglés como puente cuando ninguno de los dos habla el idioma del otro.
- Subtitulado o chat en vivo de baja latencia: al ejecutarse localmente en el dispositivo, evita el envío de conversaciones a servicios en la nube y reduce la latencia de ida y vuelta.
- Traducción de reseñas y mensajes de usuario: procesando cada mensaje como una línea independiente, el modelo traduce textos cortos de apps o foros manteniendo el registro conversacional del ajuste.
- Prototipado de pipelines de traducción con llama.cpp: sirve como punto de partida para evaluar calidad KO↔JA en entornos sin GPU y comparar contra el modelo base en la misma cuantización.
- Asistencia a la lectura de contenido japonés para hablantes de coreano (y viceversa): traducción de titulares, notificaciones y mensajes cortos en el dispositivo, con la advertencia de introducir el texto línea por línea.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre 300 frases de viaje con la métrica chrF, comparando el modelo ajustado frente al modelo base en Q4_K_M:

| Direccion | Base Q4_K_M | Modelo ajustado | Mejora |
|---|---|---|---|
| JA → KO | 55,5 | 58,0 | +2,5 |
| KO → JA | 53,8 | 57,7 | +3,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 3,2 GB para cargar el archivo GGUF Q4_K_M, más el overhead de la aplicación (llama.cpp o llama.rn).
- GPU recomendadas: no se especifican; el formato GGUF Q4_K_M está pensado para ejecución en CPU y en GPU de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores), así como en móviles de gama media-alta con suficiente RAM.
- Opciones de despliegue: llama.cpp (build b13151 o superior), llama.rn para aplicaciones móviles y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `takemehome/gemma4-e2b-ko-ja-lora-GGUF` | No disponible | No disponible | chrF JA→KO 58,0; KO→JA 57,7 (300 frases de viaje) | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| `google/gemma-4-E2B-it` (base) | No disponible | No disponible | chrF JA→KO 55,5; KO→JA 53,8 (misma evaluación) | Apache-2.0 | Pesos originales y GGUF en Hugging Face |
| Otros traductores especializados ko-ja | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la información disponible alternativas comparables de traducción ko-ja en formato GGUF para móvil.

## Limitaciones y advertencias

- Riesgo de alucinación y omisión de líneas: el autor advierte que, si se introducen párrafos multilínea en un único prompt, el modelo puede perder líneas; se recomienda entrada línea por línea.
- Contexto y longitud: no se documenta la longitud de contexto del modelo base ni el comportamiento con textos largos.
- Idiomas: el ajuste está orientado a ko, ja y en; el rendimiento en otros idiomas no está evaluado.
- Datos de entrenamiento: las traducciones de referencia se generaron con Gemini y solo el conjunto de jerga y ambigüedad se revisó manualmente, por lo que pueden heredarse sesgos o errores del generador.
- Licencia: Apache-2.0 permite uso comercial, pero las frases fuente de Tatoeba (CC BY 2.0 FR) y de Wikipedia en japonés (CC BY-SA 4.0) requieren atribución; conviene revisar las obligaciones de la licencia CC BY-SA si se redistribuyen derivados de esos datos.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente de las métricas reportadas.
- Tamaño de parámetros no verificado: el recuento de parámetros del repo no está confirmado, por lo que las estimaciones de recursos deben tomarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/takemehome/gemma4-e2b-ko-ja-lora-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Tatoeba (datos fuente): https://tatoeba.org
