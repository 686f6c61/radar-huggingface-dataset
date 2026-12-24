# Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit

## Resumen

MiniCPM5-15B-A2.5B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo openbmb/MiniCPM5-15B-A2.5B, un LLM disperso de mezcla de expertos (MoE) de la serie MiniCPM5 desarrollado por OpenBMB y distribuido en este repositorio por Xylolabs. El objetivo es ofrecer un modelo de agentes ejecutable en local, con un total de 15.000 millones de parametros y aproximadamente 2.500 millones activos por token, lo que reduce el coste computacional por paso de decodificacion.

La cuantizacion pesa 15,480 GB y esta pensada para ejecucion en Apple Silicon mediante MLX-VLM, con una longitud de contexto documentada de 32K. El repositorio declara una divergencia KL de 0,007730 y un 95,882% de coincidencia top-1 con los pesos BF16 nativos en WikiText-2, y un "answer check" de 6/6, lo que indica una degradacion muy contenida frente al modelo original.

Es relevante ahora porque la ficha del modelo base reclama el primer puesto entre modelos de menos de 20B en el indice AA-Index (puntuacion 11) y un nivel de resolucion de problemas matematicos de medalla de oro en IMO/CMO, con velocidades declaradas de hasta 52 tokens/s en un iPhone 18 Pro Max. Esta variante MLX traslada esas capacidades a Mac con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (tipo `minicpm5_moe`, segun los tags del repositorio) |
| Parametros totales | 15B (segun la nomenclatura `MiniCPM5-15B-A2.5B`; el recuento del repositorio no esta verificado) |
| Parametros activos | Aproximadamente 2,5B (segun la nomenclatura `A2.5B`) |
| Longitud de contexto | 32K (documentada en la tabla de memoria del autor) |
| Tipos de cuantizacion | MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, `safetensors`), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso: de los 15B de parametros totales solo se activan aproximadamente 2,5B por token, lo que permite velocidad de decodificacion alta con un coste de memoria comparativamente reducido. Segun la model card original, el modelo hereda la linea de trabajo LES 1.0 y anade entrenamiento nativo de prefetch-routing, que mejora la precision de prediccion de expertos en aproximadamente un 11% de media. Esa tecnica es de especial interes en ejecucion local, donde el cuello de botella es el ancho de banda de memoria.

La model card del autor enlaza dos referencias arXiv: 2506.07900 (MiniCPM Tech Report) y 2602.09003. No hay informacion disponible en los datos proporcionados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Vienen del repositorio upstream son los SLM y los modelos base indicados arriba. La cuantizacion de Xylolabs es una conversion a 8 bits para MLX con evaluacion de KL y top-1 frente a BF16 nativo en tres textos (WikiText-2, chat y held-out).

## Capacidades

- Generacion de texto instruccional y conversacional (`text-generation`, `conversational`).
- Razonamiento matemático de alta exigencia segun la model card: certificacion oficial de medalla de oro en CMO 2026 con 123/126 y 32 puntos en autoevaluacion de IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente general y de codigo: la model card afirma compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Inferencia en local con datos privados que no salen del dispositivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card solo indica que existe version en ingles y version en chino de la documentacion, lo que no confirma el soporte de idiomas del modelo).
- Capacidad de vision: no disponible para esta variante; la model card menciona MLX-VLM como requisito de ejecucion, pero no se documentan capacidades multimodales.
- Soporte de tool calling y de razonamiento multi-paso: no documentado explicitamente en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local: integrar el modelo en un arnes tipo Codex o Claude Code sobre un Mac con 32-64 GB de memoria unificada, aprovechando el formato MLX y la ventana de 32K para mantener el historial de edicion de ficheros y herramientas dentro del contexto.
- Asistencia a la programacion con datos privados: el modelo no requiere enviar codigo propietario a un servicio externo; la ejecucion via `mlx_vlm.generate` mantiene todo el flujo en el equipo.
- Resolucion de problemas matemáticos y razonamiento formal: el rendimiento declarado en CMO/IMO lo hace adecuado para pruebas de competicion, generacion de demostraciones y validacion de soluciones paso a paso.
- Atención al cliente y chat multi-turno en escritorio: con 32K de contexto, se puede mantener una conversacion larga con recuperacion de documentos locales sin salir de la maquina.
- Procesamiento documental y resumen en local: una ventana de 32K permite resumir informes largos y extraer datos estructurados en Mac Studio con 36 GB o mas.
- Prototipado y desarrollo de arneses de agentes: al ser una cuantizacion ligera de un MoE de 15B, serve para iterar sobre prompts, herramientas y bucles de planificacion a bajo coste en hardware consumer Apple Silicon.
- Evaluacion de cuantizaciones: el repositorio publica KL, top-1 y answer check frente a BF16, por lo que sirve como referencia reproducible para comparar otras cuantizaciones del mismo modelo.
- Laboratorios educativos y de investigacion: util para experimentos de eficiencia de MoE, routing de expertos y decodificacion en Apple Silicon sin depender de GPUs de datacenter.

