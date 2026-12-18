# Trecto/keyboard-169kb-pt-br

## Resumen

`Trecto/keyboard-169kb-pt-br` es un modelo de lenguaje a nivel de caracter (character-level) de tan solo 169.152 parámetros, desarrollado por el usuario Trecto y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es muy concreto: autocorrección y acentuación automática de portugués brasileño (PT-BR) directamente en el firmware de un teclado mecánico, sin depender de un host ni de la nube. Está diseñado para ejecutarse en un microcontrolador RP2040 (por ejemplo, una placa RP2040-Zero integrada en un teclado split Silakka54 con QMK/Vial).

La arquitectura es un `LlamaForCausalLM` mínimo (SwiGLU, RMSNorm, RoPE, embeddings atados) con 6 capas, dimensión oculta de 48, 4 cabezas de atención y una ventana de contexto de 64 caracteres. Su vocabulario es de 55 símbolos: ASCII y especiales más los 12 caracteres acentuados del portugués (`á à â ã é ê í ó ô õ ú ç`). El modelo se distribuye en dos formatos: un checkpoint `transformers` en `safetensors` (float32 dequantizado) y un binario empaquetado `MKS1` de 169.392 bytes en int8 listo para compilar en firmware.

Es relevante porque demuestra que un modelo de lenguaje útil para una tarea lingüística real puede caber en menos de 170 KB y ejecutarse en un microcontrolador a 240 MHz con 11,8 ms por paso de carácter, lo que abre la puerta a corrección ortográfica y acentuación contextual offline en dispositivos embebidos de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (SwiGLU, RMSNorm, RoPE, embeddings atados) |
| Parametros totales | 169.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantizacion | int8 simétrico por tensor con clipping por búsqueda de rejilla (formato MKS1); checkpoint float32 dequantizado |
| Idiomas soportados | Portugués brasileño (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) y binario MKS1 (int8, 169.392 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer causal tipo Llama de escala mínima: 6 capas, `hidden_size` de 48, 4 cabezas de atención con `head_dim` de 12, tamaño intermedio de FFN de 128, `RoPE theta` de 100,0 y embeddings atados. Opera a nivel de carácter con un vocabulario de 55 símbolos que cubre ASCII y especiales (0..42) más los 12 caracteres acentuados del portugués (43..54). La ventana de contexto es de 64 caracteres, suficiente para desambiguar formas como `esta`/`está`, `mas`/`mais` o `e`/`é` a partir del contexto inmediato.

El entrenamiento se realizó en dos fases. Primero, un preentrenamiento base de 12.000 pasos sobre un corpus de 40 millones de caracteres de portugués brasileño limpio extraído de `nicholasKluge/instruct-aira-dataset-v3` y de conversaciones en portugués de `OpenAssistant/oasst2`, con una partición de validación de 0,5 millones de caracteres. Después, una destilación a nivel de carácter de un profesor Llama de 6,8 millones de parámetros (`val_bpc = 1.355`) hacia el estudiante de 169K, con una pérdida combinada de 0,35 entropía cruzada más 0,65 divergencia KL con temperatura 1,5 durante 6.000 pasos, enriqueciendo el vocabulario técnico y la cobertura de los cuatro "porquês" del portugués brasileño (`por que`, `porque`, `por quê`, `porquê`). La cuantización final es int8 simétrico por tensor con clipping ajustado por búsqueda de rejilla, con una sobrecarga de 0,004 bpc. La BPC de validación es de 1,508 en float y 1,512 en int8 MKS1.

## Capacidades

- Generación de texto a nivel de carácter en portugués brasileño.
- Autocorrección ortográfica contextual sobre palabras escritas sin acentos o con erratas.
- Acentuación automática nativa de los 12 caracteres acentuados del portugués.
- Desambiguación contextual de pares como `esta`/`está`, `mas`/`mais`, `e`/`é`, `ja`/`já`, `ate`/`amanhã`.
- Ejecución completamente offline en microcontrolador, sin necesidad de host ni conectividad.
- Integración con firmware de teclado QMK/Vial (motor de matmul en punto fijo Q15 con caché KV en int8).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al portugués brasileño.
- Modo de pensamiento explícito, visión o audio: no disponible.

## Casos de uso

- Autocorrección en teclado mecánico embebido: el modelo se compila en el firmware QMK de un teclado con RP2040 y corrige en tiempo real las palabras escritas sin acentos, con una latencia de 11,8 ms por carácter y sin bloquear el escaneo de la matriz USB del core 0.
- Acentuación automática en entornos sin teclado ABNT2: usuarios que escriben en distribución ANSI o US y no tienen teclas de acento pueden obtener `você`, `também`, `informação` o `coração` automáticamente a partir del contexto de los 64 caracteres previos.
- Dispositivos de entrada de bajo coste para kioscos o terminales: cualquier teclado o panel con RP2040 puede incorporar corrección PT-BR sin coste de nube ni dependencia de un sistema operativo anfitrión.
- Herramientas de escritura offline para entornos aislados: al residir íntegramente en SRAM (169 KB), funciona en equipos air-gapped o en aplicaciones de campo donde no hay conectividad.
- Prototipado de investigación en modelos de lenguaje ultra-pequeños: sirve como referencia reproducible para estudiar destilación a nivel de carácter, cuantización int8 en microcontroladores y despliegue de transformers en hardware embebido.
- Filtrado y normalización de texto PT-BR en pipelines ligeros: el modelo puede emplearse para puntuar o proponer correcciones de formas no acentuadas en corpus pequeños antes de un procesamiento posterior.

## Benchmarks y rendimiento

Evaluación de ganancia de log-probabilidad (`log P(objetivo) - log P(escrito)`) con pesos MKS1 int8 y sin pulsar ninguna tecla de acento:

| Contexto + escrito | Objetivo | Ganancia de log-probabilidad |
|---|---|---|
| `eu nao` | `não` | +16,80 |
| `como voce` | `você` | +11,57 |
| `eu tambem` | `também` | +17,11 |
| `no meu coracao` | `coração` | +24,63 |
| `essa informacao` | `informação` | +33,76 |
| `eu quero mas` | `mais` | +8,92 |
| `ele esta` | `está` | +5,49 |
| `gosto de está` | `esta` | +1,64 |
| `muito obirgado` | `obrigado` | +25,18 |
| `muito dificil` | `difícil` | +12,05 |
| `isso e` | `é` | +8,69 |
| `eu ja` | `já` | +7,91 |
| `ate amanha` | `amanhã` | +4,23 |

Benchmark en hardware RP2040-Zero (teclado Silakka54, firmware `vial_led_kvm_ms`, core 1 a 240 MHz con VREG a 1,15 V, matmul en punto fijo Q15 y caché KV en int8):

| Métrica | Valor |
|---|---|
| Latencia por paso de caracter | 11,8 ms |
| Latencia para 64 pasos | 758 ms |
| Bloqueo del core 0 (USB/matriz) | 0,00 ms |
| Aceleración frente a soft-float estándar | ~56x |
| BPC de validación (float / int8 MKS1) | 1,508 / 1,512 |

Prueba real en ABNT2 sin pulsar teclas de acento: la entrada `eu nao sei se voce tambem vai amanha! muito obirgado pela informacao, no meu coracao isso esta muito dificil.` se corrige en vivo a `eu nao sei se você também vai amanhã! muito obirgado pela informação, no meu coração isso está muito difícil.` (nótese que `obirgado` no se corrige en ese ejemplo, lo que indica un límite del modelo en ese caso concreto).

## Requisitos de hardware

- VRAM para inferencia: el checkpoint float32 en `safetensors` ocupa del orden de 0,7 MB (169.152 parámetros x 4 bytes), por lo que cabe en cualquier GPU, CPU o incluso en RAM de un microcontrolador.
- El binario MKS1 int8 ocupa 169.392 bytes (~165,4 KB) y está pensado para residir íntegramente en SRAM de un RP2040.
- GPU recomendadas: no se requiere GPU; el entrenamiento original se realizó en una RTX 3080.
- Cabe en cualquier GPU consumer y en microcontroladores RP2040; también en ESP32 o similares con suficiente SRAM, aunque no hay datos publicados al respecto.
- Opciones de despliegue: `transformers` (PyTorch) para el checkpoint safetensors; firmware QMK/Vial con el binario MKS1 para RP2040. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,8 ms por carácter en RP2040 a 240 MHz; en GPU o CPU moderna la latencia sería despreciable, aunque no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/keyboard-169kb-pt-br | 169.152 | 64 caracteres | Character-level PT-BR, autocorrección embebida | Apache 2.0 | Hugging Face, binario MKS1 |
| makes-sense/keyboard-36kb | ~36 KB (no confirmado) | no disponible | Character-level ASCII, escala S1 | no disponible | Hugging Face |
| Profesor PT-BR char-level (referencia interna) | 6,8 M | no disponible | Character-level PT-BR, `val_bpc = 1.355` | no disponible | No publicado como modelo independiente |
| Modelos de corrección ortográfica tipo SymSpell/Hunspell | no aplica (basados en diccionario) | no aplica | Reglas y diccionario | variable | Ampliamente disponibles |

El modelo de Trecto extiende el enfoque de `makes-sense/keyboard-36kb` de un vocabulario ASCII de 43 símbolos a 55 símbolos con los 12 acentos del portugués, y añade desambiguación contextual que los correctores basados en diccionario no ofrecen (por ejemplo, distinguir `esta` de `está` según el contexto).

## Limitaciones y advertencias

- El modelo es específico de portugués brasileño; no soporta otros idiomas ni variantes del portugués.
- La ventana de contexto es de solo 64 caracteres, lo que limita la desambiguación a dependencias muy locales.
- Es un modelo a nivel de carácter con 169K parámetros: no razona, no responde preguntas y no genera texto libre coherente; su uso previsto es la corrección y acentuación.
- Riesgo de alucinación en el sentido de proponer correcciones incorrectas en contextos ambiguos; el ejemplo de `obirgado` que no se corrige en la prueba real muestra que la cobertura no es completa.
- El checkpoint `safetensors` es una representación float32 dequantizada de los pesos int8 del firmware, por lo que no reproduce exactamente el comportamiento del binario MKS1 en todos los casos (diferencia de 0,004 bpc).
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta evaluación exhaustiva fuera de los casos mostrados.
- El modelo no incluye mecanismos de seguridad ni filtrado de contenido; en producción debe integrarse con validaciones adicionales.
- No hay soporte documentado para tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/keyboard-169kb-pt-br
- Modelo de referencia `makes-sense/keyboard-36kb`: https://huggingface.co/makes-sense/keyboard-36kb
- Firmware QMK/Vial del autor: https://github.com/Trecto34/vial-qmk/tree/silakka54-makes-sense
- Dataset `nicholasKluge/instruct-aira-dataset-v3`: https://huggingface.co/datasets/nicholasKluge/instruct-aira-dataset-v3
- Dataset `OpenAssistant/oasst2`: https://huggingface.co/datasets/OpenAssistant/oasst2
- Documentación de Transformers: https://huggingface.co/docs/transformers
