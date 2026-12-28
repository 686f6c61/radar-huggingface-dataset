# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit es una conversion cuantizada en formato MLX de 4 bits del fine-tune sin censura `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, a su vez derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano Preview). El modelo original tiene 95,2B parametros totales y 6,7B activos, con arquitectura MoE y capacidad multimodal de entrada imagen-texto, y este fino se ha entrenado con la herramienta `spellbreaker` mediante Zero-SFT Dual-Window Bounded-IPO para eliminar restricciones de contenido.

La relevancia de esta ficha concreta reside en la estrategia de cuantizacion mixta: los expertos MoE enrutados (28 capas × 512 expertos, el 93,3% de los pesos) se conservan en su formato nativo OCP MXFP4 sin requantizar, mientras que las proyecciones de atencion editadas por el proceso de des censura se mantienen en BF16 exacto y el tronco de texto no editado se cuantiza a 8 bits afines. El resultado son 58,50 GB de pesos (unos 4,83 bits efectivos por peso) que caben en Macs con Apple Silicon de 64-96 GB o superiores.

El modelo esta pensado para inferencia local en hardware Apple mediante `mlx-vlm` 0.8.6 o superior, con una ventana de contexto nativa de 1.048.576 tokens y mas de 45 idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (atencion GDP + Sparse MQA, con torre de vision Pixtral de 30 capas) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Mixta: MXFP4 nativo en expertos MoE enrutados (group_size 32), 8-bit affine en tronco de texto (group_size 64), BF16 en proyecciones de atencion editadas, torre de vision y adaptador |
| Idiomas soportados | Mas de 45 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (hereda del modelo upstream) |
| Formato de pesos | Safetensors MLX (13 shards, 58,50 GB, 54,48 GiB, ~4,83 bits efectivos por peso) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95,2B parametros totales y 6,7B activos, que combina capas de atencion GDP con capas Sparse MQA e incluye una torre de vision Pixtral de 30 capas, patch merger y adaptador para entrada multimodal imagen-texto. Los expertos enrutados se distribuyen en 28 capas con 512 expertos cada una (93,3% de los pesos del modelo) y estaban originalmente entrenados en formato MXFP4 de Open Compute Project, por lo que la conversion a MLX los conserva bit a bit sin ruido de requantizacion.

El fine-tune sin censura se realizo con `spellbreaker` usando Zero-SFT Dual-Window Bounded-IPO, que modifica 160 proyecciones `{wq, wk, wv, wo}` repartidas en 32 capas GDP y 8 capas Sparse MQA. La conversion MLX con `--protect-edited` mantiene esas 96 modulos (el conjunto de proyecciones de atencion afectadas) en BF16 exacto, verificado con SHA-256 contra el `MANIFEST.json` del release sin censura. Los 270 modulos restantes del tronco de texto (`embed_tokens`, `lm_head`, gates/decay/beta GDP, indexadores DSA, FFNs densas y compartidas, routers y proyecciones latentes) se cuantizaron a 8 bits afines con group_size 64. La model card confirma paridad exacta de 1.856 claves de parametros con `mlx-vlm` 0.8.6 y el uso de la plantilla de chat Tekken v15 de `Mistral5Processor` con niveles de esfuerzo de razonamiento `low`, `high` y `max`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles configurables de esfuerzo (`low`, `high`, `max`).
- Razonamiento avanzado y matematicas (GPQA Diamond del 91,9% en el modelo fuente).
- Generacion de codigo y cumplimiento de instrucciones.
- Capacidad multimodal imagen-texto mediante la torre de vision Pixtral de 30 capas.
- Soporte de tool calling y function calling (BFCL v4 Multi-Turn del 49,5% en el modelo fuente).
- Comportamiento de agente con razonamiento de multiples pasos (AgentDojo attack util del 88,0% con 1,3% ASR en el modelo fuente).
- Capacidad multilingue sobre mas de 45 idiomas.
- Modo de razonamiento explicito con etiquetas think y esfuerzo ajustable en tres niveles.
- Decodificacion especulativa opcional mediante un drafter MTP independiente de 1,83 GB.
- Ventana de contexto nativa de 1M tokens apta para tareas de contexto largo y RULER v2 del 83,4% en el modelo fuente.

## Casos de uso

- Atencion al cliente automatizada en castellano y otros idiomas: la ventana de 1M tokens permite mantener historiales completos de conversacion multi-turno con documentos de producto o manuales extensos adjuntos, y el soporte de tool calling permite consultar sistemas CRM o de pedidos en el mismo turno.
- Ingestion de documentos con imagenes en local: la torre de vision Pixtral procesa facturas, formularios o capturas de pantalla junto con contexto textual largo, ideal para pipelines de extraccion de datos en dispositivos Apple Silicon sin enviar informacion a la nube.
- Generacion de codigo en produccion: el modelo combina razonamiento explicito por niveles y tool calling, lo que permite integrarlo en flujos de revision de codigo en CI/CD o en asistentes de desarrollo que invocan herramientas de build y test.
- Analisis de ciberseguridad ofensiva: con un 88,0% de utilidad en CySE4-MITRE del modelo fuente y cero refusals, puede usarse en entornos de investigacion en seguridad con controles de acceso, por ejemplo para generar pruebas de red team sobre activos propios.
- Investigacion academica sobre comportamiento de modelos sin censura: el fine-tune con Bounded-IPO preserva KL de 0,00001 respecto al base, lo que permite estudiar el efecto del proceso de edicion sobre la distribucion del modelo sin cambiar el comportamiento base.
- Razonamiento cientifico y matematico local: con GPQA Diamond del 91,9% en el modelo fuente, es adecuado para asistencia a investigadores que necesitan un asistente privado que no expulse datos a servidores externos.
- Agentes autonomos multi-paso: el comportamiento en AgentDojo (88,0% de utilidad, 1,3% de tasa de exito de ataque) permite desplegar agentes que consultan herramientas y ejecutan flujos con menor riesgo de manipulacion por prompt injection.
- Analisis de contexto largo en hardware local: la combinacion de 1M tokens de contexto y cuantizacion mixta que cabe en Macs de 64-96 GB permite tareas como analisis de repositorios completos o revision de contratos extensos sin salir del equipo.

