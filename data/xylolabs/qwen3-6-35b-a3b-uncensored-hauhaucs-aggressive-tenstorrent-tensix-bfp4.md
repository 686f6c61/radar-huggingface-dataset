# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen
Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 es una cuantizacion block-floating-point (`bfloat4_b`, BFP4) del checkpoint comunitario HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, a su vez derivado de Qwen/Qwen3.6-35B-A3B. El modelo esta adaptado especificamente para las NPU Tensix de Tenstorrent mediante el stack tt-metal/ttnn, y conserva unicamente el modulo de texto (sin torre de vision ni capa MTP). Por tanto, aunque la etiqueta del repositorio incluya image-text-to-text, la propia model card lo describe como modelo solo de texto tras la cuantizacion.

Se trata de un MoE (mixture of experts) con 35B de parametros totales y 3B activos segun el nombre del checkpoint. La cuantizacion permite reducirlo a 20,991 GB de pesos empaquetados frente a los 69,32 GB en 42 shards BF16, manteniendo un 89,90% de acuerdo top-1 y una KL media de 0,04970 frente a la referencia Q8_K_P desescalada. El modelo es relevante ahora porque demuestra que una cuantizacion BFP4 de precisión mixta (atención, Gated DeltaNet y expertos en bfloat4_b, embeddings/normas/lm_head en bf16) puede ejecutarse en hardware Tensix con una perdida acotada de calidad y sin depender de GPUs NVIDIA, lo que abre la inferencia de modelos MoE de gran tamano a aceleradores alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con atencion y capas Gated DeltaNet (tag `qwen3_5_moe`) |
| Parametros totales | 35B (segun nombre del checkpoint; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del checkpoint; recuento sin verificar) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones usan `max_length=8192`) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block-floating-point); referencia upstream `Q8_K_P` |
| Idiomas soportados | No disponibles; la evaluacion de cuantizacion cubre texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | 42 shards BF16 en safetensors con pesos empaquetados `bfloat4_b`; mapa de proyecciones en `quant4.json` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con 35B de parametros totales y 3B activos, que combina bloques de atencion con capas Gated DeltaNet (lineales) y expertos enrutados y compartidos. Sobre esa base, HauhauCS publica una variante "Uncensored Aggressive" sin filtros de rechazo, y Xylolabs (autor en el repositorio) aplica una cuantizacion BFP4 para Tenstorrent Tensix.

