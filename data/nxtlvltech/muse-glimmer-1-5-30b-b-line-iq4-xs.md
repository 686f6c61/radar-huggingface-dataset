# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS

## Resumen

Muse-Glimmer-1.5-30B-B-Line-IQ4-XS es una cuantizacion de 4 bits en formato `IQ4-XS` del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `nxtlvltech`. El pack ocupa 14,83 GB en el repositorio, lo que supone aproximadamente 1 GB menos que un INT4 estandar y deja margen para la cache KV en tarjetas de 24 GB como la Intel Arc Pro B60. La cuantizacion esta pensada para ejecutarse con el runtime B-Line (un fork modificado de Xenithium de Niluthon) sobre GPUs Intel Arc Pro B60 y B70.

El modelo base pertenece a Meta Superintelligence Labs y se distribuye bajo licencia Apache-2.0. La model card del pack documenta que el modelo cuenta con una torre de vision ViT-G/14 de 50 capas (empaquetada aparte) y con un drafter especulativo denominado Muse DBlaze. El pack IQ4-XS es el de menor huella de la coleccion B-Line para este modelo, orientado a despliegues con VRAM ajustada.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion especializada para hardware Intel Arc, con metricas de rendimiento medidas sobre configuraciones de 1, 2 y 4 tarjetas B70, asi como detalles sobre el camino de ejecucion INT8xINT4 con XMX y oneDNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K por usuario documentado en la cache KV; contexto de 1M mencionado en pruebas multi-usuario |
| Tipos de cuantizacion | IQ4-XS (4 bits), con cache KV en int8 o int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pack de 14,83 GB para runtime B-Line) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B mas alla de que es un transformer de 30B parametros con una torre de vision ViT-G/14 de 50 capas. La model card del pack menciona una estructura de 52 capas en la cache KV (39 capas sliding y 13 capas globales), lo que indica un patron de atencion hibrido con ventanas deslizantes y atencion global.

El pack IQ4-XS es una cuantizacion de 4 bits del modelo base. La model card menciona que existe una variante QAT oficial de Meta (`Muse-Glimmer-1.5-30B-INT4`) que se repackea para el camino INT8xINT4 de Intel XMX con oneDNN. Tambien se menciona un drafter especulativo Muse DBlaze entrenado con politica on-policy a temperatura 1.0. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de decodificacion especulativa mediante el drafter Muse DBlaze.
- Capacidades de vision a traves de la torre ViT-G/14 (empaquetada en el repo Vision-Q8, 2,05 GB), con 22/22 aciertos en preguntas visuales segun la model card.
- Soporte de contexto largo: 128K tokens por usuario con cache KV cuantizada, y hasta 1M en configuraciones multi-usuario.
- Servidor HTTP compatible con streaming SSE de OpenAI.
- Soporte multi-usuario con `--slots 8`.
- Lookup de copia sin perdidas (`--copy-lookup 1`) para edicion de codigo.
- No se menciona soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 128K tokens por usuario, con una cache KV de aproximadamente 965 MB en int8 o 526 MB en int4, lo que permite mantener muchas sesiones simultaneas en una sola tarjeta B60 de 24 GB.
- Generacion y edicion de codigo en produccion: el modo `--copy-lookup 1` alcanza 1.165 tok/s a temperatura 1.0 y 1.781 tok/s a temperatura 0.0 con 33,2 tok/step, adecuado para tareas de edicion de codigo donde se copian fragmentos existentes.
- Analisis de documentos con vision: la torre ViT-G/14 procesa imagenes en 64 ms en GPU o en CPU sin consumo de VRAM, con 0,0% de caida en la decodificacion de texto, util para extraccion de informacion de capturas o documentos escaneados.
- Servidor de inferencia multi-usuario: con `--slots 8` el modelo alcanza 507,8 tok/s con contexto de 8K y 323,1 tok/s con 128K en 2 tarjetas B70, y mantiene 8 sesiones de 1M tokens en 48,4 GiB en 2 tarjetas o 20,4 GiB por tarjeta en 4 tarjetas.
- Despliegue en estaciones de trabajo con Intel Arc Pro B60 de 24 GB: el pack IQ4-XS de 14,83 GB deja aproximadamente 9 GB libres para cache KV y overhead, permitiendo contexto largo en una sola tarjeta consumer de gama profesional.
- Prototipado de agentes con razonamiento multi-paso: la decodificacion especulativa con Muse DBlaze alcanza 164,7 tok/s en 1 B70 y 317,9 tok/s en 4 B70 con sampling a temperatura 1.0, lo que reduce la latencia en bucles de razonamiento iterativo.
- Evaluacion de modelos en entornos de investigacion: la licencia Apache-2.0 permite uso comercial y modificacion sin restricciones de atribucion mas alla de la licencia.

## Benchmarks y rendimiento

La model card proporciona metricas de throughput del runtime B-Line sobre Intel Arc Pro B70 con 20 prompts de GSM8K held-out, pero no proporciona resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K accuracy) del modelo base.

