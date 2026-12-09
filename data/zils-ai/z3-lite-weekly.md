# zils-ai/z3-lite-weekly

## Resumen

z3-lite-weekly es un "model soup" semanal publicado por zils-ai: un promedio plano de pesos de dos cuerpos de modelo entrenados y publicados por mineros en el marco del proyecto zils. No es un modelo conversacional ni un release de producto; es una base de minería que los mineros usan como punto de partida para entrenar la semana siguiente. El modelo se etiqueta como decision-model y feature-extraction, no como generador de texto.

El repositorio aloja una etiqueta por semana (la versión actual corresponde a 2026-w50, si bien la model card indica que el juez conservó el soup de 2026-w49 con los mismos pesos). Cada semana el validador selecciona, sobre un conjunto privado y sellado, el promedio de pesos que mejor rinde; el hash del soup permite verificar la integridad de la descarga.

Técnicamente es un transformer de aproximadamente 853 millones de parámetros (852.985.920 según safetensors), derivado de la familia qwen3_5 según los tags, empaquetado con código propio (custom_code) y pesos en safetensors. Su relevancia es acotada: sirve como ingrediente verificable dentro del ecosistema zils, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags), empaquetado con custom_code |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo es un promedio plano de pesos (model soup) de dos cuerpos: joamCriff123/zils-lite-l1125a (commit c1fbdb0) y joamCriff123/zils-lite-l1123q (commit ee390fb). No hay entrenamiento adicional por parte del validador: la selección se hace sobre un conjunto privado y sellado, y el resultado se publica con un hash de soup (`a3a33d6d5f521e4ecf64bc0546075bee705658726277d5f099c4cdfcfd719459`) y una temperatura ajustada de 0,891250938133746 que se guarda en los metadatos.

Los tags indican la familia qwen3_5 y el uso de código propio (custom_code), por lo que la carga requiere confiar en la implementación del repositorio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los cuerpos originales. Cada ingrediente mantiene su propia licencia permisiva (Apache-2.0, MIT o BSD), requisito que el validador exige a todos los cuerpos.

## Capacidades

- Extracción de características (feature-extraction): es el pipeline declarado en Hugging Face.
- Modelo de decisión (decision-model): orientado a tareas de selección o puntuación dentro del marco zils, no a generación abierta.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Minería semanal en zils: los mineros descargan la base con `zils-miner weekly-base --pool d3-lite` y entrenan a partir de ella; el hash del soup permite verificar que la base es la publicada por el validador.
- Verificación de integridad de pesos: el hash `zils.soup.soup_hash` y la temperatura en metadatos permiten auditar que un despliegue coincide con el soup seleccionado.
- Reproducción de la selección del validador: con los dos ingredientes y sus commits se puede reconstruir el promedio y comparar con el conjunto sellado.
- Investigación sobre model soups: sirve como ejemplo reproducible de promedio plano de pesos con temperatura ajustada y criterio de selección documentado.
- Extracción de características en pipelines internos: al declarar feature-extraction, puede usarse para obtener representaciones vectoriales, aunque sin documentación de contexto ni idiomas.
- Punto de partida para experimentos de ajuste fino: al ser una base de minería, es adecuado para estudiar cómo afecta el punto de partida al rendimiento semanal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que el juez seleccionó el soup sobre un conjunto privado y sellado, sin cifras públicas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,4 GB (853 M parámetros × 4 bytes); en fp16/bf16, unos 1,7 GB; en int8, unos 0,85 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por custom_code); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| z3-lite-weekly | 853 M | No disponible | Apache-2.0 | Hugging Face, etiqueta semanal |
| Qwen3 0.6B (referencia de familia) | 0,6 B | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen3 1.7B (referencia de familia) | 1,7 B | No disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparación es aproximada: z3-lite-weekly no es un release de producto y no publica benchmarks, por lo que no puede compararse en rendimiento con los modelos de la familia Qwen3.

## Limitaciones y advertencias

- No es un release de z3-lite: la model card indica explícitamente que el entrenamiento y el servicio de clientes permanecen en el modelo publicado.
- Es una base de minería semanal, no un modelo de propósito general; su uso fuera del marco zils no está documentado.
- Requiere `trust_remote_code=True` por el uso de custom_code, lo que implica ejecutar código del repositorio.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma.
- La licencia Apache-2.0 permite uso comercial, pero cada ingrediente conserva su propia licencia permisiva; conviene revisar los repositorios de origen.
- El conjunto de selección es privado y sellado, por lo que el rendimiento no es verificable de forma independiente.
- El repositorio se actualiza semanalmente; `main` apunta a la última semana, lo que puede romper reproducibilidad si no se fija una etiqueta concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zils-ai/z3-lite-weekly
- Ingrediente 1: https://huggingface.co/joamCriff123/zils-lite-l1125a/tree/c1fbdb0d84486356bf6094749d17c06255b5ef71
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-lite-l1123q/tree/ee390fb1ac176ed3f8594e1174d7d839dddc20ad
