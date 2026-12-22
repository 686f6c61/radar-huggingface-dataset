# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw es una cuantizacion de precision mixta del modelo multimodal denso Muse-Glimmer-1.5-30B (29,78B parametros, contexto de 1M tokens, codificador visual ViT-G/14 de 50 capas) desarrollado por meta-models, publicada por el usuario precisit para Apple Silicon mediante la libreria MLX. El objetivo es ofrecer una version de 16,20 GiB en disco (4,67 bits por peso efectivos) que quepa en Macs de 24 GB de memoria unificada sin degradar significativamente la calidad respecto al modelo BF16 original de 55,46 GiB.

La cuantizacion se realiza con SegKGB v2.5, una tecnica que combina escalado de canales AWQ absorbido sin sobrecoste, asignacion de sensibilidad minimax de 4 ejes con Winsorized-VJP y precision mixta hibrida: capas MLP y de salida en mxfp4@32, proyecciones sensibles de atencion y v_proj en 6-8 bits, y la torre de vision completa en 8@64. El paquete incluye soporte para decodificacion especulativa DFlash-2 mediante un modelo asistente companion de 4 bits, alcanzando 72,78 tok/s en un M5 Max.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de 30B con contexto de 1M tokens en hardware de consumo Apple con 24 GB, con licencia Apache 2.0 y carga directa en mlx-vlm sin parches privados, lo que facilita su adopcion en flujos de trabajo locales de vision-lenguaje, razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM + codificador visual ViT-G/14 de 50 capas) |
| Parametros totales | 29,78B (modelo base denso BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX mixed-precision: mxfp4@32, affine 4/6/8 bits, 8@64 para vision; 4,67 bpw efectivos |
| Idiomas soportados | Ingles y multilingue (sueco verificado en benchmarks) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (16,20 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78B parametros con un codificador visual ViT-G/14 de 50 capas, disenado para tareas image-text-to-text con ventana de contexto de 1M tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles en la informacion proporcionada.

La innovacion principal de esta variante es el esquema de cuantizacion SegKGB v2.5, que asigna precision de forma no uniforme segun la sensibilidad de cada capa: 30 proyecciones MLP y de salida con valores atipicos reciben mxfp4@32, las capas de atencion y v_proj se protegen a 6-8 bits, y la torre de vision se mantiene a 8@64. La version v2.5 anade escalado de canales AWQ absorbido y asignacion minimax de sensibilidad de 4 ejes, reduciendo la KL frente al profesor BF16 en un 19,2% en 16k tokens retenidos sin incrementar el uso de disco, RAM ni tiempo de ejecucion. El modelo admite decodificacion especulativa DFlash-2 con un asistente companion de 4 bits.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes mediante el codificador ViT-G/14 de 50 capas.
- Razonamiento de multiples pasos y modo de pensamiento (etiquetas think).
- Tool calling y function calling para integracion en agentes.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues, con evaluacion verificada en ingles y sueco.
- Decodificacion especulativa DFlash-2 para acelerar la inferencia.
- Conversacion multi-turno con memoria de contexto extensa.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo coherencia en sesiones largas sin truncar el contexto.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre informes, facturas o capturas combinando entrada visual y texto en un unico pipeline image-text-to-text.
- Generacion de codigo en produccion: su soporte de tool calling y su rendimiento en HumanEval (98,4% en la version v2.0) lo hacen apto para integrarse en pipelines de CI/CD y asistentes de programacion locales.
- Agentes autonomos en local: la combinacion de razonamiento multi-paso, tool calling y contexto de 1M permite ejecutar agentes sobre Macs de 24 GB sin depender de la nube.
- Resolucion de problemas matematicos: con un 99,0% en GSM8K-100 (v2.0), es adecuado para tutoria y verificacion de calculos en entornos educativos o de analisis.
- Procesamiento multilingue de contenido: la evaluacion en sueco y el soporte multilingue lo hacen util para traduccion, resumen y clasificacion de textos en varios idiomas.
- Asistencia de accesibilidad: descripcion de imagenes y generacion de texto alternativo en tiempo real en hardware Apple de consumo.

## Benchmarks y rendimiento

### Perplejidad y KL frente al profesor BF16 (32.768 tokens retenidos)

| Dominio | BF16 Teacher PPL | Uniform 4@64 (16,50 GiB) | 4.67bpw (16,20 GiB) |
|---|---:|---:|---:|
| Ingles (en) | 9,562 | 10,023 | 9,873 |
| Sueco (sv) | 5,865 | 6,057 | 6,015 |
| Codigo (code) | 3,253 | 3,373 | 3,355 |
| Recent-2026 | 4,978 | 5,223 | 5,091 |
| KL global / Top-1 | 0,00000 / 100% | 0,05054 / 91,57% | 0,04095 / 92,19% |

### Velocidad, memoria y contexto largo (mlx-vlm PR #3022, mlx 0.33.0)

| Hardware | Contexto y modo KV | Prompt (tok/s) | Decode (tok/s) | RAM pico (GiB) |
|---|---|---:|---:|---:|
| Apple M5 Max (128 GB) | 1K, BF16 KV | 1.055,3 | 32,50 | 18,60 |
| Apple M5 Max (128 GB) | 1K, DFlash-2 (assistant-4bit) | — | 72,78 | 20,42 |
| Apple M5 Max (128 GB) | 16K, BF16 KV | 1.052,0 | 31,41 | 19,26 |
| Apple M5 Max (128 GB) | 16K, Q8 KV | 984,9 | 31, — | — |

### Tareas de evaluacion (v2.0)

| Tarea | Resultado |
|---|---:|
| GSM8K-100 | 99,0% |
| HumanEval-64 | 98,4% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 18,60 GiB pico en contexto 1K con KV en BF16; 19,26 GiB en 16K con BF16 KV; 20,42 GiB con DFlash-2 activo.
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada (M5 Max, M6 base verificado); el modelo esta disenado exclusivamente para MLX en Apple Silicon.
- Cabe en GPU de consumo: si, en Macs de 24 GB (tier flagship de 24 GB); existe una variante 3,61bpw para Macs de 16 GB y una 3,17bpw para Mac Air/Mini de 16 GB.
- Opciones de despliegue: mlx-vlm (soporte nativo en stock, PR #3022), con decodificacion especulativa DFlash-2 mediante el modelo assistant-MLX-4bit companion.
- Latencia y throughput: 32,50 tok/s en M5 Max con 1K y BF16 KV; 72,78 tok/s con DFlash-2 (2,24x); 18,96 tok/s en M6 base con DFlash-2 (1,92x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Disco (GiB) | 32k KL vs BF16 | GSM8K | HumanEval | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B BF16 | 29,78B | 1M | 55,46 | 0,00000 | 98,0% | 95,3% | Apache 2.0 |
| Uniform 4-bit MLX (4@64) | 29,78B | 1M | 16,50 | 0,05054 | 98,0% | 95,3% | Apache 2.0 |
| 6.35bpw MLX Mixed | 29,78B | 1M | 22,00 | 0,00465 | 97,0% | 96,9% | Apache 2.0 |
| Este modelo (4.67bpw) | 29,78B | 1M | 16,20 | 0,03109 (16k v2.5) | 99,0% | 98,4% | Apache 2.0 |
| 3.61bpw MLX Mixed | 29,78B | 1M | 12,50 | 0,10712 (16k v2.5) | 98,0% | 93,8% | Apache 2.0 |
| 3.17bpw MLX Mixed | 29,78B | 1M | 11,00 | 0,22180 (16k v2.5) | 98,0% | 95,8% | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo base de meta-models, hereda los sesgos de sus datos de entrenamiento no detallados.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la cuantizacion introduce un KL de 0,03109 (16k v2.5) frente al BF16, lo que puede incrementar ligeramente los errores en tareas sensibles.
- Limitaciones de contexto o idioma: aunque soporta 1M tokens, el rendimiento con contextos muy largos puede degradarse; los benchmarks multilingues solo verifican ingles y sueco, sin datos de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se incluyen LICENSE y USAGE_POLICY.md del modelo base que deben revisarse antes de produccion.
- Caveats para produccion: exclusivo para Apple Silicon via MLX; no funciona en GPUs NVIDIA/AMD sin reconversion. La version oficial NVFP4 de Meta no carga en mlx-vlm stock por incompatibilidad de escalas globales en embed_tokens. El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos o VRAM. Los resultados de GSM8K y HumanEval corresponden a la version v2.0, no a v2.5.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version v2.0 (tag): https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw/tree/v2.0
- Variante 6.35bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Variante 3.61bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Variante 3.17bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Visualizacion de asignacion de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Paper referenciado: arxiv:2504.13181
- Paper referenciado: arxiv:2609.19969
