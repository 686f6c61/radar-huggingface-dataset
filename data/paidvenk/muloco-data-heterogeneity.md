# paidvenk/muloco-data-heterogeneity

## Resumen

`paidvenk/muloco-data-heterogeneity` no es un modelo de proposito general, sino un paquete de artefactos de investigacion: registros de entrenamiento (*run logs*) y checkpoints finales de un proyecto de la asignatura EECS 182 de la Universidad de California en Berkeley. El estudio mide cuanto del beneficio de MuLoCo (usar Muon como optimizador interno de DiLoCo) sobrevive cuando los trabajadores entrenan sobre dominios de texto distintos, es decir, en regimen federado no-IID.

El repositorio contiene 80 ejecuciones (34 de ajuste de hiperparametros, 40 de produccion y 6 de control *post hoc* etiquetadas `*_adamlr0.00075`), de las cuales 55 son de longitud completa y tienen checkpoint final. Los pesos son de un GPT pequeno de aproximadamente 51 millones de parametros en bf16, con `config.json`, `metrics.jsonl` y `summary.json` por ejecucion, ademas de un fichero `CHECKPOINTS.sha256` con las sumas de verificacion.

Su relevancia es metodologica y reproducible: permite auditar el hallazgo principal del proyecto, segun el cual MuLoCo mantiene una perdida menor en todos los niveles de sesgo de dominio, pero paga una penalizacion por heterogeneidad mayor (0,135 frente a 0,101 nats en sesgo maximo), incluso igualando la tasa de aprendizaje de AdamW, y el paso exterior de Nesterov de DiLoCo no lo protege. La licencia es MIT y el codigo, la fuente del articulo y los scripts de analisis estan en un repositorio de GitHub enlazado desde la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only), definido en `src.model.GPT` del repositorio de GitHub |
| Parametros totales | ~51 M (pesos finales en bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el constructor recibe `seq_len` desde `config.json` de cada ejecucion |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en bf16 (`final.pt`) y se cargan convertidos a float32 |
| Idiomas soportados | no disponible (entrenamiento sobre dominios de texto, idioma no declarado) |
| Licencia | MIT |
| Formato de pesos | `final.pt` (state dict de PyTorch en bf16), uno por ejecucion de longitud completa |
| Tamano del repositorio | 5,6 GB |
| Fecha de creacion / actualizacion | 2026-11-16 / 2026-12-05 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un GPT estandar de tipo decoder-only, instanciado con `GPT(vocab_size, n_layer, n_embd, n_head, seq_len)` a partir de los hiperparametros guardados en el `config.json` de cada ejecucion. El objeto de estudio no es la arquitectura en si, sino el esquema de optimizacion distribuida: MuLoCo combina Muon como optimizador interno de cada trabajador con el bucle exterior de DiLoCo, en el que los trabajadores entrenan localmente de forma sincrona y el servidor agrega los deltas mediante un paso exterior de Nesterov.

El diseno experimental cubre 80 ejecuciones: 34 de ajuste, 40 de produccion (dos de las cuales sirven ademas como lineas base de semilla 0) y 6 de control *post hoc* con tasa de aprendizaje de AdamW fijada en 0,00075. Cada ejecucion registra en `metrics.jsonl` la perdida de entrenamiento, la perdida de validacion por dominio y diagnosticos a lo largo del entrenamiento, y en `summary.json` la evaluacion final por dominio. El numero de tokens de entrenamiento, la composicion exacta de los dominios de texto y si se aplico RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; la contribucion tecnica es el analisis de sensibilidad de MuLoCo a la heterogeneidad de datos.

## Capacidades

- Generacion de texto autoregresiva con un GPT de ~51 M de parametros, en el rango de los modelos de investigacion para experimentos de escalado y optimizacion.
- Entrenamiento federado simulado con particiones de datos no-IID: el paquete permite reproducir y comparar MuLoCo frente a DiLoCo bajo distintos niveles de sesgo de dominio.
- Registro detallado de metricas: perdida de entrenamiento, perdida de validacion por dominio y diagnosticos por paso, en formato JSON Lines.
- Evaluacion final por dominio consolidada en `summary.json`, escrita al terminar la ejecucion.
- Verificacion de integridad de checkpoints mediante `CHECKPOINTS.sha256`.
- No dispone de soporte documentado de *tool calling*, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar cada `final.pt` con el `config.json` correspondiente y recalcular la perdida por dominio para verificar la penalizacion de heterogeneidad reportada (0,135 nats de MuLoCo frente a 0,101 de DiLoCo en sesgo maximo).
- Estudio de optimizadores federados: usar las 40 ejecuciones de produccion como banco de pruebas para comparar Muon y AdamW como optimizadores internos bajo el bucle exterior de DiLoCo, con y sin igualacion de tasas de aprendizaje.
- Analisis de sensibilidad al sesgo de dominio: las series de `metrics.jsonl` permiten trazar curvas de perdida por dominio a lo largo del entrenamiento y localizar el punto en que aparece la divergencia entre metodos.
- Docencia y formacion: el paquete sirve como material de practicas para asignaturas de aprendizaje federado, al incluir configuraciones completas, metricas y pesos de 55 ejecuciones de longitud completa.
- Auditoria de integridad de artefactos: el fichero de sumas SHA-256 permite comprobar que los checkpoints descargados coinciden con los publicados antes de reutilizarlos.
- Punto de partida para experimentos propios: los checkpoints de ~51 M de parametros en bf16 se pueden recargar en un GPT del repositorio y continuar el entrenamiento con nuevas particiones de datos o nuevos dominios de texto.
- Analisis de diagnosticos de entrenamiento: los campos de diagnostico de `metrics.jsonl` permiten estudiar la deriva de los trabajadores (*worker drift*) mencionada en el titulo del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado en la model card es la penalizacion por heterogeneidad en perdida de validacion: 0,135 nats para MuLoCo frente a 0,101 nats para DiLoCo en el nivel de sesgo maximo. No se proporcionan valores absolutos de perdida, perplejidad, MMLU, HumanEval, GSM8K ni ningun otro benchmark estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en bf16 para un modelo de 51 M de parametros (unos 102 MB solo de pesos), mas el estado de activaciones segun la longitud de secuencia; en float32 serian unos 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas de 4 GB o menos. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte de PyTorch, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: no hay formatos GGUF, ONNX ni safetensors publicados; la carga documentada es mediante PyTorch (`torch.load`) y la clase `GPT` del repositorio de GitHub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 51 M de parametros, la inferencia en GPU consumer seria del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas.
- Almacenamiento: el repositorio completo ocupa 5,6 GB, por lo que conviene descargar solo las ejecuciones necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paidvenk/muloco-data-heterogeneity` | ~51 M | no disponible | Artefactos de investigacion sobre MuLoCo y DiLoCo con datos no-IID | MIT | Hugging Face, 0 descargas |
| GPT-2 (124 M) | 124 M | 1024 tokens | Modelo de lenguaje de proposito general | MIT | Ampliamente disponible |
| GPT-2 small / nanoGPT | 124 M / variable | variable | Referencia para experimentos de entrenamiento | MIT | Repositorios publicos |
| Modelos de ~50 M tipo TinyStories | ~50 M | variable | Generacion de texto en dominios restringidos | variable | Hugging Face |

La comparativa es aproximada: este repositorio no compite en capacidad de lenguaje con modelos de proposito general, sino que se compara por escala de parametros con GPT-2 y con modelos de investigacion de tamano similar. No se dispone de datos de rendimiento de este paquete frente a esas alternativas.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un conjunto de artefactos de investigacion de una asignatura universitaria, con 0 descargas y 0 likes, sin model card orientada a uso general.
- No se documentan los dominios de texto utilizados, el numero de tokens de entrenamiento, el vocabulario ni el idioma de los datos, lo que impide evaluar sesgos linguisticos o de contenido.
- Riesgo de alucinacion: no evaluado; al tratarse de un modelo de ~51 M de parametros, la calidad de generacion sera baja y no debe usarse para tareas de conocimiento factual.
- No hay resultados de benchmarks estandar, por lo que no se puede comparar su calidad de lenguaje con otros modelos.
- Las capacidades multilingues no estan declaradas; se desconoce si el modelo funciona en castellano.
- Restricciones de licencia: MIT permite uso comercial, pero el contenido de los datos de entrenamiento y su procedencia no estan documentados, lo que traslada al usuario la responsabilidad sobre posibles derechos de terceros.
- El codigo necesario para cargar los checkpoints (`src.model.GPT`) no esta en el repositorio de Hugging Face, sino en el repositorio de GitHub enlazado; sin el, los pesos no son directamente utilizables.
- Los checkpoints solo existen para 55 de las 80 ejecuciones (las de longitud completa); las ejecuciones cortas de ajuste no tienen `final.pt`.
- El tamano del repositorio (5,6 GB) puede dificultar la descarga completa en entornos con ancho de banda limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paidvenk/muloco-data-heterogeneity
- Codigo, fuente del articulo y scripts de analisis: https://github.com/abhay1105/muloco-data-heterogeneity
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
