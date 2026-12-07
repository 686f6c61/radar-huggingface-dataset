# yujiepan/hy4-flash-fp8-tiny-random

## Resumen

`yujiepan/hy4-flash-fp8-tiny-random` es un checkpoint de juguete (tiny) inicializado aleatoriamente y derivado de `tencent/Hy4-flash-FP8`. No es un modelo entrenado ni utilizable para tareas reales: su proposito es servir como banco de pruebas para validar la carga, el pipeline de pesos y el servido de la arquitectura Hy4-flash en su variante nativa FP8, sin necesidad de descargar el checkpoint completo de 287 GB. Lo publica el usuario yujiepan, no Tencent.

El modelo conserva el descriptor arquitectonico del original (backbone hibrido con atencion indexada y sliding-window, mezcla Latent-MoE, memoria Engram y cabezal de decodificacion especulativa DFly2) pero con dimensiones reducidas: 46 millones de parametros totales, 10 capas y un `hidden_size` de 128. El vocabulario, en cambio, se mantiene identico al original (120.832 filas) con embeddings no atados, lo que domina el tamano del repositorio.

Su relevancia es puramente de ingenieria: Hy4-flash no tiene implementacion publica en Transformers y Transformers no puede cargar los expertos en FP8 nativo, por lo que este repositorio se valida unicamente con SGLang (PR #51672). Resulta util para desarrolladores que quieran probar el soporte de SGLang para FP8 con block-scaling antes de comprometer hardware para el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV4-Flash (transformer hibrido: atencion indexada + sliding window, Latent-MoE, memoria Engram, DFly2) |
| Parametros totales | 46.038.154 |
| Parametros activos | no disponible (MoE con 8 expertos enrutados, top-k 8, 1 compartido) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servido usa `--context-length 4096` |
| Tipos de cuantizacion | FP8 nativo (E4M3, bloque 128x128, escala BF16) en expertos, o_proj, linear_gate, q_b_proj y MLP+atencion DFly; embeddings, ViT, indexers, Latent-MoE y Engram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un unico `model.safetensors`, 87 MB) |

## Arquitectura y entrenamiento

La arquitectura replica a escala reducida el diseno de Hy4-flash: 10 capas de backbone con una cadencia de atencion de 2 capas indexadas mas 2 bloques de (3 capas sliding-window + 1 indexada), ventana SWA de 512 tokens, y un MLP compuesto por 1 capa densa y 9 capas Latent-MoE. El MoE usa 8 expertos enrutados con top-k 8 y 1 experto compartido, con anchura de experto y latente de 128. La atencion emplea 8 cabezas Q con dimensiones no-RoPE / RoPE / V de 32 / 64 / 32, y rangos LoRA de Q y KV de 128 y 512 respectivamente. Incorpora 2 capas de memoria Engram con 2 ordenes y 8 cabezas por orden, un indexador comprimido de recuperacion gruesa de etapa 2 con ratio 4, y un cabezal de borrador DFly2 con 5 capas MLA densas, fusion y correccion oculta.

No hay entrenamiento: los pesos son inicializacion aleatoria. La model card documenta que el checkpoint conserva el descriptor de cuantizacion nativa FP8 del original y sus exclusiones. El `hidden_size` se fija en 128 porque la GEMM FP8 con block-scaling exige que la dimension de reduccion K sea multiplo de 128, y `hidden` actua como K de `linear_gate`. Las matrices de tokens BF16 no atadas (120.832 filas) ocupan unos 62 MB y dominan el tamano del repositorio, superando el objetivo habitual de 30 MB para modelos tiny. El propio repositorio indica que ha sido generado por DeepSeek-V4.1-Flash.

## Capacidades

