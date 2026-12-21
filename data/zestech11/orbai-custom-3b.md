# zestech11/OrbAI-Custom-3B

## Resumen

OrbAI-Custom-3B es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario zestech11 en Hugging Face. Se trata de un modelo de generacion de texto de 3.086 millones de parametros, derivado de la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y entrenado con las librerias Unsloth y TRL de Hugging Face, segun indica la propia model card.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y esta etiquetado exclusivamente para ingles. Su relevancia es limitada: se trata de un experimento de ajuste fino personal con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica detallada sobre el dataset de entrenamiento ni resultados de evaluacion.

Al estar construido sobre Qwen2.5-3B-Instruct, hereda la arquitectura transformer decoder-only de la familia Qwen2 y su ventana de contexto, aunque el autor no documenta cambios arquitectonicos ni hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero el autor no lo confirma) |
| Tipos de cuantizacion | El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); el repo se distribuye en safetensors (tamano del repo: 6,2 GB) |
| Idiomas soportados | Ingles (segun la etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2. Segun la model card, el entrenamiento se realizo con Unsloth, que el autor describe como "2x faster", junto con la libreria TRL de Hugging Face. El punto de partida fue la variante cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit).

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni innovaciones tecnicas adicionales. Tampoco se especifica si el ajuste fino fue completo o mediante LoRA/QLoRA, aunque el uso de Unsloth y de un modelo base cuantizado en 4 bits sugiere un flujo de entrenamiento eficiente en memoria.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y resolucion de problemas basicos de nivel 3B, segun las capacidades del modelo base.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas para este ajuste).
- Soporte de tool calling / function calling: no documentado por el autor; el modelo base Qwen2.5-Instruct lo soporta, pero no hay confirmacion en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun las etiquetas; el modelo base Qwen2.5 soporta mas idiomas, pero el ajuste se declara solo en ingles.
- Modo de pensamiento (thinking): no disponible; no se mencionan etiquetas think.
- Vision y audio: no soportados.

## Casos de uso

- Prototipado rapido de chatbots en ingles: el modelo puede emplearse para validar flujos conversacionales en entornos de desarrollo gracias a su tamano reducido (3B) y a su formato safetensors compatible con transformers y text-generation-inference.
- Experimentos academicos de fine-tuning: sirve como ejemplo reproducible de ajuste fino con Unsloth y TRL sobre un modelo Qwen2.5-3B cuantizado en 4 bits.
- Generacion de texto en entornos con recursos limitados: al ser un modelo de 3B, puede ejecutarse en GPU consumer con cuantizacion adicional, aunque no hay datos de rendimiento publicados.
- Evaluacion comparativa de ajustes finos personalizados: util para investigadores que quieran medir el impacto de un fine-tuning ligero frente al modelo base Qwen2.5-3B-Instruct.
- Pruebas de integracion con TGI: el modelo incluye la etiqueta text-generation-inference y endpoints_compatible, por lo que puede desplegarse en infraestructura compatible con TGI para pruebas internas.
- Base para nuevos ajustes en cadena: al estar bajo licencia Apache 2.0, puede servir como punto de partida para experimentos posteriores de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 3,09B parametros en fp16 requiere aproximadamente 6,2 GB de VRAM solo para pesos; en cuantizacion 4 bits, alrededor de 2 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPU consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 8 GB o mas en cuantizacion 4 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y, por compatibilidad con Qwen2, potencialmente llama.cpp y Ollama tras conversion a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OrbAI-Custom-3B | 3,09B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct (modelo base) | 3,09B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Meta |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, Google |

La comparativa se basa en datos publicos de los modelos alternativos; para OrbAI-Custom-3B no hay datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- No se documenta el dataset de entrenamiento, por lo que no se pueden evaluar sesgos introducidos por el ajuste fino.
- Riesgo de alucinacion inherente a los modelos de 3B, no cuantificado para este ajuste.
- Idioma limitado al ingles segun las etiquetas del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); no se especifica si los pesos finales del repo estan en precision completa o cuantizados, lo que puede afectar a la calidad de inferencia.
- No hay informacion sobre la longitud de contexto efectiva tras el ajuste fino.
- Ausencia total de benchmarks y de documentacion tecnica detallada: no recomendable para produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/zestech11/OrbAI-Custom-3B
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
