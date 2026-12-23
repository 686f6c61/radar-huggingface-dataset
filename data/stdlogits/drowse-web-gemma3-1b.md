# stdlogits/drowse-web-gemma3-1b

## Resumen

`stdlogits/drowse-web-gemma3-1b` es una distribucion de Gemma 3 1B instruido, cuantizado en 4 bits y empaquetado especificamente para ejecutarse en el navegador mediante WebGPU. Lo publica el proyecto stdlogits como artefacto de su aplicacion drowse.ai, que no solo ejecuta el modelo en el dispositivo: tambien lee y dirige sus estados internos durante la generacion, orientado a interpretabilidad y control del proceso de decodificacion. El modelo base es `unsloth/gemma-3-1b-it`, un Gemma 3 de 1.000 millones de parametros en su variante conversacional.

El repositorio contiene los pesos cuantizados (`q4f32_1`: pesos de 4 bits con computo en float32), el tokenizador y un "core geometry pack" con estadisticas neutras y variedades conceptuales por defecto para cada contexto. Los instrumentos adicionales (lentes R, lentes S, paquetes de unidades y caracteristicas Gemma Scope) se publican en un repositorio separado, `stdlogits/drowse-web-gemma3-1b-instruments`.

Su relevancia es acotada pero tecnica: no es un checkpoint estandar de Transformers, sino un artefacto pensado para el motor WebGPU `melatonin` y consumido a traves del catalogo de drowse.ai, que fija cada descarga a una revision inmutable y verifica el SHA-256 de cada fichero. El tamano del repositorio es de 1,3 GB y el modelo tiene solo 4 descargas registradas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B, variante instruida); no se detallan mas especificaciones de la arquitectura en la informacion disponible |
| Parametros totales | 1.000 millones (modelo base Gemma 3 1B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes empaquetadas) |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits con computo en float32 (cuantizacion de MLC LLM) |
| Idiomas soportados | no disponible en la ficha del repositorio (heredados del modelo base Gemma 3) |
| Licencia | `mixed-artifact-licenses` (licencias por componente, ver LICENSES.md); la licencia del modelo base es la de Gemma 3 |
| Formato de pesos | Artefacto MLC LLM para el motor WebGPU `melatonin` (no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 4 bits de `unsloth/gemma-3-1b-it`, realizada con el pipeline de MLC LLM y consumida tal cual por el motor WebGPU `melatonin`. No se aportan datos sobre el entrenamiento del modelo base en esta ficha: numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La innovacion propia del repositorio no esta en el entrenamiento, sino en el empaquetado para interpretabilidad: un "core geometry pack" con estadisticas neutras y variedades conceptuales por defecto para cada contexto, ajustadas en `melatonin` mediante el script `webui/scripts/build-hosted-whitener.mjs` del repositorio `stdlogits/drowse.ai`, con un manifiesto `hosted-pack-artifacts.json` que lista los ficheros y sus digests.

El proposito del empaquetado es permitir que la aplicacion lea y dirija el modelo mientras genera, en lugar de tratarlo como una caja negra. Los instrumentos de interpretabilidad (lentes R, lentes S, paquetes de unidades y caracteristicas Gemma Scope) se distribuyen aparte en `stdlogits/drowse-web-gemma3-1b-instruments`. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno, heredada de Gemma 3 1B instruido.
- Ejecucion local en el navegador mediante WebGPU, sin necesidad de servidor de inferencia.
- Lectura y direccion de estados internos durante la generacion: el modelo expone su geometria (estadisticas neutras y variedades conceptuales) para su analisis y control en tiempo de ejecucion.
- Soporte de dos longitudes de contexto empaquetadas: 2048 y 4096 tokens.
- Capacidades multilingues: no disponibles en la informacion del repositorio; dependen del modelo base.
- Tool calling, function calling, agentes, vision, audio y modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Interpretabilidad en el navegador: un investigador puede cargar el modelo y sus instrumentos en una pagina web y observar como evolucionan las activaciones o las variedades conceptuales token a token, sin montar infraestructura de servidor ni GPU dedicada.
- Direccion de la generacion en tiempo real: la aplicacion puede leer el estado interno y aplicar intervenciones mientras el modelo escribe, util para experimentos de control de estilo, tono o tema en un chat local.
- Demostraciones educativas de mecanistica: al ejecutarse integramente en WebGPU con un modelo de 1B, sirve para explicar conceptos de interpretabilidad en charlas o talleres sin depender de un cluster.
- Chat local con privacidad por diseno: al no salir los datos del dispositivo, encaja en escenarios donde el texto del usuario no debe transmitirse a un servidor, con la ventana de 2048 o 4096 tokens como limite.
- Prototipado de interfaces de analisis de modelos: el core geometry pack y los paquetes de instrumentos permiten construir visores de activaciones o exploradores de conceptos sobre el modelo ya cuantizado.
- Evaluacion de cuantizacion 4-bit en WebGPU: el artefacto `q4f32_1` permite medir en el propio navegador la calidad y la latencia de Gemma 3 1B cuantizado, comparando las variantes de contexto de 2048 y 4096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador con WebGPU: el modelo se ejecuta en el dispositivo, por lo que se necesita un navegador con soporte WebGPU (Chrome, Edge u otros basados en Chromium con WebGPU habilitado).
- VRAM estimada: no se indica en el repositorio. El tamano total del repo es de 1,3 GB y los pesos son de 4 bits con computo en float32; la memoria efectiva depende de la implementacion de `melatonin` y del contexto (2048 o 4096 tokens), datos no publicados.
- GPU recomendadas: no disponible. Al ser un modelo de 1B en 4 bits, es razonable esperar que quepa en GPU de consumo integradas o dedicadas con WebGPU, pero el autor no publica una lista de GPU soportadas.
- Opciones de despliegue: exclusivamente el motor WebGPU `melatonin` a traves de drowse.ai. No es un checkpoint de Transformers, por lo que no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-1b | 1B (4 bits) | 2048 / 4096 | Artefacto MLC LLM para WebGPU | mixed-artifact-licenses | Solo via drowse.ai |
| unsloth/gemma-3-1b-it | 1B | No disponible en la ficha | Checkpoint de Transformers | Licencia Gemma 3 | Hugging Face |
| Gemma 3 1B IT (original) | 1B | No disponible en la ficha | Checkpoint de Transformers | Licencia Gemma 3 | Hugging Face |

El modelo se distingue de los checkpoints de Gemma 3 1B en que no es un checkpoint de Transformers, sino un artefacto empaquetado para un motor WebGPU concreto con instrumentos de interpretabilidad asociados. No se dispone de datos de benchmarks para comparar rendimiento con las alternativas.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `AutoModelForCausalLM` ni con las herramientas habituales; debe instalarse a traves de drowse.ai, cuyo catalogo fija la revision y verifica el SHA-256 de cada fichero.
- Dependencia del motor `melatonin`: el formato de los pesos y del core geometry pack esta ligado a ese motor WebGPU, lo que limita su portabilidad a otros entornos.
- Ventana de contexto limitada a 2048 o 4096 tokens segun la variante, insuficiente para documentos largos o conversaciones extensas.
- La cuantizacion de 4 bits introduce perdida de calidad frente al modelo base en precision completa; no se publican evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion y sesgos: no se documentan en el repositorio; son los propios de un modelo de 1B instruido y deben evaluarse antes de un uso en produccion.
- Licencia por componentes (`mixed-artifact-licenses`): es necesario revisar LICENSES.md para conocer las restricciones de uso comercial de los pesos, el tokenizador y el core geometry pack, ademas de la licencia del modelo base Gemma 3.
- Adopcion muy baja: 4 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado mas alla de los repositorios del proyecto.
- Idiomas soportados no documentados en la ficha; no debe asumirse un rendimiento multilingue concreto sin verificarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-1b
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it/tree/5b11413a10db4e486ef16a20101fd028f8f2499c
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-1b/blob/main/LICENSES.md
- Aplicacion drowse.ai: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio de drowse.ai: https://github.com/stdlogits/drowse.ai
- Repositorio de drowse: https://github.com/stdlogits/drowse
