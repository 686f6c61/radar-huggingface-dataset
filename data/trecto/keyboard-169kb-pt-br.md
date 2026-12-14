# Trecto/keyboard-169kb-pt-br

## Resumen

`keyboard-169kb-pt-br` es un modelo de lenguaje a nivel de carácter (character-level) de 169.152 parámetros, desarrollado por Trecto, diseñado para autocorrección y acentuación automática de portugués de Brasil (PT-BR) directamente en microcontroladores. Está pensado para ejecutarse embebido en un teclado mecánico (probado en un RP2040-Zero dentro de un Silakka54 con firmware QMK/Vial), sin depender de un host externo.

Se trata de un `LlamaForCausalLM` con arquitectura transformer compacta (SwiGLU, RMSNorm, RoPE, embeddings atados) de 6 capas, dimensión oculta 48 y ventana de contexto de 64 caracteres. Su vocabulario de 55 símbolos cubre ASCII y los 12 caracteres acentuados del portugués (`á à â ã é ê í ó ô õ ú ç`), lo que le permite predecir la forma acentuada correcta a partir de texto tecleado sin tildes.

Es relevante porque demuestra que un transformer útil para una tarea lingüística concreta cabe en menos de 170 KB de firmware y se ejecuta en tiempo real en un microcontrolador de 240 MHz, con 11,8 ms por paso de carácter, sin bloquear el core principal del teclado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, SwiGLU, RMSNorm, RoPE, embeddings atados) |
| Parámetros totales | 169.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantización | int8 simétrico por tensor con clipping por búsqueda de rejilla (formato MKS1); pesos raíz en float32 dequantizados |
| Idiomas soportados | portugués (pt, variante PT-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y binario MKS1 (`packed/student_pt_s1.bin`, 169.392 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo Llama con 6 capas, `hidden_size` de 48, 4 cabezas de atención (`head_dim = 12`), tamaño intermedio FFN de 128, `RoPE theta = 100.0` y embeddings atados entre entrada y salida. El vocabulario es de 55 símbolos: 43 ASCII/especiales y 12 caracteres acentuados del portugués. La ventana de contexto es de 64 caracteres, suficiente para autocorrección local por palabra o frase corta.

Se entrenó sobre 40 millones de caracteres de portugués brasileño extraídos de `nicholasKluge/instruct-aira-dataset-v3` y conversaciones en portugués de `OpenAssistant/oasst2`, más una partición de validación de 0,5 millones de caracteres. El entrenamiento fue de 12.000 pasos, batch 512, LR coseno de `4e-3` a `2e-4` con 400 pasos de warmup, AdamW (`wd=0.01`, `β=(0.9, 0.95)`) y precisión mixta `bf16` en una RTX 3080 (~4,5 minutos). La cuantización a int8 introduce un sobrecoste medido de 0,004 bpc. El BPC de validación es 1,508 en float y 1,512 en MKS1 de 8 bits.

## Capacidades

- Generación de texto a nivel de carácter en portugués brasileño.
- Autocorrección contextual: propone la palabra o forma correcta dado un contexto tecleado (por ejemplo, `eu nao` → `não`, `muito obirgado` → `obrigado`).
- Acentuación automática: añade tildes y cedillas ausentes (`informacao` → `informação`, `coracao` → `coração`).
- Desambiguación contextual entre pares válidos (`esta`/`está`, `mas`/`mais`, `a`/`há`).
- Ejecución embebida en microcontroladores (RP2040, 240 MHz) con motor de punto fijo Q15 y caché KV int8.
- Compatible con `transformers` para inspección y pruebas en host.
- No dispone de tool calling, capacidades multimodales ni razonamiento multi-paso.

## Casos de uso

- Autocorrección en teclados mecánicos personalizados: el modelo se compila en el firmware QMK junto con la lista `words_pt.txt` (20.000 palabras) para sugerir o aplicar correcciones en el propio dispositivo, sin sistema operativo anfitrión.
- Acentuación automática en escritura rápida: al teclear sin tildes (por ejemplo, en distribuciones ABNT2 con teclas muertas evitadas), el modelo inserta la forma acentuada correcta según el contexto de los últimos 64 caracteres.
- Dispositivos de entrada para accesibilidad: usuarios que no pueden pulsar combinaciones de teclas muertas obtienen acentos y cedillas inferidos por el modelo en tiempo real.
- Corrección de texto en entornos sin conexión: al residir íntegramente en SRAM del microcontrolador, funciona en dispositivos aislados o con requisitos de privacidad estrictos.
- Prototipado de asistentes de escritura ultra-ligeros: sirve como base para experimentos de modelos de lenguaje a nivel de carácter en hardware con menos de 256 KB de RAM.
- Investigación en inferencia de transformers en microcontroladores: el binario MKS1 y el motor Q15 permiten reproducir y comparar técnicas de cuantización y ejecución embebida con una tarea lingüística medible (BPC y ganancias de log-probabilidad).

## Benchmarks y rendimiento

Evaluación de acentuación y autocorrección contextual con pesos MKS1 de 8 bits (ganancia de log-probabilidad, `log P(objetivo) − log P(tecleado)`, sin pulsar teclas muertas):

| Contexto + tecleado | Objetivo | Ganancia log-prob |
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

Rendimiento en hardware (RP2040-Zero, Silakka54, Core 1 a 240 MHz, 1,15 V VREG):

| Métrica | Valor |
|---|---|
| Latencia por paso de carácter | 11,8 ms |
| Latencia para 64 pasos | 758 ms |
| Bloqueo del Core 0 (USB/matriz) | 0,00 ms |
| BPC de validación (float / MKS1 8-bit) | 1,508 / 1,512 |
| Tamaño del firmware empaquetado | 169.392 bytes (~165,4 KB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en host: inferior a 1 MB en float32 (169.152 parámetros), trivial en cualquier GPU o CPU.
- GPU recomendadas: ninguna en particular; el entrenamiento se realizó en una RTX 3080 en ~4,5 minutos.
- Cabe en cualquier GPU de consumo, e incluso en microcontroladores: el modelo completo reside en SRAM del RP2040 en formato MKS1.
- Opciones de despliegue: `transformers` en host; firmware QMK/Vial con el binario MKS1 en RP2040; el formato MKS1 es específico del ecosistema `makes-sense/keyboard-36kb` / `narasim-teja/halo`.
- Latencia y throughput: 11,8 ms por carácter en RP2040 a 240 MHz (~85 caracteres/s), con 0 ms de bloqueo del core principal del teclado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/keyboard-169kb-pt-br | 169.152 | 64 caracteres | pt (PT-BR) | Apache-2.0 | Hugging Face |
| makes-sense/keyboard-36kb | ~36 KB (S1) | no disponible | en (ASCII, 43 símbolos) | no disponible en la información | Hugging Face |
| Modelos de autocorrección basados en diccionario (p. ej. Hunspell) | no aplica | no aplica | múltiple | variable | software libre |

El modelo de Trecto amplía el `keyboard-36kb` de makes-sense pasando de 43 símbolos ASCII a 55 símbolos con los 12 acentos del portugués, y de un enfoque en inglés a PT-BR. Frente a correctores basados en diccionario, aporta desambiguación contextual (por ejemplo, `esta`/`está`, `mas`/`mais`) que un diccionario no resuelve.

## Limitaciones y advertencias

- Contexto muy corto (64 caracteres): no puede usar contexto más allá de una frase o dos; errores en frases largas son probables.
- Solo portugués de Brasil: no está entrenado para otras variantes del portugués ni para otros idiomas.
- Riesgo de alucinación a nivel de carácter: al ser un modelo generativo, puede proponer formas no válidas fuera del vocabulario de 20.000 palabras; se recomienda validar contra `words_pt.txt`.
- Tarea restringida: no es un modelo de propósito general; no sirve para generación de texto libre, código ni razonamiento.
- Dependencia de la lista de palabras para el filtrado de candidatos; el comportamiento en producción depende de cómo se integre en el firmware.
- Licencia Apache-2.0: permite uso comercial, pero el firmware QMK/Vial y el formato MKS1 tienen sus propias licencias que deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Los pesos raíz en `model.safetensors` son la representación float32 dequantizada de los pesos int8 del firmware; pequeñas diferencias numéricas respecto al binario MKS1 son esperables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/keyboard-169kb-pt-br
- Modelo inspirador (keyboard-36kb): https://huggingface.co/makes-sense/keyboard-36kb
- Repositorio `halo` (arquitectura y formato MKS1): https://github.com/narasim-teja/halo
- Firmware QMK/Vial con soporte PT-BR: https://github.com/Trecto34/vial-qmk/tree/silakka54-makes-sense
- Dataset `nicholasKluge/instruct-aira-dataset-v3`: https://huggingface.co/datasets/nicholasKluge/instruct-aira-dataset-v3
- Dataset `OpenAssistant/oasst2`: https://huggingface.co/datasets/OpenAssistant/oasst2
