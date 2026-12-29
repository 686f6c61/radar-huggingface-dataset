# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_final

## Resumen

Llama-3.1-8B-twinpath-14b8b-merge-tp_final es el checkpoint final (`tp_final`) de una ejecución TwinPath en la que se destila conocimiento desde un profesor Qwen2.5-14B-Instruct (revisión `cf98f3b3bbb4`) hacia un estudiante de 8.000 millones de parámetros, `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (revisión `0deaf1b0b334`). El autor del repositorio es `vukien2301` y el modelo se publica con la librería transformers y pesos completos en bfloat16.

El experimento combina fusión de pesos con entrenamiento por preferencias: TwinPath suma los cambios de la ruta de pares y de la ruta de tokens al estudiante SFT y después aplica preferencia sobre las respuestas del propio modelo fusionado, rankeadas por el profesor. Los pesos finales aplicados son `pair_teacher` × 1, `tp_main` × 0.125 y `tp_kd` × 0.125, seleccionados sobre preguntas de desarrollo.

Su relevancia es metodológica: documenta una receta reproducible de destilación cross-tokenizer (Qwen2.5 como profesor, Llama-3.1 como estudiante) y optimización por preferencias con prompts procedentes de `HuggingFaceH4/ultrafeedback_binarized`. No es un modelo con evaluación pública extensa; el interés está en la técnica de fusión y en el repositorio de la receta (`training.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 (derivada de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base derivado de Llama 3.1 usa 131.072 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; el autor indica que el uso se rige por la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de Meta Llama |
| Formato de pesos | safetensors (bfloat16), con tokenizer incluido |

## Arquitectura y entrenamiento

El modelo parte del estudiante SFT `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`, de arquitectura Llama 3.1, con 8.030.261.248 parámetros. Sobre esa base, TwinPath añade los cambios obtenidos por dos rutas: la ruta de pares (`pair_teacher`, con peso 1) y la ruta de tokens, desdoblada en `tp_main` y `tp_kd`, ambas con peso 0.125. El profesor empleado en la destilación es `Qwen/Qwen2.5-14B-Instruct`, lo que implica un proceso de destilación con tokenizadores distintos (cross-tokenizer), uno de los rasgos diferenciadores de la receta.

Tras la fusión, la ejecución `14b8b-merge` (semilla de entrenamiento 0) aplica un entrenamiento por preferencias sobre las respuestas generadas por el propio modelo fusionado, rankeadas por el profesor Qwen2.5-14B. Los prompts de preferencia provienen de `HuggingFaceH4/ultrafeedback_binarized`. La receta completa de pesos fusionados se documenta en `training.json` dentro del repositorio. No consta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO con detalle adicional al descrito.

## Capacidades

- Generación de texto conversacional en inglés como comportamiento esperado por el dataset de preferencias empleado.
- Destilación de comportamiento de un modelo de 14B a uno de 8B mediante fusión de cambios y optimización por preferencias.
- Capacidad multilingüe: no confirmada en la información disponible, aunque hereda el soporte idiomático del modelo base Llama 3.1.
- Soporte de tool calling / function calling: no confirmado en la información disponible; depende de las capacidades del base SFT.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Investigación en destilación cross-tokenizer: usar el modelo y su `training.json` como punto de partida reproducible para estudiar cómo transferir comportamiento desde un profesor Qwen2.5-14B a un estudiante Llama-3.1-8B con tokenizadores distintos.
- Evaluación de fusión de pesos por rutas: comparar `pair_teacher`, `tp_main` y `tp_kd` a distintos pesos sobre preguntas de desarrollo para analizar la contribución de cada ruta.
- Base para fine-tuning adicional en inglés: al ser un checkpoint de 8B en bfloat16 con tokenizer incluido, se puede usar como punto de partida de ajuste supervisado o DPO en tareas de conversación.
- Investigación en optimización por preferencias: sirve para reproducir el esquema de preferencias con respuestas del propio modelo rankeadas por un profesor más grande.
- Despliegue experimental en entornos de laboratorio: compatible con transformers y con la librería de text-generation-inference según los tags del repositorio.
- Estudio de pistas de razonamiento destiladas: si el base SFT conserva etiquetas think, el estudiante puede mantener ese comportamiento, aunque la model card no lo detalla; no se puede afirmar sin evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16 GB solo para pesos (8.030 M parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en FP16: aproximadamente 16 GB para pesos.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB, con las limitaciones asociadas a no haber publicado receta de cuantización.
- VRAM estimada en cuantización de 4 bits: alrededor de 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 80 GB para inferencia en bfloat16 con contexto largo; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 con secuencias de longitud moderada.
- Compatibilidad con tarjetas de consumo: cabe en RTX 4090 y A6000 en bfloat16; en GPU de 8-12 GB con cuantización, si se generan pesos cuantizados (no incluidos en el repositorio).
- Opciones de despliegue: transformers (soporte garantizado), text-generation-inference (según tags del repositorio); vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-twinpath-14b8b-merge-tp_final | 8.030 M | no disponible | sin benchmarks publicados | no disponible (heredada de base y Meta Llama) | Hugging Face, 0 descargas |
| Qwen2.5-14B-Instruct (profesor) | 14B | no disponible | no disponible aquí | no disponible en la información proporcionada | Repositorio oficial Qwen |
| xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (base) | 8.030 M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se publican benchmarks; cualquier afirmación sobre rendimiento frente al base o al profesor es especulativa.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria ni evidencia de uso en producción.
- La licencia no está declarada en el repositorio; el autor remite a la de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y a la licencia de Meta Llama, lo que exige verificar condiciones de uso comercial antes de desplegar.
- Riesgo de alucinación y de sesgos heredados: no evaluado.
- Al proceder de destilación cross-tokenizer, pueden aparecer artefactos en la tokenización de idiomas distintos del inglés.
- No se detalla la longitud de contexto efectiva; se asume la del base, sin confirmar.
- El entrenamiento de preferencias usa `ultrafeedback_binarized` y respuestas rankeadas por el profesor; el modelo puede sobreajustar estilo al ranking del profesor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_final
- Modelo base SFT: https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Meta Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B