- Generacion de texto: la arquitectura soporta `text-generation`, aunque con pesos aleatorios la salida es ruido.
- Entrada imagen-texto: pipeline `image-text-to-text`, con torre ViT en BF16 y soporte de partes `image_url` en mensajes estilo OpenAI.
- Conversacional: plantilla de chat compatible con la API de chat completions de OpenAI.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`.
- Capacidades del modelo original (razonamiento, codigo, tool calling, agentes, multilingue): no verificables en este checkpoint; no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Validacion del soporte FP8 nativo en SGLang: permite comprobar que la PR #51672 carga correctamente expertos con block-scaling 128x128 y escalas BF16 sin descargar los 287 GB del checkpoint original.
- Pruebas de integracion de la API compatible con OpenAI: sirve para verificar el enrutado de mensajes de texto e imagen en un servidor SGLang local antes de desplegar el modelo real.
- CI/CD de codigo de inferencia: al ocupar 87 MB, se puede incluir en pipelines de integracion continua para detectar regresiones en el cargador de pesos o en el parser de arquitectura.
- Desarrollo de herramientas de conversion y cuantizacion: util como fixture para probar scripts que manipulan descriptores FP8, embeddings no atados o capas Engram.
- Pruebas de humo en clusters con CUDA 13: el ejemplo de la model card usa `--tp 2` en H20 con driver 535, lo que permite validar la pila (torch 2.14.1+cu130, flashinfer 0.7.4, sgl-fa3, sgl-flash-mla) sin reservar GPUs de gran memoria.
- Formacion y depuracion de infraestructura: permite reproducir el log de estructura (`.meta/model.log`) y comparar el grafo generado frente al del modelo completo.
- Benchmarking de latencia del servidor: con contexto limitado a 4096 tokens, sirve para medir el overhead del servidor SGLang independientemente del tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad seria irrelevante.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los 46 M de parametros; el repositorio pesa 87 MB en safetensors.
- GPU recomendadas: cualquier GPU CUDA con soporte para la pila CUDA 13; el ejemplo verificado usa una H20 con `--tp 2`.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante), si bien la pila de software exige CUDA 13 y kernels especificos.
- Opciones de despliegue: SGLang (unica via verificada, con la PR #51672 y `SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1`). Transformers no puede cargar los expertos FP8 nativos; llama.cpp, Ollama y TGI no estan soportados segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yujiepan/hy4-flash-fp8-tiny-random | 46 M | no disponible (ejemplo a 4096) | no disponible | Hugging Face, 55 descargas | Checkpoint aleatorio de prueba, solo SGLang |
| tencent/Hy4-flash-FP8 | ~66,78 B en BF16 mas 153,47 B en FP8 (segun recuento de tensores) | no disponible | no disponible | Hugging Face | Modelo original; sin implementacion en Transformers |
| Otros modelos tiny de prueba (p. ej. variantes `tiny-random` de Llama o Qwen) | decenas de millones | variable | habitualmente igual a la del modelo base | Hugging Face | Suelen cargar en Transformers; este no |

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: no produce salidas coherentes ni es apto para uso en produccion, evaluacion o investigacion de calidad.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar la licencia de `tencent/Hy4-flash-FP8`.
- Sin soporte en Transformers: la carga requiere SGLang desde una rama no publicada en wheel, con pila CUDA 13 y variables de entorno especificas.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- El vocabulario completo (120.832 filas) con embeddings no atados infla el repositorio muy por encima de lo habitual en modelos tiny, lo que puede afectar a pruebas que asuman un tamano maximo.
- El `hidden_size` de 128 es una restriccion tecnica de la GEMM FP8, no una eleccion de diseno; no debe interpretarse como una configuracion representativa del modelo original.
- Riesgo de confusion: el nombre puede llevar a pensar que es una version oficial de Tencent; no lo es.
- No hay garantias de mantenimiento ni changelog mas alla de la entrada inicial del 25 de noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/hy4-flash-fp8-tiny-random
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- PR de SGLang con soporte FP8 nativo para Hy4-flash: https://github.com/sgl-project/sglang/pull/51672
- Cookbook de Hy4-flash en SGLang: https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4-flash
- Script de creacion del repositorio: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generacion: `.meta/env.json` (dentro del repositorio)
