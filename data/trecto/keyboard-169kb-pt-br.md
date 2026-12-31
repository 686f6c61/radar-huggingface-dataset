# Trecto/keyboard-169kb-pt-br

## Resumen
`Trecto/keyboard-169kb-pt-br` es un modelo de lenguaje a nivel de carácter (character-level) de 169.152 parámetros, desarrollado por el usuario Trecto, que implementa una arquitectura tipo Llama (`LlamaForCausalLM` con SwiGLU, RMSNorm, RoPE y embeddings atados) entrenado para autocorrección y acentuación automática de portugués de Brasil (PT-BR). El modelo está pensado para ejecutarse íntegramente en microcontroladores, y el autor lo ha probado en vivo sobre un RP2040-Zero integrado en un teclado mecánico split Silakka54 con firmware QMK/Vial.

El problema que resuelve es muy concreto: en teclados cuyas teclas no incluyen caracteres acentuados, o cuando el usuario escribe rápido sin usar teclas muertas, el modelo predice la forma acentuada o corregida del carácter siguiente a partir de los últimos 64 caracteres de contexto. Parte del enfoque `makes-sense/keyboard-36kb` (escala S1) y amplía el vocabulario de 43 símbolos ASCII a 55 símbolos PT-BR, incluyendo los 12 caracteres acentuados (`á à â ã é ê í ó ô õ ú ç`).

Es relevante porque demuestra que un LM útil para corrección contextual puede caber en 169 KB de firmware (formato binario int8 `MKS1`) y ejecutarse con un coste computacional muy bajo: el autor reporta 11,8 ms por paso de carácter en el RP2040 a 240 MHz, sin bloquear el núcleo que gestiona la matriz del teclado y el USB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), con SwiGLU, RMSNorm, RoPE y embeddings atados |
| Parametros totales | 169.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantizacion | int8 simétrico por tensor con clipping por búsqueda en rejilla (`MKS1`); checkpoint raíz en float32 dequantizado |
| Idiomas soportados | portugués (pt), variante PT-BR |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32 dequantizado) y binario `MKS1` (`packed/student_pt_s1.bin`, 169.392 bytes) |

Dimensiones adicionales de la arquitectura:

| Parametro | Valor |
|---|---|
| Vocabulario | 55 símbolos (0..42 ASCII/especiales + 43..54 acentuados) |
| Hidden size | 48 |
| Capas | 6 |
| Cabezas de atención | 4 (`head_dim = 12`) |
| Tamaño intermedio FFN | 128 |
| RoPE theta | 100,0 |
| BPC de validación (float / int8 MKS1) | 1,508 / 1,512 bits por carácter |

## Arquitectura y entrenamiento
Se trata de un transformer causal denso estándar de tipo Llama, con 6 capas, ancho de 48, 4 cabezas de atención de dimensión 12, FFN de 128 unidades con activación SwiGLU y embeddings atados entre entrada y salida. El vocabulario de 55 símbolos opera a nivel de carácter, no de subpalabra: cada token es un carácter individual, lo que es lo que permite que un modelo de este tamaño tenga utilidad real en tareas de corrección y acentuación locales.

El entrenamiento consta de dos fases. Primero, un preentrenamiento base de 12.000 pasos sobre un corpus de 40 millones de caracteres de portugués brasileño limpio extraído de `nicholasKluge/instruct-aira-dataset-v3` y de conversaciones en portugués de `OpenAssistant/oasst2`, con una partición de validación reservada de 0,5 millones de caracteres; el autor indica que se ejecutó en una RTX 3080. Después, una destilación carácter a carácter desde un profesor Llama PT-BR de 6,8 millones de parámetros (`val_bpc = 1,355`) hacia el estudiante de 169.000 parámetros, con una función de pérdida combinada `0,35 CE + 0,65 KL`, temperatura 1,5 y 6.000 pasos. El profesor incluía vocabulario técnico y de desarrollo ampliado y cobertura específica de los cuatro *porquês* del portugués brasileño (`por que`, `porque`, `por quê`, `porquê`). La cuantización a int8 es simétrica por tensor con clipping ajustado por búsqueda en rejilla, y el autor reporta un sobrecoste de 0,004 bits por carácter en la BPC de validación.

