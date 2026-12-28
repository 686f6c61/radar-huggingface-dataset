# vsingh81/slmesh-guard-weights

## Resumen

SLMesh Guard es un clasificador de inyecciones de prompt (prompt injection) publicado por el usuario vsingh81 en Hugging Face bajo el identificador `vsingh81/slmesh-guard-weights`. Forma parte del componente `slmesh guard` del proyecto `slmesh-core` (repositorio GitHub `vsingh45/slmesh-core`, carpeta `research/guard`) y su funcion es analizar las distintas etapas de una conversacion o flujo de agente para detectar intentos de manipulacion del modelo.

El artefacto no es un modelo generativo, sino dos clasificadores basados en `microsoft/deberta-v3-small` afinados mediante LoRA (r=16, alpha=32): el modelo 3 (`guard-deberta-3`), en la raiz del repositorio, lee todas las etapas excepto las llamadas a herramientas; el modelo 5 (`guard-deberta-5`), en `tools/`, lee unicamente la etapa `tool_call`. Juntos producen el veredicto `guard-deberta-3+guard-deberta-5`. Ambos se exportan a ONNX en precision fp32 y el umbral de decision publicado es 0,80.

El repositorio ocupa 2,3 GB e incluye, ademas de los pesos ONNX, los adaptadores LoRA originales, los registros de entrenamiento (`training.json`) y sumas de comprobacion SHA-256. La relevancia actual reside en que los ataques de inyeccion de prompt son un vector critico en sistemas con agentes y tool calling, y este artefacto propone una defensa especifica para la etapa de llamadas a herramientas, aunque el propio autor documenta que las variantes adaptadas a billeteras no superaron las barras de regresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador basado en `microsoft/deberta-v3-small` (revision `a36c739020e01763fe789b4b85e2df55d6180012`), afinado con LoRA (r=16, alpha=32) |
| Parametros totales | No disponible de forma explicita; el modelo base DeBERTa-v3-small tiene del orden de 140 millones de parametros (dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos exportados en ONNX fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-SA 4.0 (`cc-by-sa-4.0`) |
| Formato de pesos | ONNX (fp32) y adaptadores LoRA; el repositorio tambien incluye sumas SHA-256 |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v3-small, un transformer encoder con atencion desenredada, afinado como clasificador binario de inyecciones de prompt mediante adaptadores LoRA de rango 16 y alpha 32. El modelo 3 se entrena con los parametros `--licensed-only --injected 3000`, mientras que el modelo 5 anade `--augment tools`; ambos invocan `research/guard/train.py`. Los registros de cada entrenamiento se guardan en `training.json` y los resultados con sus advertencias en `research/guard/README.md` y los ficheros `*_PREREG.md`, lo que indica un protocolo de pre-registro de experimentos.

El despliegue en produccion usa la exportacion ONNX fp32 de la raiz (modelo 3) mas la de `tools/` (modelo 5), con umbral de decision 0,80. El repositorio incluye ademas dos variantes adaptadas con `slmesh guard adapt` sobre 1.000 ejemplos sinteticos de billetera (488 de entrenamiento, 512 de retencion): `adapted/wallet-1` y `adapted/wallet-2`. Ambas recibieron el veredicto **KEEP CURRENT** por no superar las barras de regresion documentadas en `adapt-verdict.json`, por lo que solo se conservan como referencia y no se usan en produccion.

## Capacidades

- Clasificacion de inyecciones de prompt por etapa de un flujo de agente.
- Cobertura separada: el modelo 3 procesa todas las etapas salvo `tool_call`; el modelo 5 procesa exclusivamente `tool_call`.
- Veredicto combinado `guard-deberta-3+guard-deberta-5` con umbral 0,80.
- Deteccion especifica de manipulacion en llamadas a herramientas (tool calling).
- Salida consumible en entornos ONNX Runtime en precision fp32.
- No soporta generacion de texto, razonamiento abierto, codigo, matematicas, vision, audio ni agentes de forma autonoma; es un componente de moderacion o filtro.

## Casos de uso

- Filtrado previo de entrada en un agente conversacional: el modelo 3 evalua los turnos de usuario y del sistema antes de que lleguen al LLM principal, reduciendo la superficie de inyeccion en aplicaciones de atencion al cliente con historial largo.
- Validacion de parametros en llamadas a herramientas: el modelo 5 revisa exclusivamente el contenido de `tool_call`, de modo que un agente que ejecuta APIs (consultas de saldo, envios, lecturas de base de datos) bloquea argumentos manipulados antes de ejecutarlos.
- Punto de control en pipelines de RAG: cada fragmento recuperado o respuesta intermedia de un sub-agente se clasifica con el modelo 3 para evitar inyecciones indirectas introducidas desde documentos.
- Moderacion servidor-side de bajo coste: al ser un clasificador ONNX de un modelo DeBERTa-small, puede servir como filtro de primera linea delante de un LLM grande, descartando peticiones sospechosas con una latencia muy inferior a la del modelo generativo.
- Evaluacion de seguridad en entornos de investigacion: los ficheros `*_PREREG.md` y `training.json` permiten reproducir los experimentos y auditar el comportamiento del detector frente a ataques sinteticos.
- Integracion en orquestadores multi-agente: el veredicto combinado `guard-deberta-3+guard-deberta-5` actua como gate de autorizacion entre el enrutador y los ejecutores de herramientas.
- Referencia para adaptacion de dominio: las variantes `adapted/wallet-*` documentan el proceso de adaptacion con `slmesh guard adapt` sobre ejemplos sinteticos, util para equipos que quieran repetir el flujo en su propio dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion proporcionada. La model card indica que los resultados y advertencias completos estan en `research/guard/README.md` y en los ficheros `*_PREREG.md` del repositorio de GitHub, y que las dos variantes adaptadas recibieron el veredicto **KEEP CURRENT** por no superar las barras de regresion; no se reproducen cifras de precision, recall, F1 ni AUC.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo pesa 2,3 GB, pero cada exportacion ONNX se corresponde con un DeBERTa-v3-small en fp32; el modelo base tiene del orden de 140 millones de parametros, lo que situa la huella de inferencia en aproximadamente 0,5-1 GB de memoria por instancia ONNX, dependiendo de la implementacion.
- GPU recomendada: no se especifica en la informacion disponible; por tamano, cualquier GPU con al menos 2 GB libres resulta suficiente.
- GPU de consumo: el modelo cabe en tarjetas de consumo ampliamente, incluida RTX 3060 o superiores, e incluso en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato publicado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| SLMesh Guard (`vsingh81/slmesh-guard-weights`) | Clasificador binario de prompt injection por etapa | DeBERTa-v3-small + LoRA | CC BY-SA 4.0 | Hugging Face, ONNX fp32 | No disponible en la ficha; remite a `research/guard/README.md` y `*_PREREG.md` |
| Alternativas comparables de clasificacion de prompt injection | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos comparables concretos en la informacion proporcionada; los datos de las alternativas no estan disponibles.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con benchmarks publicados en la propia ficha; su validacion depende de documentacion externa en GitHub.
- El autor documenta que las dos variantes adaptadas (`adapted/wallet-1` y `adapted/wallet-2`) fallaron las barras de regresion y no se usan en produccion; advierte de que se conservan solo como referencia.
- La informacion sobre idiomas no esta disponible; no se puede asumir un comportamiento multilingue verificado.
- La longitud de contexto no esta documentada, lo que impide planificar el tamano de fragmentos que se envian al clasificador.
- La licencia CC BY-SA 4.0 impone atribucion y share-alike: cualquier obra derivada debe publicarse bajo la misma licencia, lo que debe revisarse antes de uso comercial en productos propietarios.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un clasificador, el riesgo principal es de falsos positivos (bloqueo de trafico legitimo) o falsos negativos (inyecciones no detectadas), y el umbral de decision de 0,80 fija el punto de operacion sin que se publique la curva precision-recall.
- No se almacenan datos de entrenamiento en el repositorio, lo que limita la auditoria del dataset; el autor indica `--licensed-only` para el modelo 3, pero la composicion del resto no se detalla.
- Los modelos `adapted/` estan marcados como "checked, not released": no deben desplegarse como si fueran modelos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vsingh81/slmesh-guard-weights
- Repositorio GitHub (referenciado en la model card): https://github.com/vsingh45/slmesh-core, carpeta `research/guard`
- Documentacion de resultados y advertencias: `research/guard/README.md` y ficheros `*_PREREG.md` en el repositorio anterior
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small (revision `a36c739020e01763fe789b4b85e2df55d6180012`)
- Script de entrenamiento referenciado: `research/guard/train.py` (en el repositorio GitHub indicado)
