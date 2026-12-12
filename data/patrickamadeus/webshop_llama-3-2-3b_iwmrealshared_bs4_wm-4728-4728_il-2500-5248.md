# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2500.5248` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de un punto intermedio de un entrenamiento mas largo: concretamente, los pesos correspondientes al paso 2.500 de un calendario de 5.248 pasos, dentro de una ejecucion identificada como `NR_RUN=srrwsabreal`, brazo `IWM`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

El nombre del checkpoint sugiere un entrenamiento orientado a tareas de agente en entornos tipo WebShop (navegacion y compra en una tienda web simulada), con el sufijo `bs4` apuntando a un tamano de batch de 4 y `IL.2500.5248` indicando el paso actual frente al total. El autor solo publica los pesos; el estado del optimizador permanece en la maquina de entrenamiento y la carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git.

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin model card descriptiva mas alla de la nota de entrenamiento. Su relevancia es, por tanto, acotada: sirve para reproducir o inspeccionar un experimento concreto de ajuste fino sobre Llama 3.2 3B Instruct, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en el formato original) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, del que este checkpoint hereda todos los hiperparametros estructurales. No se ha modificado la topologia; el ajuste fino solo altera los pesos. El modelo base fue entrenado por Meta con datos multilingues y posteriormente alineado con tecnicas de instruccion (SFT y preferencias), aunque la model card del checkpoint no detalla esos extremos.

El entrenamiento de este checkpoint concreto es un ajuste fino supervisado (o posiblemente por refuerzo, dado el sufijo `IWM`, que podria corresponder a un metodo de aprendizaje por mundo imaginado) ejecutado durante 2.500 pasos de un total de 5.248, con un tamano de batch de 4. La ejecucion se identifica como `srrwsabreal`, brazo `IWM`, en la rama `repro/srreal` del repositorio `imagined-experience`. El autor no publica el numero de tokens vistos, la composicion del dataset ni si hubo RLHF o DPO; solo indica que la configuracion exacta, los hashes del dataset y el commit de git estan en la carpeta `resume/` del repositorio. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento basico, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato conversacional, ya que el punto de partida es un modelo Instruct.
- Capacidad potencial para tareas de agente en entornos tipo WebShop (seleccion de productos, navegacion de catalogo), segun sugiere el nombre del checkpoint, aunque no hay evaluacion publicada que lo confirme.
- Soporte de tool calling y function calling: no documentado en este checkpoint; el modelo base Llama 3.2 3B Instruct lo soporta parcialmente, pero el ajuste fino puede haber degradado o alterado esa capacidad.
- Capacidades multilingues: no documentadas para este checkpoint; el modelo base declara soporte para varios idiomas, pero no se ha verificado tras el ajuste.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Vision o audio: no soportado (el modelo base es solo texto).

## Casos de uso

- Reproduccion de experimentos de ajuste fino: el checkpoint permite retomar el entrenamiento desde el paso 2.500 usando la configuracion de `resume/`, util para investigadores que quieran verificar resultados del brazo `IWM`.
- Investigacion en agentes para comercio electronico: el nombre sugiere entrenamiento sobre WebShop, por lo que puede emplearse como linea base en experimentos de navegacion y compra simulada, comparando su comportamiento con el del modelo base sin ajustar.
- Analisis de degradacion por fine-tuning: al ser un checkpoint intermedio, sirve para estudiar como evoluciona el rendimiento de Llama 3.2 3B a lo largo del entrenamiento en tareas de instruccion y agente.
- Prototipado de bajo coste en local: con 3.600 millones de parametros, cabe en GPUs de consumo con cuantizacion (aunque el repositorio no incluya versiones GGUF), lo que facilita pruebas rapidas en estaciones de trabajo.
- Evaluacion comparativa de metodos de alineacion: util para contrastar el brazo `IWM` frente a otras variantes del mismo repositorio `imagined-experience` en tareas de decision secuencial.
- Docencia y formacion: ejemplo real de artefacto de investigacion con pesos intermedios y trazabilidad via git, adecuado para explicar practicas de reproducibilidad en fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones teoricas, no verificadas con este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o inferencia en precision completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en fp16.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB e incluso en GPUs de 8 GB si se cuantiza a 4 bits, siempre que se genere una version GGUF (no incluida en el repositorio).
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles con la arquitectura Llama; Ollama tambien, previa conversion a GGUF. El repositorio solo contiene safetensors, por lo que la conversion es responsabilidad del usuario.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion, y no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWM... (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluaciones publicadas por Meta |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva y buen rendimiento en codigo y matematicas |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128.000 tokens | MIT | Hugging Face | Modelo denso de Microsoft, fuerte en razonamiento y con licencia muy permisiva |

La comparacion con el modelo base es la mas directa: este checkpoint parte de Llama 3.2 3B Instruct y solo difiere en los pesos ajustados durante 2.500 pasos; no hay datos que permitan afirmar que mejora o empeora respecto al original en tareas generales.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.248): no representa el resultado final del entrenamiento y puede mostrar un comportamiento inestable o incompleto.
- No hay model card descriptiva ni evaluaciones publicadas; se desconoce su rendimiento real en cualquier tarea.
- El autor no publica el dataset ni los detalles de composicion; solo hashes y configuracion en `resume/`, lo que limita la auditoria externa.
- Riesgo de alucinacion: inherente a los modelos de 3.000 millones de parametros, y potencialmente agravado por un ajuste fino sin evaluacion.
- Sesgos: no documentados; el modelo base Llama 3.2 tiene sesgos conocidos, y el ajuste fino sobre WebShop podria introducir sesgos adicionales en la seleccion de productos.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (incluida la politica de uso aceptable de Meta y obligaciones de atribucion); es necesario revisar el texto completo antes de un despliegue en produccion.
- Idiomas: no se declara que idiomas conserva tras el ajuste; el modelo base es multilingue, pero el fine-tuning podria haber reducido esa cobertura.
- Contexto: no se especifica si se mantiene la ventana de 128.000 tokens del modelo base; el ajuste fino con batch pequeno podria no haber explotado contextos largos.
- Uso en produccion: no recomendado sin una evaluacion previa propia; se trata de un artefacto de investigacion con cero adopcion publica.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2500.5248
- Repositorio de entrenamiento (mencionado en la model card): https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
