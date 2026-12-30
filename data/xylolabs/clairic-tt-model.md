# Xylolabs/clairic-tt-model

## Resumen
`clairic-tt-model` es un paquete de despliegue creado por Xylolabs (Inc.) que permite ejecutar el modelo base `Cloudflare/clairic` sobre hardware Tenstorrent Blackhole. No se trata de un modelo nuevo entrenado desde cero: es una integración de inferencia para una arquitectura específica, con pesos cuantizados en formato `bfp4-packed` (22,45 GB) y servidor HTTP compatible con OpenAI mediante `ttnn==0.83.0`. El paquete se integra con `tt-model-manager`, el catálogo `tt-model-catalog` y un runner propio (`tensix-runner`) con kernels `tensix-kernels`.

Su relevancia es práctica: demuestra cómo llevar un LLM base de Cloudflare a aceleradores de IA no convencionales (Tensix / Blackhole), con perfiles medidos para 1, 2 y 4 chips (`p150`, `p300`, `p300x2`) y métricas de latencia, throughput y consumo energético. La ventana de contexto configurada en el servidor es de 4.224 tokens, con un servidor de una sola petición concurrente (`max_num_seqs = 1`).

El modelo soporta un modo de razonamiento opcional que se activa mediante `chat_template_kwargs` con `enable_thinking`, desactivado por defecto. El bundle está orientado a uso en inferencia local y experimental sobre QuietBox 2 y superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Cloudflare/clairic`; no se especifica en la información) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len`) en el servidor de inferencia |
| Tipos de cuantizacion | bfp4-packed (formato específico para Tensix / Blackhole); pesos en 22,45 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `bfp4-packed/` (carpeta dentro de `Xylolabs/clairic-Tenstorrent-Tensix`), más `safetensors`/`GGUF` no disponibles |

## Arquitectura y entrenamiento
La ficha pública no describe la arquitectura interna del modelo base (`Cloudflare/clairic`): no se indica si es un transformer denso, MoE o híbrido, ni el número de parámetros totales o activos. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineación (RLHF, DPO u otras). Cualquier dato de arquitectura o entrenamiento debe consultarse en la card original de `Cloudflare/clairic`.

