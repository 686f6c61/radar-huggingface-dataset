# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo microsoft/Phi-4-mini-instruct, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole/Wormhole) mediante el stack tt-metal y ttnn. El modelo aplica cuantizacion en bloque de punto flotante (block-floating-point, BFP) con formato `bfloat4_b` en las capas MLP y `bfloat8_b` en las capas de atencion, manteniendo el resto de tensores en BF16. Los pesos se almacenan en formato de tiles nativos de Tensix dentro del directorio `bfp4-packed/`, con un tamano empaquetado de 4,689 GB.

El modelo base es un transformer de la familia Phi-4-mini de Microsoft, orientado a generacion de texto en ingles y disenado para tareas de razonamiento, codigo y matematicas en un formato compacto. La relevancia de esta variante radica en que demuestra una ruta de despliegue de LLMs sobre hardware no-GPU (ASICs de Tenstorrent), con metricas publicadas de rendimiento y consumo energetico en chips Blackhole p300c.

La cuantizacion reportada alcanza un KL medio de 0,050273 frente a BF16 sobre 16.312 posiciones en ingles y coreano, y la decodificacion greedy coincide con Transformers en 32/32 tokens en las capas verificadas (0, 16 y 31 con PCC >= 0,999988).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: microsoft/Phi-4-mini-instruct) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MLP), `bfloat8_b` (atencion), BF16 para el resto |
| Idiomas soportados | Ingles (tag `en`); la evaluacion KL incluye tambien coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`), 4,689 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Phi-4-mini-instruct de Microsoft, sin cambios estructurales. La modificacion introducida por Xylolabs es exclusivamente de cuantizacion: las matrices de las capas MLP se representan en `bfloat4_b` y las de atencion en `bfloat8_b`, ambos formatos de punto flotante en bloque propios de Tensix, mientras que el resto de tensores permanece en BF16. Los pesos se almacenan como tiles Tensix empaquetados y se desempaquetan a BF16 mediante la herramienta `tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). La validacion de la cuantizacion se realiza mediante divergencia KL frente a BF16 sobre 16.312 posiciones en ingles y coreano, con un valor medio de 0,050273. Las capas 0, 16 y 31 alcanzan un PCC >= 0,999988 y la decodificacion greedy coincide con Transformers en 32 de 32 tokens.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Razonamiento, codigo y matematicas heredados del modelo base Phi-4-mini-instruct.
- Inferencia sobre hardware Tenstorrent Tensix (Blackhole p300c y, por extension del stack, Wormhole) mediante `tensix-runner` v0.2.0 o superior.
- Ejecucion multi-chip: se reportan mediciones con 1, 2 y 4 chips.
- Decodificacion trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado en tiles Tensix y se carga directamente con `tensix-runner`, lo que permite servir generacion de texto en aceleradores Blackhole sin depender de GPUs NVIDIA o AMD.
- Inferencia de bajo consumo energetico: con 75,6 W y 0,629 J/token en un solo chip Blackhole, es adecuado para entornos con restricciones de potencia o despliegues en el borde.
- Evaluacion de cuantizacion BFP en produccion: sirve como referencia para validar la fidelidad de `bfloat4_b`/`bfloat8_b` frente a BF16 usando la metrica KL publicada y la coincidencia greedy.
- Servicio de chat o generacion de texto en ingles: el modelo base Phi-4-mini-instruct esta orientado a asistencia conversacional y tareas de razonamiento de proposito general.
- Escalado horizontal en TT-QuietBox 2: las mediciones con 2 y 4 chips (hasta 158,71 tok/s sostenidos) permiten planificar despliegues multi-chip para mayor throughput.
- Prototipado de pipelines de IA sobre tt-metal/ttnn: util para equipos que integran modelos en el stack de Tenstorrent y necesitan un modelo de referencia con benchmarks reproducibles.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, traced decode, MTP off, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KL medio vs BF16 | 0,050273 |
| Posiciones evaluadas | 16.312 (ingles y coreano) |
| PCC capas 0, 16, 31 | >= 0,999988 |
| Coincidencia greedy | 32/32 tokens |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Tensix (Blackhole p300c; el stack tt-metal/ttnn cubre tambien Wormhole).
- Tamano empaquetado: 4,689 GB en `bfp4-packed/`.
- VRAM: no aplica; el modelo se ejecuta en memoria on-chip/LPDDR de Tenstorrent, no en GPU.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2).
- Despliegue: `tensix-runner` v0.2.0+ y utilidades de `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual de tiles Tensix.
- Throughput sostenido: 120,48 tok/s (1 chip), 154,63 tok/s (2 chips), 158,71 tok/s (4 chips).
- Eficiencia energetica: 0,629 J/token en 1 chip; empeora con el escalado (1,278 J/token en 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP | no disponible | no disponible | Tiles Tensix BFP4/BFP8 | MIT | Tenstorrent Blackhole/Wormhole |
| microsoft/Phi-4-mini-instruct (BF16) | no disponible | no disponible | Safetensors BF16 | MIT | GPU/CPU |
| Otras variantes cuantizadas de Phi-4-mini (GPTQ/AWQ/GGUF) | no disponible | no disponible | GGUF/GPTQ | MIT | GPU/CPU |

La comparativa se limita a la relacion con el modelo base y variantes de cuantizacion estandar; no se dispone de datos de rendimiento de esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en hardware Tenstorrent; no se puede cargar con transformers estandar sin desempaquetar los tiles a BF16.
- Idiomas: solo ingles declarado; el coreano aparece en la evaluacion KL pero no como idioma soportado oficialmente.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas tras la cuantizacion.
- La cuantizacion `bfloat4_b` en MLP introduce una divergencia KL de 0,05 frente a BF16, que puede afectar a tareas sensibles a precision.
- El rendimiento energetico empeora al escalar a 4 chips (1,278 J/token frente a 0,629 J/token en 1 chip).
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.
- Licencia MIT heredada del modelo base; se recomienda revisar `NOTICE` y `CODE_LICENSE` del repositorio.
- No hay datos publicados de tool calling, agentes ni capacidades multimodales; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
