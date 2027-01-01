# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una conversión cuantizada del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs, pensada específicamente para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix mediante el runtime tensix-runner y la pila tt-metal/ttnn. El repositorio incluye únicamente los pesos del decodificador de texto y la cabeza LM del modelo base en formato empaquetado por baldosas (tiles) de Tensix, no el resto del pipeline visual original.

El paquete emplea una mezcla de precisiones de punto flotante por bloques (block-floating-point): `bfloat4_b` en atención y proyecciones down del MLP (salvo en las capas 0-2, que usan `bfloat8_b`), `bfloat8_b` en gate/up del MLP y `bf16` en el resto de tensores. El tamaño del repositorio es de 9,4 GB y la licencia declarada es MIT, heredada del modelo base.

Es relevante ahora porque demuestra un flujo práctico de cuantización agresiva (BFP4 mixta) orientada a hardware de inferencia no-GPU, con métricas de fidelidad publicadas (KL medio de 0,02167 y top-1 del 92,8 % frente al modelo original) y benchmarks medidos en un chip Blackhole p300c. Para desarrolladores e investigadores interesados en despliegue en silicio alternativo, ofrece un punto de partida reproducible con dos comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer multimodal (GLM-4.6V-Flash); pesos del decodificador de texto y LM head empaquetados en tiles de Tensix |
| Parametros totales | No disponible (recuento sin verificar; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4-mix: `bfloat4_b` en atención y MLP down (capas 0-2 en `bfloat8_b`); `bfloat8_b` en MLP gate/up; resto en `bf16` |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT (heredada del modelo base; cambios en `NOTICE`) |
| Formato de pesos | safetensors empaquetados en tiles de Tensix (`bfp4-mix-packed/`); desempaquetables a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash es un modelo multimodal de tipo imagen-texto-a-texto. Esta conversión de Xylolabs preserva la arquitectura del decodificador de texto del original pero reorganiza los pesos en el layout de baldosas que requiere la arquitectura Tensix, y los cuantiza con una estrategia de punto flotante por bloques mixta: las capas más sensibles del MLP (gate/up) mantienen `bfloat8_b`, las proyecciones de atención y down se comprimen a `bfloat4_b` —excepto en las tres primeras capas, que conservan `bfloat8_b`— y el resto de tensores permanece en `bf16`.

La cuantización se genera con la herramienta `tensix-bfp-gptq` (repositorio del autor), y el runtime correspondiente es `tensix-runner` v0.4.0 o superior. No se documentan en la información proporcionada los datos de entrenamiento del modelo original (número de tokens, composición, RLHF/DPO) ni innovaciones técnicas adicionales del modelo base. Sí se documenta la fidelidad de la cuantización: KL medio de 0,02167 y top-1 del 92,8 %, medidos sobre 16.256 posiciones de inglés y coreano (WikiText-2 y Wikipedia en coreano), aunque el modelo declara soporte solo de chino e inglés.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento y diálogo multilingüe limitado a chino e inglés.
- Integración en flujos con agentes de código para la puesta en marcha (la model card propone un prompt de arranque para agentes de programación).
- Despliegue en hardware Tenstorrent (Blackhole p300c, Wormhole según tags) mediante `tensix-runner`, `tt-metal`, `ttnn` y `tt-forge`.
- Desempaquetado a `bf16` para uso con Transformers mediante `python -m tensix_bfp.packed unpack`.
- Integración en oTensix bajo el nombre corto `glm4.6v:flash`.
- Soporte de tool calling, agentes multi-paso o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en aceleradores Tenstorrent: el paquete está diseñado para ejecutarse en chips Blackhole y Wormhole mediante `tensix-runner`, lo que permite desplegar un modelo visión-lenguaje en silicio distinto de GPU con un consumo de 180 W TDP en el chip de referencia.
- Prototipado de cuantización BFP4: investigadores que estudian compresión agresiva pueden reutilizar el layout `bfp4-mix-packed` y las métricas de KL/top-1 como referencia para comparar estrategias.
- Pruebas de fidelidad de cuantización: el repositorio publica KL medio y paridad greedy 32/32, útil como banco de evaluación al reproducir el flujo.
- Evaluación comparativa de hardware: los benchmarks (pp512 de 3.934 tok/s, tg128 de 11,57-11,58 tok/s y 3,931 J/token) sirven para ubicar el coste energético frente a GPU.
- Desarrollo de flujos agénticos de puesta en marcha: el prompt para agentes de código demuestra un patrón de integración automatizada de entornos de ejecución.
- Integración en oTensix: el identificador `glm4.6v:flash` permite levantar el modelo desde ese entorno sin configuración adicional.
- Uso en investigación de lenguajes chino e inglés: el modelo declara solo esos dos idiomas, adecuado para tareas bilingües.

## Benchmarks y rendimiento

Cuantización y fidelidad (`bfp4-mix-packed/`):

| Metrica | Valor |
|---|---|
| Tamano | 9,430 GB |
| KL medio | 0,02167 |
| Top-1 | 92,8 % |
| Cobertura de KL | 16.256 posiciones (WikiText-2 en inglés y Wikipedia en coreano) |

Inferencia en un chip Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode eager, ttnn 0.83.0; paridad greedy 32/32 en ruta de texto):

