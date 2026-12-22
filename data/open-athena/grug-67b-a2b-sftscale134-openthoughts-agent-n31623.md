# open-athena/Grug-67B-A2B-SFTScale134-OpenThoughts-Agent-n31623

## Resumen
Grug-67B-A2B-SFTScale134-OpenThoughts-Agent-n31623 es un modelo de lenguaje de 67.078.882.816 parametros desarrollado por open-athena, resultado de un ajuste fino supervisado (SFT) sobre el modelo base open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05. Se trata de un artefacto de investigacion perteneciente a un estudio de escalado de datos SFT agenticos, concretamente la dosis de 31.623 trayectorias del estudio registrado en marin-community/marin-logbooks#134.

El modelo emplea una arquitectura de mezcla de expertos (MoE) tipo Grug con 26 capas, 256 expertos y enrutamiento top-4, con una ventana de contexto de 262.144 tokens y un vocabulario de 128.256 tokens. Esta especializado en tareas agenticas, ingenieria de software (SWE) y function calling, y su relevancia radica en que forma parte de una escalera de dosis de datos que permite estudiar el efecto del volumen de trayectorias agenticas en el rendimiento, con mejoras notables sobre el modelo base en SWE-100 y Terminal-Bench 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Grug (transformer), 26 capas, 256 expertos, top-4 |
| Parametros totales | 67.078.882.816 |
| Parametros activos | no disponible (etiqueta A2B en el nombre, valor exacto no publicado) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (39 shards BF16, 20.392 tensores) |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos con 26 capas, 256 expertos y enrutamiento top-4, con un vocabulario de 128.256 tokens y contexto de 262.144 tokens. Es un finetune del modelo base open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05 (revision ac60d9401820953943f5a56e06f36e13c86b12d6).

El entrenamiento SFT utilizo 31.623 trayectorias agenticas completas del dataset open-thoughts/OpenThoughts-Agent-SFT-100K (revision 45fb28fcc38d352133cb28a1c8a43a2f14fea97b), que contiene 94.334 trazas unicas pese a su nombre. Las tareas incluyen SWE-Smith, SuperUser, tareas sinteticas de Tezos e IssueTasks, con GLM-4.7 como profesor y el harness Terminus-2. La receta: 159 actualizaciones, batch de 256 secuencias de 262.144 tokens, optimizador Grug MoE MuonH con lr 5e-5, momentum 0.95 Nesterov, betas 0.9062/0.95, sin weight decay ni gradient clipping, schedule constante, perdida solo en turnos del asistente, z-loss 1e-4 y multiplicador de lr 5.66 para tokens especiales. Se entreno con 128 H100 en bf16.

## Capacidades
- Generacion de texto conversacional con ventana de contexto de 262.144 tokens.
- Razonamiento agentico multi-paso y resolucion de tareas de ingenieria de software (SWE).
- Function calling y tool calling (evaluado en BFCL).
- Ejecucion de tareas en terminal y entornos de linea de comandos (evaluado en Terminal-Bench 2).
- Razonamiento matematico (evaluado en AIME).
- Capacidades multilingues: no disponible.
- Etiquetas think: no mencionadas en la informacion disponible.

## Casos de uso
- Agentes de resolucion de incidencias de software: el modelo puede recibir un issue, navegar el repositorio y proponer un parche, gracias a su entrenamiento en trazas SWE-Smith e IssueTasks y su contexto de 262.144 tokens.
- Automatizacion de operaciones en terminal: puede ejecutar y encadenar comandos en entornos de linea de comandos, adecuado para tareas de administracion y depuracion automatizada (evaluado en Terminal-Bench 2).
- Integracion en pipelines de CI/CD con function calling: su rendimiento en BFCL (76,09%) lo hace apto para orquestar herramientas externas en flujos automatizados de integracion.
- Asistente de desarrollo en IDE: generacion y refactorizacion de codigo con contexto largo para manejar archivos y repositorios extensos.
- Investigacion sobre escalado de datos SFT: el checkpoint forma parte de una escalera de dosis (1.000 / 3.162 / 10.000 / 31.623 / 94.334 trazas) que permite estudiar el efecto del volumen de datos agenticos.
- Razonamiento matematico asistido: util para resolver problemas de competicion (AIME) en entornos de investigacion, aunque con cobertura de evaluacion limitada.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Base (10/05 SFT) |
|---|---:|---:|
| SWE-100 | 53,61% (291/300) | 36,70% (297/300) |
| Terminal-Bench 2 (89x3) | 19,84% (257/267) | 12,40% (250/267) |
| BFCL | 76,09% (368/369) | 68,56% (369/369) |
| AIME (60x3) | 75,47% (106/180, por debajo de la regla de cobertura del 90%) | 46,93% (179/180) |

Los resultados estan registrados en marin-community/marin-logbooks#134. SWE-100 usa 100 tareas de SWE-bench Verified a tres intentos; Terminal-Bench 2 usa el cohorte completo de 89 tareas a tres intentos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 67.078.882.816 parametros en BF16 los pesos ocupan aproximadamente 134 GB, por lo que la inferencia en precision completa requiere multiples GPU.
- GPU recomendadas: el entrenamiento se realizo con 128 H100; para inferencia se necesitarian configuraciones multi-GPU de clase H100/A100 en BF16.
- Cabe en GPU consumer: no en BF16; seria necesario cuantizar, aunque no se publican tipos de cuantizacion soportados.
- Opciones de despliegue: transformers (libreria declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-100 | BFCL | Licencia |
|---|---|---|---|---|---|
| Grug-67B-A2B-SFTScale134-OpenThoughts-Agent-n31623 | 67,08B (MoE) | 262.144 | 53,61% | 76,09% | openmdw-1.1 |
| Grug-67B-A2B-Datakit-SFT-262K-2026.10.05 (base) | 67,08B (MoE) | 262.144 | 36,70% | 68,56% | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Artefacto de investigacion: el autor indica explicitamente que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; uso en produccion bajo riesgo propio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: OpenMDW 1.1; el dataset upstream declara Apache-2.0 sin auditoria de licencias por fuente.
- Los benchmarks SWE-100 y Terminal-Bench 2 se solapan con las familias de tareas del dataset de entrenamiento, por lo que las cifras pueden estar sesgadas al alza.
- La evaluacion de AIME queda por debajo de la regla de cobertura del 90% (106/180), por lo que su resultado es menos fiable.
- El export corrigio el stop id de fin de turno que el escritor de octubre habia omitido; los stop ids incluidos son [128001, 128009].

## Enlaces
- Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-SFTScale134-OpenThoughts-Agent-n31623
- Modelo base: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05
- Dataset: https://huggingface.co/datasets/open-thoughts/OpenThoughts-Agent-SFT-100K
- Estudio y resultados: https://github.com/marin-community/marin-logbooks/issues/134
- Licencia: https://huggingface.co/open-athena/Grug-67B-A2B-SFTScale134-OpenThoughts-Agent-n31623/blob/main/LICENSE
