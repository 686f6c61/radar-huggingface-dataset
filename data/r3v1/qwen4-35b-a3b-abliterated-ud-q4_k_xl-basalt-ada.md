# r3v1/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt-Ada

## Resumen
Este paquete no es un modelo nuevo, sino una conversión de formato del checkpoint abliterado `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` (cuantización UD-Q4_K_XL con imatrix de Unsloth) al formato propietario `.basalt`, ejecutable únicamente con el motor Basalt-Ada sobre GPUs NVIDIA Ada Lovelace (RTX 40). El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) del equipo Qwen (Alibaba) con 35B parámetros totales y 3B activos, distribuido bajo Apache-2.0. La "abliteración" aplicada por SC117 proyecta fuera una dirección de rechazo en 78 matrices de pesos (capas 8 a 33), reduciendo drásticamente las negativas del modelo.

La relevancia de esta ficha es doble: por un lado documenta un caso de uso de inferencia cuantizada en GPUs de consumo (el autor verifica que carga y conversa en una RTX 4070 Laptop de 8 GB con 32 GB de RAM); por otro, sirve de ejemplo de empaquetado con decodificación especulativa mediante la cabeza MTP y torre de visión heredadas del paquete oficial de looch. La conversión no reentrena ni recuantiza: copia los bloques GGUF byte a byte y solo transforma los routers F32 a BF16 con verificación de exactitud.

