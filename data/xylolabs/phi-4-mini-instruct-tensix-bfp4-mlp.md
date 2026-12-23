# Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tensix-BFP4-MLP es una version cuantizada de microsoft/Phi-4-mini-instruct, publicada por Xylolabs, orientada especificamente al hardware de aceleracion de Tenstorrent (arquitectura Tensix). El modelo convierte los pesos del transformer original a bloques de coma flotante de baja precision: las capas MLP se almacenan en `bfloat4_b` y las de atencion en `bfloat8_b`, mientras el resto de tensores permanecen en BF16, todo empaquetado como tiles de Tensix en la carpeta `bfp4-packed/`.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue optimizado para chips Blackhole (TT-QuietBox 2) mediante el runtime `tensix-runner` y la libreria `ttnn`. El repositorio ocupa 4,7 GB y declara una divergencia media de KL de 0,050273 frente al modelo base en BF16 sobre 16.312 posiciones de texto en ingles y coreano. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Phi-4-mini-instruct); pesos cuantizados en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto de tensores en BF16 (block floating point) |
| Idiomas soportados | Ingles (etiqueta del repo); la evaluacion KL incluye tambien coreano |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), desempaquetables a BF16 con `tensix_bfp.packed unpack`; safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer denso de la familia Phi-4 de Microsoft, y no ha sido reentrenado: se trata de una cuantizacion post-entrenamiento a bloques de coma flotante (`bfloat4_b` y `bfloat8_b`) disenada para ejecutarse en los nucleos Tensix de Tenstorrent. La cuantizacion se aplica de forma selectiva: las capas MLP usan 4 bits de bloque y las de atencion 8 bits de bloque, lo que reduce el tamano del repositorio a 4,689 GB empaquetados manteniendo una divergencia media de KL de 0,050273 respecto a BF16.

El pipeline de cuantizacion se distribuye en el repositorio `XylolabsInc/tensix-bfp-gptq` y el runtime de ejecucion en `XylolabsInc/tensix-runner` (v0.2.0 o superior). En las pruebas publicadas sobre Blackhole `p300c`, las capas 0, 16 y 31 alcanzan un PCC mayor o igual a 0,999988 y la decodificacion greedy coincide con Transformers en 32 de 32 tokens. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO, ya que el modelo base no se describe en esta ficha.

## Capacidades

- Generacion de texto en ingles, heredada de Phi-4-mini-instruct.
- Razonamiento y resolucion de problemas de dificultad media, segun las capacidades del modelo base.
- Generacion de codigo y matematicas, segun el modelo base.
- Ejecucion en hardware Tenstorrent (Blackhole `p300c`) mediante `tensix-runner`.
- Decodificacion greedy verificada contra Transformers (32/32 tokens coincidentes).
- Soporte de cuantizacion mixta por capa (4 bits en MLP, 8 bits en atencion).
- No se documentan tool calling, function calling, modo thinking ni capacidades multimodales en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en chips Blackhole mediante `tensix-runner`, aprovechando la cuantizacion `bfloat4_b`/`bfloat8_b` para reducir el consumo energetico (0,629 J/token en configuracion de 1 chip).
- Inferencia de bajo consumo en edge o servidores con TT-QuietBox 2: con 75,6 W en 1 chip y 120,48 tok/s de decodificacion sostenida, es adecuado para entornos donde la eficiencia energetica es critica.
- Evaluacion de cuantizacion: el modelo sirve como referencia para medir el impacto de la cuantizacion BFP4/BFP8 frente a BF16 usando la metrica KL publicada.
- Chat y asistencia en ingles: al derivar de Phi-4-mini-instruct, mantiene capacidades conversacionales para tareas de generacion de texto en ingles.
- Prototipado en investigacion de hardware: util para validar kernels `ttnn` y el pipeline `tensix-bfp-gptq` en nuevas versiones de `tt-metal`.
- Desempaquetado a BF16: mediante `python -m tensix_bfp.packed unpack` se puede recuperar una version BF16 para ejecutar en GPUs convencionales o para inspeccion de pesos.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Divergencia media de KL frente a BF16: 0,050273 sobre 16.312 posiciones en ingles y coreano. PCC por capa en las capas 0, 16 y 31: mayor o igual a 0,999988. Coincidencia greedy con Transformers: 32/32 tokens.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria de chips Tenstorrent, no en GPU convencional.
- GPU recomendadas: no disponible para GPU; el hardware objetivo es Tenstorrent Blackhole `p300c` (TT-QuietBox 2).
- Configuraciones de chips: 1, 2 o 4 chips Blackhole, con rendimiento creciente segun la tabla anterior.
- Consumo: 75,6 W (1 chip), 123,0 W (2 chips), 202,8 W (4 chips).
- Despliegue: `tensix-runner` v0.2.0 o superior; tambien es posible desempaquetar a BF16 con `tensix_bfp.packed unpack` para usar en otros runtimes.
- Latencia y throughput: 120,48 tok/s sostenidos en 1 chip; 158,71 tok/s en 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tensix-BFP4-MLP | no disponible | no disponible | BFP4/BFP8/BF16 | MIT | Tenstorrent Blackhole |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible | BF16 | MIT | GPU/CPU |
| Otras cuantizaciones de Phi-4-mini (GGUF, AWQ) | no disponible | no disponible | 4-8 bits enteros | MIT | GPU/CPU |

No se dispone de datos comparativos de benchmarks frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta cuantizado especificamente para tiles Tensix; no es directamente ejecutable en GPUs sin desempaquetar a BF16.
- La divergencia KL de 0,050273 implica una perdida de fidelidad respecto a BF16 que puede afectar a tareas sensibles.
- El idioma declarado es ingles; la evaluacion incluye coreano pero no se garantiza soporte multilingue amplio.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.
- El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.
- La licencia MIT permite uso comercial, pero se debe citar microsoft/Phi-4-mini-instruct.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni longitud de contexto del modelo base en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
