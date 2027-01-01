# Xylolabs/Ling-3.3-flash-MLX-4bit

## Resumen
Ling-3.3-flash-MLX-4bit es una cuantizacion en 4 bits para Apple MLX de Ling-3.3-flash, un modelo mixto de expertos (MoE) multimodal nativo desarrollado por inclusionAI (Alibaba). La version original tiene 560 000 millones de parametros totales con 25 000 millones activos por token y una ventana de contexto de 1 millon de tokens; esta variante la empaqueta en safetensors para ejecutarse en ml-explore/mlx-lm.

La version cuantizada, publicada por Xylolabs el 26 de diciembre de 2026, ocupa 325,7 GB frente a los 566,7 GB de los pesos FP8 originales y mantiene una divergencia KL de 0,0568 en chat respecto a FP8, con un acierto top-1 del 93,0 %. Es relevante porque permite ejecutar un MoE de escala frontera en Apple Silicon con mlx-lm sin necesidad de GPUs NVIDIA.

El empaquetado esta pensado solo para texto: aunque el modelo base acepta entradas de texto, imagen y video, la cuantizacion MLX de Xylolabs no incluye las capacidades de vision. La licencia MIT de los pesos y el soporte de etiquetas think para razonamiento la hacen util en investigacion y desarrollo local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal nativa (tipo `bailing_moe_v3_vl` segun el repositorio); esta variante solo ejecuta texto |
| Parametros totales | 560 000 millones (modelo base) |
| Parametros activos | 25 000 millones por token |
| Longitud de contexto | 1 000 000 de tokens en el base; la guia de ejecucion en MLX estima un contexto de 32K con 512 GB de RAM |
| Tipos de cuantizacion | 4-bit (MLX); existe tambien una version 3-bit de Xylolabs |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX, cuantizacion 4-bit) |

## Arquitectura y entrenamiento
El modelo base es un transformer mixto de expertos multimodal nativo con 560 000 millones de parametros totales y 25 000 millones activos por token, disenado para procesar texto, imagen y video con una ventana de 1 millon de tokens. El identificador de arquitectura en el repositorio es `bailing_moe_v3_vl`, lo que confirma la variante afinada de MoE de la familia Ling. La cuantizacion MLX 4-bit que nos ocupa conserva las capas de atencion lineal (linear attention) del base, segun se desprende del aviso del autor sobre el drafter DSpark, que no se incluye porque mlx-lm no puede deshacer tokens rechazados en capas de atencion lineal.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Respecto a la cuantizacion, Xylolabs reporta la divergencia KL frente a los pesos FP8 originales (no hay publicacion en BF16): 0,0568 en chat, 0,0321 en WikiText-2, 0,0261 en held-out y 0,0282 en un texto de 32K, con una coincidencia top-1 del 93,0 % en el conjunto de chat frente al 90,1 % de la version 3-bit. Los pesos originales en FP8 ocupan 566,7 GB y la cuantizacion pasa a 325,7 GB (42 % de reduccion de la KL de chat respecto al 3-bit).

## Capacidades
- Generacion de texto conversacional y razonamiento, con soporte de modo de pensamiento mediante etiquetas think (desactivable en el servidor con `enable_thinking: false`).
- Razonamiento cientifico y resolucion compleja de problemas (Terminal-Bench-Science, HLE Diamond), segun las metricas descritas en el card del modelo base.
- Automatizacion de flujos de trabajo multietapa (AutomationBench-AA), con mejoras reportadas de 64,4 a 78,7 puntos frente a Ling-3.2-flash.
- Comprension de documentos profesionales y factualidad (GDP.pdf, AA-Omniscience, con la tasa de alucinacion reducida del 34,7 % al 20,8 %).
- Capacidades de agentes y programacion segun el modelo base (SWE-Marathon, FrontierSWE, SkillsBench, Toolathlon, BrowseComp aparecen referenciados en los benchmarks del base).
- Multilingue en ingles y chino.
- En esta cuantizacion MLX no hay soporte de vision, imagen ni video: solo texto.