| Metrica | Valor |
|---|---|
| pp512 | 3.934 tok/s |
| tg128 d0 | 11,57 tok/s |
| tg128 d4096 | 11,58 tok/s |
| Consumo | 50,0 W |
| Energía | 3,931 J/tok |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este paquete.

## Requisitos de hardware

- VRAM: no aplica; el destino es un acelerador Tenstorrent (Tensix), no GPU.
- Hardware de referencia: un chip Blackhole p300c (TT-QuietBox 2), con 180 W TDP declarados.
- Consumo medido en el chip durante inferencia: 50,0 W, con 3,931 J/tok.
- GPU: no soportado de forma nativa; sería necesario desempaquetar a `bf16` y usar Transformers.
- Opciones de despliegue: `tensix-runner` v0.4.0+, `ttnn 0.83.0`, `tt-metal`, `tt-forge`, `oTensix` (nombre `glm4.6v:flash`) y Transformers tras desempaquetado con `tensix_bfp.packed unpack`.
- Latencia/throughput: pp512 3.934 tok/s; decode 11,57 tok/s en d0 y 11,58 tok/s en d4096.
- Nota: la primera ejecución compila los kernels y tarda más. La información del repo no permite estimar requisitos de VRAM en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Precision | Tamano | Licencia | Hardware | Rendimiento |
|---|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 | Cuantización para Tensix | BFP4-mix | 9,430 GB | MIT | Tenstorrent Blackhole/Wormhole | 3.934 tok/s pp512, 11,57 tok/s tg128 |
| zai-org/GLM-4.6V-Flash (base) | Modelo original | BFP/bf16 (no especificado) | No disponible | MIT | GPU (no especificado) | No disponible |
| GLM-4.6V-Flash-Tenstorrent-Tensix (sin BFP4) | Referencia del autor | No disponible | No disponible | MIT | Tenstorrent | No disponible |

No hay datos publicados en la información disponible para comparar con otros modelos cuantizados de la misma categoría en hardware Tensix.

## Limitaciones y advertencias

- Solo se incluyen los pesos del decodificador de texto y la LM head; no está documentado que el pipeline visual completo esté incluido en este repositorio.
- Los idiomas declarados son solo chino e inglés; los benchmarks de fidelidad incluyen coreano, lo que puede sugerir cobertura parcial no declarada.
- La cuantización a `bfloat4_b` introduce pérdidas: KL medio 0,02167 y top-1 del 92,8 %, es decir, aproximadamente un 7,2 % de divergencia top-1 frente al original.
- El modelo está empaquetado en tiles de Tensix; no es directamente consumible por Transformers sin desempaquetado previo.
- La primera ejecución compila kernels y tarda más; no se documentan tiempos de compilación.
- El proyecto no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- Los benchmarks se midieron con batch 1, decode eager y ttnn 0.83.0; no se documentan rendimientos con batching mayor ni en otros chips.
- Licencia MIT declarada por el modelo original; los cambios deben reflejarse en `NOTICE` y se recomienda citar a zai-org/GLM-4.6V-Flash.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Entorno oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks completos (referenciados en la model card): `./BENCHMARKS.md` dentro del repositorio
- Aviso de marcas y licencia: `./NOTICE` y `./LICENSE` dentro del repositorio