## Capacidades
- Predicción del carácter siguiente a nivel de carácter en portugués brasileño, con ventana de 64 caracteres.
- Acentuación automática contextual: predice `á`, `à`, `â`, `ã`, `é`, `ê`, `í`, `ó`, `ô`, `õ`, `ú` y `ç` sin que el usuario pulse teclas muertas.
- Corrección contextual de palabras: distingue pares que solo se diferencian por contexto, como `mas`/`mais`, `esta`/`está`, `e`/`é` y `a`/`há`.
- Detección de errores tipográficos simples en contexto, por ejemplo `obirgado` frente a `obrigado`.
- Ejecución en microcontrolador con inferencia en punto fijo Q15 y matmul por bloques int16, caché KV en int8 y el modelo completo residente en SRAM.
- Compatible con `transformers` (checkpoint dequantizado en float32) y con el pipeline `text-generation`.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio: el modelo es un predictor de caracteres de 169 KB y su ámbito es exclusivamente la autocompletación y corrección textual local.

## Casos de uso
- Acentuación en tiempo real en teclados sin teclas muertas: el modelo consume los últimos 64 caracteres y propone la forma acentuada del siguiente carácter; el autor lo ha probado en un Silakka54 con ABNT2 sin pulsar ninguna tecla de acento, corrigiendo `voce`, `tambem`, `amanha`, `informacao`, `coracao` y `dificil` sobre la marcha.
- Autocorrección contextual en firmware QMK/Vial: el binario `MKS1` de 169.392 bytes se compila dentro del firmware y se ejecuta en el Core 1 del RP2040, de modo que la corrección ocurre en el propio teclado sin depender del sistema operativo anfitrión ni de la nube.
- Teclados personalizados y dispositivos de entrada DIY: encaja en placas con SRAM limitada (RP2040-Zero y similares) donde no es viable un modelo de subpalabras ni un servicio externo, con 11,8 ms por paso de carácter y 0,00 ms de bloqueo del Core 0 dedicado a USB y matriz.
- Corrección de pares homófonos o casi homógrafos en portugués: útil para distinguir `mas`/`mais`, `esta`/`está`, `e`/`é`, `a`/`há` en el momento de la escritura, donde un diccionario estático no puede decidir.
- Preprocesado de texto en el borde: para entradas de texto en portugués generadas en dispositivos con poca memoria, el modelo puede normalizar acentuación antes de enviar el texto a un pipeline posterior, reduciendo tráfico y dependencias.
- Prototipado e investigación en modelos de lenguaje ultracompactos a nivel de carácter: el script `train_pt_s1.py` incluido permite reproducir el entrenamiento y la exportación a `MKS1`, lo que lo convierte en una base para experimentos de destilación y cuantización de LM en el borde.

## Benchmarks y rendimiento
El autor publica dos tipos de evaluación: ganancias de log-probabilidad (`log P(objetivo) - log P(escrito)`) con los pesos int8 `MKS1` y sin pulsar teclas muertas, y una medición de latencia sobre hardware real.

Evaluación de acentuación y corrección contextual (pesos int8 `MKS1`):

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

Métricas de calidad del lenguaje: BPC de validación de 1,508 bits por carácter en float y 1,512 en int8 `MKS1` (sobrecoste de cuantización de 0,004 bpc).