La cuantizacion mantiene en `bfloat4_b` la atencion, Gated DeltaNet, los expertos enrutados y los expertos compartidos, mientras que las compuertas de expertos compartidos, `lm_head`, embeddings y normas permanecen en `bf16`. Los pesos se desescalan a partir del checkpoint de referencia `Q8_K_P` (hash `f12a584f`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ni sobre tecnicas de decodificacion especulativa.

## Capacidades
- Generacion de texto en conversaciones multi-turno mediante plantilla de chat.
- Razonamiento y matematicas (evaluado en GSM8K con 85,90% estricto y 87,19% flexible).
- Conocimiento general y comprension del lenguaje (MMLU 80,90%, HellaSwag 82,64%, ARC-Challenge 72,10%).
- Seguimiento de instrucciones (IFEval 0-shot: 83,18% prompt strict, 88,85% inst strict).
- Modo thinking configurable; las evaluaciones publicadas usan thinking desactivado.
- Ejecucion en NPU Tensix mediante tt-metal/ttnn, disenada para despliegue en hardware Tenstorrent (Wormhole, Blackhole).
- No incluye soporte de vision en esta cuantizacion (sin torre de vision) ni capa MTP.
- No se detalla soporte de tool calling, function calling, agentes o capacidades multilingues especificas; no disponible.

## Casos de uso
- Despliegue en granjas de NPU Tenstorrent: el modelo esta pensado para ejecutarse con tt-metal/ttnn en Wormhole y Blackhole, permitiendo inferencia de un MoE de 35B (3B activos) en hardware no NVIDIA a 20,991 GB de pesos.
- Prototipado de asistentes conversacionales sin filtros: util en investigacion de seguridad, red teaming o evaluacion de alineamiento, donde se requiere un modelo que responda sin rechazos aplicados en postentrenamiento.
- Evaluacion academica de cuantizacion: la model card publica KL media (0,04970) y top-1 (89,90%) frente a Q8_K_P, lo que lo convierte en una referencia para estudiar el impacto de BFP4 en MoE.
- Generacion de codigo y razonamiento en entornos controlados: pese a no haber benchmarks de codigo, las metricas MMLU/GSM8K indican calidad cercana al base (-0,17 a -1,46 pp), suficiente para tareas de scripting y analisis.
- Investigacion en decodificacion de bajo coste: con 3B parametros activos y 42 shards, el modelo es adecuado para estudiar el rendimiento de memoria y latencia en Tensix frente a GPUs.
- Educacion y experimentacion local con hardware alternativo: al estar bajo Apache 2.0 y no autorizar afiliacion con Tenstorrent, terceros pueden modificarlo y redistribuirlo en placas Tensix.

## Benchmarks y rendimiento
Datos de evaluacion de capacidades, en BF16, con vLLM, decodificacion greedy (`temperature=0`), thinking desactivado y `max_length=8192`:

| Tarea | Metrica | Base (Qwen3.6-35B-A3B) | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36% | 80,90% | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88% / 88,78% | 85,90% / 87,19% | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27% | 72,10% | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78% | 82,64% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10% / 88,97% | 83,18% / 88,85% | -0,92 / -0,12 pp |

Fidelidad de la cuantizacion BFP4 frente a la referencia Q8_K_P desescalada (8.188 tokens de texto en ingles y coreano):

| Cuantizacion | Tamano empaquetado | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90% |

El repositorio ocupa 69,32 GB en disco por los 42 shards BF16; el tamano empaquetado BFP4 es 20,991 GB. No se publican resultados de benchmarks especificos de codigo (HumanEval, MBPP).

## Requisitos de hardware
- El objetivo de despliegue principal son las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal/ttnn; los requisitos de memoria de la NPU no se detallan en la informacion disponible.
- Los pesos empaquetados BFP4 suman 20,991 GB, lo que implica al menos ~21 GB de capacidad de memoria para almacenarlos; la inferencia completa requiere adicionalmente memorias auxiliares en bf16, no especificadas.
- El repositorio almacena 42 shards BF16 (69,32 GB); descargarlo y desescalarlo exige ~70 GB de disco.
- No se confirma compatibilidad con GPU consumer (RTX 4090, etc.) ni con A100/H100; no disponible.
- Opciones de despliegue: transformers con AutoModelForCausalLM (dtype bfloat16, device_map="auto") segun la model card; vLLM se cita para las evaluaciones del checkpoint base/uncensored, no necesariamente para esta cuantizacion.
- No se publican latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs ... Tensix BFP4 | 35B totales / 3B activos | No disponible | 80,90% (en BF16) | Apache 2.0 | HF (esta ficha) |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / 3B | No disponible | 80,90% | Apache 2.0 | HF |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B | No disponible | 82,36% | Apache 2.0 (segun modelo base) | HF |

La cuantizacion Tensix BFP4 no modifica la calidad nominal (las metricas citadas se miden en BF16), pero reduce el tamano de 69,32 GB a 20,991 GB empaquetados y habilita Tensix como plataforma de ejecucion.

## Limitaciones y advertencias
- Es una version "uncensored": pueden aparecer respuestas que otros modelos filtran por politicas de seguridad; no apto para despliegues orientados al publico sin filtros propios.
- Perdida de calidad frente al base: hasta -1,46 pp en MMLU al pasar al checkpoint uncensored; la cuantizacion BFP4 introduce además una KL media de 0,04970 y un 10,1% de discrepancias top-1.
- Alucinaciones y sesgos: no se documentan sesgos conocidos ni tasas de alucinacion; el uso en produccion exige evaluacion propia.
- Solo texto: la torre de vision y la capa MTP se eliminan en esta cuantizacion, aunque las etiquetas del repo indiquen image-text-to-text.
- Idiomas: no se especifica cobertura multilingue; la evaluacion de cuantizacion usa solo ingles y coreano.
- Hardware: orientado a Tensix/tt-metal/ttnn; no se documenta soporte para llama.cpp, Ollama o GPU consumer.
- Comunidad: proyecto independiente sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; sus nombres y marcas son propiedad de esta empresa. El soporte y mantenimiento no estan garantizados.
- Licencia Apache 2.0, sin restricciones conocidas de uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- La cuantizacion fue realizada por `hletrd` segun NOTICE; los cambios del fork Xylolabs no estan explicitados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base 1: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base 2: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repo citado en la model card: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Mapa de cuantizacion: `quant4.json` (en el repositorio)
