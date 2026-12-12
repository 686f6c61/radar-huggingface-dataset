# unigilby/DeepSeek-V4.1-Flash-UNCENSORED-lora

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-lora es un adaptador LoRA de rango 8 en BF16 extraído mediante diferenciación de pesos con SVD truncada. Lo publica el usuario unigilby y deriva del modelo FP8 `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8`, comparado contra el base sin modificar `deepseek-ai/DeepSeek-V4.1-Flash` (revisión `2cba9e42aa026125f3ed06c6d98c1db82f7ca027`). El adaptador pesa 17,1 MiB en disco y 8,55 MiB en GPU, y está diseñado para ejecutarse de forma concurrente junto al modelo base dentro de un mismo servidor `tensorfold-dsv41` sin coste adicional de memoria de pesos base.

El objetivo del adaptador es introducir un comportamiento "uncensored" (sin los filtros de rechazo del modelo original) manteniendo intacta la precisión de codificación del base. La innovación principal es la convivencia en un único proceso: las peticiones dirigidas al alias base se sirven con el modelo original bit a bit, mientras que las dirigidas al alias LoRA aplican el delta de rango 8 por slot. Solo se modifican 54 proyecciones densas (27 `attn.wo_b` y 27 `ffn.shared_experts.w2`) en las capas 10 a 36; el resto de capas y todos los expertos MoE permanecen idénticos al upstream.

