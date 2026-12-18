# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs, orientada a la ejecucion del decodificador de texto sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. El paquete redistribuye los pesos del decodificador de texto y la cabeza LM en formato tile-packed de punto flotante por bloques (BFP), con precision mixta `bfloat4_b`/`bfloat8_b`/`bf16`, y omite el codificador de vision del modelo original.

El modelo base es un modelo imagen-texto a texto con soporte para chino e ingles, publicado bajo licencia MIT. Esta variante concreta es relevante porque demuestra que un modelo multimodal de nueva generacion puede ejecutarse en hardware no-GPU (Tenstorrent Blackhole p300c) con una huella de 9,43 GB y una degradacion de calidad medida (KL medio de 0,02167 y 92,8 % de top-1 sobre posiciones de texto en ingles y coreano), lo que abre la puerta a despliegues en aceleradores de bajo consumo (50 W medidos en decodificacion).

La ficha se centra en esta variante cuantizada para Tensix; los datos de arquitectura, contexto y capacidades del modelo base que no aparecen en la informacion disponible se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto); pesos del decodificador de texto empaquetados en tiles Tensix (codificador de vision omitido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP mixto: `bfloat4_b` (atencion y MLP down, capas 0-2 en `bfloat8_b`), `bfloat8_b` (MLP gate/up), `bf16` (resto) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors tile-packed (`bfp4-mix-packed/`, 9,43 GB); descomprimible a `bf16` para Transformers |
| Tamano del repo | 9,4 GB |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Pipeline | image-text-to-text |
| Runtime | tensix-runner (`fc5416c` o posterior), ttnn 0.83.0 |

## Arquitectura y entrenamiento

El modelo base es GLM-4.6V-Flash, un modelo multimodal de la familia GLM-4V que acepta imagen y texto y genera texto. Esta variante no reentrena el modelo: es una cuantizacion post-entrenamiento (formato BFP con empaquetado en tiles) de los pesos del decodificador de texto y de la cabeza LM, generada con el pipeline `tensix-bfp-gptq`. La cuantizacion aplica `bfloat4_b` a las proyecciones de atencion y a la proyeccion down del MLP (con `bfloat8_b` en las capas 0-2 para preservar precision en las capas iniciales), `bfloat8_b` a las proyecciones gate/up del MLP y `bf16` al resto de tensores. El codificador de vision no se incluye en este paquete.

El detalle tecnico del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO, innovaciones como decodificacion especulativa o atencion lineal) no esta disponible en la informacion proporcionada. La evaluacion de la cuantizacion reportada por el autor cubre 16.256 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano), con un KL medio de 0,02167 y un top-1 del 92,8 % frente al modelo de referencia.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text), segun la etiqueta del modelo base.
- Razonamiento multimodal y descripcion de imagenes: el modelo base es de la familia GLM-4V, orientada a comprension de imagen; esta variante solo incluye el decodificador de texto, por lo que la vision requiere el codificador omitido.
- Capacidades multilingues limitadas a chino e ingles (segun la model card).
- Ejecucion en hardware Tenstorrent Tensix mediante tensix-runner y ttnn, con paridad greedy 32/32 en la ruta de texto.
- Soporte de tool calling, function calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en aceleradores Tenstorrent: desplegar el decodificador de texto de GLM-4.6V-Flash en un Blackhole p300c (TT-QuietBox 2) usando tensix-runner, con 3.934 tok/s en prefill (pp512) y 11,57 tok/s en decodificacion (tg128) a 50 W.
- Despliegue de bajo consumo en edge: el modelo cabe en 9,43 GB de pesos y opera con 50 W medidos en decodificacion, lo que lo hace adecuado para entornos con restricciones termicas o de energia donde no hay GPU.
- Evaluacion de cuantizacion BFP: usar la variante como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente a `bf16` en tareas de generacion de texto (KL 0,02167, top-1 92,8 %).
- Prototipado de pipelines imagen-texto: combinando el decodificador cuantizado con el codificador de vision del modelo base (no incluido) para tareas de descripcion de imagenes en chino e ingles.
- Investigacion en hardware abierto: reproducir los benchmarks de Blackhole p300c (pp512, tg128 d0/d4096) y comparar con implementaciones en GPU.
- Integracion en flujos de Transformers: descomprimir el paquete a `bf16` con `tensix_bfp.packed unpack` para ejecutar el modelo en entornos estandar de Transformers sin hardware Tenstorrent.
- Servicio de generacion de texto en ingles y chino: usar el decodificador cuantizado como backend de un servicio de chat o resumen en esos dos idiomas.

## Benchmarks y rendimiento

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion eager, ttnn 0.83.0, paridad greedy 32/32 en ruta de texto):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| pp512 (tok/s) | 3.934 |
| tg128 d0 (tok/s) | 11,57 |
| tg128 d4096 (tok/s) | 11,58 |
| Potencia (W) | 50,0 |
| Energia (J/tok) | 3,931 |
| KL medio (16.256 posiciones, en/coreano) | 0,02167 |
| Top-1 (%) | 92,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 9,43 GB para el paquete `bfp4-mix-packed/`; el repo completo ocupa 9,4 GB.
- Hardware objetivo: chip Tenstorrent Blackhole p300c (probado en TT-QuietBox 2, 180 W TDP); la model card menciona Tensix en general (Blackhole y Wormhole como marcas de Tenstorrent), pero solo hay benchmarks de Blackhole p300c.
- GPU consumer: no aplica directamente; el paquete esta empaquetado en tiles Tensix y requiere descompresion a `bf16` para ejecutarse en Transformers/GPU.
- Opciones de despliegue: tensix-runner (`tensix-runner run ...`), ttnn 0.83.0; descompresion a `bf16` con `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq para Transformers.
- Latencia y throughput: 3.934 tok/s en pp512 y 11,57-11,58 tok/s en tg128 (d0 y d4096) en Blackhole p300c; 3,931 J/tok y 50 W en decodificacion.
- No se dispone de datos de VRAM para GPU ni de latencia en otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 (esta variante) | no disponible | no disponible | MIT | Tenstorrent Tensix (Blackhole p300c) | Cuantizacion BFP4/BFP8; 9,43 GB; 11,57 tok/s en tg128; 50 W |
| zai-org/GLM-4.6V-Flash (base) | no disponible | no disponible | MIT | GPU (Transformers) | Modelo multimodal completo, incluido codificador de vision; sin datos de rendimiento en la informacion disponible |
| Otras cuantizaciones de GLM-4.6V-Flash (p. ej. GGUF/AWQ) | no disponible | no disponible | MIT (heredada) | GPU/CPU | No disponibles en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El paquete omite el codificador de vision: no es un modelo imagen-texto completo por si mismo; solo contiene el decodificador de texto y la cabeza LM.
- La cuantizacion BFP4/BFP8 introduce degradacion medible (KL 0,02167, top-1 92,8 % sobre texto en ingles y coreano); no hay evaluacion publicada en otros dominios ni en tareas multimodales.
- Solo se soportan chino e ingles segun la model card; el rendimiento en otros idiomas no esta evaluado.
- Los benchmarks se limitan a un unico chip Blackhole p300c con batch 1 y decodificacion eager; no hay datos de escalado multi-chip ni de otros aceleradores.
- La licencia MIT se hereda del modelo base; el autor declara cambios en `NOTICE`, pero no se detallan restricciones adicionales.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada.
- Requiere tensix-runner `fc5416c` o posterior y ttnn 0.83.0; versiones anteriores pueden no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
