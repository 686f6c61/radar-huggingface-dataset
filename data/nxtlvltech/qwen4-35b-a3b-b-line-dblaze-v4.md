# nxtlvltech/Qwen4-35B-A3B-B-Line-DBlaze-V4

## Resumen

Qwen4-35B-A3B-B-Line-DBlaze-V4 es un modelo borrador (drafter) de decodificación especulativa de tipo DFlash2, publicado por nxtlvltech, diseñado específicamente para acelerar la inferencia de Qwen/Qwen4-35B-A3B. No es un modelo generativo autónomo, sino un componente de inferencia que propone tokens candidatos que el modelo objetivo verifica después; con una verificación sin pérdida que mantiene la salida codiciosa idéntica byte a byte. Su relevancia actual radica en que reduce la latencia de generación de un MoE de 35B de parámetros totales con muy poca memoria adicional.

El modelo tiene 395.158.784 parámetros (unos 395,2 millones), 5 capas y un peso activo inferior a 0,5 GB. Se distribuye en safetensors BF16 (753,7 MiB) y GGUF (q8_0 de 411,2 MiB y bf16 de 764,4 MiB), con licencia Apache-2.0. Está entrenado exclusivamente con datos públicos de trayectorias on-policy con licencias permisivas comercialmente y sobre GPUs Intel Arc Pro B70.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash2 (arch GGUF `dflash`, 5 capas), integrado con el mecanismo B-Line; se empareja con tap layers `[19, 23, 27, 31, 35]` del objetivo |
| Parámetros totales | 395.158.784 (395,2 M) |
| Parámetros activos | No aplica (el modelo base objetivo Qwen4-35B-A3B es MoE; el drafter no es MoE) |
| Longitud de contexto | No disponible (el `block_size` de verificación es de 8; `num_target_layers = 40` en el objetivo) |
| Tipos de cuantización | Safetensors: BF16; GGUF: Q8_0 y BF16; en B-Line: INT8 (~400 MiB) e INT4 (~218 MiB) |
| Idiomas soportados | No disponible (depende del modelo objetivo Qwen4-35B-A3B) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (con `config.json`), GGUF (`Q8_0`, `BF16`) y `SHA256SUMS` |

Tabla adicional de ficheros:

| Ruta | Tamaño | Formato | Notas |
|---|---:|---|---|
| `model.safetensors` + `config.json` | 753,7 MiB | BF16 Safetensors | Uso directo en B-Line (~400 MiB INT8 / ~218 MiB INT4 en VRAM), SGLang y vLLM |
| `gguf/Qwen4-35B-A3B-DBlaze-V4-q8_0.gguf` | 411,2 MiB | GGUF Q8_0 | Exportación compacta (< 0,5 GB), `arch=dflash`, 81 tensores |
| `gguf/Qwen4-35B-A3B-DBlaze-V4-bf16.gguf` | 764,4 MiB | GGUF BF16 | Fuente BF16 para recuantización personalizada |
| `SHA256SUMS` | — | SHA-256 | Sumas de control de los 4 artefactos |

## Arquitectura y entrenamiento

Arquitectura de verificador especulativo DFlash2 con 5 capas, tipo drafter, inicializado estrictamente desde el modelo Apache-2.0 RadixArk/Qwen4-35B-A3B-Dflash2 y afinado sobre 11.988 trayectorias on-policy públicas. El mecanismo encaja en las tap layers estándar de Qwen4-35B-A3B (`target_layer_ids = [19, 23, 27, 31, 35]` que corresponden a post-tap `[20, 24, 28, 32, 36]`), con `block_size = 8` y `num_target_layers = 40`. La verificación sin pérdida garantiza paridad exacta de salida codiciosa (24/24 byte-idéntica) con el drafter activado frente a la línea base.

