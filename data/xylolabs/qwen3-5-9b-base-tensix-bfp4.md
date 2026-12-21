# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tensix-BFP4 es una version cuantizada y empaquetada del modelo base Qwen/Qwen3.5-9B-Base, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent (arquitectura Tensix, en concreto Blackhole). El modelo conserva la arquitectura del original —un transformer causal hibrido con Gated Delta Networks y mezcla de expertos dispersa, con codificador de vision— pero sus pesos de atencion, MLP y DeltaNet se almacenan en formatos de coma flotante por bloques propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`), lo que reduce el tamano del repositorio a 9,377 GB (BFP4) o 12,833 GB (BFP8) frente a los 16,7 GB del repo completo.

La relevancia de esta ficha radica en que no es un modelo para uso general en GPU convencional: es un artefacto de despliegue especifico para el stack `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent, con dos carpetas (`bfp4-packed/` y `bfp8-packed/`) que ofrecen un compromiso distinto entre precision y rendimiento. El autor publica metricas de divergencia KL frente al modelo en BF16 (0,02453 para BFP4 y 0,00064 para BFP8 sobre 8.188 posiciones de texto en ingles y coreano) y curvas de rendimiento en Blackhole p300c con 1, 2 y 4 chips.

El modelo base declara 9B parametros, soporte multimodal imagen-texto, 201 idiomas y licencia Apache 2.0. La cuantizacion es una modificacion de la comunidad, no oficial de Qwen, y el propio autor aclara que no esta afiliado ni respaldado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Gated Delta Networks y mezcla de expertos dispersa (MoE), mas codificador de vision |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 empaquetado (`bfloat4_b` en atencion, MLP y DeltaNet excepto `a`/`b`; `bfloat8_b` en DeltaNet `a`/`b`; resto BF16/FP32) y BFP8 empaquetado (`bfloat8_b` en atencion, DeltaNet y MLP; resto BF16/FP32) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base); el calculo de KL se hizo sobre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato Tensix BFP (`bfp4-packed/`, `bfp8-packed/`); descompactables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base combina dos innovaciones arquitectonicas declaradas por Qwen: Gated Delta Networks (una forma de atencion lineal con estado recurrente) junto con mezcla de expertos dispersa, disenadas para inferencia de alto rendimiento con baja latencia. Ademas incorpora un codificador de vision con fusion temprana de tokens multimodales, de modo que el modelo es de tipo imagen-texto a texto. El entrenamiento del base incluye preentrenamiento y postentrenamiento, con RL escalado sobre entornos multiagente y una infraestructura de entrenamiento multimodal que, segun Qwen, alcanza cerca del 100 % de eficiencia frente al entrenamiento solo de texto. No se dispone del numero de tokens de entrenamiento ni de la composicion del dataset en la informacion proporcionada.

La contribucion de Xylolabs es exclusivamente de cuantizacion y empaquetado: aplica GPTQ con formatos de coma flotante por bloques de Tenstorrent (`bfloat4_b`, `bfloat8_b`) sobre los pesos del base y los empaqueta para el runtime `tensix-runner`. La carpeta BFP4 deja en BF16/FP32 las proyecciones `a`/`b` de DeltaNet y el resto de capas no cuantificadas, mientras que BFP8 cuantiza tambien DeltaNet y MLP. El autor reporta que las capas 0, 16 y 31 alcanzan PCC >= 0,999993 y que la decodificacion greedy coincide con Transformers en 32/32 tokens en todas las configuraciones probadas.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin plantilla de chat obligatoria; el modelo base esta pensado para fine-tuning e in-context learning).
- Comprension multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y el autor indica que la ruta `--image` funciona en Blackhole con `tensix-runner` a partir del commit `75a66da`.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5, aunque no se publican benchmarks especificos de esta cuantizacion.
- Soporte multilingue amplio (201 idiomas y dialectos declarados por Qwen); la validacion de la cuantizacion solo cubre ingles y coreano.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir PEFT tipo LoRA con la plantilla de chat oficial sin reentrenar embeddings.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible para esta variante.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el caso principal es ejecutar un modelo de 9B en TT-QuietBox 2 (1, 2 o 4 chips) usando `tensix-runner`, con throughput de 56 a 131 tokens/s en BFP4 segun numero de chips. Es adecuado porque los pesos estan empaquetados en el formato nativo del acelerador y evitan la conversion en tiempo de carga.
- Evaluacion de precision de cuantizacion BFP: investigadores que comparan BFP4 frente a BFP8 pueden usar las dos carpetas del repo y la metrica de KL publicada (0,02453 vs 0,00064) para decidir el compromiso precision/energia en su carga de trabajo.
- Inferencia multimodal en el borde: la ruta imagen-texto permite clasificacion o descripcion de imagenes en un dispositivo Tenstorrent de bajo consumo (70,6 W en BFP4 con 1 chip), util en entornos donde no hay GPU.
- Fine-tuning posterior: al ser un modelo base con tokens de control preparados para LoRA, se puede adaptar a dominios concretos y despues recuantizar a BFP para el despliegue en Tensix.
- Servicio de generacion de texto con requisitos de eficiencia energetica: el autor reporta 1,108 J/token en BFP4 con 1 chip y 1,789 J/token con 4 chips, datos utiles para dimensionar coste energetico por token en produccion.
- Banco de pruebas de portabilidad: sirve para validar que una pila de inferencia (vLLM, SGLang o Transformers tras descompactar a BF16) reproduce la salida del runtime Tensix, gracias a la coincidencia greedy 32/32 documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de divergencia y de rendimiento en Blackhole p300c (180 W TDP, reloj de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |
| `bfp8-packed/` | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 |
| `bfp8-packed/` | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 |

Divergencia KL frente al modelo en BF16, sobre 8.188 posiciones de texto plano en ingles y coreano: 0,02453 para BFP4 y 0,00064 para BFP8.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual, ya que el destino es memoria de aceleradores Tensix. El tamano empaquetado es de 9,377 GB (BFP4) y 12,833 GB (BFP8); el repo completo ocupa 16,7 GB.
- GPU recomendadas: no disponible para GPU convencional; el autor solo documenta Blackhole p300c (TT-QuietBox 2) con 1, 2 y 4 chips.
- Cabe en consumer GPU: no disponible. No se documenta ejecucion en RTX 4090 ni similares; los pesos estan en formato BFP empaquetado y requieren descompactado a BF16 para usarse fuera de Tensix.
- Opciones de despliegue: `tensix-runner` (>= commit `ce67aea`) sobre `tt-metal`/`ttnn`; descompactado a BF16 con `tensix_bfp.packed unpack` del repo `tensix-bfp-gptq`. El modelo base original es compatible con Hugging Face Transformers, vLLM y SGLang.
- Latencia y throughput: 56,03 tokens/s (BFP4, 1 chip) hasta 131,32 tokens/s (BFP4, 4 chips) en estado estacionario; 40,95 a 107,84 tokens/s en BFP8. Prefill pp512 de 1.602,25 a 5.064,60 tokens/s segun carpeta y numero de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4 | 9B (base) | no disponible | 56-131 tok/s en Blackhole (BFP4); KL 0,02453 | Apache 2.0 | Hugging Face, 58 descargas |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face, oficial |
| Xylolabs/Qwen3.5-9B-Base-Tensix-BFP8 | 9B (base) | no disponible | 41-108 tok/s en Blackhole (BFP8); KL 0,00064 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: la model card del original advierte que el uso previsto es fine-tuning, in-context learning e investigacion, no interaccion directa.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,02453 frente a 0,00064 en BFP8); para tareas sensibles a la precision conviene usar la carpeta BFP8 o descompactar a BF16.
- La validacion de la cuantizacion solo cubre 8.188 posiciones de texto en ingles y coreano; no hay evaluacion en otros de los 201 idiomas declarados ni en tareas de codigo o matematicas.
- Dependencia fuerte del ecosistema Tenstorrent: requiere `tt-metal`, `ttnn` y `tensix-runner` en versiones concretas; no es un checkpoint portable a GPU sin descompactado previo.
- El autor declara explicitamente que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0; el uso comercial esta permitido por la licencia, pero la ausencia de benchmarks de calidad impide garantizar comportamiento en produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
