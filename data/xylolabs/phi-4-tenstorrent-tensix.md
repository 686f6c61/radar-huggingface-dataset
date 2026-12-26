# Xylolabs/phi-4-Tenstorrent-Tensix

## Resumen

`Xylolabs/phi-4-Tenstorrent-Tensix` es un paquete de pesos cuantizados y empaquetados de `microsoft/phi-4` para su ejecución en aceleradores NPU de Tenstorrent (familias Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`. Lo desarrolla Xylolabs, un proyecto comunitario independiente sin afiliación con Tenstorrent Inc., y su objetivo es hacer viable la inferencia de un transformer de 14.700 millones de parámetros sobre hardware Tensix usando formatos de coma flotante en bloque (`bfloat4_b` y `bfloat8_b`) propios del silicio.

El repositorio no contiene un modelo nuevo: mantiene la arquitectura, el vocab y el comportamiento del modelo base Phi-4 de Microsoft, pero redistribuye los pesos en dos carpetas empaquetadas (`bfp4-packed/` de 11,563 GB y `bfp8-packed/` de 16,544 GB, frente a los 26,0 GB del repo completo) junto con utilidades de desempaquetado a BF16. La relevancia radica en que ofrece una vía reproducible para servir Phi-4 en NPUs de bajo consumo energético: en Blackhole p300c se miden hasta 4.381,77 tokens/s en prefill de 512 y 65,25 tokens/s en generación con 4 chips, con un coste de 2,115 J/token en configuración de un solo chip.

La cuantización está validada con métricas de divergencia frente al modelo original: la variante BFP4 presenta una KL media de 0,02224 y la BFP8 de 0,00071 sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano), además de coincidencia greedy-32 con `transformers` y un PCC mínimo por capa de 0,999992.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (heredada de microsoft/phi-4); pesos empaquetados para NPU Tensix |
| Parametros totales | 14.700 millones (modelo base phi-4); no disponible el recuento exacto tras cuantización |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b`, `bfloat8_b` y capas residuales en `bf16` |
| Idiomas soportados | Ingles (etiqueta `en` del repo); la evaluacion KL incluye tambien texto en coreano |
| Licencia | MIT (coincide con el modelo base; modificaciones documentadas en `NOTICE`) |
| Formato de pesos | Pesos empaquetados Tensix (`bfp4-packed/`, `bfp8-packed/`) y safetensors/BF16 tras desempaquetar |

## Arquitectura y entrenamiento

El modelo subyacente es `microsoft/phi-4`, un transformer decoder-only denso de aproximadamente 14.700 millones de parámetros. Este repositorio no reentrena ni ajusta el modelo: aplica una cuantización de punto flotante en bloque (BFP) orientada a las unidades Tensix de Tenstorrent. La carpeta BFP4 deja la atención y las proyecciones gate/up del MLP en `bfloat4_b`, la proyección down del MLP en `bfloat8_b` y el resto de tensores en `bf16`; la carpeta BFP8 pasa atención y MLP completos a `bfloat8_b`, manteniendo el resto en `bf16`.

No hay información sobre el corpus de entrenamiento original en la documentación disponible. Sí se documenta el procedimiento de evaluación de la cuantización: la divergencia KL se calcula sobre 16.280 posiciones repartidas entre WikiText-2 (inglés) y Wikipedia en coreano, con plantilla simple y con plantilla de chat. Las herramientas asociadas son `tensix-bfp-gptq` (empaquetado y desempaquetado), `tensix-runner` (ejecución) y `tensix-kernels` (kernels sobre TT-NN 0.83.0).

## Capacidades

- Generación de texto en inglés con la calidad del modelo base Phi-4.
- Razonamiento y matemáticas heredados de Phi-4, sin ajuste adicional documentado en este repositorio.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, con decodificación trazada ("plain traced decode") y MTP desactivado en las mediciones.
- Modo conversacional mediante plantilla de chat, evaluado explícitamente en el cálculo de KL.
- Desempaquetado a BF16 para su uso en otros runtimes (`tensix_bfp.packed unpack`).
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en NPU Tenstorrent: desplegar Phi-4 en un TT-QuietBox 2 con Blackhole para generar texto en inglés a 40,36 tokens/s con un chip y 65,25 tokens/s con cuatro, sin GPU.
- Servicio de bajo consumo energético: la configuración BFP4 con un solo chip consume 87,0 W y 2,115 J/token, adecuada para entornos con presupuesto térmico o eléctrico restringido.
- Evaluación de cuantización BFP: usar las métricas KL del repo (0,02224 en BFP4, 0,00071 en BFP8) como referencia para validar pipelines propios de `tensix-bfp-gptq`.
- Investigación en compiladores y kernels: los repositorios `tensix-runner` y `tensix-kernels` permiten reproducir los benchmarks pp512 y tg128 y medir mejoras sobre TT-NN.
- Integración en pipelines automatizados: el flujo de descarga (`hf download --include "bfp4-packed/*"`) y ejecución con `tensix-runner` se presta a scripts de CI que verifiquen la coincidencia greedy-32 frente a `transformers`.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat está cubierta en la evaluación de KL, lo que da una medida de fidelidad del comportamiento conversacional tras cuantizar.
- Comparativa de eficiencia NPU frente a GPU: usar los datos de J/token y throughput para decidir entre servir Phi-4 en Blackhole o en GPUs convencionales.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica), batch 1, decodificación trazada simple:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| `bfp4-packed/` | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| `bfp4-packed/` | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |
| `bfp8-packed/` | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| `bfp8-packed/` | 2 | 3.185,27 | 51,14 | 47,16 | 52,57 | 162,2 | 3,086 |
| `bfp8-packed/` | 4 | 4.063,34 | 65,97 | 56,17 | 69,77 | 271,0 | 3,884 |

