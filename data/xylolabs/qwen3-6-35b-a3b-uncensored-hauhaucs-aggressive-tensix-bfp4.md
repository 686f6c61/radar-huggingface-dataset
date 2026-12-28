# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 es una cuantización en coma flotante por bloques (`bfloat4_b`) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, a su vez derivado de Qwen/Qwen3.6-35B-A3B. El objetivo de esta versión es ejecutar el modelo sobre NPUs Tensix de Tenstorrent (Blackhole/Wormhole) mediante el stack `tt-metal`/`ttnn`, reduciendo el peso empaquetado a 20,991 GB frente a los 69,32 GB del checkpoint de referencia dequantizado en BF16.

La arquitectura subyacente es `qwen3_5_moe`, un transformer con mezcla de expertos (MoE, indicado por el sufijo A3B) que combina atención con capas Gated DeltaNet. El autor describe el modelo como "uncensored", es decir, una variante del checkpoint base con los mecanismos de rechazo reducidos o eliminados. La model card declara compatibilidad con `transformers` y un pipeline de `text-generation`.

La relevancia actual radica en dos frentes: por un lado, las cuantizaciones de 4 bits por bloques que permiten desplegar modelos MoE grandes en hardware de borde o aceleradores especializados; por otro, el soporte experimental de Tenstorrent dentro de ecosistemas como `transformers`. El repo tiene 1.050 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`), con atención, Gated DeltaNet, expertos enrutados y expertos compartidos |
| Parametros totales | No verificados (el nombre del modelo indica 35B-A3B; no se infiere del claim sin verificar) |
| Parametros activos | No verificados (nombre indica A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating-point); `bf16` en gates de expertos compartidos, `lm_head`, embeddings y norms; referencia dequantizada `Q8_K_P` |
| Idiomas soportados | No disponible (los benchmarks de fidelidad cuantitativa se hicieron sobre texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | 42 shards BF16 safetensors; tamaño empaquetado `bfloat4_b` de 20,991 GB; repo total 69,32 GB |
| Tamaño de contexto nativo | No disponible |
| Pipeline | `text-generation` (sin torre de visión ni capa MTP) |
| Hardware objetivo | NPUs Tensix de Tenstorrent (`tt-metal`, `ttnn`); también utilizable con `transformers` estándar |

## Arquitectura y entrenamiento

El modelo es una cuantización de `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`, que a su vez parte de `Qwen/Qwen3.6-35B-A3B`. La arquitectura es `qwen3_5_moe`: un transformer MoE que combina atención convencional, capas Gated DeltaNet (un mecanismo híbrido con estado recurrente) y bloques de expertos enrutados junto con expertos compartidos. La model card indica que la cuantización se aplicó en atención, Gated DeltaNet, expertos enrutados y expertos compartidos, mientras que los gates de los expertos compartidos, `lm_head`, embeddings y norms permanecen en `bf16`. El mapa por proyección está en `quant4.json`.

El esquema de cuantización es block floating-point de 4 bits (`bfloat4_b`), orientado a los formatos nativos de Tenstorrent. Los datos de entrenamiento del modelo base no se detallan en la información proporcionada. La model card indica además que esta versión es solo texto (se eliminan torre de visión y capa MTP) y que se dequantizó desde el checkpoint `Q8_K_P` referenciado en el repo upstream.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y matemáticas básicas (se reportan resultados en GSM8K).
- Conocimiento factual y respuesta a preguntas (MMLU, ARC-Challenge).
- Seguimiento de instrucciones (IFEval).
- Generación de código y tareas técnicas (pipeline `text-generation`, formatos de chat estándar).
- Modo de razonamiento con etiquetas think (la evaluación se hizo con el modo thinking desactivado).
- Variante "uncensored": respuestas menos filtradas, con la advertencia del apartado de limitaciones.
- Soporte de chat multi-turno mediante `apply_chat_template`.
- Se han eliminado torre de visión y capa MTP, por lo que no hay entrada de imagen en esta versión.

## Casos de uso

- Ejecución en NPUs Tenstorrent: el modelo está empaquetado en `bfloat4_b` con shards BF16 para correr sobre Blackhole/Wormhole vía `ttnn`, reduciendo el peso empaquetado a 20,991 GB.
- Servicio de chat self-hosted con `transformers` y `vLLM` en entornos donde no se quiera depender de API externa.
- Investigación en modelos "uncensored": permite estudiar el impacto de eliminar mecanismos de rechazo frente a un baseline alineado, con las métricas de comparación publicadas.
- Ajuste fino (fine-tuning) sobre una base cuantizada: los pesos quedan disponibles en 42 shards BF16 para PEFT/LoRA con el stack de `transformers`.
- Evaluación de pipelines híbridos de IA para desarrolladores que trabajan en agentes compatibles con `endpoints_compatible` y formatos de chat estándar.
- Aplicaciones de generación de texto en inglés y coreano: el autor reporta métricas de fidelidad cuantitativa sobre un corpus de 8.188 tokens en esos idiomas.
- Prototipado de servicios de bajo nivel (traducción, resumen, generación de código) con un único endpoint y presupuesto de cómputo acotado.

## Benchmarks y rendimiento

### Fidelidad de la cuantización BFP4 frente al checkpoint Q8_K_P dequantizado (inglés y coreano, 8.188 tokens)

| Cuantizacion | Tamano empaquetado | Mean KL | Top-1 |
|---|---:|---:|---:|
| **BFP4** | 20,991 GB | 0,04970 | 89,90 % |

### Capacidad frente al modelo base (BF16, vLLM, greedy `temperature=0`, thinking off, `max_length=8192`)

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

La model card advierte de que estos datos corresponden al checkpoint `Q8_K_P` dequantizado, no directamente a la precisión BFP4; la tabla anterior mide la fidelidad de la cuantización respecto al dequantizado de referencia.

## Requisitos de hardware

- VRAM estimada: el peso empaquetado `bfloat4_b` ocupa 20,991 GB, que es la referencia mínima. Para ejecución en BF16 conviene contar con al menos 69,32 GB en disco y una memoria similar en GPU/CPU según el backend (no disponible el reparto exacto de memoria activa).
- GPU recomendadas: no disponibles en la información. El diseño objetivo son NPUs Tensix de Tenstorrent (Blackhole/Wormhole).
- ¿Cabe en consumer GPU? No disponible; con 20,991 GB empaquetados no entra en GPU de un solo consumidor convencional.
- Opciones de despliegue: `transformers` (quickstart de la model card con `device_map="auto"` y `dtype="bfloat16"`), `vLLM` (usado en la evaluación del checkpoint Q8_K_P), y el stack `tt-metal`/`ttnn` de Tenstorrent.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs BFP4 (este) | Paquete `bfloat4_b` 20,991 GB; repo 69,32 GB | No disponible | Mean KL 0,0497; Top-1 89,90 % frente al Q8_K_P | Apache 2.0 | Hugging Face, 1.050 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (Q8_K_P) | No disponible en esta ficha | No disponible | MMLU 80,90 %; GSM8K 85,90 % / 87,19 % | Apache 2.0 (según base) | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | No disponible en esta ficha | No disponible | MMLU 82,36 %; GSM8K 86,88 % / 88,78 % | Apache 2.0 (según modelo base) | Hugging Face |

## Limitaciones y advertencias

- La variante es "uncensored": los mecanismos de rechazo están reducidos o eliminados, por lo que el modelo puede producir contenido que otros modelos alineados rechazarían. No es adecuado para despliegues sin filtros de salida y supervisión humana.
- Esta versión es solo texto: no hay torre de visión ni capa MTP. Las capacidades multimodales del modelo base no están disponibles aquí.
- La cuantización introduce degradación medida: Mean KL 0,04970 y Top-1 89,90 % frente al checkpoint dequantizado. La pérdida frente al base en benchmarks de capacidad ronda 0,1-1,6 puntos porcentuales.
- Los benchmarks de capacidad se hicieron sobre el checkpoint Q8_K_P, no sobre BFP4; no sustituyen a una evaluación directa del modelo cuantizado.
- El autor declara explícitamente el nombre del proyecto como no afiliado, ni respaldado, ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los idiomas soportados no están declarados en la metadata; la evaluación de fidelidad se hizo solo en inglés y coreano. Para español no hay datos.
- No se dispone información sobre sesgos, safety evals ni comportamiento multilingüe más allá de lo anterior.
- La longitud de contexto no está publicada en la información disponible.
- El recuento de parámetros marcado como "sin verificar" en la metadata: no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base (upstream): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repo relacionado citado en la model card: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- `BENCHMARKS.md` (dentro del repo): ./BENCHMARKS.md
- `quant4.json` (mapa de cuantización por proyección, dentro del repo): ./quant4.json
- `LICENSE` y `NOTICE` (dentro del repo): ./LICENSE, ./NOTICE
