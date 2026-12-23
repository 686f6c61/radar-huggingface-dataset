# oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF

## Resumen

Qwen3.8-27B-DFlash2-Kapitsa-GGUF es un modelo borrador (draft model) para decodificación especulativa sobre Qwen3.8 27B, distribuido en formato GGUF para llama.cpp. El repositorio lo publica el usuario oneiron-dev, que ha convertido a GGUF el drafter Kapitsa de nace-ai (originalmente `nace-ai/Qwen3.8-27B-DFlash2-Kapitsa`). No es un modelo generativo independiente: su función es proponer los próximos tokens que Qwen3.8 27B verifica en un solo paso y conserva si coinciden.

El interés práctico reside en la aceleración de inferencia: según las mediciones del autor en una RTX 4090 con un solo usuario, 80 prompts de MT-Bench y decodificación greedy, la velocidad pasa de 49,55 tokens/s (Qwen3.8 27B solo) a 142,64 tokens/s con el drafter, un factor de 2,88x. Con muestreo activado el factor baja a 2,51x sobre 16 prompts. El drafter propone hasta 15 tokens por paso (`--spec-draft-n-max 15`).

El modelo pesa 1.924.404.480 parámetros (metadatos del Hub) y el repositorio ocupa 6,7 GB. Está licenciado bajo Apache 2.0 y solo está etiquetado para inglés. Es relevante porque permite mejorar el throughput de Qwen3.8 27B en hardware de consumo sin cambiar el modelo principal, aunque a costa de ~19,8 GB de VRAM combinados en el test del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (drafter) para decodificación especulativa DFlash2; arquitectura base no detallada en la información disponible |
| Parametros totales | 1.924.404.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de ejemplo usa `-c 4096` para el modelo principal) |
| Tipos de cuantizacion | GGUF; el archivo de ejemplo es `q4mix-d2t96k-hQ4_0` (mezcla Q4 con salida hQ4_0); existe también una variante de vocabulario completo |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa del tipo DFlash2, pensado para ejecutarse junto a Qwen3.8 27B. En cada paso propone hasta 15 tokens candidatos; el modelo principal los verifica en una sola pasada y conserva el prefijo coincidente. La arquitectura interna del drafter (capas, atención, dimensiones) no se detalla en la información disponible.

El autor indica que el drafter es la conversión a GGUF del modelo Kapitsa de nace-ai, no un entrenamiento propio. No se publican datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO. Se menciona que el archivo de ejemplo usa una lista recortada de tokens para proponer candidatos (los tokens raros fuera de la lista los escribe Qwen directamente), y que el repositorio incluye una variante de vocabulario completo, más grande, que midió 2,80x frente a los 2,88x de la variante recortada.

## Capacidades

- Decodificación especulativa: propone hasta 15 tokens por paso que Qwen3.8 27B verifica conjuntamente.
- Aceleración de inferencia en llama.cpp mediante `--spec-type draft-dflash2`.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Uso conversacional como parte del pipeline con el modelo principal.
- No es un modelo autónomo: no genera texto por sí solo ni funciona con modelos distintos de Qwen3.8 27B.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento propias del drafter.

## Casos de uso

- Aceleración de inferencia local de Qwen3.8 27B en una GPU de 24 GB: el drafter se carga junto al modelo principal y eleva la velocidad de 49,55 a 142,64 tokens/s en el benchmark del autor, útil para uso interactivo de un solo usuario.
- Razonamiento matemático y extracción de datos: el autor recomienda Kapitsa específicamente para cargas de matemáticas y extracción, donde obtuvo mejores resultados que el drafter alternativo RedHatAI.
- Servicio de chat de un solo usuario en llama-server: se lanza con `-hf unsloth/Qwen3.8-27B-GGUF:UD-Q4_K_M -hfd oneiron-dev/Qwen3.8-27B-Kapitsa-DFlash2-GGUF` y el flag `--spec-type draft-dflash2`.
- Evaluación de pipelines de decodificación especulativa: sirve como banco de pruebas para medir el impacto de DFlash2 en latencia y throughput con decodificación greedy o con muestreo.
- Integración en entornos con API compatible con endpoints: al estar marcado como `endpoints_compatible`, puede desplegarse detrás de servidores que expongan la API de llama.cpp.
- Procesamiento por lotes de prompts cortos en inglés: con contexto limitado a 4096 tokens en la configuración de ejemplo, encaja en tareas de generación breve donde la aceleración por token es el cuello de botella.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad Qwen3.8 27B solo | 49,55 tokens/s |
| Velocidad con Kapitsa DFlash2 | 142,64 tokens/s |
| Aceleración (greedy) | 2,88x |
| Aceleración (muestreo, 16 prompts) | 2,51x |
| Aceleración con archivo de vocabulario completo | 2,80x |
| Hardware del test | RTX 4090, un usuario, 80 prompts MT-Bench, greedy |
| Memoria GPU combinada | ~19,8 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son exclusivamente de velocidad de decodificación.