Rendimiento en hardware: el motor es un matmul en punto fijo Q15 con bloques int16 y caché KV en int8, con los 169 KB activos residentes en SRAM, ejecutado en el Core 1 del RP2040 mediante ChibiOS (`RP_CORE1_START`) a 240 MHz con VREG a 1,15 V. Latencia medida de 11,8 ms por paso de carácter (758 ms para 64 pasos, aproximadamente 56 veces más rápido que el soft-float de serie en RP2040) y 0,00 ms de bloqueo del Core 0 para USB y matriz. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia en microcontrolador: 169.392 bytes de peso `MKS1` en int8, residentes en SRAM del RP2040-Zero; probado en un Silakka54 con firmware `vial_led_kvm_ms`.
- Inferencia en `transformers`: el checkpoint raíz almacena los pesos dequantizados en float32, de modo que la huella en memoria es mayor que la del binario int8; el tamaño del repositorio en el Hub figura como 0,0 GB.
- GPU: no se menciona ninguna GPU de inferencia; el entrenamiento base se realizó en una RTX 3080. Cabe en cualquier GPU de consumo y también en CPU, dado el tamaño del modelo.
- Opciones de despliegue: `transformers` para el checkpoint safetensors y el binario `MKS1` compilado en firmware QMK para RP2040. El autor no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,8 ms por paso de carácter en RP2040 a 240 MHz, equivalente a unos 85 pasos por segundo, y 758 ms para una ventana completa de 64 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/keyboard-169kb-pt-br | 169.152 | 64 caracteres | apache-2.0 | Carácter, PT-BR, autocorrección y acentuación en microcontrolador | Hugging Face, safetensors + binario MKS1 |
| makes-sense/keyboard-36kb | no disponible | no disponible | no disponible | Carácter, 43 símbolos ASCII, escala S1 en la que se inspira este modelo | Hugging Face |
| Profesor char-level Llama PT-BR del autor | 6,8 M | no disponible | no disponible | Carácter, PT-BR, `val_bpc = 1,355`, usado como profesor en la destilación | no disponible |

## Limitaciones y advertencias
- Ventana de contexto de solo 64 caracteres: no hay coherencia a nivel de documento ni de conversación larga; la corrección depende exclusivamente del contexto inmediato.
- Modelo a nivel de carácter con 169.152 parámetros: su uso queda limitado a predicción y corrección de caracteres; no es adecuado como asistente conversacional ni para generación de texto extenso.
- El vocabulario cubre 55 símbolos, incluidos los 12 acentuados del portugués brasileño; no se documenta soporte para otros idiomas ni para caracteres fuera de ese conjunto.
- El resultado del caso de prueba real, `muito obirgado` → `muito obrigado`, no aparece corregido en la salida transcrita por el autor, lo que indica que la corrección contextual no es completa y puede fallar en errores tipográficos internos de palabra.
- La evaluación publicada es cualitativa y de ganancia de log-probabilidad en 13 pares concretos, no un benchmark estandarizado; no hay datos de MMLU, HumanEval ni GSM8K.
- Licencia apache-2.0: permite uso comercial con atribución y aviso de licencia; conviene conservar el texto de la licencia y los créditos al empaquetar el modelo en firmware.
- La ganancia de log-probabilidad no equivale a precisión de corrección: el modelo puntúa la forma objetivo por encima de la escrita, pero la integración en el teclado debe decidir cuándo aplicar la sustitución y aplicar salvaguardas para no introducir cambios no deseados.
- El entrenamiento se apoya en datasets conversacionales (`instruct-aira-dataset-v3`, `oasst2`), por lo que puede heredar sesgos de esas fuentes; el autor no documenta análisis de sesgo.
- Detalle de la model card incompleto en el material disponible: el ejemplo de inicio rápido con `transformers` aparece truncado, de modo que no se ha podido verificar el uso exacto de la API en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Trecto/keyboard-169kb-pt-br
- Firmware QMK/Vial del autor (rama `silakka54-makes-sense`): https://github.com/Trecto34/vial-qmk/tree/silakka54-makes-sense
- Modelo inspirador: https://huggingface.co/makes-sense/keyboard-36kb
- Dataset de entrenamiento: https://huggingface.co/datasets/nicholasKluge/instruct-aira-dataset-v3
- Dataset de conversaciones: https://huggingface.co/datasets/OpenAssistant/oasst2
- Documentación de Transformers: https://huggingface.co/docs/transformers
