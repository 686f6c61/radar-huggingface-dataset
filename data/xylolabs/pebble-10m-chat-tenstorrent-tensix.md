# Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix

## Resumen

Pebble-10M-Chat-Tenstorrent-Tensix es un export cuantizado en formatos nativos de Tenstorrent (`bfloat8_b` y `bfloat4_b`, empaquetado en tiles) del modelo de chat basically-ai/Pebble-10M-Chat, una arquitectura híbrida Mamba2/Transformer de unos 10-11 millones de parámetros. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su objetivo es ofrecer pesos ya adaptados al layout Tensix para su despliegue en aceleradores Tenstorrent (Wormhole, Blackhole) o para su inspección y desempaquetado en CPU.

El modelo base es un chat autoregresivo muy compacto: 8 capas (6 Mamba2 y 2 de atención, con patrón repetido 3:1), dimensión oculta 384, vocabulario de 2.048 tokens con BPE a nivel de byte y una ventana de contexto de 512 tokens. Se entrenó con ~25.000 millones de tokens de mezclas de texto educativa, matemática y de fraseo, y después se ajustó con SFT sobre 250 millones de tokens de smol-smoltalk.

Su relevancia es de nicho pero clara: es un caso de estudio de cuantización tile-aligned sobre un híbrido SSM-atención de tamaño minúsculo, con paridad de pesos medida frente al checkpoint original (PCC medio de 0,999969 en bfp8 y 0,993568 en bfp4) y licencia Apache-2.0, lo que facilita la experimentación reproducible en hardware Tenstorrent y en pipelines de investigación de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención, repetido; 8 capas en total: 6 Mamba2 y 2 de atención) |
| Parametros totales | ~10 M (el export se describe como modelo de 11 M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, ~8 bits empaquetado en tiles) y `bfloat4_b` (bfp4, ~4,5 bits empaquetado en tiles); embeddings, normas, pesos de conv1d y capas `in_proj` de Mamba2 no alineadas a 32 quedan sin cuantizar |
| Idiomas soportados | No disponible (la model card no declara idiomas; el vocabulario es de 2.048 tokens con BPE a nivel de byte) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/` (formato Tensix tile-packed, requiere `tensix-bfp-gptq` para verificar y desempaquetar a BF16); tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo base combina bloques de espacio de estados Mamba2 con bloques de atención en una proporción de 3:1, con dimensión oculta 384, 8 capas (6 Mamba2 y 2 de atención), vocabulario de 2.048 tokens y contexto de 512. El preentrenamiento usó ~25.000 millones de tokens repartidos entre FineWeb-Edu (30%), DCLM (20%), Cosmopedia-v2 (15%), FineMath-4+ (15%), FinePhrase (12%) y NPset (8%). La optimización empleó un esquema mixto Muon (para pesos ocultos 2D) + AdamW (embeddings, normas y escalares), con pesos maestros en fp32 y autocast en bf16. Posteriormente se aplicó SFT con 250 millones de tokens procedentes de smol-smoltalk.

El export de Xylolabs no reentrena el modelo: cuantiza 14 matrices lineales alineadas a tiles (las de Mamba2 y atención) en formatos `bfloat8_b` y `bfloat4_b` propios del layout Tensix, dejando sin cuantizar embeddings (`wte`, `lm_head`), normas, pesos de conv1d y las capas `in_proj` de Mamba2 que no están alineadas a 32. La paridad en espacio de pesos se midió en CPU con PyTorch 2.15.0 frente al checkpoint original (`112b13b067f`): en bfp8, PCC mínimo de 0,999930, PCC medio de 0,999969 y error relativo L2 medio de 0,00773; en bfp4, PCC mínimo de 0,992567, PCC medio de 0,993568 y error relativo L2 medio de 0,11316.

## Capacidades

- Generacion de texto autoregresiva en modo chat, tras el ajuste SFT sobre smol-smoltalk.
- Razonamiento basico y respuesta a preguntas de sentido comun y aritmetica muy elemental (los benchmarks publicados apenas superan la linea base aleatoria).
- Procesamiento de secuencias de hasta 512 tokens; el uso de bloques Mamba2 reduce el coste de estado frente a una pila puramente atencional.
- Tokenizacion a nivel de byte con BPE de 2.048 tokens, lo que permite representar cualquier secuencia de bytes, aunque con eficiencia baja en textos largos.
- No dispone de vision, audio, tool calling, modo thinking ni capacidades de agente documentadas.
- Capacidades multilingues: no disponibles; el vocabulario tan reducido y la ausencia de informacion de idiomas impiden asumir un buen rendimiento fuera del ingles.

## Casos de uso

- Investigacion en cuantizacion de SSM hibridos: validar el pipeline `tensix-bfp-gptq` (verificacion y desempaquetado a BF16) y comparar bfp8 frente a bfp4 midiendo PCC y error L2 frente al checkpoint de basically-ai.
- Prototipado de despliegue en Tenstorrent Wormhole/Blackhole: los pesos ya estan empaquetados en el layout Tensix, lo que evita reformatear matrices al portar el modelo a esos aceleradores.
- Pruebas de integracion de arquitecturas Mamba2 con codigo remoto en Hugging Face Transformers (`trust_remote_code=True`), como caso minimo para depurar cargadores y kernels CUDA/Triton.
- Laboratorio docente de modelos de lenguaje: con 10-11 M de parametros y contexto de 512, se puede entrenar, cuantizar y evaluar de extremo a extremo en una sola GPU de consumo.
- Experimentos de tokenizacion con vocabulario ultrarreducido (2.048 tokens a nivel de byte): analisis de trade-offs entre compresion, longitud efectiva de contexto y calidad en tareas cortas.
- Banco de pruebas de robustez de cuantizacion: comparar el efecto de bfp8 y bfp4 sobre un mismo modelo en tareas de aritmetica y sentido comun (PIQA, ARC, HellaSwag) para calibrar umbrales de calidad.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni agentes: no hay soporte documentado de tool calling, el contexto es de 512 tokens y la precision en benchmarks es practicamente aleatoria.

## Benchmarks y rendimiento

Benchmarks del modelo base (evaluacion zero-shot de opcion multiple, segun la model card de basically-ai/Pebble-10M-Chat):

| Benchmark | Precision | Linea base aleatoria |
|---|---:|---:|
| PIQA | 51,41% | 50,00% |
| ARC-Easy | 26,09% | 25,00% |
| ARC-Challenge | 20,22% | 25,00% |
| HellaSwag | 25,30% | 25,00% |
| ArithMark-2.0 | 27,28% | 25,00% |
| ArithMark-3.0 | 27,50% | 25,00% |

Notas: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en sus splits de train por falta de test adecuado.

Paridad de pesos del export frente al checkpoint original (medida en CPU con PyTorch 2.15.0 sobre las 14 matrices lineales empaquetadas):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 28,82 MB | 14 | 0,999930 | 0,999969 | 0,00773 |
| `bfp4-packed/` | 26,17 MB | 14 | 0,992567 | 0,993568 | 0,11316 |

No se han publicado resultados de benchmarks de generacion (por ejemplo perplejidad o evaluaciones de chat) para el export cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~10-11 M de parametros, los pesos ocupan del orden de decenas de MB (el repo completo son 0,1 GB); cabe sobradamente en cualquier GPU de consumo con 4 GB o mas, e incluso en CPU.
- GPU recomendadas: para ejecutar el codigo original de Mamba2 con kernels CUDA/Triton se recomienda Ampere o superior (RTX 30xx, A100, H100); para el export Tenstorrent, aceleradores Wormhole o Blackhole con el layout Tensix correspondiente.
- Cabe en GPU de consumo: si, en cualquier RTX 20xx/30xx/40xx o equivalente; el cuello de botella no es memoria sino la compilacion de los kernels `causal-conv1d` y `mamba-ssm`.
- Opciones de despliegue: verificacion y desempaquetado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify|unpack`); inferencia con Transformers pasando `trust_remote_code=True` en tokenizer y modelo; despliegue en Tenstorrent mediante el pipeline Tensix correspondiente (no se detalla en la informacion disponible). No hay indicios de soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M-Chat-Tenstorrent-Tensix | ~10-11 M | 512 | Hibrida Mamba2/Transformer (3:1) | Apache-2.0 | Hugging Face, export Tenstorrent (bfp8/bfp4) |
| basically-ai/Pebble-10M-Chat | ~10 M | 512 | Hibrida Mamba2/Transformer (3:1) | Apache-2.0 | Hugging Face, checkpoint original |
| Modelos de ~10 M puramente Transformer (familia GPT-2 small-like o TinyStories) | 10-30 M | 512-1.024 | Transformer denso | Variable | No disponible como comparacion concreta en la informacion proporcionada |

