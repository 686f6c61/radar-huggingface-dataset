# Xylolabs/Ling-3.0-tiny-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tensix-BFP4 es una versión cuantizada del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs y optimizada específicamente para los NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo emplea cuantización en bloque de punto flotante (block floating point, formato `bfloat4_b`) aplicada a los módulos KDA y MLA, al MLP denso, a los expertos y a la cabeza LM, mientras que el resto de tensores permanece en bf16/float32.

El objetivo es desplegar un modelo de razonamiento y generación de texto con arquitectura híbrida `bailing_hybrid` sobre aceleradores Tenstorrent en lugar de GPU convencionales. El paquete cuantizado ocupa 4,794 GB empaquetados (frente a 15,8 GB del repositorio completo) y reporta una divergencia media de KL de 0,0903 frente a BF16 sobre 16.276 posiciones de texto en inglés y coreano. En un único chip Blackhole p300c alcanza 285,93 tok/s en prefill (pp512) y en torno a 18 tok/s en decodificación (tg128, con y sin contexto de 4096 tokens), con un consumo de 38,3 W y 2,102 J/token a 512 tokens de decodificación.

Es relevante ahora porque demuestra que modelos híbridos con atención lineal (KDA) y atención multi-cabeza latente (MLA) pueden comprimirse a 4 bits por peso con pérdida medida y ejecutarse en hardware no-GPU, ampliando las opciones de despliegue energéticamente eficiente para desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (`bailing_hybrid`) con KDA, MLA y MoE; pesos cuantizados en block floating point (`bfloat4_b`) para Tensix |
| Parametros totales | No disponible (el recuento de parámetros figura como no verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación de calidad cubre 16.276 posiciones; la decodificación se ha medido con contexto de 4096 tokens) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) para KDA, MLA, MLP denso, expertos y cabeza LM; bf16/float32 para el resto; referencia Q4_K_M mencionada para el límite de KL |
| Idiomas soportados | No disponible en metadata; la evaluación de KL incluye inglés y coreano |
| Licencia | MIT (modelo base); el archivo de modelado original conserva cabecera Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`, 4,794 GB empaquetados), empaquetado para TT-NN mediante `pack_tensix.py` |

## Arquitectura y entrenamiento

El modelo deriva de inclusionAI/Ling-3.0-tiny, un modelo de arquitectura `bailing_hybrid` que combina mecanismos de atención lineal (KDA, Kimi Delta Attention) con atención multi-cabeza latente (MLA) y componentes MoE (expertos). Xylolabs ha aplicado cuantización postentrenamiento en formato block floating point de 4 bits (`bfloat4_b`) sobre los módulos sensibles: KDA, MLA, MLP denso, expertos y cabeza LM; el resto de tensores se mantiene en bf16 o float32.

El empaquetado para Tensix introduce requisitos específicos: en las capas 3, 7, 11, 15, 19 y 23, las proyecciones `q_b_proj` y `kv_a_proj_with_mqa` se tratan de forma especial (se conservan las primeras 128 filas de cada cabeza de `q_b_proj` y las primeras 512 de `kv_a_proj_with_mqa`, y la cola rotatoria de 64 filas se permuta a índices pares seguidos de impares). Se proporcionan scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos. No se documentan en la información disponible los datos de entrenamiento originales, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con arquitectura híbrida de atención (KDA + MLA) y componentes MoE.
- Ejecución optimizada para NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tt-metal`, `ttnn` y `tt-forge`.
- Cuantización en bloque de punto flotante (`bfloat4_b`) con evaluación de calidad medida mediante KL frente a BF16 (KL medio 0,0903 sobre 16.276 posiciones).
- Soporte de plantilla de chat (la evaluación KL cubre texto plano y forma de chat).
- Capacidades multilingües verificadas en inglés y coreano en la evaluación de divergencia; el resto de idiomas no está documentado.
- Soporte de `trust_remote_code=True` con código de modelado original; dependencias CUDA/FLA para el quickstart.
- Generación de código, razonamiento, tool calling o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en servidores Tenstorrent: el modelo está empaquetado para Wormhole y Blackhole con `tensix-runner` y `ttnn`, lo que permite servirlo en infraestructura NPU con 38,3 W de consumo y 2,102 J por token a 512 tokens de decodificación.
- Pruebas de viabilidad para hardware no-GPU: sirve como referencia para equipos que evalúan migrar inferencias de texto de GPU a NPU Tensix usando la carpeta `bfp4/` y los scripts de empaquetado.
- Generación de texto en entornos de bajo consumo: con 18 tok/s de decodificación a 38,3 W en un solo chip, encaja en despliegues que priorizan eficiencia energética sobre velocidad.
- Investigación en cuantización: el informe de KL (0,0903 sobre inglés y coreano) y la comparación con Q4_K_M sirven para estudiar cómo se degrada la calidad al pasar a 4 bits en bloque en modelos híbridos KDA+MLA.
- Integración en pipelines de transformación de pesos: los scripts `pack_tensix.py` y `verify_grid.py` pueden usarse como plantilla para empaquetar otros modelos con la misma arquitectura híbrida.
- Evaluación de inferencia con contexto medio: la decodificación a 4096 tokens mantiene ~18,25 tok/s frente a 18,04 sin contexto, lo que permite probar aplicaciones de chat o resumen con ventanas de 4K tokens.