Lo específico de este paquete es la capa de despliegue: pesos cuantizados en `bfp4-packed` optimizados para los bloques Tensix de Blackhole (`bfp4` = block floating point de 4 bits). Se ejecuta a través de `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, con un servidor HTTP compatible con OpenAI. El servidor es de una sola petición concurrente (`max_num_seqs = 1`) y compila kernels TT-NN para cada longitud de prompt en `.tt-cache` en el primer arranque, lo que implica un coste de warm-up importante.

## Capacidades
- Generación de texto y chat mediante servidor HTTP compatible con OpenAI.
- Modo de razonamiento opcional: activado con `"chat_template_kwargs": {"enable_thinking": true}`; desactivado por defecto.
- Soporte de tool calling / function calling verificado con `tt-model check --tools`.
- Streaming de respuestas con preservación de listas y ocultación de cadenas de parada.
- Conservación de tipos de argumentos en llamadas a herramientas.
- Integración con `tt-model-manager`, `tt-model-cache` y `tt-model-catalog`.
- Despliegue en configuraciones de 1, 2 y 4 chips Blackhole (perfiles `p150`, `p300`, `p300x2`).
- Despliegue mediante servidor HTTP local con `tt-model serve` en el puerto configurable (por defecto 20000).

No se documentan capacidades de visión, audio, agentes multi-paso ni multilingües específicas.

## Casos de uso
- **Inferencia local sobre Blackhole P150**: montar un endpoint OpenAI-compatible en un servidor con un solo chip Blackhole para pruebas de integración y prototipado de aplicaciones LLM sin depender de GPU NVIDIA.
- **Investigación en cuantización bfp4**: comparar calidad de respuestas (KL divergence y answer-check recogidos en `clairic-Tenstorrent-Tensix`) de la variante `bfp4-packed` frente a pesos en mayor precisión.
- **Despliegue en QuietBox 2**: usar el perfil `p300x2` (4 chips) para servir el modelo con 45,5 tokens/s de generación, aprovechando la baja huella energética (267,7 W) frente a alternativas GPU.
- **Evaluación de tool calling**: probar agentes que emiten argumentos tipados mediante `tt-model check --tools` antes de llevar el modelo a producción.
- **Generación con razonamiento opcional**: activar `enable_thinking` solo en consultas que requieran razonamiento y desactivarlo por defecto para reducir latencia y coste energético.
- **Integración en pipelines de CI con `tt-model pull`**: automatizar descarga, arranque y comprobación del modelo (`tt-model pull`, `serve`, `check`, `stop`) para validar builds en hardware Tenstorrent.
- **Prototipado con agentes de código**: seguir el quickstart "Slowstart for humans" para que un agente de código instale y ejecute el modelo sin configuración manual.

## Benchmarks y rendimiento

El autor publica métricas de inferencia medidas en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 529,3 | 967,2 | 17,91 | 77,5 | 4,132 | 1 chip bfp4-packed (d4096: 17,64) |
| p300 | 512 | 128 | 1 | 360,4 | 1420,5 | 28,45 | 144,9 | 4,858 | 2 chips bfp4-packed (d4096: 28,08) |
| p300x2 | 512 | 128 | 1 | 244,4 | 2095,0 | 45,52 | 267,7 | 5,529 | 4 chips bfp4-packed (d4096: 44,99) |

Notas: TTFT en milisegundos, `pp` = prefill throughput, `tg` = token generation throughput, `W` = potencia en vatios, `J/tok` = julios por token.

## Requisitos de hardware
- **Hardware mínimo**: 1 chip Blackhole `P150`, Linux x86_64, TT-KMD >= 2.11 y `tt-model` (de `tenstorrent/tt-model-manager`).
- **Hardware recomendado**: QuietBox 2 con 4x Blackhole `p300c` (180 W TDP) para el perfil `p300x2` (45,52 tg, 2095 pp).
- **Memoria**: pesos en 22,45 GB (`bfp4-packed/`); los requisitos de VRAM adicionales no están especificados.
- **GPU NVIDIA / AMD**: no aplica; el paquete está orientado a aceleradores Tenstorrent Blackhole. No hay soporte documentado en consumer GPU convencionales.
- **Despliegue**: servidor HTTP compatible con OpenAI mediante `tt-model serve` (puerto 20000 por defecto); `tt-model check --tools` para validar tool calling.
- **Latencia y throughput**: ver tabla de benchmarks (TTFT entre 244,4 y 529,3 ms; tg entre 17,91 y 45,52 tokens/s según número de chips).
- **Warm-up**: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar `clairic-tt-model` con otros modelos desde el punto de vista de parámetros, contexto o benchmarks. Como referencia, el propio autor publica tres configuraciones del mismo modelo, que sirven como comparativa interna de hardware:

| Configuración | Chips | tg (tokens/s) | pp (tokens/s) | TTFT (ms) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 17,91 | 967,2 | 529,3 | 77,5 | 4,132 |
| p300 | 2 | 28,45 | 1420,5 | 360,4 | 144,9 | 4,858 |
| p300x2 | 4 | 45,52 | 2095,0 | 244,4 | 267,7 | 5,529 |

Otros modelos comparables (mismo tamaño o misma tarea) no están documentados en la información disponible.

## Limitaciones y advertencias
- **Contexto limitado**: `max_model_len = 4224` tokens en el servidor de inferencia; insuficiente para tareas con ventanas largas.
- **Sin concurrencia**: `max_num_seqs = 1`; el servidor no maneja múltiples peticiones simultáneas.
- **Hardware específico**: requiere Blackhole `P150` o superior, TT-KMD >= 2.11 y Linux x86_64; no funciona en GBit/NVIDIA ni en entornos sin drivers Tenstorrent.
- **Warm-up con coste**: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`; el arranque puede ser lento en producción.
- **Idiomas no especificados**: la card no indica la distribución idiomática del modelo base; no se recomienda asumir cobertura multilingüe.
- **Arquitectura y entrenamiento no documentados**: no hay información sobre número de parámetros, datos de entrenamiento ni alineación; conviene revisar la card de `Cloudflare/clairic`.
- **Calidad de cuantización**: la variante `bfp4-packed` es una cuantización agresiva; se recomienda verificar KL divergence y accuracy antes de producción.
- **Riesgo de alucinación**: no se documenta; al ser un LLM generativo, aplican las advertencias habituales.
- **Licencia**: Apache-2.0 tanto en scripts/manifest como en pesos (según hereda de `Cloudflare/clairic`); no se indican restricciones comerciales adicionales, aunque conviene revisar `LICENSE` y `NOTICE` del bundle.
- **Marcas**: proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Pesos cuantizados: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/clairic-tt-model/
- `tenstorrent/tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repo `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