La comparativa cuantitativa con alternativas externas no esta disponible en la informacion recibida: los benchmarks publicados del export son de paridad de pesos, no de calidad frente a otros modelos de 10 M de parametros.

## Limitaciones y advertencias

- Calidad muy limitada: en los benchmarks del modelo base las precisiones rondan la linea base aleatoria (por ejemplo, ARC-Challenge 20,22% frente a 25,00% aleatorio), lo que descarta usos productivos serios.
- Contexto de 512 tokens: inviable para tareas de contexto largo, recuperacion de informacion o conversaciones multi-turno extensas.
- Vocabulario de 2.048 tokens a nivel de byte: menor eficiencia de compresion y riesgo de mayor numero de tokens por palabra; no hay informacion sobre idiomas soportados.
- Riesgo alto de alucinacion y de texto incoherente dado el tamano y la precision en benchmarks.
- Requiere `trust_remote_code=True`: el codigo de arquitectura personalizada se ejecuta desde el repositorio, lo que implica un riesgo de seguridad que conviene auditar antes de cargar el modelo.
- Dependencia de kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`) para el modelo base; la version Tenstorrent usa un layout propietario de tensores y requiere las herramientas de `tensix-bfp-gptq` para su desempaquetado.
- El export bfp4 empaqueta solo 14 matrices lineales y deja sin cuantizar embeddings, normas, conv1d y capas `in_proj` de Mamba2 no alineadas a 32; su error relativo L2 medio (0,11316) es sensiblemente mayor que el de bfp8 (0,00773), lo que puede degradar aun mas la calidad.
- Licencia Apache-2.0, permisiva para uso comercial, pero el proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La model card original enuncia un aviso sobre la diferencia entre 10 M de parametros y 11 M descritos en el export; conviene verificar el conteo exacto antes de reportar cifras.

## Enlaces

- [Pebble-10M-Chat-Tenstorrent-Tensix en Hugging Face](https://huggingface.co/Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix)
- [Modelo base: basically-ai/Pebble-10M-Chat](https://huggingface.co/basically-ai/Pebble-10M-Chat)
- [Revision del checkpoint base usada (112b13b067bf)](https://huggingface.co/basically-ai/Pebble-10M-Chat/tree/112b13b067bfeb37cd8d3cb0d108135aa8071bc2)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Dataset smol-smoltalk](https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk)
- BENCHMARKS.md, quant_report.json, MANIFEST, LICENSE y NOTICE incluidos en el repositorio del modelo.
