# wolframko/Kordon-Probe-12M-v1.1

## Resumen

Kordon-Probe-12M-v1.1 es un modelo de etiquetado de tokens (token classification) especializado en deteccion de datos personales (PII), secretos y entidades nombradas, desarrollado por Roman Khomutov (wolframko) y Artem Parshin (apararti) en el marco de proyectos de infraestructura de IA en produccion de Winvestor y la Don State Technical University (DSTU). Se presenta como la version endurecida frente a falsos positivos de Kordon-Probe-12M (v1.0), disenada para entornos empresariales con abundante ruido de marcado interno (tickets de Jira, commits de bots, logs de CI).

Tecnicamente es una cabeza ligera de dos capas BiGRU seguida de una capa CRF con etiquetado BIOES de 73 clases, montada sobre el encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b`. El componente entrenable ocupa solo 12,54 MiB (12,52 MiB en el checkpoint PyTorch) y anade aproximadamente 12 MiB de VRAM sobre el encoder, con un rendimiento declarado de 50-70 documentos por segundo.

Su relevancia actual radica en el equilibrio entre coste computacional minimo y reduccion de falsos positivos en corpus empresariales reales: segun la model card, v1.1 reduce la tasa de falsos positivos en documentos Jira/Confluence retenidos de 76,15 % a 16,43 % (calibrado) manteniendo un recall del 90,59 % sobre PII real, y se ha desplegado en produccion sobre 28.909 documentos reales en 9 minutos y 32 segundos con una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b` + cabeza BiGRU de 2 capas (1024 a 384x2) + CRF BIOES de 73 clases |
| Parametros totales | 12,54 MiB de cabeza entrenable (parametros del encoder: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete de produccion `kordon_probe12m_v11.kpb` es un binario empaquetado para el motor CUDA `pplx-embed`; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | PyTorch (`best.pt`, 12,52 MiB) y binario empaquetado (`kordon_probe12m_v11.kpb`, 12,54 MiB) para el kernel CUDA `kernels_kordon.cu` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: representaciones contextuales extraidas por el encoder `perplexity-ai/pplx-embed-v2-late-0.6b` (estrictamente congelado) y una cabeza secuencial BiGRU de dos capas (dimension de entrada 1024, 384 unidades por direccion) que proyecta sobre 73 etiquetas BIOES gestionadas por una capa CRF con sesgo de Viterbi calibrado (`cal_bias = -0.8`, documentado en `viterbi_calibration.json`). El modelo base se mantiene sin ajuste, de modo que la cabeza se entrena de forma independiente.

El entrenamiento se realizo desde cero sobre el corpus `wolframko/Kordon-Corpus-159K`, ampliado con negativos duros extraidos de cargas reales de Jira y Confluence: identificadores de ticket como `PROJ-1012` o `CORE-11203`, mensajes de commit de bots, logs de CI y nombres de bancos de pruebas. Ese reentrenamiento completo evita el olvido catastrofico respecto a v1.0 y es el mecanismo que explica la reduccion de falsos positivos. No se documentan datos sobre numero total de tokens, composicion detallada del dataset ni fases de RLHF o DPO, y no se menciona ninguna innovacion de decodificacion especulativa.

## Capacidades

- Deteccion de PII en texto: nombres, identificadores, datos personales y entidades nombradas mediante etiquetado BIOES con CRF.
- Deteccion de secretos: credenciales y claves, con resultados declarados en el conjunto `eval_egemma_secrets` (F1 estricto 93,07 %, tasa de cero falsos positivos 100 %).
- Filtrado de falsos positivos en dominios tecnicos: identificadores de tickets, mensajes de bot, logs de CI y nombres de entornos de pruebas.
- Soporte bilingue ruso e ingles.
- Uso como salvaguarda (guardrails) y como primera etapa de pipelines de auditoria de privacidad.
- Sin capacidad de generacion de texto: es un modelo de clasificacion de tokens, no un modelo generativo.
- No se documenta soporte de tool calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Auditoria de privacidad en repositorios Jira y Confluence: el modelo actua como etapa 1A de un pipeline en cascada (con un guard LLM y un juez de mayor tamano) para tamizar decenas de miles de documentos a 50-70 docs/s antes de pasar los candidatos a etapas mas costosas. Su baja tasa de falsos positivos sobre marcado empresarial reduce el volumen que llega al LLM juez.
- Prevencion de fugas en logs de CI y commits: al estar entrenado con negativos duros de mensajes de commit y logs, discrimina entre un identificador de ticket benigno y una credencial o dato personal real en esos mismos canales.
- DLP (prevencion de perdida de datos) en pasarelas de correo o chat: la latencia del modelo, con solo ~12 MiB adicionales de VRAM, permite inspeccionar mensajes entrantes y salientes en linea junto a un servidor de embeddings ya desplegado.
- Redaccion de documentos antes de enviarlos a vectores o almacenamiento externo: el etiquetado BIOES con CRF permite localizar exactamente los tramos a enmascarar, no solo detectar que un documento contiene PII.
- Analitica de riesgo y priorizacion de hallazgos: clasificar hallazgos por severidad (en la validacion en produccion se reportan 565 CRITICAL, 918 HIGH y 986 MEDIUM de 2.469 hallazgos reales) para ordenar la revision humana.
- Redaccion de corpus para investigacion o formacion: eliminar datos personales de conjuntos rusos e ingleses antes de su publicacion o uso interno.
- Guardrail en aplicaciones de asistentes de codigo: detectar claves y datos personales en tickets, PRs y descripciones de incidencias generados o procesados por herramientas internas.

## Benchmarks y rendimiento

Resultados publicados en `eval_kordon_v11.json` comparando v1.0 y v1.1 (sesgo de Viterbi calibrado: -0.8; se muestra el valor calibrado / sin calibrar):

| Benchmark | Metrica | Kordon-1.0 (cal / raw) | Kordon-1.1 (cal / raw) | Delta |
|---|---|---:|---:|---:|
| Jira/Confluence empresarial retenido, falsos positivos (998 negativos) | Tasa de FP | 76,15 % / 65,63 % | 16,43 % / 13,63 % | -59,7 p.p. (4,6x menos FP) |
| Jira/Confluence empresarial, PII real (85 positivos) | Recall | 100,0 % / 98,82 % | 90,59 % / 84,71 % | Mantiene recall alto |
| `val_v3_fp_killers` (250 documentos limpios dificiles) | Documentos con 0 FP | 98,40 % / 99,60 % | 99,20 % / 100,0 % | +0,80 / +0,40 p.p. |
| `eval_egemma_secrets` | F1 estricto / 0 FP | 92,45 % / 100,0 % | 93,07 % / 100,0 % | +0,62 p.p. |
| `eval_castel_ru` | F1 estricto / 0 FP | 91,49 % / 80,0 % | 90,47 % / 85,0 % | +5,0 p.p. en 0 FP |
| `eval_redmadrobot` | F1 estricto / 0 FP | 79,70 % / 79,38 % | 79,73 % / 85,41 % | +6,03 p.p. en 0 FP |
| `eval_hivetrace` | F1 estricto / 0 FP | 87,30 % / 95,77 % | 85,41 % / 97,88 % | +2,11 p.p. en 0 FP |

Validacion en produccion sobre 28.909 documentos reales de Jira y Confluence: escaneados en 9 minutos y 32 segundos (~50 docs/s) sobre RTX 3090, con 156 hallazgos de PII o secretos confirmados que un LLM de 35B por si solo no detecto, dentro de un total verificado de 2.469 hallazgos reales. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas, por lo que no son aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: el modelo base `pplx-embed-v2-late-0.6b` (encoder de 0,6B) es el que domina el consumo de memoria, pero la model card no indica cifras exactas de su huella; la cabeza anade ~12 MiB adicionales (11,96 MiB reportados en el binario `kordon_probe12m_v11.kpb`).
- GPU recomendadas: se valida explicitamente en una RTX 3090; por el tamano del encoder (0,6B) es razonable esperar compatibilidad con GPU consumer de 8-12 GB o superiores, aunque la model card no publica requisitos minimos.
- Cabida en GPU consumer: si, con el encoder de 0,6B; no se detalla la VRAM concreta necesaria, por lo que no se afirma un limite minimo.
- Opciones de despliegue: motor CUDA propio (`engine/kernels_kordon.cu`, binario `kordon_probe12m_v11.kpb`, integrado en el servidor `pplx-embed-0.6b`) y checkpoint PyTorch `best.pt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50-70 documentos por segundo en RTX 3090; 28.909 documentos procesados en 9 minutos y 32 segundos.

## Comparativa con modelos similares

No se dispone de comparativas con modelos externos de deteccion de PII o secretos en la informacion proporcionada. La unica comparacion publicada es con su propia version anterior:

| Modelo | Tamano de cabeza | Licencia | F1 estricto en `eval_egemma_secrets` | F1 estricto en `eval_castel_ru` | Tasa de FP en Jira/Confluence |
|---|---|---|---|---|---|
| Kordon-Probe-12M (v1.0) | 12 MiB | Apache-2.0 | 92,45 % | 91,49 % | 76,15 % (cal) |
| Kordon-Probe-12M-v1.1 | 12,54 MiB | Apache-2.0 | 93,07 % | 90,47 % | 16,43 % (cal) |

Modelos comparables de terceros: no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de falsos positivos: aunque v1.1 reduce los FP drásticamente en corpus empresariales, la tasa sigue en el 16,43 % (calibrado) sobre los 998 negativos retenidos de Jira/Confluence.
- Reduccion de recall: el recall sobre PII real cae del 100,0 % al 90,59 % en el conjunto empresarial retenido, es decir, aproximadamente 1 de cada 10 casos reales no se detecta con la configuracion calibrada.
- Idiomas limitados: solo ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- No es un modelo generativo: no puede explicar, resumir ni redactar; solo etiqueta tokens. Para tareas de auditoria completa requiere componerse con etapas posteriores (LLM guard y juez).
- Dependencia de un encoder concreto: al estar congelado sobre `perplexity-ai/pplx-embed-v2-late-0.6b`, el despliegue exige ese encoder y su motor de inferencia; no se documentan alternativas de ejecucion en CPU pese al titulo del articulo tecnico.
- Licencia y atribucion: Apache-2.0 con obligacion de retener `LICENSE` y `NOTICE` (seccion 4(d)) en redistribuciones y derivados, y de citar a Roman Khomutov y Artem Parshin con enlace al repositorio en investigaciones, productos, articulos o videos.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible.
- Longitud de contexto y comportamiento con documentos muy largos: no disponible.
- El repositorio aparece con 0 descargas y 0 likes y un tamano listado de 0,0 GB en los metadatos, lo que puede indicar empaquetado en curso o problemas de subida; conviene verificar los artefactos antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Probe-12M-v1.1
- Version base v1.0: https://huggingface.co/wolframko/Kordon-Probe-12M
- Encoder base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Corpus de entrenamiento: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Coleccion Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Modelos hermanos: https://huggingface.co/wolframko/Kordon-0.6B-Full · https://huggingface.co/wolframko/Kordon-Shared128 · https://huggingface.co/wolframko/Kordon-MoE-GRPO · https://huggingface.co/wolframko/Kordon-Teacher-9B · https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Articulo tecnico (EN, PDF): `paper/kordon_paper.pdf` en el repositorio del modelo
- Articulo tecnico (RU, PDF): `paper/kordon_paper_ru.pdf` en el repositorio del modelo
- Resumen del articulo en HF: `paper/kordon_hf_article.md` en el repositorio del modelo
- Evaluacion completa v1.0 vs v1.1: `eval_kordon_v11.json` en el repositorio del modelo
- Autores: https://huggingface.co/wolframko · https://huggingface.co/apararti · https://winvestor.ru/
