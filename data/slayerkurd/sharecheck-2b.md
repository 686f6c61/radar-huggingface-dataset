# slayerkurd/ShareCheck-2B

## Resumen

ShareCheck 2B es un modelo derivado de Qwen3.5-2B, publicado por el usuario slayerkurd en Hugging Face, especializado en una tarea muy concreta: clasificar los números que aparecen en quejas públicas de reembolso y en borradores de soporte privado, asignándoles un rol de visibilidad (`keep`, `ref` o `hide`) según el contexto. No es un modelo de propósito general, sino un afinado con LoRA (rango 32, alpha 64) sobre el modelo base, fusionado en pesos BF16, que se emplea con decodificación restringida para emitir una etiqueta por cada span numérico detectado de forma determinista.

El problema que aborda es la fuga de datos en textos de atención al cliente: códigos de acceso, identificadores de pago, números de contacto o referencias ajenas que no deberían mostrarse en una publicación pública o en un canal de comercio. El modelo propone una etiqueta por número y deja la decisión final al redactor, sin publicar automáticamente nada. Está pensado para inglés, hindi en Devanagari e hinglish romanizado.

Es relevante por su enfoque de privacidad aplicada y por su tamaño contenido (1.880 millones de parámetros), que permite ejecución local. Sin embargo, sus propios datos de evaluación muestran que aceptar sus sugerencias de forma automática seguiría exponiendo valores privados en 15 borradores públicos y 62 de comercio, por lo que debe usarse exclusivamente como ayuda a la revisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer generativo (derivado de Qwen3.5-2B), adaptado con LoRA rango 32 y fusionado; decodificación restringida para la tarea |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | Inglés (en), hindi (hi), hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se obtiene fusionando un adaptador LoRA de rango 32 con alpha 64 generado mediante Adaption AutoScientist. Se excluye la pila de visión del modelo base, por lo que es estrictamente texto. Los módulos objetivo del adaptador son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento consistió en 1 iteración, 4 épocas, learning rate de 1e-05, schedule coseno y 84 pasos de optimizador.

Los datos de entrenamiento son 3.096 borradores sintéticos generados con asistencia de IA, sin registros reales de clientes. En el piloto, Adaption corrigió 15 etiquetas débiles e introdujo dos errores; solo 38 filas de pares completos y verificados usaron las etiquetas de la plataforma. Se añadieron 144 ejemplos para corregir fallos de ambigüedad y de selección de orden. El JSONL supervisado final tiene SHA-256 `1eeafb0d7c399f083d884bb33ff9b75d6563116dfc4d34b4361b5f2d78341727`. Un hallazgo relevante: los 28 borradores iniciales con cinco números contenían tanto una referencia relevante como otro valor privado, por lo que se añadió una segunda colección de 1.224 borradores pareados (incluyendo 113 excepciones de cinco números) y una evaluación separada con 18 contraejemplos a ese atajo.

La inferencia se realiza con decodificación restringida: el código extrae los spans numéricos con una expresión regular y el modelo emite una etiqueta por cada uno, en orden. La fusión a BF16 cambió 1 de 18 predicciones de diagnóstico; se verificaron las 18 salidas tras recargar los pesos guardados.

## Capacidades

- Clasificación de spans numéricos en textos cortos de quejas y borradores de soporte, asignando uno de tres roles: `keep`, `ref` o `hide`.
- Extracción determinista de números, incluidos precios agrupados con separadores (`1,299`, `1.299`).
- Soporte multilingüe limitado a inglés, hindi en Devanagari e hinglish romanizado.
- Generación de texto subyacente (modelo causal), aunque en la práctica se usa con decodificación restringida para la tarea de etiquetado.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think desactivadas en el ejemplo de inferencia).
- No identifica nombres, direcciones de correo, todos los detalles de pago, números escritos con palabras ni todas las convenciones de puntuación.

## Casos de uso