## Benchmarks y rendimiento

Resultados de cuantizacion publicados por el autor (referencia: pesos MLX BF16 nativos):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 8-bit | 15,480 GB | 0,007730 | 95,882% | 0,005690 | 96,679% | 0,008377 | 95,196% | 6/6 |

Datos del modelo base citados en la model card (no verificados en esta ficha): AA-Index 11, primera posicion entre modelos de menos de 20B; 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con aproximadamente 3 GB de memoria; 123/126 en CMO 2026 (medalla de oro oficial); 32 en IMO 2026 (corte de oro: 29). No hay comparativa numerica publicada en esta ficha con MMLU, HumanEval, GSM8K u otros conjuntos estándar.

## Requisitos de hardware

- Plataforma: Apple Silicon con MLX. La model card exige un build especifico de MLX-VLM con soporte para MiniCPM5 MoE (`github.com/Neywa-Labs/mlx-vlm`, commit `7150870c0ebfd8e3b07f8bb41d0c7f939998b4f6`).
- Memoria unificada recomendada por el autor, con el peso de 15,48 GB en 8 bits: 36 GB (Mac Studio M5 Max, 32-core GPU), 48 GB y 64 GB (M5 Max, 40-core GPU), 96 GB (M5 Ultra), 128 GB (M5 Max 40-core), 256 GB (M5 Ultra) y 512 GB (M5 Ultra 80-core). La ventana indicada en todos los casos es de 32K.
- GPU CUDA: no disponible, porque el formato MLX no es directamente ejecutable en CUDA ni en llama.cpp; habría que usar el modelo base en safetensors/GGUF con otro runtime.
- Opciones de despliegue: `mlx_vlm.generate` (comando de ejemplo en la model card). vLLM, llama.cpp, Ollama y TGI no estan documentados para esta variante.
- Latencia y throughput: solo se declaran velocidades del modelo base en iPhone 18 Pro Max (52 tokens/s sin restriccion y 30 tokens/s con ~3 GB); no hay cifras publicadas para Mac Studio en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-MLX-8bit (esta ficha) | 15B / ~2,5B | 32K | KL 0,0077 y 95,9% top-1 frente a BF16 en WikiText-2 (cuantizacion) | Apache 2.0 | HF, formato MLX |
| openbmb/MiniCPM5-15B-A2.5B | 15B / ~2,5B | 32K (segun la tabla del autor) | Referencia BF16 del modelo base | Apache 2.0 | HF, safetensors |
| Qwen3.6-35B-A3B | 35B / ~3B | no disponible | La model card del base afirma que MiniCPM5 lo supera en capacidad global con menos de la mitad de parametros; no hay cifras detalladas en esta ficha | no disponible en la informacion proporcionada | HF |

No hay en la informacion proporcionada otros modelos comparables con datos numericos verificables; las comparativas con Qwen provienen de la propia model card del upstream y no se han comprobado de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha publicado informacion sobre sesgos en los datos proporcionados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el "answer check" 6/6 mide fidelidad de la cuantizacion, no la veracidad del modelo.
- Limitaciones de contexto e idioma: la ventana documentada es de 32K; no se especifican los idiomas soportados. La documentacion del modelo base está en ingles y chino, lo que no garantiza el comportamiento en castellano.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso; conviene revisar `LICENSE` y `NOTICE`.
- Dependencia de un build no oficial: la model card exige un fork concreto de MLX-VLM, lo que supone un riesgo de mantenimiento y de reproducibilidad en produccion.
- Recuento de parametros sin verificar: el repositorio advierte que el alcance del recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de ese dato.
- Este repositorio es una cuantizacion de terceros (Xylolabs) del modelo de OpenBMB; la responsabilidad del comportamiento del modelo en produccion recae en quien lo despliega, que deberia validar la cuantizacion con sus propias evaluaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card del base en un commit concreto: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6/README.md
- Demo del base: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper adicional citado en los tags: arxiv:2602.09003
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Build de MLX-VLM requerido: https://github.com/Neywa-Labs/mlx-vlm (commit `7150870c0ebfd8e3b07f8bb41d0c7f939998b4f6`)
- Repositorio de Xylolabs referenciado en los assets: https://github.com/XylolabsInc/tensix-bfp-gptq
