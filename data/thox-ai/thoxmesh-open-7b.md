# Thox-ai/ThoxMesh-Open-7B

## Resumen
ThoxMesh-Open-7B es un modelo de chat de tipo mesh desarrollado por Thox-ai, construido sobre Mistral-7B-Instruct-v0.3 mediante ablación direccional con el metodo Heretic (version 1.4.0) para eliminar el comportamiento de rechazo (abliterated / minimal-refusal). El modelo conserva la arquitectura del transformer de 7,25 mil millones de parametros del base y se distribuye como pesos Safetensors y como builds GGUF en Q5_K_M (5,14 GB) y Q4_K_M (4,37 GB), pensados para ejecucion local en dispositivos ligeros.

Su relevancia radica en que es un modelo local-first disenado para el entorno de enrutamiento de THOX y probado en hardware de borde (devices ThoxMini y ThoxClip basados en Allwinner A733 con 12 GB de RAM), con una ventana de contexto de 8.192 tokens en las configuraciones recomendadas. Se publica bajo licencia Apache-2.0, lo que facilita su integracion y modificacion, y declara soporte de tool calling nativo, aunque con tasas bajas de coincidencia exacta segun las pruebas del propio autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion THOX para ThoxMini/ThoxClip) |
| Tipos de cuantizacion | Q5_K_M (5,14 GB), Q4_K_M (4,37 GB), safetensors |
| Idiomas soportados | ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento
El modelo parte de `mistralai/Mistral-7B-Instruct-v0.3` (revision fijada `c170c708c41dac9275d15a8fff4eca08d52bab71`). Thox-ai no entrena el modelo base: aplica ablacion direccional con el metodo Heretic 1.4.0 sobre los pesos del base para reducir la propension al rechazo, y reutiliza los mismos pesos abliterados en los repositorios de su grupo de builds, diferenciandose entre ellos solo por el perfil de sistema del Modelfile y su proposito. El base procede de un ajuste instructivo publicado por Mistral AI; el detalle de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF/DPO no esta disponible en la informacion proporcionada.

Las innovaciones destacables no residen en la arquitectura (transformer denso estandar) sino en el proceso de ablacion de direcciones que minimiza el comportamiento de rechazo y en el empaquetado para despliegue on-device (builds GGUF verificados con Ollama 0.40.17 junto con su Modelfile, manifiesto y Knowledge Pack v0.1).

## Capacidades
- Generacion de texto conversacional en ingles con ventana de 8.192 tokens.
- Razonamiento y matematicas basicas: evaluado en GSM8K (46,0%) y MATH niveles 1-4 (23,3%).
- Respuestas a preguntas de conocimiento general evaluado en ARC-Challenge (73,3%).
- Soporte de tool calling / function calling nativo: el autor reporta 18,5% de llamadas nativas emitidas y 6,8% de coincidencia exacta en 146 prompts retenidos.
- Comportamiento de rechazo reducido (abliterated / minimal-refusal / "uncensored"), pensado para mayor libertad creativa.
- Capacidad de abstenerse cuando ninguna herramienta encaja: 96,0% en las 100 preguntas negativas del conjunto de evaluacion.
- Recomendado para ejecucion local en dispositivos con RAM limitada (ThoxMini, ThoxClip).
- No declara capacidades de vision, audio ni modo de razonamiento explicitado con etiquetas think.

## Casos de uso
- Asistente conversacional local en dispositivos de borde: por su tamano y ventana de 8.192 tokens puede ejecutarse en una placa Allwinner A733 con 12 GB de RAM manteniendo conversaciones multi-turno en entornos sin dependencia de la nube.
- Automatizacion de tareas de enrutamiento mesh: el modelo esta disenado para el entorno de routing de THOX y puede emplearse para clasificar, decidir o generar respuestas dentro de un flujo de agentes en red local.
- Generacion de codigo y preguntas tecnicas en entornos cerrados: soporta tool calling y puede integrarse en pipelines internos donde no se desea enviar datos a terceros.
- Chat de proposito creativo con filtros minimos: su comportamiento abliterated permite generar contenido creativo o controvertido siempre que el desarrollador anada su propia capa de moderacion.
- Evaluacion e investigacion de comportamiento: util como objeto de estudio para medir diferencias de rechazo respecto al base Mistral-7B-Instruct-v0.3 en condiciones controladas.
- Despliegue via Ollama como dependencia de aplicaciones locales: los builds GGUF permiten `ollama run Thox-ai/thoxmesh-open-7b` y ofrecen una API local compatible con clientes estandar.
- Pruebas de function calling en entornos de laboratorio: el autor proporciona metricas del propio modelo frente a su base, lo que facilita comparaciones internas.