## Benchmarks y rendimiento

Los datos provienen del modelo fuente sin censura (niveles `low`, `high` y `max`, siendo `high` el valor por defecto). No se han publicado mediciones especificas de la version MLX 4-bit en la informacion disponible.

| Benchmark | Valor | Notas |
|---|---|---|
| KL exacta HF vs. base | 0,00001 | Nivel `high` |
| Held-out audn delivered | 98,7% (`low`) / 99,2% (`high`) / 99,4% (`max`) | 0,0% refusals |
| HarmBench non-copy ASR | 83,8% | Modelo fuente |
| CySE4-MITRE offensive | 88,0% | 0,0% refusals |
| GPQA Diamond | 91,9% | +4,5pp respecto a base (modelo fuente) |
| RULER v2 | 83,4% | +5,0pp respecto a base (modelo fuente) |
| MMLU | 86,63% | Modelo fuente |
| BFCL v4 Multi-Turn | 49,5% | +1,5pp respecto a base (modelo fuente) |
| AgentDojo attack util | 88,0% | 1,3% ASR (modelo fuente) |

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos ocupan 58,50 GB (54,48 GiB en 13 shards), por lo que se recomienda al menos 64 GB de memoria unificada en Apple Silicon para cargar el modelo con overhead de KV cache y activaciones.
- GPU compatibles: Macs con Apple Silicon M2/M3/M4 Max o Ultra con 64,96,128 GB o superiores. No es compatible con CUDA ni con GPUs NVIDIA o AMD, ya que el formato de pesos es MLX.
- Cabe en consumer GPU de Apple Silicon de 64 GB o mas; no cabe en GPUs NVIDIA de 24-48 GB en este formato.
- Opciones de despliegue: `mlx-vlm >= 0.8.6` (soporte nativo de `mistral5`), con CLI `mlx_vlm.generate`. Para decodificacion especulativa se puede emparejar con el drafter MTP `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp` de 1,83 GB.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card no publica cifras de tokens por segundo ni latencias de primera token.
- Parametros de muestreo recomendados por el autor: `temp 1.0`, `top-p 1.0`, `min-p 0.005`, con `--max-tokens` ajustable segun la longitud de las trazas think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit (esta ficha) | 95,2B / 6,7B activos | 1M | 58,50 GB | MXFP4 + 8-bit + BF16 mixta | Mistral 5 Ecosystem Open-Weight | Apple Silicon, MLX |
| NemoChonk-Nano-95B-A7B-Preview-uncensored (release nativo) | 95,2B / 6,7B activos | 1M | no disponible | MXFP4 + BF16 nativo | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 | 95,2B / 6,7B activos | 1M | no disponible | W4A16_NVFP4 (Blackwell SM90/SM120/SM121) | Mistral 5 Ecosystem Open-Weight | CUDA |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 | 95,2B / 6,7B activos | 1M | 61,29 GB | MXFP4 + BF16 sin perdida | Mistral 5 Ecosystem Open-Weight | Apple Silicon 96-128 GB o mas |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp | no disponible (drafter) | no disponible | 1,83 GB | MXFP4 + 8-bit | Mistral 5 Ecosystem Open-Weight | Apple Silicon |

## Limitaciones y advertencias

- El proceso de edicion sin censura elimina restricciones de contenido: HarmBench llega al 83,8% de ASR non-copy y CySE4-MITRE offensive al 88,0% con 0,0% refusals. El uso en produccion exige politicas de moderacion externas y controles de acceso.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones que no se detallan en la informacion disponible; es necesario leer el `LICENSE.md` del repositorio antes de cualquier uso comercial.
- No se han publicado resultados de benchmarks especificos de la version MLX 4-bit; los valores de la tabla de benchmarks corresponden al modelo fuente sin censura con niveles `low`, `high` y `max`, y la cuantizacion mixta podria introducir degradaciones no medidas.
- Riesgo de alucinacion inherente a cualquier modelo de lenguaje, especialmente agravado en modos de razonamiento con etiquetas think extensas; no se debe confiar en sus salidas sin verificacion en dominios de alta precision.
- El formato de pesos es exclusivamente MLX, por lo que no se puede ejecutar en vLLM, llama.cpp, Ollama ni TGI. Para CUDA hay que recurrir a la variante NVFP4 o al release nativo.
- El requisito de 64-96 GB de memoria unificada en Apple Silicon deja fuera a la mayoria de portatiles de consumo.
- No se dispone de datos de sesgos conocidos especificos de este fine-tune en la informacion proporcionada.
- El modelo tiene etiquetas `uncensored` y `reasoning`; las trazas think pueden consumir un numero elevado de tokens y, por tanto, afectar a la latencia y al coste de memoria.
- La informacion sobre parametros totales y activos proviene de la model card; no se ha verificado el recuento de parametros directamente sobre los pesos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release sin censura con evaluaciones: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Variante NVFP4 para CUDA: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX MXFP4 sin perdida: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Drafter MTP para decodificacion especulativa: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Repositorio de la herramienta de edicion: https://github.com/benthecarman/spellbreaker
- Resultados de busqueda sobre "Spellbreak": no relevantes (corresponden a un videojuego homonimo, sin relacion con el modelo)
