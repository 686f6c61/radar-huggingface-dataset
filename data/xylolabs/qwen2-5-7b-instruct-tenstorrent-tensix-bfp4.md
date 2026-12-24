# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen
Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen2.5-7B-Instruct empaquetada especificamente para los aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). La version BFP4 usa formato block floating point de 4 bits (bfloat4_b) en las capas MLP, bfloat8_b en atencion y bf16 en el resto de componentes, con un peso empaquetado de 6,269 GB y una divergencia media de 0,0470 en KL frente a BF16 evaluada sobre 16.104 posiciones (WikiText-2 de test y Wikipedia en coreano). Sobre Blackhole p300c, con batch 1 y decodificacion trazada sin MTP, el modelo alcanza 57,32 tokens/s en decode tg128 con un chip y 99,10 tokens/s con cuatro chips. No es un modelo nuevo: es un artefacto de despliegue que permite ejecutar Qwen2.5-7B-Instruct en hardware Tenstorrent, que requiere cuantizacion de bajo bit ancho para lograr CPD competitivo y eficiencia energetica (1,305 J/token con un chip). La cuantizacion se realiza con la herramienta tensix-bfp-gptq y se ejecuta con tensix-runner y tensix-kernels sobre TT-NN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) con pesos cuantizados para Tenstorrent Tensix en tiles empaquetados |
| Parametros totales | No disponible (recuento sin verificar; modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada del base Qwen2.5-7B-Instruct |
| Tipos de cuantizacion | BFP4: MLP bfloat4_b, atencion bfloat8_b, resto bf16; BFP8: atencion y MLP bfloat8_b, resto bf16; descompactado a BF16 disponible |
| Idiomas soportados | en (segun metadata); evaluacion KL sobre ingles y coreano |
| Licencia | Apache 2.0 (heredada del base) |
| Formato de pesos | safetensors (tiles Tensix empaquetados: `bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del base Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de aproximadamente 7.000 millones de parametros entrenado por Alibaba. La innovacion principal de este artefacto reside en la cuantizacion mediante block floating point (block floating point GPTQ, tensix-bfp-gptq) con precisiones mixtas: bfloat4_b para las capas MLP y bfloat8_b para la atencion en el paquete BFP4, con el resto de pesos en bf16. Los tensores se empaquetan como tiles Tensix para que el runtime (tensix-runner con tensix-kernels) los cargue directamente. Los datos de entrenamiento del modelo base no se detallan en la model card. Sobre la fidelidad numerica, la model card reporta KL medio a BF16 de 0,0470 en BFP4 y 0,00158 en BFP8, calculados sobre 16.104 posiciones de WikiText-2 y Wikipedia en coreano. La prueba de greedy-32 coincide con transformers en 31 de 32 casos en BFP4 (1, 2 y 4 chips) y 32 de 32 en BFP8, con una correlacion de Pearson minima por capa de 0,999813.

## Capacidades
- Generacion de texto condicionada por instrucciones, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, generacion de codigo y matematicas del modelo base (capacidades no reportadas por separado en esta model card).
- Ejecucion sobre hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Descompactado a BF16 con `python -m tensix_bfp.packed unpack`.
- Rango de precisiones seleccionable: carpeta BFP4 (menor huella) o BFP8 (mayor fidelidad).
- Capacidades de tool calling, agentes o multimodalidades: no disponible para este artefacto.

## Casos de uso
- Inferencia local en implementaciones con Tenstorrent Blackhole TT-QuietBox 2: la version BFP4 cabe en 6,269 GB empaquetados y rinde 57,32 tok/s en tg128 con un chip y 99,10 tok/s con cuatro, adecuada para asistentes de texto en borde.
- Despliegue de bajo consumo energetico: 1,305 J/token y 75,6 W con un chip Blackhole p300c en BFP4, util en entornos con presupuesto termico y electrico restringido.
- Evaluacion y experimentacion con hardware Tenstorrent: el repo permite probar modelos de 7B en Wormhole/Blackhole sin cuantizar manualmente, usando el comando de descarga dirigida `--include "bfp4-packed/*"`.
- Chat y generacion condicionada en ingles: siendo un instruct-tuned de 7B, sirve para preguntas y respuestas, redaccion y resumenes en ingles con la ventana de contexto del base.
- Prototipado de aplicaciones con requisitos de fidelidad: el paquete BFP8 (9,121 GB, KL 0,00158) ofrece una opcion mas cercana a BF16 para tareas sensibles a la deriva numerica.
- Validacion de fidelidad numerica de kernels: la comparativa greedy-32 contra transformers (31/32 en BFP4, 32/32 en BFP8) sirve para comprobar integridad de la cuantizacion en integracion continua.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad del tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los datos publicados son numericos y de rendimiento:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| bfp4-packed | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| bfp4-packed | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| bfp8-packed | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| bfp8-packed | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| bfp8-packed | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Condiciones: Blackhole p300c (180 W TDP), batch 1, decodificacion trazada sin MTP, tensix-runner fuente de 2026-12-15 a 2026-12-18, tensix-kernels fuente de 2026-12-14 a 2026-12-17, TT-NN 0.83.0.

## Requisitos de hardware
- Tamano empaquetado: 6,269 GB (BFP4) y 9,121 GB (BFP8); el repositorio ocupa 13,2 GB. La model card advierte que el recuento de parametros esta sin verificar y que no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole; probado en TT-QuietBox 2 con p300c (180 W TDP).
- VRAM estimada: no disponible; no es un despliegue CUDA.
- Comportamiento por numero de chips: de 1 a 4 chips con escalado de prefill (hasta 9.213,78 tok/s en BFP4) y de decode (hasta 99,10 tok/s en tg128); la energia por token aumenta con el numero de chips (de 1,305 a 2,104 J/tok en BFP4).
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; la descarga se hace con `hf download --include "bfp4-packed/*"`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Descompactado: tensix-bfp-gptq permite pasar a BF16 (`python -m tensix_bfp.packed unpack`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / precision | Licencia | Hardware | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 | Base 7B (recuento sin verificar) | No disponible | BFP4 / bfloat8_b / bf16 | Apache 2.0 | Tenstorrent Wormhole y Blackhole | 57,32 tok/s tg128 con 1 chip; 99,10 con 4 (Blackhole p300c) |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP8 | Base 7B (recuento sin verificar) | No disponible | BFP8 / bf16 | Apache 2.0 | Tenstorrent Wormhole y Blackhole | 44,58 tok/s tg128 con 1 chip; 86,60 con 4; KL 0,00158 |
| Qwen/Qwen2.5-7B-Instruct (base) | ~7B | No disponible en la informacion | BF16 (original) | Apache 2.0 | GPU convencionales | Base de referencia; sin datos de rendimiento en esta ficha |

## Limitaciones y advertencias
- Dependencia total de hardware Tenstorrent Tensix: el artefacto esta empaquetado en tiles Tensix y no es directamente utilizable en GPU o CPU convencionales sin descompactar a BF16.
- Perdida de calidad por cuantizacion: BFP4 introduce una divergencia media de KL a BF16 de 0,0470, sensiblemente mayor que la de BFP8 (0,00158); en BFP4, la coincidencia greedy-32 con transformers cae a 31 de 32.
- Sesgos conocidos: no se documentan en esta model card; hereda los sesgos del base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: no documentado especificamente para este artefacto; el modelo base puede alucinar y la cuantizacion de 4 bits puede amplificar errores numericos.
- Limitaciones de idioma: la metadata solo declara ingles; las revisiones KL se hicieron sobre ingles y coreano, sin garantias para el resto.
- Longitud de contexto: no se indica en la model card, por lo que debe consultarse la del modelo base antes de usarlo en produccion.
- Advertencia de parametros: la model card senala que el recuento de parametros no esta verificado y que no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Desactualizacion de dependencias: los datos de rendimiento corresponden a versiones especificas (tensix-runner, tensix-kernels, TT-NN 0.83.0) de diciembre de 2026; otras versiones pueden ofrecer resultados distintos.
- Licencia: Apache 2.0, compatible con uso comercial segun la licencia heredada del base.
- Proyecto comunitario: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Adopcion muy baja en el momento de redactar: 22 descargas y 0 likes en el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Model Zoo y guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
