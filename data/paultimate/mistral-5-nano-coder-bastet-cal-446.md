# Paultimate/Mistral-5-Nano-Coder-Bastet-Cal-446

## Resumen

Mistral 5 Nano Coder Bastet Cal-446 es una cuantizacion y poda de expertos de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de Mistral de 95.000 millones de parametros totales con 7.000 millones activos. El autor, Paultimate, ha eliminado parte de los expertos (conserva unos 446 de los 512 por capa principal) y ha re-cuantizado los pesos para que el modelo quepa en una GPU consumer de 12 GB de VRAM junto con 32 GB de RAM del sistema, sin lectura desde SSD.

El pack esta orientado a generacion de codigo y funciona exclusivamente con el motor Bastet, un fork de Basalt. No es un formato GGUF ni safetensors, por lo que no se puede cargar en llama.cpp, vLLM ni Transformers. La relevancia de esta ficha es documentar un caso extremo de despliegue local de un MoE de gran tamano mediante poda selectiva de expertos y cuantizacion mixta MXFP4/Q2, con metricas internas de degradacion de calidad y velocidad medidas sobre una RTX 5070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivado de NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | ~95B (modelo base); pack podado a ~446 expertos de 512 por capa principal |
| Parametros activos | ~7B (A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 62 expertos MXFP4 + 384 expertos Q2 (media por capa); drafter MTP recortado a 256 expertos; `--dense-quant iq4_nl` en inferencia |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (con condiciones extra para MaaS y grandes empresas) |
| Formato de pesos | Propietario `.basalt` + `.prof` (no GGUF, no safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95B de parametros totales y 7B activos, disenado para razonamiento y generacion de codigo. El pack Cal-446 no reentrena el modelo: aplica una seleccion de expertos que reduce la media a unos 446 expertos por capa principal y re-cuantiza los expertos restantes con una mezcla de MXFP4 (62 expertos) y Q2 (384 expertos). El drafter MTP (multi-token prediction) se recorta a 256 expertos. El resultado ocupa 35,69 GiB en disco y cabe en 12 GB de VRAM mas 32 GB de RAM sin acceso a SSD durante la inferencia.

No se han publicado datos sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO en la informacion disponible. La innovacion tecnica principal del pack es la poda de expertos guiada por perfil (`--expert-profile`) combinada con cuantizacion mixta por experto, lo que permite ejecutar un MoE de 95B en hardware consumer. El motor Bastet anade decodificacion especulativa (`--spec 0`, `--suffix-draft 5`) y pooling de workers (`--pool-workers 6`).

## Capacidades

- Generacion de texto orientada a codigo en multiples lenguajes (Python, Godot/GDScript, PowerShell, entre otros segun la suite de calibracion del autor).
- Generacion de texto general y chat casual, aunque con degradacion notable respecto al modelo original.
- Razonamiento matematico en texto (evaluado solo como prediccion de texto de soluciones GSM8K, no como tasa de acierto).
- Edicion de texto y copy-editing (con `--suffix-draft 5` alcanza 119-128 tok/s).
- Decodificacion especulativa mediante drafter MTP recortado.
- Capacidades de vision: no probadas en este pack.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: no disponible en la informacion.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: el pack cabe en una RTX 5070 de 12 GB y 32 GB de RAM, por lo que permite autocompletado y generacion de codigo sin conexion a la nube, con 76 tok/s en carga de codigo.
- Edicion y copy-editing de documentacion tecnica: con `--suffix-draft 5` el motor alcanza 119-128 tok/s, adecuado para reescritura de parrafos y correccion de estilo en local.
- Prototipado de pipelines de codigo en Python y GDScript: la suite de codigo mantiene 96,0% de acuerdo top-1 con el original y un aumento de perplejidad de solo +1,22%, por lo que es viable para generacion de scripts en esos lenguajes.
- Entornos con restricciones de privacidad: al ejecutarse integramente en local (GPU + RAM, 0% lecturas de SSD), es apto para procesar codigo propietario que no puede salir de la organizacion.
- Experimentacion con MoE podados y cuantizacion mixta: util para investigadores que quieran medir el impacto de eliminar expertos y comparar con el pack Cal4Tier-512 de mayor calidad y menor velocidad.
- Evaluacion de motores alternativos: sirve como banco de pruebas para el motor Bastet y su decodificacion especulativa frente a Basalt, midiendo throughput con prompts cortos y largos (un prompt de 20K tokens se lee a ~3.900-4.100 tok/s en `misteral.20`).
- Generacion de codigo en PowerShell: la divergencia KL de 0,024 en PowerShell indica que el pack conserva buena fidelidad en ese lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K como tasa de acierto) en la informacion disponible. El autor proporciona metricas internas comparando el pack con el modelo original MXFP4:

| Test | Cambio de perplejidad | Divergencia KL | Acuerdo top-1 |
|---|---:|---:|---:|
| Texto general | +13,02% | 0,172 | 78,9% |
| Suite de codigo | +1,22% | 0,0262 | 96,0% |
| Chat casual (held out) | +4,82% | 0,0931 | 86,2% |

| Perplejidad | Original | Este pack |
|---|---:|---:|
| Texto general | 5,2652 | 5,9508 |
| Suite de codigo | 1,5804 | 1,5997 |
| Chat casual | 8,5109 | 8,9211 |

| Prueba de codigo | Resultado |
|---|---:|
| Python, acuerdo top-1 | 94,9% |
| Godot, acuerdo top-1 | 93,5% |
| PowerShell, divergencia KL | 0,024 |
| Godot, divergencia KL | 0,044 |

| Texto lejano a los datos de calibracion | Cambio de perplejidad |
|---|---:|
| Wikipedia | +24,00% |
| Texto legal | +21,09% |
| Texto de soluciones GSM8K | +4,34% |

| Carga de trabajo | tok/s |
|---|---:|
| Codigo | 76 |
| Chat | 73 |
| Copy-editing con `--suffix-draft 5` | 119 a 128 |

Las pruebas son internas y pequenas (1.855 tokens puntuados para general y codigo, 319 para chat), no benchmarks publicos. La suite de codigo esta ponderada segun la mezcla de lenguajes del autor. La fila de GSM8K mide prediccion de texto de soluciones, no tasa de resolucion.

## Requisitos de hardware

- VRAM estimada: 12 GB para el pack completo en inferencia con `--dense-quant iq4_nl` y perfil de expertos (`--expert-profile`); el autor lo probo en una RTX 5070 de 12 GB.
- RAM del sistema: 32 GB DDR5 (probado con DDR5-6000); el diseno evita lecturas de SSD durante la inferencia (0% SSD reads).
- GPU recomendadas: RTX 5070 12 GB (probada); no se han publicado pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, en RTX 5070 12 GB con 32 GB de RAM; no se ha verificado en otras consumer.
- Opciones de despliegue: exclusivamente Bastet (`basalt serve Mistral-5-Nano-Cal-446.basalt --dense-quant iq4_nl --expert-profile Mistral-5-Nano-Cal-446.prof --spec 0 --suffix-draft 5 --pool-workers 6`). No es compatible con llama.cpp, vLLM, Ollama ni Transformers.
- Latencia y throughput: 76 tok/s en codigo, 73 tok/s en chat, 119-128 tok/s en copy-editing con `--suffix-draft 5`; lectura de prompt de 20K tokens a ~3.900-4.100 tok/s en el motor `misteral.20`. Medido en RTX 5070 12 GB, Ryzen 5 7600X, 32 GB DDR5-6000, NVMe SK hynix P41, Windows 11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Coder Bastet Cal-446 (este) | ~95B totales, ~7B activos (podado a ~446/512 expertos) | no disponible | Suite de codigo +1,22% perplejidad, 96,0% top-1 vs original; 76 tok/s en RTX 5070 | mistral-5-ecosystem-open-weight-license | Solo motor Bastet, formato `.basalt` |
| Mistral 5 Nano Coder Bastet Cal4Tier-512 | ~95B totales, ~7B activos (512 expertos) | no disponible | Mayor calidad, menor velocidad (segun el autor) | mistral-5-ecosystem-open-weight-license | Solo motor Bastet |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | ~95B totales, ~7B activos | no disponible | Perplejidad general 5,2652; codigo 1,5804 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato original |

No se dispone de datos de benchmarks publicos ni de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos degrada notablemente el texto general: +13,02% de perplejidad y 78,9% de acuerdo top-1 frente al original; en textos alejados de la calibracion (Wikipedia +24,00%, texto legal +21,09%) la degradacion es mayor.
- El modelo esta especializado en codigo; no es adecuado para tareas generales de alta fidelidad.
- Dependencia total del motor Bastet: los archivos no cargan en llama.cpp, vLLM, Ollama ni Transformers, lo que limita su portabilidad y soporte.
- Las metricas de calidad son pruebas internas pequenas (1.855 tokens para general y codigo, 319 para chat), no benchmarks publicos; no deben interpretarse como MMLU o HumanEval.
- La fila de GSM8K mide prediccion de texto, no tasa de resolucion de problemas matematicos.
- Vision no probada en este pack.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; la degradacion de perplejidad en texto general sugiere mayor riesgo fuera del dominio de codigo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; la calibracion se hizo con una mezcla de lenguajes de programacion del autor.
- Licencia con condiciones adicionales para negocios de model-as-a-service y empresas muy grandes; revisar `LICENSE.md` antes de uso comercial.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Paultimate/Mistral-5-Nano-Coder-Bastet-Cal-446
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Bastet: https://github.com/Quest79/Bastet
- Motor Basalt (fork origen): https://github.com/jesdga95/basalt
- Pack alternativo Cal4Tier-512 Coder: https://huggingface.co/Paultimate/Mistral-5-Nano-Coder-Bastet-Cal4Tier-512