## Casos de uso
- Asistente de razonamiento tecnico en local para investigadores que quieren probar un MoE de escala frontera en Apple Silicon sin depender de GPU NVIDIA; la ventana de 32K en MLX es suficiente para analisis de documentos largos e iteracion conversacional.
- Automatizacion de flujos de trabajo en un entorno agente: el modelo base puntua 78,7 en AutomationBench-AA, por lo que encaja en pipelines de tareas multietapa con razonamiento explicito activado y desactivable en caliente.
- Generacion asistida de codigo y depuracion: los pesos provienen de un base evaluado en SWE-Marathon y FrontierSWE, y via mlx-lm.server se expone un endpoint compatible OpenAI para integrarlo en IDE y scripts.
- Evaluacion de modelos en investigacion sobre cuantizacion: al existir las variantes FP8, MLX 3-bit y MLX 4-bit con KL medida, es util para comparar perdida de fidelidad frente a FP8 bajo un mismo prompt set.
- Procesamiento de documentacion tecnica en ingles y chino, con la cautela de que las metricas de comprension documental del base incluyen modalidad visual no disponible aqui; para texto puro la fiabilidad declarada en AA-Omniscience (34,0 % de acierto y 20,8 % de alucinacion) sugiere usar verificacion adicional.
- Experimentos de contexto largo en Mac Studio M3 Ultra de 512 GB, donde la guia del autor estima encajar un contexto de 32K; util para prototipado de pipelines con muchos turnos y contexto sostenido.
- Servidor HTTP local para equipos pequenos de desarrollo que quieran un endpoint de chat con razonamiento activado/desactivado por peticion, sin coste de API y sin salida de datos.

## Benchmarks y rendimiento

Metricas de la cuantizacion MLX (divergencia KL frente a FP8 original, menor es mejor):

| Version | Tamano | KL chat | KL WikiText-2 | KL held-out | KL un texto 32K | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0613 | 0,0837 | 90,1 % |
| Xylolabs MLX 4-bit | 325,7 GB | 0,0568 | 0,0321 | 0,0261 | 0,0282 | 93,0 % |

Benchmarks reportados por inclusionAI para Ling-3.3-flash (base, no la cuantizacion):

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1 % | 39,0 % |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (cumplimiento de todos los requisitos) | 24,8 % | 38,0 % |
| AA-Omniscience (alucinacion) | 34,7 % | 20,8 % |
| AA-Omniscience (precision) | 31,8 % | 34,0 % |

## Requisitos de hardware
- Esta cuantizacion MLX esta disenada para Apple Silicon: el fichero pesa 325,7 GB y la guia del autor estima un Mac de 512 GB de RAM para un contexto de 32K con el limite de memoria cableada por defecto.
- No cabe en ninguna GPU de consumo (RTX 4090, 5090) ni en A100 80 GB o H100 80 GB individual: 325,7 GB en 4 bits excede la VRAM de cualquier acelerador individual convencional. Para 1 GPU, el autor remite a su variante Strata.
- No hay datos de latencia ni throughput publicados para esta cuantizacion.
- Despliegue previsto: mlx-lm >= 0.32.2 con `mlx_lm.server --model ... --trust-remote-code`, que carga el archivo `ling33_mlx.py` del repositorio. Tambien se puede consumir desde Python con la libreria mlx-lm.
- El drafter especulativo DSpark de inclusionAI no esta incluido, porque mlx-lm no puede deshacer tokens rechazados en las capas de atencion lineal.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ling-3.3-flash-MLX-4bit | 560B / 25B | 1M en base; ~32K en la guia MLX | KL 0,0568 vs FP8, top-1 93,0 % | MIT | Hugging Face, 403 descargas, 1 like |
| Xylolabs Ling-3.3-flash-MLX-3bit | 560B / 25B | Igual que la anterior | KL 0,0974 vs FP8, top-1 90,1 % | MIT | Hugging Face |
| inclusionAI Ling-3.3-flash (FP8 original) | 560B / 25B | 1M | Referencia (y multimodal texto/imagen/video) | Configuracion del autor (no consta en la informacion) | Hugging Face y ModelScope |
| inclusionAI Ling-3.2-flash | ~560B / 25B | No disponible | Indice AA 30 vs 41; resto de mejoras en tablas anteriores | No disponible | Hugging Face |

## Limitaciones y advertencias
- Solo texto: los pesos MLX no incluyen las capacidades multimodales (imagen y video) del modelo base.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta medido en la informacion disponible.
- Los benchmarks de calidad (Intelligence Index, AutomationBench, GDP.pdf, etc.) pertenecen al modelo base de inclusionAI, no a esta cuantizacion; la utilidad practica debe valorarse a traves de la KL reportada.
- La tasa de alucinacion del base en AA-Omniscience es del 20,8 %, por lo que en produccion conviene verificacion documental externa.
- La divergencia KL se mide frente a FP8 y no frente a BF16, porque no existe publicacion en BF16; los numeros no son directamente comparables con cuantizaciones de terceros.
- Requiere Apple Silicon con al menos 512 GB de RAM para un contexto de 32K; no es desplegable en GPUs estandar de datacenter.
- Requiere `--trust-remote-code` por la inclusion de `ling33_mlx.py` en el repositorio.
- No se proporciona drafter especulativo (DSpark) para esta cuantizacion, lo que implica mayor latencia que el pipeline completo de inclusionAI.
- Licencia MIT en los pesos, con un archivo NOTICE a consultar por condiciones adicionales de atribucion.

## Enlaces
- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.3-flash-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit
- Variante Strata (1 GPU): https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Ling-3.2-flash: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Organizacion inclusionAI: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
