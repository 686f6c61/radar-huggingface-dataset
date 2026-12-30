# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tensix-BFP4 es una cuantizacion en bloque de punto flotante (block floating point) del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs y empaquetada especificamente para el acelerador Tensix de Tenstorrent (Blackhole y Wormhole). No es un modelo nuevo: es un artefacto de pesos optimizado para ejecutarse en hardware de Tenstorrent mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`, con formatos `bfloat4_b` y `bfloat8_b` propios del bloque flotante de Tensix.

El modelo subyacente, Qwen3.5-9B-Base, es un modelo fundacional multimodal de Qwen con arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con Mixture-of-Experts disperso, entrenado con fusion temprana de tokens multimodales y cobertura de 201 idiomas y dialectos. La version publicada aqui es la variante pre-entrenada (sin ajuste instructivo), pensada para fine-tuning, experimentos de aprendizaje en contexto y desarrollo.

Su relevancia actual es doble: por un lado, permite ejecutar un modelo de 9B en hardware no-GPU de Tenstorrent con anchos de banda y consumo muy contenidos (70,6 W y 1,108 J/token en un solo chip Blackhole `p300c` con `bfp4-packed`); por otro, demuestra la viabilidad de cuantizaciones de 4 bits en bloque con perdida muy baja (KL media de 0,02453 frente al BF16 en 8.188 posiciones de texto en ingles y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (atencion lineal) + Mixture-of-Experts disperso; transformer multimodal con fusion temprana |
| Parametros totales | 9B (segun el nombre del modelo base; recuento exacto de parametros activos no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (carpeta `bfp4-packed/`, 9,377 GB) y `bfloat8_b` (carpeta `bfp8-packed/`, 12,833 GB); resto de tensoras en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato Tensix (`bfp4-packed/`, `bfp8-packed/`); no son pesos GGUF ni safetensors estandar de PyTorch |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida que combina Gated Delta Networks con una capa Mixture-of-Experts dispersa. Esta combinacion busca alto rendimiento en inferencia con baja latencia y coste computacional, al estilo de los modelos con atencion lineal y expertos dispersos. La model card del modelo base menciona entrenamiento con fusion temprana de tokens multimodales (vision y texto), paridad con Qwen3 y mejora sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual. Tambien se cita escalado de aprendizaje por refuerzo en entornos multiagente de hasta un millon de agentes, aunque no se detallan cifras de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras tecnicas de alineamiento.

La aportacion tecnica de esta publicacion de Xylolabs es la cuantizacion en bloque de punto flotante especifica de Tensix. Los tensores de atencion, MLP y DeltaNet (salvo las proyecciones `a`/`b`, que quedan en `bfloat8_b`) se cuantizan a `bfloat4_b` en la carpeta `bfp4-packed/`, mientras que `bfp8-packed/` cuantiza atencion, DeltaNet y MLP a `bfloat8_b`. El resto de pesos (embeddings, normalizaciones, sesgos) permanecen en BF16/FP32. La perdida de calidad se evalua con KL divergence media sobre 8.188 posiciones de texto plano en ingles y coreano: 0,02453 para BFP4 y 0,00064 para BFP8. Las capas 0, 16 y 31 alcanzan PCC >= 0,999993 y la decodificacion greedy coincide con Transformers en 32/32 tokens en todas las filas evaluadas.

## Capacidades

- Generacion de texto autoregresiva en modo base (continuacion y aprendizaje en contexto); no es un modelo instructivo por defecto.
- Razonamiento, programacion, matematicas y comprension visual heredados de Qwen3.5-9B-Base (fusion temprana multimodal).
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text` y la ejecucion con imagen (`--image`) funciona en Blackhole con `tensix-runner` v0.4.0 o superior.
- Cobertura multilingue de 201 idiomas y dialectos segun el modelo base.
- Los tokens de control de chat (tipo `im_start`/`im_end`) estan entrenados para permitir PEFT tipo LoRA eficiente con la plantilla oficial, sin necesidad de reentrenar embeddings.
- Soporte de ejecucion trazada (`--trace`) en `tensix-runner` para decodificacion de texto, y modo MTP disponible en la configuracion del runner (desactivado en las mediciones publicadas).
- No se documentan capacidades de tool calling, function calling, modo agente, thinking mode, audio u otras en la informacion disponible; al tratarse de un modelo base, estas capacidades dependen del fine-tuning posterior.

## Casos de uso

- Fine-tuning especifico de dominio sobre el modelo base: las etiquetas de control de chat y el diseno de vocabulario permiten adaptar el modelo con LoRA/PEFT a tareas concretas (clasificacion, extraccion, asistencia) sin grandes costes de embedding.
- Despliegue en infraestructura Tenstorrent sin GPU: la cuantizacion BFP4 permite ejecutar el modelo en un TT-QuietBox 2 con Blackhole p300c a 70,6 W y ~64 tokens/s en estado estacionario en un solo chip, adecuado para entornos con restricciones de potencia o de refrigeracion.
- Experimentacion con atencion lineal y MoE: util para investigacion sobre arquitecturas hibridas DeltaNet+MoE y sobre el efecto de cuantizacion de 4 bits en bloque en calidad de decodificacion.
- Evaluacion de perdida por cuantizacion: la carpeta `bfp8-packed/` (\(\mathrm{KL}=0{,}00064\)) frente a `bfp4-packed/` (\(\mathrm{KL}=0{,}02453\)) permite comparar el compromiso calidad/memoria en un mismo modelo y hardware.
- Procesamiento de imagen y texto en el borde: la ejecucion multimodal en Blackhole habilita tareas de descripcion o comprension de imagenes en hardware de bajo consumo.
- Pruebas de escalado de tensor－parallel: los datos publicados de TP2/TP4 con `FABRIC_1D_RING` (hasta 131,32 tokens/s con 4 chips) sirven para validar despliegues multimodulo en entornos Blackhole.
- Base para destilacion o generacion sintetica de datos: al ser un modelo base con licencia Apache 2.0, puede usarse para generar datos de entrenamiento o evaluacion sin restricciones de uso comercial.

## Benchmarks y rendimiento

Benchmarks publicados por Xylolabs en Tenstorrent Blackhole (`p300c`, 180 W TDP, relojes de serie, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, TP2/TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |
| `bfp8-packed/` | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 |
| `bfp8-packed/` | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 |

Calidad de cuantizacion (KL divergence media sobre 8.188 posiciones de texto plano en ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atencion, MLP y DeltaNet (salvo `a`/`b`); `bfloat8_b` en `a`/`b`; resto BF16/FP32 | 9,377 | 0,02453 |
| `bfp8-packed/` | `bfloat8_b` en atencion, DeltaNet y MLP; resto BF16/FP32 | 12,833 | 0,00064 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este artefacto.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tensix de Tenstorrent, concretamente Blackhole `p300c` (TT-QuietBox 2) con 180 W TDP; las mediciones se realizaron con relojes de serie y batch 1. Tambien se menciona Wormhole como familia soportada.
- Requiere al menos un chip para `bfp4-packed/` y `bfp8-packed/`; las configuraciones TP2 y TP4 se han probado con `FABRIC_1D_RING`.
- Consumo publicado: 70,6 W (1 chip, BFP4), 134,4 W (2 chips, BFP4), 234,9 W (4 chips, BFP4); 74,0 W, 142,7 W y 250,8 W respectivamente para BFP8.
- Importe del repositorio: 16,7 GB en total. Tamanos empaquetados: 9,377 GB (`bfp4-packed/`) y 12,833 GB (`bfp8-packed/`).
- No es compatible directamente con GPU convencionales ni con vLLM, llama.cpp, Ollama o TGI a partir de estos pesos: el formato es Tensix BFP y requiere `tensix-runner` v0.4.0 o superior y `tensix-kernels` (rama v0.4.0).
- Herramientas de conversión: `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq` permite descomprimir a BF16.
- Latencia y throughput: 56,03 tokens/s (tg128 d0) con 1 chip y 120,18 tokens/s con 4 chips en BFP4; 40,95 y 95,14 tokens/s en BFP8. El primer arranque compila los kernels y tarda mas.
- No hay estimaciones de VRAM ni requisitos de GPU publicados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-Tensix-BFP4 (este) | 9B | no disponible | BFP4/BFP8 Tensix, Blackhole/Wormhole | Apache 2.0 | Cuantizado para Tenstorrent, 9,377 GB empaquetado, 70,6 W en 1 chip |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | safetensors BF16 estandar, GPU/CPU | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad y formato |
| Qwen3-VL (familia) | no disponible | no disponible | estandar | no disponible | La model card de Qwen3.5 indica superioridad de Qwen3.5 frente a Qwen3-VL en razonamiento, codigo, agentes y vision |
| Alternativas cuantizadas GGUF de modelos 9B | 9B aprox. | variable | GGUF, llama.cpp/Ollama | variable | Formato y ecosistema distintos; no sustituyen este artefacto en hardware Tensix; no hay comparacion directa publicada |

No se dispone de comparaciones de rendimiento en benchmarks academicos frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base (pre-entrenado), no instructivo: la interaccion directa no es el uso previsto; se recomienda fine-tuning o aprendizaje en contexto.
- La cuantizacion BFP4 introduce perdida medible (KL media 0,02453) frente a BFP8 (0,00064); en tareas sensibles conviene evaluar el impacto antes de produccion.
- No hay datos publicados sobre longitud de contexto, parametros activos, composicion del dataset ni sesgos conocidos; deben validarse en el despliegue.
- La cobertura de 201 idiomas proviene de la model card del modelo base; no se detallan niveles de calidad por idioma.
- El formato Tensix BFP no es portable a vLLM, llama.cpp o TGI sin desempaquetado a BF16; queda restringido al ecosistema `tensix-runner`/`tt-metal`/`ttnn`/`tt-forge`.
- El primer arranque requiere compilacion de kernels en `tensix-kernels`, con tiempo de arranque elevado.
- Las mediciones publicadas se han realizado en hardware Blackhole `p300c` con `ttnn 0.83.0` y una version concreta de `tensix-runner` (2026-12-15 a 2026-12-18); otras revisiones pueden cambiar el rendimiento.
- Riesgo de alucinacion: al ser un modelo base sin ajuste instructivo, no se han publicado evaluaciones de fidelidad ni de tasa de alucinacion.
- Licencia Apache 2.0 heredada del modelo base; existe un fichero `NOTICE` con los cambios de Xylolabs. El proyecto es independiente y no esta afiliado a Tenstorrent Inc., que mantiene las marcas Tenstorrent, Tensix, Blackhole y Wormhole.
- El tamano del repositorio (16,7 GB) incluye varias carpetas de cuantizacion; descargar solo `bfp4-packed/*` o `bfp8-packed/*` segun el caso de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado/desempaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Integracion en oTensix: https://github.com/XylolabsInc/oTensix
- Informe de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Documentacion upstream de Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