## Requisitos de hardware

- VRAM estimada: ~19,8 GB en total para Qwen3.8 27B (UD-Q4_K_M) más el drafter, según el test del autor.
- GPU recomendadas: RTX 4090 (24 GB) es la tarjeta usada en las mediciones; en una tarjeta de 24 GB el drafter deja poco margen para contextos largos.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB, pero con contexto reducido; para contextos largos el autor sugiere ejecutar Qwen sin drafter o usar el drafter RedHatAI, que consume menos memoria.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte para `--spec-type draft-dflash2`; el repositorio es GGUF y está etiquetado como `llama.cpp`.
- Latencia y throughput: 142,64 tokens/s con el drafter frente a 49,55 tokens/s sin él en el benchmark del autor (RTX 4090, greedy, 80 prompts MT-Bench).
- Nota de escalado: la decodificación especulativa suele beneficiar al usuario único; para servir a varios usuarios puede ser más rápido usar decodificación por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-Kapitsa-GGUF (este) | 1.924.404.480 | no disponible | 2,88x sobre Qwen3.8 27B (greedy, RTX 4090) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.8-27B-RedHatAI-DFlash2-GGUF | no disponible | no disponible | Más rápido en conjunto y con menos VRAM según el autor (mediciones separadas, no lado a lado) | no disponible | GGUF en Hugging Face (oneiron-dev) |
| nace-ai/Qwen3.8-27B-DFlash2-Kapitsa | no disponible | no disponible | Modelo original del que deriva esta conversión | no disponible | Hugging Face (nace-ai) |
| Qwen3.8 27B (modelo principal, sin drafter) | 27B (según nombre) | no disponible | 49,55 tokens/s en el mismo test | no disponible | GGUF en unsloth/Qwen3.8-27B-GGUF |

## Limitaciones y advertencias

- Solo funciona con Qwen3.8 27B; no es compatible con otros modelos.
- En una GPU de 24 GB deja poco espacio para contextos largos; para contextos extensos conviene prescindir del drafter o usar la variante RedHatAI.
- La verificación de varios tokens a la vez puede alterar empates cercanos entre tokens, de modo que el texto generado puede diferir del que produciría Qwen3.8 27B solo, incluso con decodificación greedy. El autor reprodujo 32 prompts con cambios y todos eran empates cercanos.
- El archivo de ejemplo usa una lista recortada de tokens; en texto con muchos tokens raros la aceleración disminuye. La variante de vocabulario completo es más grande y midió 2,80x.
- La aceleración medida (2,88x) corresponde a los ajustes del benchmark, no a los valores por defecto del servidor.
- La decodificación especulativa beneficia principalmente al usuario único; con varios usuarios puede ser preferible la decodificación por lotes.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias del drafter; el modelo solo está etiquetado para inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo principal Qwen3.8 27B tiene su propia licencia que debe verificarse por separado.
- Requiere una compilación de llama.cpp que incluya `--spec-type draft-dflash2`.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter original (nace-ai): https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
- Drafter alternativo RedHatAI (GGUF): https://huggingface.co/oneiron-dev/Qwen3.8-27B-RedHatAI-DFlash2-GGUF
- GGUF del modelo principal (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.8-27B-Kapitsa-DFlash2-GGUF/resolve/main/oneiron-release.json