- Revisión previa a la publicación de quejas de reembolso: el modelo etiqueta cada número del texto para que el redactor decida qué ocultar antes de publicar en un foro o red social de consumidores.
- Borradores de soporte para comercios: distingue la referencia de pedido o ticket (`ref`) que el comercio sí debe ver de códigos de acceso o identificadores de pago que deben ocultarse (`hide`).
- Moderación asistida en plataformas de atención al cliente: se integra como paso de previsualización que resalta números potencialmente sensibles antes de que un agente envíe un mensaje.
- Formación de agentes de soporte: sirve como ejemplo didáctico de qué datos numéricos son seguros en cada canal, mostrando las tres categorías de rol.
- Investigación sobre privacidad en texto: útil como caso de estudio de clasificación de entidades numéricas con datos sintéticos y evaluación de atajos.
- Filtrado en pipelines de datos: puede emplearse para marcar borradores que contengan identificadores antes de almacenarlos o exportarlos, siempre con revisión humana posterior.
- Prototipado local en entornos con requisitos de privacidad: al ejecutarse en local con safetensors y transformers, permite probar el flujo sin enviar textos a servicios externos.

## Benchmarks y rendimiento

| Evaluación | ShareCheck 2B | Qwen3.5-2B (base) |
|---|---|---|
| Borradores con todos los roles correctos (192 borradores sintéticos retenidos) | 116 | 20 |
| Mejora absoluta | +50,00 puntos porcentuales | — |
| Borradores públicos con valor privado expuesto al aceptar automáticamente | 15 | No disponible |
| Borradores de comercio con valor privado expuesto al aceptar automáticamente | 62 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación es sintética, con familias de plantillas repetidas y sin validación humana independiente ni en despliegue real.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 4 GB para los pesos (1.880 millones de parámetros × 2 bytes), más overhead de activaciones y tokenizer; con cuantización a 8 bits bajaría a unos 2 GB y a 4 bits a unos 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; en 4-6 GB requeriría cuantización.
- Opciones de despliegue: transformers con safetensors (método documentado por el autor); llama.cpp, Ollama o vLLM no están documentados para este modelo, pero al ser un transformer estándar podrían adaptarse convirtiendo los pesos.
- Latencia y throughput: no disponibles. El autor menciona que la extracción de números y el renderizado son deterministas y que la tarea del modelo es solo la selección de rol.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShareCheck 2B | 1.880 M | No disponible | Clasificación de roles numéricos en quejas | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-2B (base) | ~2.000 M | No disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Modelos de clasificación de entidades (NER) genéricos | Variable | Variable | Detección de entidades, no roles de visibilidad | Variable | Variable |

La comparación directa con alternativas específicas no está disponible en la información proporcionada. El modelo base Qwen3.5-2B es el referente inmediato: ShareCheck lo supera en la tarea concreta (+50 puntos porcentuales en borradores con todos los roles correctos) a costa de perder generalidad.

## Limitaciones y advertencias

- Aceptar automáticamente las sugerencias expone valores privados en 15 borradores públicos y 62 de comercio según la propia evaluación del autor; nunca debe publicarse el resultado sin revisión humana.
- El modelo puede exponer códigos, números de otras personas o identificadores, y también ocultar información útil.
- No identifica nombres, direcciones de correo, todos los detalles de pago, números escritos con palabras ni todas las convenciones de puntuación.
- No puede autenticar al destinatario de un mensaje.
- Al ser un modelo generativo usado con decodificación restringida, una respuesta sin restricciones puede no seguir la política de etiquetado.
- La evaluación es sintética, con plantillas repetidas y sin validación humana independiente ni en despliegue real; los recuentos no establecen fiabilidad en el mundo real.
- Riesgo de alucinación inherente al modelo base generativo, mitigado parcialmente por la decodificación restringida.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de exactitud; el uso en producción requiere validación propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slayerkurd/ShareCheck-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Demo offline (HTML): https://huggingface.co/slayerkurd/ShareCheck-2B/resolve/main/ShareCheck.html?download=true
- Evaluación con 135 pares: https://huggingface.co/slayerkurd/ShareCheck-2B/resolve/main/Results.html?download=true
- Código fuente y tests: https://huggingface.co/slayerkurd/ShareCheck-2B/resolve/main/ShareCheck-source.zip?download=true