Los datos de entrenamiento son 100 % públicos y permisivos comercialmente (Apache-2.0, CC-BY-4.0, ODC-BY, MIT, CC0-1.0), sin datos NC, SA ni privados, y con cero solapamiento exacto, de prefijo, de 8-gram ni de 13-gram con el conjunto de evaluación. El entrenamiento se realizó sobre GPUs Intel Arc Pro B70. No se detalla si hubo fases de RLHF/DPO específicas para el drafter más allá del ajuste con trayectorias on-policy.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos con un bloque de verificación de 8 tokens que valida el modelo objetivo Qwen4-35B-A3B.
- Verificación sin pérdida: la salida codiciosa es idéntica a la del modelo base (`T=0.0`, drafter ON == baseline).
- Compatibilidad directa (drop-in) con B-Line, SGLang y vLLM mediante safetensors; soporte de GGUF para `llama.cpp`.
- Modos de footprint ajustables en B-Line: INT8 (~400 MiB) e INT4 (~218 MiB) en VRAM.
- Funciona tanto en decodificación codiciosa (`T=0.0`) como en muestreo (`T=1.0`).
- Mejora específica documentada en tool calling/agentes (accept `E[L]` de 2,87 a 6,06, +111 % en 1× B70 INT4 `T=1.0`).
- Depende del modelo objetivo para todas las capacidades generativas (texto, código, matemáticas, razonamiento, tool calling); el drafter no soporta vision, audio ni generación autónoma.

## Casos de uso

- Servicio de inferencia de producción con requisito de latencia: desplegar Qwen4-35B-A3B con el drafter en B-Line permite +4-6,8 % de tokens/s con menos de 0,5 GB de VRAM adicional y sin degradar la salida codiciosa.
- Atención al cliente multi-turno: el drafter acelera las respuestas consecutivas del agente Qwen4-35B-A3B en flujos conversacionales largos, manteniendo el comportamiento base del modelo objetivo.
- Agentes con tool calling: el aumento de acceptación en tareas de herramientas (de 2,87 a 6,06) reduce la latencia percibida en pipelines de agentes multi-paso.
- Aceleración de código y matemáticas: en el conjunto de evaluación (coding, math, reasoning, prose, agent) se observan ganancias de +4,7 % a +6,8 % en tok/s tanto en modo greedy como en muestreo.
- Despliegue en GPU Intel Arc Pro B70: es el escenario validado (una o dos B70), con recomendación de INT8 en 2× B70 e INT4 para el footprint compacto en 1× B70.
- Integración en stacks vLLM/SGLang: al exportar safetensors compatible con el objetivo Qwen4-35B-A3B y taps estándar, puede incorporarse a entornos ya existentes de servido de inferencia.
- Recuantización a medida: a partir del GGUF BF16 (764,4 MiB) se pueden generar cuantizaciones propias para hardware con límites de VRAM distintos.

## Benchmarks y rendimiento

Resultados verificados en Intel Arc Pro B70 con B-Line v1.5.9, sobre Qwen4-35B-A3B en pesos W4 y una suite de 24 prompts sin contaminación (coding, math, reasoning, prose, agent tool-calling), comparando frente a la línea base RadixArk/Qwen4-35B-A3B-Dflash2:

| Configuración | Modo | Baseline (R/R2 Mid) | DBlaze-V4 (NEW) | Velocidad (tok/s) | Accept medio E[L] |
|---|---|---:|---:|---:|---:|
| 1× B70 Default (INT8, ~400 MiB) | T=0.0 greedy | 333,6 tok/s (4,20) | 354,9 tok/s (4,46) | +6,4 % | +6,2 % |
| 1× B70 Default (INT8, ~400 MiB) | T=1.0 muestreo | 298,5 tok/s (3,74) | 318,8 tok/s (3,97) | +6,8 % | +6,1 % |
| 1× B70 Compact (INT4, ~218 MiB) | T=0.0 greedy | 341,4 tok/s (4,24) | 357,3 tok/s (4,43) | +4,7 % | +4,6 % |
| 1× B70 Compact (INT4, ~218 MiB) | T=1.0 muestreo | 303,8 tok/s (3,76) | 320,3 tok/s (4,01) | +5,4 % | +6,8 % |
| 2× B70 Default (INT8, ~400 MiB) | T=0.0 greedy | 468,7 tok/s (4,03) | 487,6 tok/s (4,31) | +4,0 % | +6,9 % |
| 2× B70 Default (INT8, ~400 MiB) | T=1.0 muestreo | 426,6 tok/s (3,72) | 445,1 tok/s (3,89) | +4,3 % | +4,7 % |
| 2× B70 Compact (INT4, ~218 MiB) | T=1.0 muestreo | 423,7 tok/s (3,74) | 440,2 tok/s (3,93) | +3,9 % | +5,2 % |