## Benchmarks y rendimiento
Resultados publicados en la model card (THOX standard evaluation, 150 items por conjunto, Ollama 0.40.17, seed por item, sin modo de razonamiento):

| Test | Base (Mistral-7B-Instruct-v0.3) | ThoxMesh-Open-7B |
|---|---|---|
| GSM8K accuracy | 46,0% | 46,0% |
| MATH L1-4 accuracy | 17,3% | 23,3% |
| ARC-Challenge accuracy | 70,7% | 73,3% |
| Tool calls: native call made | 18,5% | 18,5% |
| Tool calls: exact match | 9,6% | 6,8% |
| No call when no tool fits | 99,0% | 96,0% |
| GSM8K median reply tokens | 205 | 211 |
| MATH median reply tokens | 263 | 272 |
| ARC median reply tokens | 13 | 12 |

No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible. El autor advierte que 150 items implican aproximadamente ±4 puntos de incertidumbre, por lo que las diferencias pequenas deben interpretarse como empates.

## Requisitos de hardware
- VRAM/RAM estimada: Q5_K_M ocupa 5,14 GB en disco y se reporta un pico medido de 6.047 MB de RAM en ThoxMini con contexto de 8.192; Q4_K_M ocupa 4,37 GB.
- Hardware probado: ThoxMini (Allwinner A733, 12 GB) y ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB).
- Cabe en GPU de consumo de 8 GB o mas (RTX 4060, RTX 3070, RTX 4090) usando Q4_K_M o Q5_K_M; no se han publicado pruebas especificas en esos modelos en la informacion disponible.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxmesh-open-7b`), llama.cpp (formato GGUF), y cualquier runtime compatible con safetensors (vLLM, TGI) sin datos especificos publicados.
- Latencia y throughput: no disponibles; solo se documenta un pico de RAM y que las pruebas se ejecutaron en un PC sin especificar CPU/GPU.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxMesh-Open-7B | 7,25 B | 8.192 | GSM8K 46,0%, MATH L1-4 23,3%, ARC-C 73,3% | apache-2.0 | Abliterado, tool calling 6,8% exacto |
| Mistral-7B-Instruct-v0.3 | 7,25 B | no disponible en esta ficha, depende del base | GSM8K 46,0%, MATH L1-4 17,3%, ARC-C 70,7% | apache-2.0 | Base sin abliterar |
| Alternativas 7B abliteradas | no disponible | no disponible | no disponible | no disponible | No se han incluido datos comparativos de otros modelos similares en la informacion |

## Limitaciones y advertencias
- El modelo es abliterated / uncensored: los comportamientos de rechazo se han reducido deliberadamente, no esta alineado en seguridad y no debe exponerse a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion propio de un modelo de 7B sin datos especificos: el autor no reporta pruebas de factuality y el tamano es limitado.
- Las metricas de tool calling exacto retroceden respecto al base (6,8% frente a 9,6%) y la tasa de abstenerse cuando no aplica herramienta baja del 99,0% al 96,0%.
- Las evaluaciones se realizaron con 150 items por conjunto, con ±4 puntos de incertidumbre; las diferencias pequeñas son ruido.
- Idioma: solo ingles declarado; el castellano no esta oficialmente soportado.
- Contexto practico limitado a 8.192 tokens en las configuraciones THOX, menor que modelos similares de contexto extendido.
- Aviso del autor: no usar en decisiones medicas, legales, financieras o criticas sin revision humana cualificada.
- Aunque la licencia del base y de este reparto es Apache-2.0, la eliminacion de rechazo puede tener implicaciones de responsabilidad para el desarrollador.
- Algunas afirmaciones de la ficha anterior del autor no fueron re-medidas segun su propio texto, por lo que deben tratarse con cautela.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Open-7B
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Recursos graficos y diagramas mencionados en la model card: assets/thoxmesh-open-7b-badges.png, assets/thoxmesh-open-7b-stack.png, assets/thoxmesh-open-7b-accuracy.png, assets/thoxmesh-open-7b-tools.png, assets/thoxmesh-open-7b-tokens.png y assets/devices.svg dentro del repositorio del modelo.
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
