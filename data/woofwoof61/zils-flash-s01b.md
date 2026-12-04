# woofwoof61/zils-flash-s01b

## Resumen

Zils-flash-s01b es un modelo de 9.409.813.744 parámetros publicado por el usuario woofwoof61 en Hugging Face bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de un "body" (cuerpo) de pesos sin modificar procedente de t-tech/T-Decision-1-9B, que a su vez es un fine-tune de Qwen/Qwen3.5-9B. La model card indica explícitamente que los pesos de lenguaje y visión son idénticos a los del modelo base y que no se incluye la capa de lectura (readout) original.

El propósito declarado es servir como cuerpo de una "soup" para el pool d3-flash de la subnet 127 de Zils. El pool ejecuta cada cuerpo con su propia capa de respuesta fijada, por lo que este repositorio proporciona únicamente el tronco del modelo. Es relevante como pieza de infraestructura para ese ecosistema concreto, no como modelo autónomo listo para inferencia estándar.

Al carecer de readout, el modelo no es directamente utilizable como generador de texto sin emparejarlo con la capa de respuesta correspondiente del pool. La información pública disponible es mínima: no hay pipeline declarado, idiomas no especificados y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B vía T-Decision-1-9B); detalles no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros, del que T-Decision-1-9B es un fine-tune y del que este repositorio copia los pesos de lenguaje y visión sin cambios. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias en cualquiera de las etapas de la cadena.

El autor no ha realizado ningún entrenamiento adicional: el repositorio es un "body" para el pool d3-flash de la subnet 127 de Zils. La innovación técnica, si la hay, reside en el esquema del pool, que separa el tronco del modelo de la capa de lectura y ejecuta cada cuerpo con su propia capa de respuesta fijada. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento explícitos.

## Capacidades

- Generación de texto y razonamiento: heredadas del tronco Qwen3.5-9B, aunque no utilizables directamente sin la capa de lectura del pool.
- Procesamiento de visión: la model card menciona pesos de visión incluidos en el cuerpo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo de pensamiento (etiquetas think): no disponible.
- Audio: no disponible.

## Casos de uso

- Participación en el pool d3-flash de la subnet 127 de Zils: el uso previsto es servir como cuerpo candidato que el pool empareja con su capa de respuesta fijada para evaluar o combinar respuestas.
- Investigación sobre model soups: permite estudiar cómo se comporta un tronco de 9,4B sin readout propio al combinarse con cabezas ajenas.
- Experimentación con separación tronco-cabeza: útil para analizar el impacto de distintas capas de lectura sobre un mismo cuerpo de pesos congelado.
- Reproducción de la cadena Qwen3.5-9B → T-Decision-1-9B → zils-flash-s01b: sirve para verificar la integridad de pesos en fine-tunes encadenados.
- Base para fine-tuning posterior: al estar en safetensors y bajo Apache-2.0, puede reutilizarse como inicialización de un ajuste propio si se añade una cabeza de lenguaje.
- Auditoría de licencias y atribución: el repositorio incluye LICENSE y NOTICE, útil como ejemplo de propagación de atribución en derivados de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 9,5-10 GB; en 4 bits: alrededor de 5-6 GB (estimaciones teóricas, no verificadas para este repositorio).
- GPU recomendadas para precisión completa: A100 40 GB, H100, L40S o RTX 4090 (24 GB, justo para pesos más overhead).
- GPU de consumo: cabe en RTX 4090 en bf16 con contexto moderado; en RTX 3090/4080 requiere cuantización para contextos largos.
- Opciones de despliegue: al carecer de readout, no es desplegable directamente en vLLM, llama.cpp, Ollama o TGI sin añadir una capa de respuesta compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-flash-s01b | 9,41B | no disponible | Apache-2.0 | Hugging Face, sin readout |
| t-tech/T-Decision-1-9B (base) | ~9B | no disponible | Apache-2.0 | Hugging Face, modelo completo |
| Qwen/Qwen3.5-9B (raíz) | ~9B | no disponible | Apache-2.0 | Hugging Face, modelo completo |

La diferencia clave frente a sus antecesores es que zils-flash-s01b omite la capa de lectura, por lo que no es funcional de forma autónoma. En parámetros y licencia es equivalente a T-Decision-1-9B; el rendimiento comparado no puede evaluarse sin benchmarks publicados.

## Limitaciones y advertencias

- No incluye la capa de lectura (readout): no genera texto por sí solo sin emparejarlo con la capa de respuesta del pool d3-flash.
- Sesgos conocidos: no documentados; al heredar pesos de Qwen3.5-9B, arrastra los sesgos de su dataset original, no especificado.
- Riesgo de alucinación: no evaluado para este repositorio; aplicable el del modelo raíz, sin datos públicos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero exige mantener LICENSE y NOTICE con la atribución a los autores originales.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.
- Fecha de creación registrada como 2026-12-01, posterior a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.
- Uso en producción no recomendado sin una evaluación propia del emparejamiento tronco-cabeza.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-flash-s01b
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-9B
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del modelo base citada: a034d52dd1010cdbb832b83f3d8e8332d4025b38
