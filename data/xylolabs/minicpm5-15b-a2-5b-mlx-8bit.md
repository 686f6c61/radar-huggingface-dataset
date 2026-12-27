# Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit

## Resumen

MiniCPM5-15B-A2.5B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por Xylolabs para su uso con la libreria MLX de Apple y, segun la model card, con MLX-VLM. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) disperso con 15.000 millones de parametros totales y 2.500 millones activos, disenado explicitamente para agentes que se ejecutan en dispositivo (telefonos y ordenadores personales).

La relevancia de esta publicacion radica en que ofrece una version de 15,5 GB de pesos que puede ejecutarse en hardware Apple Silicon sin salir del ecosistema MLX, manteniendo una fidelidad alta frente al modelo BF16 nativo: la propia model card reporta una divergencia KL de 0,0077 en WikiText-2 y un 95,9 % de coincidencia top-1, con cifras similares en datos de chat y texto reservado. El modelo base destaca por su densidad de capacidad: OpenBMB lo situa como el mejor modelo por debajo de 20B en el indice AA y le atribuye resultados de nivel medalla de oro en competiciones de matematicas (CMO 2026 e IMO 2026).

La licencia Apache 2.0 y la disponibilidad de pesos cuantizados en un formato pensado para inferencia local lo convierten en una opcion practica para desarrolladores que quieran desplegar agentes de codigo o asistentes generales en portatiles y equipos de sobremesa con chip de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, tipo minicpm5_moe |
| Parametros totales | 15B (15.000 millones) |
| Parametros activos | 2,5B (2.500 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (formato MLX); el repo contiene unicamente la variante 8-bit |
| Idiomas soportados | no disponible en la informacion proporcionada (la model card enlaza documentacion en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, cuantizacion 8-bit (tamano del repo: 15,5 GB) |
| Libreria | mlx |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B (revision 7fb38b9e63b5) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts dispersa de la familia MiniCPM5: 15.000 millones de parametros totales con solo 2.500 millones activos por token, lo que reduce el coste computacional por paso de decodificacion a costa de mantener una huella de memoria propia de un modelo de 15B. La model card del modelo base menciona que, sobre LES 1.0, MiniCPM5-15B-A2.5B incorpora entrenamiento nativo de prefetch-routing, que mejora la precision de prediccion de expertos en torno a un 11 % de media; este mecanismo esta orientado a la decodificacion en dispositivo, donde la precarga de expertos reduce las esperas de memoria.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card enlaza el informe tecnico de MiniCPM (arXiv:2506.07900) y el conjunto de datos UltraData de OpenBMB como referencias, pero no detalla sus cifras. La cuantizacion a 8 bits de este repositorio es un trabajo posterior de Xylolabs sobre los pesos BF16 oficiales, con evaluacion de fidelidad (KL y top-1) contra la referencia nativa MLX BF16 en WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto conversacional y de proposito general, orientada a tareas de agente.
- Razonamiento matematico de alto nivel: segun la model card del base, certificacion de medalla de oro en la final del CMO 2026 (123 sobre 126) y 32 puntos en autoevaluacion del IMO 2026, por encima del corte de medalla de oro (29).
- Capacidades de agente de codigo, con compatibilidad declarada con Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Inferencia local en dispositivo: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de memoria gracias al prefetch de expertos.
- Capacidad multilingue: no detallada en la informacion disponible; la documentacion oficial del base existe en ingles y chino.
- Soporte de tool calling, modo de razonamiento o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en portatil con Apple Silicon: el modelo puede integrarse en arneses tipo Claude Code o Codex ejecutandose completamente en local via MLX, lo que permite asistencia de programacion sin enviar codigo propietario a servicios externos. Los 15,5 GB de pesos caben en equipos con 24 GB o mas de memoria unificada.
- Asistente personal con privacidad total en movil o tableta: con el esquema de prefetch-routing y unos 3 GB de memoria, el modelo permite conversaciones y tareas de agente en dispositivo, manteniendo los datos del usuario fuera de la nube.
- Resolucion de problemas matematicos: los resultados reportados en CMO 2026 e IMO 2026 lo hacen adecuado para tutoria y verificacion de problemas de competicion, siempre con supervision humana por el riesgo de alucinacion en pasos intermedios.
- Automatizacion de tareas de escritorio: como agente generalista, puede encadenar acciones sobre ficheros y aplicaciones locales en un Mac, aprovechando su condicion de modelo disenado para arneses de agente.
- Prototipado rapido de aplicaciones MLX: el comando de generacion de mlx-vlm permite lanzar el modelo en una linea, lo que facilita validar prompts y flujos antes de invertir en infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16, de modo que sirve como referencia para estudiar el impacto de la cuantizacion 8-bit en modelos MoE pequenos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion. Los unicos datos numericos disponibles son las metricas de fidelidad de la cuantizacion frente a BF16 nativo en MLX, junto con los resultados declarados por OpenBMB para el modelo base en competiciones de matematicas y el indice AA.

| Metrica | Xylolabs MLX 8-bit | Referencia externa (anionex MLX 8-bit) |
|---|---:|---:|
| Tamano (GB) | 15,480 | 15,998 |
| WikiText-2 KL | 0,0077 | 0,0074 |
| WikiText-2 Top-1 | 95,9 % | 96,2 % |
| Chat KL | 0,0057 | 0,0054 |
| Chat Top-1 | 96,7 % | 96,7 % |
| Held-out KL | 0,0084 | 0,0078 |
| Held-out Top-1 | 95,2 % | 95,6 % |

Datos declarados por OpenBMB para el modelo base: indice AA de 11 (primer puesto entre modelos de menos de 20B), 123/126 en la final del CMO 2026 (medalla de oro oficial) y 32 puntos en autoevaluacion del IMO 2026 (corte de oro: 29). No se dispone de resultados desglosados de MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- Memoria para pesos: 15,5 GB segun la propia model card; la cache KV se suma aparte, por lo que el consumo real dependera de la longitud de contexto (no disponible).
- El modelo esta pensado para Apple Silicon mediante MLX; no hay datos de ejecucion en GPU NVIDIA o AMD en la informacion disponible.
- Encaje en hardware de consumo: con 15,5 GB de pesos, es viable en Mac con 24 GB o mas de memoria unificada; la model card cita cifras de 30 tokens/s con unos 3 GB en iPhone 18 Pro Max, lo que sugiere margen en dispositivos con memoria gestionada por el sistema.
- Latencia y throughput declarados por el autor del modelo base: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso.
- Opciones de despliegue: MLX y MLX-VLM (forks indicados en la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no consumen directamente este formato de pesos.
- Se recomienda instalar la version de mlx-vlm fijada en el commit 7150870c0ebf del fork de Neywa-Labs, tal como indica la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este, MLX 8-bit) | 15B | 2,5B | Apache 2.0 | no disponible | Formato MLX, 15,5 GB; primer puesto sub-20B en AA-Index segun OpenBMB |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | OpenBMB afirma que MiniCPM5 supera su capacidad global con menos de la mitad de parametros |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Aparece en el radar comparativo de la model card del base |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Alternativa MoE de Google citada en el radar |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Alternativa MoE de similar numero de parametros activos |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Alternativa MoE de NVIDIA citada en el radar |

Los datos de licencia, contexto y rendimiento de los modelos comparados no se proporcionan en la informacion disponible y deberian consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion pequena pero medible: 95,9 % de coincidencia top-1 en WikiText-2 y 95,2 % en texto reservado, frente al BF16 nativo. Para tareas sensibles a la precision conviene validar el comportamiento.
- No hay informacion sobre sesgos, composicion de datos de entrenamiento ni filtros de seguridad; el riesgo de alucinacion es el habitual en modelos de este tamano y no se ha cuantificado.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar escenarios de contexto largo.
- El idioma soportado no se detalla mas alla de la existencia de documentacion en ingles y chino; el comportamiento en castellano no esta verificado.
- Los pesos estan en formato MLX 8-bit: no son directamente utilizables con vLLM, llama.cpp, Ollama ni TGI, y requieren convertirlos o recurrir al modelo base en safetensors BF16.
- La model card fija una version concreta de mlx-vlm en un fork (Neywa-Labs) con un commit especifico; usar otra version puede provocar incompatibilidades.
- La licencia Apache 2.0 permite uso comercial, pero las cifras de rendimiento declaradas (CMO, IMO, indice AA) provienen del autor del modelo base y no han sido verificadas de forma independiente en la informacion disponible.
- El modelo se presenta como orientado a agentes en dispositivo; en produccion con agentes autonomos se recomienda limitar el alcance de las acciones y anadir supervision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card del base (ingles): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README.md
- Model card del base (chino): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
- Informe tecnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Segunda referencia arXiv: https://arxiv.org/abs/2602.09003
- Repositorio GitHub de OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Fork de mlx-vlm usado en el quickstart: https://github.com/Neywa-Labs/mlx-vlm/tree/7150870c0ebfd8e3b07f8bb41d0c7f939998b4f6
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
