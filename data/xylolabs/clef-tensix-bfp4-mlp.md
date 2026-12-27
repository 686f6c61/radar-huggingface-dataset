# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

Xylolabs/clef-Tensix-BFP4-MLP es una cuantizacion del modelo Cloudflare/clef orientada a las NPU Tenstorrent Tensix (Wormhole y Blackhole), empaquetada como tiles Tensix en el directorio `bfp4-packed/`. La variante emplea block floating point BFP4 (`bfloat4_b`) en las capas MLP y BFP8 (`bfloat8_b`) en atencion y DeltaNet, manteniendo el resto de pesos en bf16. Resuelve el problema de ejecutar un modelo de decision y clasificacion de texto sobre hardware no-GPU de Tenstorrent con una perdida de fidelidad medida de KL medio 0.00939 frente a BF16.

El modelo hereda la arquitectura de Cloudflare/clef, un modelo de clasificacion con soporte de etiquetas think, orientado a tareas de decision con opciones restringidas y evaluado en registros de entre 152 y 16.384 tokens. Soporta ingles y coreano, se publica bajo licencia Apache 2.0 y su repo ocupa 23,4 GB en formato empaquetado.

Es relevante ahora porque demuestra una ruta de cuantizacion especifica para la arquitectura Tensix (que no usa GEMM convencional sino tiles y kernels propios) con mediciones de rendimiento y consumo energetico en Blackhole, incluyendo prefill y decode a batch 1 en configuraciones de 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet; pesos cuantizados a block floating point (BFP4/BFP8) |
| Parametros totales | no disponible (el recuento publicado no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalua con entradas de 152 a 16.384 tokens) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en MLP, BFP8 (`bfloat8_b`) en atencion y DeltaNet, bf16 en el resto |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); convertible a bf16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base, Cloudflare/clef, es un modelo de clasificacion de texto con capas de atencion combinadas con DeltaNet, una arquitectura de estado lineal recurrente. Esta variante no se ha reentrenado: es una cuantizacion post-entrenamiento (el autor la etiqueta como `quantized` respecto a Cloudflare/clef) generada con el pipeline tensix-bfp-gptq de Xylolabs.

La innovacion tecnica reside en el formato de almacenamiento y ejecucion: los pesos se empaquetan en tiles Tensix compatibles con tt-metal/ttnn, con MLP en BFP4 y atencion/DeltaNet en BFP8. El autor reporta una divergencia de KL medio de 0,00939 frente a BF16 sobre 44 registros (55 preguntas, de 152 a 16.384 tokens) y coincidencia greedy de 32/32 con transformers, con PCC por capa >= 0,999992 en configuraciones de 1, 2 y 4 chips. No se detallan datos de entrenamiento ni procesos de RLHF/DPO, ya que el modelo es una cuantizacion de un base model.

## Capacidades

- Clasificacion de texto y modelos de decision sobre opciones restringidas (el pipeline declarado es `text-classification`).
- Soporte de etiquetas think, segun la evaluacion sobre distribuciones de opciones permitidas.
- Razonamiento y generacion de texto a partir del base model (el quickstart muestra una consulta generativa "What is the capital of France?").
- Procesamiento de entradas largas de hasta 16.384 tokens en las pruebas reportadas.
- Multilingue limitado a ingles y coreano.
- Ejecucion nativa en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner y tensix-kernels.
- No se declara soporte de tool calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion de documentos en produccion sobre NPU: el modelo puede desplegarse en Wormhole o Blackhole para clasificar textos con opciones predefinidas, aprovechando el formato BFP4/BFP8 para reducir huella y consumo.
- Filtrado y enrutamiento de consultas: dado su pipeline `text-classification`, sirve para decidir la categoria de una peticion antes de enviarla a un modelo generativo mayor, con latencia baja en decode a batch 1.
- Evaluacion de modelos en hardware alternativo: util para investigadores que quieren comparar fidelidad de cuantizacion BFP frente a BF16 midiendo KL y PCC por capa.
- Procesamiento de documentos largos en ingles o coreano: con entradas de hasta 16.384 tokens puede clasificar contratos, informes o conversaciones completas sin truncar.
- Despliegue energetico en borde o centros de datos con restricciones de potencia: el autor reporta 77,6 W y 4,116 J/token en un solo chip Blackhole en decode, lo que permite planificar presupuestos termicos.
- Inferencia escalada en multi-chip: las configuraciones de 2 y 4 chips alcanzan 28,48 y 45,60 tok/s en decode tg128, adecuadas para servicios con varios flujos concurrentes.
- Integracion en pipelines de CI para validacion de cuantizaciones: el flujo de unpack a BF16 con tensix-bfp-gptq permite verificar que las modificaciones de pesos no degradan la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad y rendimiento en hardware Tenstorrent:

| Metrica | Valor |
|---|---|
| KL medio a BF16 | 0,00939 (44 registros, 55 preguntas, 152-16.384 tokens) |
| Coincidencia greedy | 32/32 frente a transformers |
| PCC por capa | >= 0,999992 (1c, 2c, 4c) |

| Configuracion Blackhole | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| `bfp4-packed/` | 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| `bfp4-packed/` | 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

Mediciones en Blackhole p300c (limite de placa 180 W), batch 1, decode trazado sin MTP, con tensix-runner (fuentes de 15 y 17 de diciembre de 2026), tensix-kernels (14 de diciembre de 2026) y TT-NN 0.83.0.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, generaciones Wormhole y Blackhole. No esta pensado para GPU convencional.
- VRAM estimada: no disponible; el repo empaquetado ocupa 23,4 GB y debe residir en la memoria de la NPU/placa.
- Despliegue: tensix-runner con tensix-kernels; el pipeline `tensix-bfp-gptq` permite desempaquetar a BF16 para inspeccion o ejecucion en otros entornos.
- Throughput reportado: prefill pp512 de 972,41 tok/s (1 chip) a 2.094,75 tok/s (4 chips); decode tg128 de 18,39 a 45,60 tok/s.
- Potencia: 77,6 W con 1 chip, 143,6 W con 2 y 271,3 W con 4; energia por token entre 4,116 y 5,602 J.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/clef-Tensix-BFP4-MLP | no disponible | no disponible (hasta 16.384 en pruebas) | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | Tenstorrent Tensix |
| Cloudflare/clef (base) | no disponible | no disponible | safetensors BF16 | Apache 2.0 (segun la ficha) | GPU/CPU |
| Rivales de cuantizacion BFP | no disponible | no disponible | BFP | no disponible | Tenstorrent |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros publicado no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- Solo se cubren ingles y coreano; no hay soporte declarado para castellano ni otros idiomas.
- La cuantizacion BFP4 introduce una divergencia medible (KL medio 0,00939) frente a BF16; en tareas sensibles a la calibracion de probabilidades conviene validar la opcion elegida.
- El modelo esta empaquetado para Tensix; no es directamente ejecutable en GPU/CPU sin desempaquetar y convertir.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al tratarse de una variante de clasificacion, la salida se restringe a opciones, pero la generacion libre no esta evaluada.
- Las mediciones de rendimiento corresponden a batch 1 y decode trazado sin MTP; el rendimiento con lotes mayores no se reporta.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las notas de modificaciones en `NOTICE` y las condiciones de `CODE_LICENSE` para los scripts auxiliares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Modelo referenciado en el quickstart: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