El interés práctico está en el perfil de despliegue: un MoE multimodal de 35B en 35,46 GiB que corre en hardware consumer, con API compatible OpenAI y Anthropic servida localmente. La contrapartida es clara: formato cerrado a Basalt, sin benchmarks repetidos en este motor y con los efectos secundarios propios de la abliteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con cabeza MTP y torre de visión; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (designación del modelo base) |
| Parametros activos | 3B (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic, con imatrix); routers convertidos de F32 a BF16 |
| Idiomas soportados | multilingüe (sin listado detallado en la información disponible) |
| Licencia | Apache-2.0 (pesos); motor Basalt MIT |
| Formato de pesos | `.basalt` v2 (17 secciones: tokenizer, dense, experts, gguf, mtp/*, hc8, vision/*, meta); no compatible con llama.cpp ni otros runtimes GGUF |
| Tamano del archivo | 38 071 519 069 bytes (35,46 GiB), archivo único |
| SHA-256 | `a2618e9b7121cebe1e8742dc56427429417a8115dc84a0c1c929375e9cf23615` |
| Hardware objetivo | NVIDIA Ada Lovelace (sm_89), RTX 40 series |
| Modelo base | SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (revisión `8e83888d9935112e126c806a859fa32c17a6cba7`) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de mezcla de expertos de Qwen con 35B parámetros totales y 3B activos por token. La model card menciona tensores `ssm_out` en las capas afectadas por la abliteración, lo que sugiere componentes de tipo state-space (SSM) o híbridos en la arquitectura, aunque la información disponible no detalla la proporción entre atención y SSM ni el número de capas totales. El paquete incluye además una cabeza MTP (multi-token prediction) para decodificación especulativa y una torre de visión, lo que confirma capacidades multimodales de entrada imagen-texto.

No hubo entrenamiento, fine-tuning, merge ni recuantización en este paquete. La cadena de procedencia es: pesos originales Qwen4-35B-A3B (Apache-2.0), cuantización UD-Q4_K_XL con imatrix de Unsloth, abliteración de SC117 sobre 78 tensores (`ssm_out`/`attn_output`, `ffn_down_shexp` y `ffn_down_exps` en capas 8 a 33), y conversión final a Basalt con los routers F32 almacenados como BF16 tras verificar que los valores son exactos en ese formato. La cabeza MTP y la torre de visión se copian byte a byte del paquete de looch, construido sobre el GGUF oficial no abliterado; el `blk.40` del GGUF original se descarta. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y conversación multi-turno en modo chat.
- Razonamiento con modo thinking: la model card distingue tasas de rechazo con etiquetas think activadas y desactivadas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): la torre de visión permite entrada multimodal.
- Capacidades multilingües (etiqueta `multilingual`; sin listado de idiomas).
- Decodificación especulativa mediante la cabeza MTP integrada en el paquete.
- Servidor con API compatible OpenAI y Anthropic en `127.0.0.1:8080`, lo que habilita tool calling y flujos de agente en la medida en que el modelo base los soporte (no detallado en la información disponible).
- Comportamiento "uncensored": la abliteración reduce las negativas del modelo base.

## Casos de uso
- Asistente local multimodal en estación de trabajo: con 35,46 GiB en disco y carga verificada en una RTX 4070 Laptop de 8 GB con 32 GB de RAM, permite montar un chat con entrada de imágenes sin depender de la nube, útil para prototipado y pruebas de privacidad.
- Investigación sobre abliteración y alineación: el paquete reproduce exactamente los tensores abliterados de SC117, lo que permite estudiar el efecto de la proyección de la dirección de rechazo en un entorno de inferencia alternativo (Basalt) y comparar comportamiento frente al modelo oficial.
- Evaluación de decodificación especulativa con MTP: al incluir la cabeza MTP y no la sección DFlash 2, sirve para medir tasas de aceptación del drafter sobre pesos modificados y cuantificar la caída de velocidad de decodificación respecto al paquete de looch.
- Sustitución de endpoint OpenAI/Anthropic en desarrollo: el servidor habla ambas APIs, de modo que se puede apuntar código existente a `127.0.0.1:8080` para probar prompts, herramientas y flujos de agente contra un modelo local sin cambiar el cliente.
- Procesamiento de documentos con imágenes en local: la torre de visión permite extraer información de capturas, formularios escaneados o gráficos en entornos con requisitos de confidencialidad, dentro de los límites de contexto del modelo base.
- Pruebas de robustez y red teaming: dado que el modelo rechaza mucho menos, es adecuado para auditar salvaguardas, medir tasas de cumplimiento de peticiones dañinas y diseñar capas de filtrado propias antes de exponerlo.
- Comparación de motores de inferencia: al existir el mismo contenido cuantizado en GGUF (SC117) y en Basalt, permite contrastar rendimiento y fidelidad numérica entre llama.cpp y Basalt-Ada sobre el mismo checkpoint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para este paquete. La model card indica explícitamente que no se han medido KLD, perplejidad, benchmarks ni tasa de rechazo en Basalt. El único dato numérico aportado es de SC117 sobre su GGUF: KLD macro de 0,03695 en cinco dominios frente al UD-Q4_K_XL oficial, y tasas de rechazo que bajan del 99 % al 10 % con thinking desactivado y del 97 % al 5 % con thinking activado (auditoría propia, n=100).

| Metrica | Valor | Fuente |
|---|---|---|
| KLD macro (5 dominios) vs UD-Q4_K_XL oficial | 0,03695 | SC117 (GGUF, no repetido en Basalt) |
| Tasa de rechazo, thinking off | 99 % → 10 % | SC117 (n=100) |
| Tasa de rechazo, thinking on | 97 % → 5 % | SC117 (n=100) |
| Benchmarks estándar (MMLU, HumanEval, GSM8K) | no disponible | — |

## Requisitos de hardware
- VRAM estimada: el archivo ocupa 35,46 GiB; el autor lo ejecuta en una RTX 4070 Laptop de 8 GB con 32 GB de RAM en Linux, lo que implica descarga parcial de capas a memoria del sistema y rendimiento reducido. Para mantener el pack íntegro en VRAM se necesitan al menos 36-40 GB, es decir, GPUs de 48 GB o configuraciones multi-GPU.
- GPUs recomendadas: familia Ada Lovelace (sm_89) por requisito del motor Basalt-Ada: RTX 4090 (24 GB), RTX 4080, RTX 4070 Ti, RTX 4070 y variantes Laptop. El motor no soporta otras arquitecturas según la información disponible.
- Cabe en GPU de consumo: sí, con descarga a RAM; la verificación del autor es una RTX 4070 Laptop de 8 GB con 32 GB de RAM.
- Opciones de despliegue: exclusivamente Basalt-Ada (compilación desde el repositorio, `bin/basalt serve --config basalt_config.json`). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que la tasa de aceptación del drafter MTP puede ser algo menor que con el paquete de looch, porque la cabeza se entrenó sobre el modelo original y no sobre los pesos abliterados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| r3v1/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt-Ada | 35B totales / 3B activos | no disponible | Basalt v2, solo Basalt-Ada | Apache-2.0 | Abliterado; MTP y visión de looch; sin benchmarks en Basalt |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | GGUF, llama.cpp y compatibles | Apache-2.0 | Mismo contenido cuantizado; KLD 0,03695; rechazo 10 %/5 % |
| looch/Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3 | 35B totales / 3B activos | no disponible | Basalt v2, solo Basalt-Ada | Apache-2.0 | Versión oficial no abliterada; fuente del MTP y la torre de visión |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Cuantización UD-Q4_K_XL con imatrix, sin abliterar |

## Limitaciones y advertencias
- Modelo abliterado: puede producir texto dañino, falso u ofensivo cuando se le solicita. El autor recomienda añadir salvaguardas propias antes de exponerlo a terceros y cumplir la legislación aplicable.
- La abliteración altera el comportamiento más allá de los rechazos: se esperan diferencias pequeñas frente a Qwen4-35B-A3B en otras tareas, sin cuantificar.
- Riesgo de alucinación: no medido en este paquete; aplican los riesgos del modelo base, agravados por la reducción de negativas.
- Formato cerrado: el archivo solo carga en Basalt; no hay conversión documentada a GGUF ni a safetensors en la información disponible.
- Dependencia de hardware: requiere GPU NVIDIA Ada Lovelace (sm_89); no funciona en Ampere, Hopper ni GPUs de otros fabricantes según la información disponible.
- Rendimiento no verificado: KLD, perplejidad, benchmarks y tasa de rechazo no se han repetido en Basalt; los datos de SC117 aplican en principio por identidad de bytes, pero no están confirmados.
- Velocidad de decodificación potencialmente inferior: la cabeza MTP se entrenó sobre el modelo original y se usa con pesos abliterados, lo que puede reducir la tasa de aceptación del drafter.
- Longitud de contexto e idiomas concretos no disponibles en la información proporcionada.
- Licencia Apache-2.0 en pesos y MIT en el motor: permite uso comercial, pero la responsabilidad sobre el contenido generado y el cumplimiento normativo recae en el desplegador.

## Enlaces
- [Hugging Face: r3v1/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt-Ada](https://huggingface.co/r3v1/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-Basalt-Ada)
- [Modelo base abliterado: SC117/Qwen4-35B-A3B-abliterated-UD-GGUF](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF)
- [Paquete oficial de referencia: looch/Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3](https://huggingface.co/looch/Qwen4-35B-A3B-UD-Q4_K_XL-Ada-v3)
- [Cuantización original: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Motor Basalt (Jesús Gulfo)](https://github.com/jesdga95/basalt)
- [Port Basalt-Ada (KurrynDev13)](https://github.com/KurrynDev13/Basalt-Ada)