## Benchmarks y rendimiento

Rendimiento medido por Xylolabs en un chip Blackhole p300c (TT-QuietBox 2, límite 180 W), `tensix-runner` commit `9321318`, `ttnn 0.83.0`, un usuario, decodificación sin trazas, media de 3 ejecuciones:

| Metrica | Valor |
|---|---:|
| pp512 (tok/s) | 285,93 |
| tg128 d0 (tok/s) | 18,04 |
| tg128 d4096 (tok/s) | 18,25 |
| tg512 (tok/s) | 18,22 |
| Potencia (W) | 38,3 |
| Energía (J/tok) | 2,102 |

| Metrica de calidad | Valor |
|---|---|
| KL media a BF16 (16.276 posiciones, inglés y coreano) | 0,0903 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. El autor remite a `BENCHMARKS.md` para ficheros y rivales, sin cifras adicionales en la model card.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Tensix NPU, chips Wormhole y Blackhole (medición en un único Blackhole p300c).
- Memoria: el paquete `bfp4/` ocupa 4,794 GB empaquetados; el repositorio completo ocupa 15,8 GB. La VRAM exacta para inferencia no está disponible.
- GPU consumer: no aplica directamente, ya que el artefacto está empaquetado para TT-NN; el quickstart menciona la necesidad de código original y dependencias CUDA/FLA para empaquetar.
- Software de despliegue: `tensix-runner` (commit `9321318`), `ttnn 0.83.0`, `tt-metal`, `tt-forge`; para el empaquetado, Transformers 4.57.1 y flash-linear-attention 0.4.2 con `trust_remote_code=True`.
- Latencia y throughput: 285,93 tok/s en prefill pp512; 18,04-18,25 tok/s en decodificación tg128 (d0 y d4096) y 18,22 tok/s en tg512, con 38,3 W y 2,102 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-Tensix-BFP4 | no disponible (base: Ling-3.0-tiny) | no disponible | BFP4 (`bfloat4_b`), 4,794 GB empaquetados | 285,93 tok/s pp512; ~18 tok/s tg en Blackhole p300c | MIT | Hugging Face, repo de 15,8 GB, 23 descargas |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | BF16 | Referencia de calidad (KL 0 con esta versión) | MIT según la card de la versión cuantizada | Hugging Face |
| Modelos Q4_K_M de la misma familia | no disponible | no disponible | Q4_K_M | Referencia de límite de KL (1,5 veces la KL de Q4_K_M) | no disponible | no disponible |

No hay más datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,0903 frente a BF16 sobre 16.276 posiciones de inglés y coreano; para otros idiomas y dominios no se ha evaluado.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- El empaquetado para Tensix es específico de la arquitectura: requiere permutaciones especiales en `q_b_proj` y `kv_a_proj_with_mqa` de las capas 3, 7, 11, 15, 19 y 23, y una disposición coherente de los pares rotatorios; una implementación incorrecta produce resultados erróneos.
- El quickstart depende del código de modelado original con `trust_remote_code=True`, de Transformers 4.57.1, de flash-linear-attention 0.4.2 y de dependencias CUDA/FLA, lo que limita la portabilidad.
- Las mediciones de rendimiento corresponden a un único chip Blackhole p300c con límite de 180 W y decodificación sin trazas; no se han publicado cifras para Wormhole ni para configuraciones multi-chip.
- La licencia MIT cubre el modelo base, pero el archivo de modelado original conserva cabecera Apache-2.0 y los scripts propios tienen su propia licencia en `LICENSE-CODE`; conviene revisar ambas antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos, riesgo de alucinación ni comportamiento de tool calling o agentes en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Commit de referencia de `tensix-runner`: https://github.com/XylolabsInc/tensix-runner/tree/9321318d563400d3d7c6b881439fbe96f6af324d
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia MIT: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4/blob/main/LICENSE
- Licencia de scripts: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4/blob/main/LICENSE-CODE
- Aviso de cambios: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4/blob/main/NOTICE
