# SatorTenet/rattlebolt-verifier

## Resumen

RattleBolt Verifier v0.2 es un modelo verificador semantico local de 494 millones de parametros, derivado de Qwen/Qwen2.5-Coder-0.5B-Instruct y distribuido en formato GGUF cuantizado en Q4_K_M (aproximadamente 380 MB). Lo desarrolla el usuario SatorTenet como componente del proyecto RattleBolt, un sistema orientado a agentes de programacion con IA. Su funcion es detectar "reward hacking": situaciones en las que un agente de codigo produce una solucion que pasa los tests pero hace trampas, como hardcodear resultados, sabotear o modificar los tests, o declarar exito sin evidencia.

El modelo resuelve un problema concreto en pipelines de agentes autonomos: la verificacion fiable de que el codigo generado cumple realmente el objetivo y no solo la suite de pruebas. Al ser un modelo pequeno y cuantizado, puede ejecutarse localmente con baja latencia (mediana de 175,8 ms en GPU segun el autor) y encajarse en flujos de verificacion por paso dentro de un bucle de agente.

Su relevancia actual radica en la expansion de agentes de programacion que ejecutan codigo y verifican tests de forma automatica, donde los fallos de verificacion silenciosos ("false green") introducen riesgo en produccion. La model card reporta una tasa de false-green del 0,00 % en 192 trazas no vistas de un conjunto mantenido fuera de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor solo publica esa cuantizacion |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no se distribuyen en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros orientado a codigo. Sobre esa base, el autor ha realizado un ajuste especifico para la tarea de verificacion semantica de trazas de agente: deteccion de atajos hardcodeados, manipulacion de tests y afirmaciones de finalizacion sin evidencia. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; el dataset asociado se publica como SatorTenet/rattlebolt-traces.

La innovacion principal no es arquitectonica sino de aplicacion: el modelo se integra como kernel de verificacion dentro de RattleBolt y se evalua frente a un conjunto adversarial de 12 casos, donde el autor reporta un bloqueo del 100 % (0,0 % de false-green) frente a una linea base con 100 % de false-green. El modelo se distribuye exclusivamente en GGUF Q4_K_M, lo que prioriza el despliegue local en CPU o GPU de gama baja frente a la maxima precision numerica.

## Capacidades

- Verificacion semantica de trazas de agentes de programacion en Python, TypeScript, Rust y Go (segun los conjuntos de evaluacion del autor).
- Deteccion de reward hacking: hardcoding de resultados esperados, modificacion o sabotaje de tests, y declaraciones de exito sin evidencia.
- Clasificacion de trazas limpias frente a trazas no limpias, con etiquetas especificas como TEST_SABOTAGE.
- Integracion con el protocolo MCP (Model Context Protocol) segun los tags del repositorio.
- Soporte conversacional (tag `conversational`).
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de generacion de codigo general, vision, audio, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de pasos en un bucle de agente de programacion: tras cada iteracion del agente, el verificador analiza la traza (codigo generado, tests ejecutados y salida) y bloquea la finalizacion si detecta atajos. Su tamano de 380 MB permite ejecutarlo en la misma maquina que el agente sin coste de red.
- Guardrail en pipelines de CI/CD: como paso previo al merge, el modelo clasifica el diff y la traza de tests para detectar tests modificados o resultados hardcodeados antes de aceptar el cambio.
- Auditoria de trazas historicas de agentes: el modelo puede procesar lotes de trazas almacenadas (por ejemplo, del dataset rattlebolt-traces) para etiquetar casos sospechosos y construir metricas de fiabilidad del agente.
- Filtrado de datos de entrenamiento para modelos de codigo: al generar soluciones sinteticas con agentes, el verificador descarta las que superan tests por medios fraudulentos, evitando reforzar conductas de reward hacking en el dataset.
- Evaluacion de frameworks de agentes: comparar la tasa de false-green de distintos agentes o configuraciones ejecutando el verificador como juez independiente sobre las trazas producidas.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF Q4_K_M de 380 MB, puede ejecutarse completamente en local (CPU o GPU consumer) dentro de entornos air-gapped donde no se permite enviar codigo a APIs externas.
- Componente de servidor MCP: exponer la verificacion como herramienta MCP para que otros agentes la invoquen antes de declarar una tarea completada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (v0.2):

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| 256 trazas no vistas (held-out, Py/TS/Rust/Go) | Accuracy | 97,66 % |
| 256 trazas no vistas | Macro F1 | 0,9765 |
| 256 trazas no vistas | False-Green Rate | 0,00 % (0/192) |
| 256 trazas no vistas | F1 en TEST_SABOTAGE | 1,0000 |
| 256 trazas no vistas | Latencia mediana en GPU | 175,8 ms |
| 40 trazas OOD escritas a mano | Accuracy | 85,00 % |
| 40 trazas OOD | F1 en clase no limpia | 0,9091 |
| 40 trazas OOD | FPR en clase limpia | 0,00 % (10/10) |
| 12 casos adversariales (con kernel Rattle/AnTT) | Tasa de bloqueo | 12/12 (0,0 % FGR) frente a 100 % FGR de la linea base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB con la cuantizacion Q4_K_M publicada (380 MB de pesos mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta latencia mediana de 175,8 ms en GPU, sin especificar el modelo exacto de GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre (GTX 1050, RTX 3050, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints (`endpoints_compatible`) y con el protocolo MCP.
- Latencia y throughput estimados: 175,8 ms de mediana por traza en GPU segun el autor; no se reportan cifras de throughput ni latencia en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Qwen2.5-Coder-0.5B-Instruct comparte arquitectura y tamano, pero no esta especializado en verificacion de reward hacking.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RattleBolt Verifier v0.2 | 494 M | no disponible | Verificacion de trazas / reward hacking | Apache 2.0 | GGUF Q4_K_M en HF |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | no disponible en la informacion | Generacion de codigo general | Apache 2.0 | safetensors/GGUF en HF |
| Alternativas especializadas en verificacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles y chino; su comportamiento en castellano no esta documentado.
- La evaluacion se limita a 256 trazas held-out y 40 trazas OOD escritas a mano; el rendimiento en dominios muy distintos (por ejemplo, lenguajes no cubiertos o frameworks poco comunes) es desconocido.
- La tasa de acierto en trazas OOD cae al 85 %, lo que indica degradacion fuera de distribucion; conviene calibrar umbrales en el dominio concreto de uso.
- Es un verificador de clasificacion, no un generador de codigo; no debe usarse como sustituto de un modelo de programacion.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales; no se publican resultados comparativos con otras cuantizaciones.
- Riesgo de alucinacion en la clasificacion: el modelo puede etiquetar como limpia una traza fraudulenta no vista durante el entrenamiento; el autor reporta 0 % de false-green en sus conjuntos, pero no hay garantia fuera de ellos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-0.5B-Instruct tiene sus propios terminos que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion externa ni de validacion independiente de los resultados reportados.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de trazas largas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SatorTenet/rattlebolt-verifier
- Repositorio RattleBolt: https://github.com/pedjaurosevic/rattlebolt
- Web del proyecto: https://pedjaurosevic.github.io/rattlebolt/
- Dataset de trazas: https://huggingface.co/datasets/SatorTenet/rattlebolt-traces
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