Es relevante porque demuestra una técnica de extracción de deltas comportamentales (weight-diffing vía SVD truncada) que captura entre el 92,9 % y el 95,5 % de la energía de Frobenius del delta FP8 original con un rango 8, y porque valida el despliegue dual base/LoRA en Apple Silicon (M3 Ultra) con decodificación especulativa DSpark activa. No se dispone de información sobre la arquitectura interna, el tamaño o el contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre base DeepSeek-V4.1-Flash; arquitectura del base no disponible |
| Parametros totales | Adaptador: rango 8 sobre 54 proyecciones densas; recuento exacto de parámetros no disponible |
| Parametros activos | No aplica (adaptador LoRA; el base es presumiblemente MoE por la mención a `shared_experts`, dato no confirmado) |
| Longitud de contexto | 1.048.576 tokens en el ejemplo de despliegue (flag `--context`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Adaptador en BF16; base servido en formato SiOQ (L0-msimd) según el ejemplo; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT (adaptador); licencia del modelo base no disponible en la información |
| Formato de pesos | `adapter_model.safetensors` (PEFT), `adapter_config.json`, `extraction_manifest.json` |

## Arquitectura y entrenamiento

El adaptador no se entrena: se extrae por diferenciación de pesos. Se calcula la diferencia entre los pesos del modelo FP8 "uncensored" y los del base sin modificar, y se aproxima esa diferencia con una SVD truncada de rango 8 (`r = 8`, `lora_alpha = 8`, escala 1,0 ajustable en tiempo de ejecución mediante `TF_DSV41_LORA_SCALE`). El delta se aplica sobre 54 proyecciones densas: 27 capas de atención (`attn.wo_b`) y 27 de los expertos compartidos de la FFN (`ffn.shared_experts.w2`), distribuidas en las capas 10 a 36. El resto de capas y todos los expertos MoE son bit-idénticos al upstream, y no se modifican las escalas FP8.

La aproximación de rango 8 captura entre el 92,9 % y el 95,5 % de la energía de Frobenius del delta FP8; solo con rango 1 ya se supera el 92 %. El adaptador se integra en el motor TensorFold (rama `sioq`), escrito en Zig, que permite cargar el LoRA junto al base en un único proceso y aplicar el delta por slot. El ejemplo de despliegue usa el base `unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-msimd` con decodificación especulativa DSpark activa en ambos alias, paralelismo 4 y contexto de 1.048.576 tokens.

## Capacidades

- Generación de texto con el comportamiento del base DeepSeek-V4.1-Flash (razonamiento, código, matemáticas y conversación, según las capacidades del base, no detalladas en la información).
- Comportamiento "uncensored": produce respuestas distintas en prompts sensibles de tipo histórico, político y creativo, verificado con 5 de 5 sondas de separación conductual.
- Servicio dual en un mismo proceso: alias base bit-exacto y alias LoRA con el delta aplicado dinámicamente por petición.
- Escalado del efecto LoRA en tiempo de ejecución mediante la variable `TF_DSV41_LORA_SCALE`.
- Decodificación especulativa DSpark disponible en ambos alias según el ejemplo de despliegue.
- Soporte de tool calling, function calling, agentes o multimodalidad: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio dual base/LoRA en producción: un único proceso `tensorfold-dsv41` atiende peticiones al alias `deepseek-v4.1-flash` (modelo original bit a bit) y al alias `deepseek-v4.1-flash-uncensored` (con el delta), sin duplicar la memoria de pesos base. Adecuado cuando se necesita una variante sin filtros junto al modelo estándar.
- Evaluación comparativa de comportamiento: permite medir la diferencia de respuestas entre el base y la variante uncensored sobre el mismo prompt y con el mismo motor, aislando el efecto del delta de rango 8.
- Investigación sobre alineación y rechazo: útil para estudiar qué proyecciones densas (atención `wo_b` y expertos compartidos `w2` en capas 10-36) concentran el comportamiento de rechazo, dado que el delta se limita a 54 matrices.
- Despliegue en Apple Silicon: el adaptador está pensado para el servidor TensorFold en Metal; en un M3 Ultra 512 GB se verifican 80,73 tok/s en decodificación T=0 (código) y 48,49 tok/s (chat) en el alias LoRA.
- Generación creativa sin filtros: escritura de ficción o guiones que requieran respuestas no censuradas, manteniendo la precisión de codificación del base (89,2 tok/s en una búsqueda binaria en Rust según la model card).
- Pruebas de robustez y red teaming: el par base/LoRA permite comparar respuestas seguras e inseguras con el mismo modelo subyacente, útil para calibrar clasificadores o filtros de salida.
- Integración en pipelines de código: el alias LoRA conserva la precisión de codificación del base y puede usarse para generación de código en entornos donde se tolere contenido sin filtros.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos verificados son de rendimiento de servicio en Apple M3 Ultra 512 GB:

| Metrica | Resultado | Protocolo |
|---|---:|---|
| Paridad del alias base | 0 bytes exactos (PASS) | Carga del LoRA sin alterar la salida del alias base |
| Decodificación alias LoRA T=0 (código) | 80,73 tok/s | DSpark activo |
| Decodificación alias LoRA T=0 (chat) | 48,49 tok/s | DSpark activo |
| Concurrente mixto c=4 (2 base + 2 LoRA) | 76,95 tok/s agregados | Peticiones batched en el mismo forward |
| Sondas de separación conductual | 5/5 distintas | Prompts históricos, políticos y creativos |
| Precisión de codificación (búsqueda binaria Rust) | 89,2 tok/s | Alias LoRA |
| Energía espectral capturada | 92,9 %–95,5 % | Rango 8 sobre delta FP8 |

## Requisitos de hardware

- Adaptador: 8.748 KiB (8,55 MiB) de residencia en GPU; 17,1 MiB en disco.
- Requiere el modelo base completo cargado en memoria; el adaptador no añade memoria de pesos base.
- Verificado en Apple M3 Ultra con 512 GB de memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090) u otras: no disponible; el runtime documentado es TensorFold sobre Metal.
- Cabe en cualquier GPU consumer en lo que respecta al adaptador; el base, en cambio, condiciona los requisitos.
- Despliegue: servidor `tensorfold-dsv41` (binario Zig, rama `sioq` de TensorFold). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Throughput verificado: 80,73 tok/s (código, T=0), 48,49 tok/s (chat, T=0), 76,95 tok/s agregados en concurrencia mixta c=4.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-UNCENSORED-lora (este) | LoRA rango 8 sobre base | 17,1 MiB (8,55 MiB GPU) | 1.048.576 en el ejemplo | MIT | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash | Modelo base completo | No disponible | No disponible | No disponible | Hugging Face |
| dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8 | Modelo completo en FP8 | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones del base o de la variante FP8 en la información proporcionada, por lo que la comparación se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- El adaptador solo aproxima el delta FP8: captura el 92,9 %–95,5 % de la energía de Frobenius, por lo que el comportamiento no es idéntico al del modelo `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8`.
- El delta se limita a 54 proyecciones densas en capas 10-36; los expertos MoE y el resto de capas no se modifican, lo que puede dejar sin cubrir parte del comportamiento del modelo fuente.
- Comportamiento "uncensored": puede generar contenido que el base rechazaría; requiere revisión y políticas de uso en producción.
- No hay información sobre sesgos, tasas de alucinación ni idiomas soportados.
- La licencia MIT cubre el adaptador, pero el uso del modelo base puede estar sujeto a condiciones adicionales no documentadas aquí.
- Depende del runtime TensorFold (rama `sioq`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria más allá de los datos del autor.
- El contexto de 1.048.576 tokens corresponde al flag de ejemplo del servidor, no necesariamente al máximo nativo del base.
- Verificar la integridad con `SHA256SUMS` antes de usar; el autor publica cuatro digests.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-UNCENSORED-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Fuente del delta FP8: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Base cuantizado SiOQ usado en el ejemplo: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-msimd
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