Fidelidad frente al modelo original:

| Métrica | `bfp4-packed/` | `bfp8-packed/` |
|---|---:|---:|
| KL media (16.280 posiciones, inglés y coreano) | 0,02224 | 0,00071 |
| Coincidencia greedy-32 con `transformers` | 31+1/32 o 32/32 | no disponible |
| PCC mínimo por capa | >= 0,999992 | no disponible |

No se han publicado en la información disponible resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) para este paquete; las comparativas con rivales se remiten a `BENCHMARKS.md`, que no se ha podido consultar.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (mediciones sobre Blackhole p300c, 180 W TDP). No se documenta ejecución en GPU en esta ficha.
- Tamaño empaquetado: 11,563 GB para `bfp4-packed/` y 16,544 GB para `bfp8-packed/`; el repositorio completo ocupa 26,0 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2). Con 4 chips el throughput de generación apenas supera al de 2 chips (65,25 frente a 61,64 tok/s en BFP4), con mayor consumo (234,2 W frente a 159,2 W).
- Despliegue: `tensix-runner` del repositorio `XylolabsInc/tensix-runner` más `tensix-kernels`, sobre TT-NN 0.83.0; el desempaquetado a BF16 se hace con `tensix-bfp-gptq`.
- Descarga: `hf download Xylolabs/phi-4-Tenstorrent-Tensix --include "bfp4-packed/*" --local-dir phi-4-Tenstorrent-Tensix`.
- Latencia y throughput: los valores de la tabla anterior (por ejemplo, 41,12 tok/s en régimen estable con un chip en BFP4 y 2,115 J/token).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|
| `Xylolabs/phi-4-Tenstorrent-Tensix` | 14,7 B (base) | no disponible | 41,12 tok/s steady (1 chip BFP4) | MIT | NPU Tenstorrent Wormhole/Blackhole |
| `microsoft/phi-4` | 14,7 B | no disponible | referencia: coincidencia greedy-32 verificada | MIT | GPU/CPU (BF16) |
| `bfp8-packed/` (misma familia) | 14,7 B (base) | no disponible | 29,52 tok/s steady (1 chip) | MIT | NPU Tenstorrent |
| Otros paquetes cuantizados del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa cuantitativa documentada es interna, entre las dos carpetas BFP4 y BFP8 de este repositorio: BFP8 reduce la KL en más de un orden de magnitud (0,00071 frente a 0,02224) a cambio de un 43 % más de tamaño empaquetado (16,544 frente a 11,563 GB) y un throughput de generación entre un 25 % y un 33 % menor según la configuración de chips.

## Limitaciones y advertencias

- Solo están documentados pesos empaquetados y un único runtime (`tensix-runner`); no se describe integración con vLLM, llama.cpp, Ollama o TGI.
- El idioma declarado del repositorio es inglés; cla evaluación KL incluye coreano, pero no se documenta soporte multilingüe como capacidad del modelo.
- La métrica principal de calidad es la divergencia KL frente a Phi-4; no hay benchmarks estándar de accuracy para estos pesos.
- Solo se han medido 1, 2 y 4 chips Blackhole; no hay datos de rendimiento con GPU ni con Wormhole en la información disponible.
- Las mediciones provienen de versiones concretas de código (tensix-runner entre el 13 y el 17 de diciembre de 2026, tensix-kernels entre el 14 y el 17 de diciembre, TT-NN 0.83.0), por lo que otras versiones pueden variar.
- El repositorio y el proyecto son comunitarios e independientes: no están respaldados por Tenstorrent Inc., y las marcas se mencionan como propiedad de esa empresa.
- Las modificaciones respecto al modelo base deben citarse conforme a `NOTICE` y a `microsoft/phi-4`.
- El autor registra 20 descargas y 0 likes, por lo que no hay evidencia de uso en producción amplio.
- Riesgo de alucinación y sesgos: no se documenta evaluación específica en la información disponible; los riesgos son los heredados de Phi-4.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks (referenciados en la model card): `BENCHMARKS.md`
