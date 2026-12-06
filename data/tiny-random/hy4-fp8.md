# tiny-random/hy4-fp8

## Resumen

`tiny-random/hy4-fp8` es un checkpoint de juguete (tiny model) generado a partir de `tencent/Hy4-FP8`, un modelo vision-lenguaje de tipo Mixture-of-Experts (MoE) con cuantizacion FP8 por bloques. No es un modelo entrenado para producir respuestas utiles: sus pesos son inicializaciones aleatorias que reproducen la estructura del modelo original a escala reducida. Su proposito es servir como banco de pruebas para validar pipelines de carga, inferencia y despliegue (SGLang, transformers) sin necesidad de descargar los 786 GB del checkpoint completo.

El modelo conserva la arquitectura del original: backbone de 10 capas (1 densa + 9 MoE), atencion MLA con LoRA de bajo rango, indexer de atencion dispersa, Hyper-Connections independientes y una torre de vision reducida. La cuantizacion tambien se replica: descriptores `compressed-tensors` block FP8 (E4M3 con escalas F32 en bloques 128x128), con matrices de tokens, ViT y atencion de la capa 0 en BF16.

Es relevante ahora porque permite a desarrolladores e investigadores probar la integracion de soporte Hy4-VL block-FP8 en SGLang (PR #51672) y en transformers con un repositorio de apenas 0,2 GB, verificando chat, imagen y video contra el endpoint compatible con OpenAI antes de escalar al modelo real de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hy4-VL (transformer MoE con atencion MLA, indexer disperso, Hyper-Connections y torre de vision) |
| Parametros totales | 70.017.254 (segun safetensors) |
| Parametros activos | no disponible (top-k 8 de 32 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible (el ejemplo de SGLang usa `--context-length 4096`) |
| Tipos de cuantizacion | block FP8 E4M3 con escalas F32 en bloques 128x128; BF16 en matrices de tokens, ViT y atencion de capa 0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 108,9 MB), `compressed-tensors` |
| Capas del backbone | 10 (1 densa + MoE) |
| Ancho oculto | 128 |
| Expertos enrutados / top-k / compartidos | 32 / 8 / 1 |
| Tamano intermedio de experto | 256 |
| Cabeceras Q; dimensiones no-RoPE / RoPE / V | 8; 32 / 64 / 32 |
| Rango LoRA Q / KV | 64 / 512 |
| Cabeceras / dimension / top-k del indexer | 32 / 128 / 2.048 |
| Capas de vision / ancho / ancho de salida | 4 / 64 / 128 |
| Filas de vocabulario / embeddings atados | 120.832 / false |
| Capas draft DFly2 | 5 capas densas MLA con fusion y correccion oculta |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con atencion Multi-head Latent Attention (MLA) y un indexer de atencion dispersa que se ejecuta completo en las capas 0 y 1 y cada cuatro capas despues, con 32 cabeceras de dimension 128 y top-k de 2.048. Incorpora cuatro flujos de Hyper-Connections independientes con pre-ramas con compuerta, gating MLA elementwise, sinks aprendidos y clamp SwiGLU de 10. El layout MLP combina una capa densa con 9 capas MoE de 32 expertos enrutados (top-k 8) mas un experto compartido de tamano intermedio 256. Incluye ademas un modulo de decodificacion especulativa DFly2 con 5 capas densas MLA, fusion y correccion oculta.

La cuantizacion replica el esquema del checkpoint original: block FP8 E4M3 con escalas F32 en bloques de 128x128, almacenando los expertos enrutados por experto (`experts.E.{gate,up,down}_proj.weight[_scale]`). Como el GEMM block-FP8 en SM90 exige `K % 128 == 0` en la dimension de reduccion, la variante tiny fija `hidden_size=128`. Las matrices de tokens BF16 no atadas dominan el tamano del repo (unos 62 MB con hidden 128).

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO: el autor indica explicitamente que los pesos son de inicializacion aleatoria y que el repo se genero con DeepSeek-V4.1-Flash para pruebas y depuracion.

## Capacidades

- Generacion de texto conversacional multi-turno (estructura compatible con el pipeline `image-text-to-text`).
- Entrada multimodal: texto, imagen y video mediante los marcadores `<image>` y `<video>` en el prompt.
- Soporte de tool calling y function calling a nivel de servidor (`--tool-call-parser auto` en SGLang).
- Soporte de razonamiento multi-paso a nivel de parser (`--reasoning-parser auto`), con etiquetas think.
- Capacidades multilingues: no disponible.
- Capacidades especiales: decodificacion especulativa DFly2, atencion MLA con sinks aprendidos, indexer disperso.
- Advertencia: al ser pesos aleatorios, las salidas no son coherentes; las capacidades descritas son estructurales, no funcionales.

## Casos de uso

- Validacion de soporte block-FP8 en SGLang: levantar el servidor con `sglang serve --model-path tiny-random/hy4-fp8 --tp 2` para comprobar que el PR #51672 carga correctamente descriptores `compressed-tensors` sin descargar el modelo completo.
- Pruebas de integracion en transformers: cargar el checkpoint en CI para verificar que la clase `hy_v4_vl` se instancia, tokeniza y ejecuta un forward pass con entradas de texto e imagen.
- Desarrollo de parsers de razonamiento y tool calling: usar el endpoint compatible con OpenAI para probar `--reasoning-parser auto` y `--tool-call-parser auto` con respuestas de estructura realista.
- Benchmarking de infraestructura: medir latencia de arranque, uso de VRAM y throughput del pipeline de cuantizacion en GPUs SM90 (H20, H100) antes de migrar al checkpoint de 786 GB.
- Pruebas de pipeline multimodal: enviar peticiones con `<image>` y `<video>` para validar el preprocesado de la torre de vision reducida (4 capas, ancho 64) y el flujo image-text-to-text.
- Verificacion de despliegue en CUDA 13: comprobar la combinacion torch 2.14.1+cu130, flashinfer 0.7.4 y `SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1` en entornos con driver 535 y `cuda-compat-13`.
- Reproducibilidad de repos de prueba: servir como plantilla para generar otros checkpoints tiny con el script `.meta/create_model.py` y comparar estructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) seria irrelevante.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en BF16/FP8, dado que el repo pesa 0,2 GB y el tensor principal 108,9 MB.
- GPU recomendadas: H20 o H100 (SM90) para validar el camino block-FP8; el ejemplo verificado usa `--tp 2` en H20 con driver 535.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM, aunque el soporte block-FP8 de SGLang esta orientado a SM90.
- Opciones de despliegue: SGLang (PR #51672, no incluido en wheel publicado), transformers con `compressed-tensors`. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Stack requerido para SGLang: CUDA 13, torch 2.14.1+cu130, flashinfer 0.7.4, `sgl-fa3`, `sgl-flash-mla` y variable `SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Proposito |
|---|---|---|---|---|---|
| tiny-random/hy4-fp8 | 70 M | no disponible | no disponible | safetensors FP8 | Pruebas de estructura Hy4-VL |
| tencent/Hy4-FP8 | ~774 B (11,58 B BF16 + 762,82 B F8) | no disponible | no disponible | safetensors FP8 (786 GB) | Modelo real vision-lenguaje |
| Otros tiny models de prueba | variable | variable | variable | safetensors | Validacion de pipelines |

No se dispone de datos de rendimiento para establecer una comparativa funcional con alternativas de la misma categoria.

## Limitaciones y advertencias

- Pesos de inicializacion aleatoria: el modelo no genera texto, codigo ni respuestas coherentes; no debe usarse en produccion ni para evaluacion de calidad.
- Sesgos conocidos: no aplicables por ausencia de entrenamiento; el modelo original de Tencent puede tener sesgos no documentados en esta informacion.
- Riesgo de alucinacion: total, al no haber aprendizaje; cualquier salida es ruido estadistico.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas no disponibles: no hay garantia de soporte linguistico.
- Contexto no documentado: el ejemplo de SGLang fija 4.096 tokens, pero no se especifica el maximo real de la arquitectura.
- Dependencia de un PR no publicado de SGLang: el soporte block-FP8 requiere instalar desde un commit concreto, no desde un wheel estable.
- Requiere CUDA 13 y driver con compatibilidad: en H20 con driver 535 es necesario anteponer `libcuda.so.1` de `cuda-compat-13` a `LD_LIBRARY_PATH` y `LIBRARY_PATH`.
- El checkpoint no reutiliza el ancho del hermano BF16 por la restriccion `K % 128 == 0` del GEMM block-FP8 en SM90.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/hy4-fp8
- Modelo base: https://huggingface.co/tencent/Hy4-FP8
- Script de creacion: `.meta/create_model.py` (incluido en el repo)
- Log de estructura: `.meta/model.log` (incluido en el repo)
- Entorno: `.meta/env.json` (incluido en el repo)
- PR de SGLang con soporte Hy4-VL block-FP8: https://github.com/sgl-project/sglang/pull/51672
- Commit de SGLang verificado: https://github.com/sgl-project/sglang/commit/a0804a2f99719f5666ed2018e5d00a75645de6a8
