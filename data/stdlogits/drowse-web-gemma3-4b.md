# stdlogits/drowse-web-gemma3-4b

## Resumen

`stdlogits/drowse-web-gemma3-4b` es un artefacto de navegador derivado de `unsloth/gemma-3-4b-it`, preparado por stdlogits para su uso en drowse.ai, una aplicacion que ejecuta el modelo en el dispositivo del usuario mediante WebGPU e inspecciona y dirige su generacion en tiempo real. No es un checkpoint de Transformers, sino un paquete con pesos cuantizados, tokenizador y un "core geometry pack" (estadisticas neutras y variedades de conceptos por contexto) que permite leer y manipular representaciones internas durante la inferencia.

El modelo conserva la arquitectura Gemma 3 de 4 mil millones de parametros en su variante instruct, pero se distribuye en cuantizacion 4 bits con computo en float32 (`q4f32_1`, la cuantizacion 4-bit de MLC LLM) y con dos longitudes de contexto precompiladas: 2048 y 4096 tokens. El motor de ejecucion es melatonin, el motor WebGPU de drowse.

Su relevancia radica en que combina un modelo de chat pequeno y desplegable en navegador con herramientas de interpretabilidad (lentes R y S, unidades y caracteristicas de Gemma Scope, alojadas en un repositorio hermano), lo que lo hace util para investigacion aplicada sobre control y lectura de modelos en entornos cliente, sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, derivado de unsloth/gemma-3-4b-it) |
| Parametros totales | 4B (segun el modelo base Gemma 3 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes compiladas) |
| Tipos de cuantizacion | `q4f32_1`: pesos 4-bit, computo float32 (MLC LLM) |
| Idiomas soportados | No disponible |
| Licencia | `other` / `mixed-artifact-licenses` (ver LICENSES.md) |
| Formato de pesos | Artefactos MLC LLM para WebGPU (no safetensors/GGUF); libreria `mlc-llm` |
| Tamano del repositorio | 2.6 GB |
| Motor de ejecucion | melatonin (WebGPU) |
| Repositorio de instrumentos | stdlogits/drowse-web-gemma3-4b-instruments (lentes R y S, unidades, Gemma Scope) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de `unsloth/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3 de Google, en su version instruct de 4B parametros. stdlogits no ha reentrenado el modelo: ha tomado los pesos del checkpoint de Unsloth (revision fijada `bf46152c47f5dd20b896357cb51abc4c03b8ee8c`), los ha cuantizado a 4 bits con MLC LLM (`q4f32_1`) y los ha empaquetado para lectura directa por melatonin, el motor WebGPU de drowse.

La innovacion principal no esta en el entrenamiento sino en el empaquetado de interpretabilidad: el repositorio incluye un "core geometry pack" con estadisticas neutras y variedades de conceptos por contexto, ajustadas en melatonin mediante el script `webui/scripts/build-hosted-whitener.mjs` del proyecto `stdlogits/drowse.ai`, con digests listados en `hosted-pack-artifacts.json`. Las lentes R y S, las unidades y las caracteristicas de Gemma Scope se distribuyen en el repositorio hermano de instrumentos. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO; esa informacion corresponde al modelo base Gemma 3 y no se detalla en esta ficha.

## Capacidades

- Generacion de texto conversacional en modo chat, heredada de Gemma 3 4B instruct.
- Lectura y direccion de representaciones internas durante la generacion (lentes R y S, unidades, caracteristicas de Gemma Scope), orientada a interpretabilidad.
- Ejecucion en navegador mediante WebGPU, sin servidor, a traves de drowse.ai.
- Contexto de 2048 o 4096 tokens segun la variante compilada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de interpretabilidad en cliente: cargar el modelo en drowse.ai y usar las lentes R y S y las variedades de conceptos para inspeccionar como se activan representaciones internas durante una generacion, sin enviar datos a un servidor.
- Experimentos de direccion de comportamiento (steering): aplicar las variedades de conceptos del core geometry pack para modular la respuesta del modelo en tiempo real y estudiar el efecto de intervenciones sobre la activacion.
- Demos educativas de mecanistica de transformers: ejecutar un modelo de 4B en el navegador con visualizacion de unidades y caracteristicas, util en docencia y divulgacion.
- Prototipado de aplicaciones de chat privadas: usar el modelo como chat local con contexto de 2048-4096 tokens para pruebas de UX donde la privacidad del dato en cliente es requisito.
- Evaluacion de cuantizacion 4-bit en WebGPU: comparar la calidad de `q4f32_1` frente al modelo base en tareas de chat para medir el impacto de la cuantizacion en un entorno de navegador.
- Analisis de caracteristicas de Gemma Scope: cruzar las caracteristicas del repositorio de instrumentos con activaciones del modelo para estudiar conceptos especificos en un checkpoint cuantizado.
- Integracion en pipelines de investigacion reproducibles: el catalogo de drowse.ai fija cada descarga a una revision inmutable y verifica SHA-256 de cada fichero, lo que facilita reproducir experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2.6 GB; con pesos 4-bit y computo float32 se espera un uso de memoria en el rango de 2-3 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. El requisito real es un navegador con soporte WebGPU; no se especifican modelos de GPU.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: drowse.ai (catalogo con verificacion SHA-256) y el motor melatonin; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint de Transformers ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-4b | 4B | 2048 / 4096 | 4-bit (`q4f32_1`) | mixed-artifact-licenses | WebGPU via drowse.ai |
| unsloth/gemma-3-4b-it | 4B | No disponible | No disponible | Gemma (segun modelo base) | Hugging Face, Transformers |
| Gemma 3 4B IT (Google) | 4B | No disponible | No disponible | Gemma Terms of Use | Hugging Face, amplio ecosistema |

La diferencia clave frente a los modelos base es el empaquetado para WebGPU con instrumentos de interpretabilidad; en parametros y contexto compilado, el modelo es equivalente a Gemma 3 4B IT, con la salvedad de la cuantizacion 4-bit y del limite de contexto reducido a 2048/4096 tokens.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no se puede cargar con `AutoModelForCausalLM` ni con librerias habituales; solo funciona con el motor melatonin a traves de drowse.ai.
- La cuantizacion 4-bit puede degradar la calidad respecto al modelo base de 4B en tareas de razonamiento y codigo; no hay benchmarks publicados que lo cuantifiquen.
- El contexto maximo es de 4096 tokens, inferior al contexto nativo de Gemma 3, lo que limita conversaciones largas y documentos extensos.
- La licencia es `mixed-artifact-licenses` y se aplica por componente (pesos, tokenizador, core geometry pack); es obligatorio revisar LICENSES.md antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a un modelo de 4B; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingue depende del modelo base y no esta verificada aqui.
- El proyecto depende de WebGPU y del navegador del usuario; el rendimiento varia segun el hardware cliente y no hay cifras de latencia publicadas.
- Repositorio con muy baja adopcion (13 descargas, 0 likes) y creado en 2026; no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-4b
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments
- Modelo base en Unsloth: https://huggingface.co/unsloth/gemma-3-4b-it/tree/bf46152c47f5dd20b896357cb51abc4c03b8ee8c
- Licencias: https://huggingface.co/stdlogits/drowse-web-gemma3-4b/blob/main/LICENSES.md
- Motor melatonin: https://github.com/stdlogits/melatonin
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Proyecto drowse: https://github.com/stdlogits/drowse