| Configuracion (20 prompts GSM8K held-out) | Sampling | 1x B70 Med | 2x B70 Med | 4x B70 Med |
|---|---|---|---|---|
| B-Line + Muse DBlaze (tw15, K=15) | temp=1.0, p=0.95, k=64 | 164,7 tok/s | 243,6 tok/s | 317,9 tok/s |
| B-Line + Muse DBlaze (tw23, arbol de 24 filas) | temp=1.0, p=0.95, k=64 | 170,3 tok/s | 249,1 tok/s | 302,4 tok/s |
| B-Line + Muse DBlaze (servidor HTTP) | temp=0.0 (greedy) | 193,9-200,2 tok/s | 294,8-298,9 tok/s | 399,4 tok/s |
| B-Line + Muse DBlaze (CLI directo, 256 tok) | temp=0.0 (greedy) | no disponible | 385,3 tok/s (pico 524) | 471,9 tok/s (pico 683) |
| Multi-usuario (`--slots 8`) | temp=1.0 | no disponible | 507,8 tok/s (8K) / 323,1 tok/s (128K) | 277,4 tok/s agregado |
| Lookup de copia (`--copy-lookup 1`) | temp=1.0 / 0.0 | no disponible | 1.165 / 1.781 tok/s | 33,2 tok/step |
| Vision (`--vision 1` / `--vision-cpu 1`) | GPU / CPU | 64 ms / 0 GB | 64 ms / 0 GB | 64 ms / 0 GB |

La model card indica que la variante de maxima velocidad usa los pesos QAT INT4 oficiales de Meta repackeados para el camino INT8xINT4 de Intel XMX con oneDNN, junto con embeddings y normas de W4-g32, KV rotada de 4 bits y el drafter Muse DBlaze. Los resultados de calidad reportados son 4/4 en needle de contexto largo y 20/20 en paridad GSM8K con KV int4, y 22/22 (100%) en preguntas visuales.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack IQ4-XS ocupa 14,83 GB, mas la cache KV. Para 128K tokens por usuario, la cache KV requiere aproximadamente 965 MB en int8 o 526 MB en int4 (reduccion del 45,5%). Para 1M de contexto, 3,69 GiB por usuario.
- GPU recomendadas: Intel Arc Pro B60 (24 GB) y B70 (32 GB) segun la model card. No se documenta soporte para GPUs NVIDIA en la informacion disponible.
- Cabe en GPU consumer: si, en Intel Arc Pro B60 de 24 GB con margen de aproximadamente 9 GB para cache KV y overhead.
- Opciones de despliegue: runtime B-Line v1.4.0-rc1 (fork modificado de Xenithium de Niluthon), con servidor HTTP compatible con streaming SSE de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 164,7 a 200,2 tok/s en 1 B70, 243,6 a 298,9 tok/s en 2 B70 y 302,4 a 399,4 tok/s en 4 B70 con decodificacion especulativa; 64 ms por imagen en vision.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card unicamente compara variantes del mismo pack dentro de la coleccion B-Line:

| Repo | Tamano | Rol |
|---|---|---|
| Mix-B22 | 21,85 GB | Mayor precision mixed-bit (Q8_0/Q5_K, KL 0,00189 vs BF16) |
| Mix-A18 | 18,19 GB | Equilibrio calidad/tamano (Q8_0/Q6_K/Q4_K, KL 0,00823 vs BF16) |
| W4-g32 | 16,13 GB | 4-bit con grupos de 32 (base para overlay XMX QAT) |
| IQ4-XS | 14,83 GB | Menor huella 4-bit, ideal para B60 de 24 GB |
| Vision-Q8 | 2,05 GB | Torre ViT-G/14 de 50 capas |
| DBlaze-P7 | 5,20 GB | Drafter DFlash-2 on-policy a temp=1.0 |

## Limitaciones y advertencias

- La cuantizacion IQ4-XS es la de menor precision de la coleccion, pensada para maximizar el margen de VRAM en tarjetas de 24 GB; puede implicar perdida de calidad frente a Mix-B22 o Mix-A18, aunque la model card no reporta metricas de calidad especificas para IQ4-XS.
- El runtime B-Line es un fork modificado de Xenithium y se encuentra en estado release candidate (v1.4.0-rc1), por lo que puede presentar inestabilidad en produccion.
- La informacion disponible esta orientada exclusivamente a GPUs Intel Arc Pro B60 y B70; no se documenta compatibilidad con GPUs NVIDIA, AMD ni con runtimes estandar como llama.cpp o vLLM.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados del modelo base.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base pertenece a Meta Superintelligence Labs y el runtime a Niluthon; conviene revisar las condiciones de ambos componentes.
- El pack requiere componentes adicionales (Vision-Q8 y DBlaze-P7) para aprovechar vision y decodificacion especulativa, que se descargan por separado.
- No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K accuracy) del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pack Mix-B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Pack Mix-A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Pack W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Pack Vision-Q8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8
- Pack DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Runtime B-Line v1.4.0-rc1: https://github.com/nxtlvllyt/b-line/releases/tag/v1.4.0-rc1