Notas de paridad declaradas por el autor: en 2× B70 con INT4 y `T=0.0` la mejora medida es de +1,7 %, por debajo del umbral del 2 % que consideran aceptable; a concurrencia alta (2× B70, `C=8`) hay paridad operativa (862,5 tok/s `T=0.0`, 856,8 tok/s `T=1.0`, +1,3 %). Los GGUF están verificados estructuralmente (81/81 tensores, `arch=dflash`, `block_size=8`, `target_layers=[20,24,28,32,36]`), pero no se han publicado mediciones en runtime de `llama.cpp`.

## Requisitos de hardware

- VRAM del drafter: ~400 MiB en INT8 y ~218 MiB en INT4 en B-Line; safetensors BF16 pesan 753,7 MiB en disco; GGUF Q8_0 411,2 MiB y BF16 764,4 MiB.
- VRAM total: no disponible para el modelo objetivo Qwen4-35B-A3B; el drafter se añade al despliegue del objetivo.
- GPU validadas: Intel Arc Pro B70 (1 y 2 unidades). No hay datos publicados de rendimiento en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible; el borrador en sí cabe en cualquier GPU con ~0,5 GB libres, pero la viabilidad final depende del modelo objetivo de 35B.
- Opciones de despliegue: B-Line (`bline-server`), SGLang y vLLM con safetensors; GGUF para `llama.cpp` (verificado solo estructuralmente).
- Latencia y throughput: ~318-357 tok/s por B70 en decodificación individual; ~440-488 tok/s con 2× B70; 856,8-862,5 tok/s a concurrencia 8 en 2× B70.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Rendimiento (tok/s, T=0.0, 1× B70 INT8) | Contexto |
|---|---:|---|---|---:|---|
| Qwen4-35B-A3B-B-Line-DBlaze-V4 | 395,2 M | Safetensors, GGUF | Apache-2.0 | 354,9 | Se apoya en el objetivo Qwen4-35B-A3B |
| RadixArk/Qwen4-35B-A3B-Dflash2 (baseline) | No disponible | Safetensors | Apache-2.0 | 333,6 | Se apoya en Qwen4-35B-A3B |
| Otros drafters para Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen4-35B-A3B como objetivo y un motor compatible (B-Line, SGLang, vLLM o `llama.cpp`).
- Los GGUF están verificados solo estructuralmente; no hay mediciones publicadas de rendimiento en `llama.cpp`.
- En 2× B70 con INT4 y `T=0.0` la ganancia cae a +1,7 %; a concurrencia 8 en 2× B70 hay paridad operativa (+1,3 %).
- Todo el rendimiento publicado procede de GPUs Intel Arc Pro B70; no hay datos en A100, H100 ni RTX.
- Hereda los sesgos y riesgos de alucinación del modelo objetivo Qwen4-35B-A3B, que no se detallan en la model card.
- Idiomas soportados no disponibles en la model card; dependen del modelo base.
- Repositorio recién creado (0 descargas, 0 likes) y pipeline no disponible; falta validación independiente por terceros.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar la compatibilidad con la del modelo objetivo y con los pesos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-DBlaze-V4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter inicial: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor B-Line: https://github.com/nxtlvlyt/b-line
