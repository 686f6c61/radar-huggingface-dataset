# RachelForster/shinsekai-portable

## Resumen

`RachelForster/shinsekai-portable` es un repositorio de pesos publicado en Hugging Face por la autora RachelForster, con un tamano total de 36,1 GB y licencia Polyform Strict 1.0.0. La model card asociada es practicamente vacia: unicamente declara los metadatos de licencia, sin descripcion del modelo, arquitectura, datos de entrenamiento ni capacidades. El pipeline no esta declarado y los idiomas soportados no estan disponibles.

Por el volumen del repositorio (36,1 GB) y el sufijo "portable" del nombre, es plausible que se trate de un checkpoint de un modelo de lenguaje de escala media (del orden de decenas de miles de millones de parametros en precision completa o bf16), pero no hay informacion publicada que permita confirmarlo. El modelo no registra descargas ni likes en el momento de la consulta (0 y 0 respectivamente), lo que indica que se trata de un lanzamiento sin traccion ni validacion comunitaria.

Su relevancia actual es limitada: sin documentacion tecnica, sin benchmarks y con una licencia restrictiva, no es un candidato recomendable para evaluacion en produccion sin un analisis previo de los pesos y del contrato de licencia. Esta ficha recoge toda la informacion disponible y marca explicitamente como no disponibles los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Polyform Strict 1.0.0 (identificador `other`, con enlace a LICENSE en el repositorio de GitHub de la autora) |
| Formato de pesos | no disponible (el repositorio ocupa 36,1 GB; no se especifica si safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos de Hugging Face. No hay datos sobre numero de capas, dimensiones de atencion, uso de Mixture of Experts, atencion lineal o arquitecturas hibridas.

Tampoco hay informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas destacables. El unico dato objetivo es el tamano del repositorio (36,1 GB), que sugiere pesos en precision alta o un checkpoint de escala media-grande, pero es una inferencia no confirmada por la autora.

## Capacidades

No hay informacion publicada sobre las capacidades del modelo. En concreto, no se puede confirmar:

- Generacion de texto, razonamiento, codigo o matematicas.
- Soporte de tool calling o function calling.
- Soporte de agentes o razonamiento multi-paso.
- Capacidades multilingues.
- Capacidades especiales como modo de razonamiento extendido (etiquetas think), vision o audio.

La ausencia de pipeline declarado impide incluso confirmar que sea un modelo de lenguaje; podria tratarse de otro tipo de artefacto (por ejemplo, pesos de un modelo multimodal o de un componente auxiliar).

## Casos de uso

Dado que no hay documentacion sobre arquitectura, capacidades ni contexto, no es posible recomendar casos de uso concretos con garantias. Los siguientes escenarios solo serian aplicables tras una evaluacion tecnica previa del checkpoint:

- Evaluacion interna de pesos: descargar el repositorio y inspeccionar los ficheros para determinar formato, configuracion y arquitectura antes de cualquier uso.
- Experimentacion en investigacion: usar el modelo como base para pruebas comparativas dentro de un entorno controlado, siempre que la licencia lo permita.
- Analisis de licencias: revisar el contrato Polyform Strict 1.0.0 para determinar si el uso previsto (comercial, interno o de investigacion) esta permitido.
- Reproduccion de resultados: si la autora publica documentacion posterior, emplear el checkpoint para reproducir sus experimentos.
- Integracion en pipelines de evaluacion automatizada: solo tras confirmar el formato de pesos y el pipeline real del modelo.
- Estudio de artefactos comunitarios: analizar el repositorio como ejemplo de publicacion sin model card para entender riesgos de trazabilidad en el ecosistema open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (36,1 GB) sugiere que la carga en precision completa o bf16 requeriria del orden de 36 GB de VRAM o mas, pero no hay confirmacion del formato de pesos ni del numero de parametros.
- GPU recomendadas: no disponible. Si se confirma un checkpoint de ese volumen, serian necesarias GPUs de centro de datos (A100 40/80 GB, H100) o configuraciones multi-GPU; en consumer GPU solo cabria con cuantizacion agresiva, no documentada.
- Cabe en consumer GPU: no confirmado; probablemente no en precision nativa.
- Opciones de despliegue: no disponible (no se especifica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Al no conocerse la arquitectura, el tamano en parametros ni las capacidades del modelo, no es posible identificar alternativas comparables de forma rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion de arquitectura, entrenamiento, datos ni capacidades, lo que impide evaluar sesgos, riesgos de alucinacion o limites de contexto.
- Idiomas no declarados: no se puede asumir soporte multilingue ni calidad en castellano.
- Licencia Polyform Strict 1.0.0: es una licencia restrictiva que limita el uso comercial y la redistribucion; debe revisarse el texto completo antes de cualquier despliegue.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso ni de calidad.
- Formato de pesos no especificado: 36,1 GB en el repositorio sin indicar safetensors, GGUF u otro formato; la carga puede requerir conversion previa.
- Riesgo de artefacto incompleto o experimental: el nombre "portable" y la falta de documentacion sugieren un lanzamiento no finalizado; no se recomienda su uso en produccion sin auditoria tecnica.
- Fecha de creacion futura en los metadatos (2026-12-02): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RachelForster/shinsekai-portable
- Licencia (GitHub de la autora): https://github.com/RachelForster/Shinsekai/blob/main/LICENSE
