# SimSimDanDan/qwen3.5-4b-makie-lab

## Resumen

Qwen3.5-4B for Makie Lab es una exportacion especializada del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el desarrollador SimSimDanDan para su uso dentro de Makie Lab, un entorno de visualizacion cientifica interactiva basado en WebGPU y en el ecosistema Julia (Whisk.jl). No se trata de un modelo entrenado desde cero, sino de una adaptacion del modelo base con pesos cuantizados en Q4_K y un prefijo de sistema precomputado de 8.500 tokens que contiene una guia de referencia (cheatsheet) de Makie y una referencia de graficos y atributos generada a partir de las docstrings de Makie.

El objetivo del proyecto es permitir la generacion de codigo y asistencia sobre la API de Makie directamente en el navegador, sin necesidad de servidores de inferencia dedicados. Para ello, los pesos se empaquetan en dos ficheros de rangos de bytes que el navegador descarga bajo demanda y verifica mediante SHA-256 por fragmento, junto con manifiestos de grafo para subgrupos de 32, 64 y 128 lanes, WGSL precompilado y el tokenizador.

La relevancia de esta ficha es acotada: el modelo tiene cero descargas y cero likes en el momento de la consulta, y su interes esta en el enfoque de despliegue (inferencia WebGPU en el navegador con cuantizacion Q4_K y prompt de sistema precomputado), no en mejoras de capacidad respecto al modelo base. La informacion disponible sobre arquitectura, entrenamiento y benchmarks del modelo base Qwen3.5-4B no se detalla en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B; la model card no la detalla) |
| Parametros totales | no disponible (el nombre indica 4B, sin confirmacion en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el prefijo de sistema precomputado ocupa 8.500 tokens) |
| Tipos de cuantizacion | Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos del modelo); MIT para la referencia generada de docstrings de Makie |
| Formato de pesos | paquetes de rangos de bytes (byte-range packs) en `browser-assets.tar.gz`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-4B ni detalla el proceso de entrenamiento, los datos utilizados ni si hubo fases de RLHF o DPO. Lo unico documentado es el proceso de adaptacion: se parte de Qwen3.5-4B, se cuantiza a Q4_K y se empaqueta para inferencia en navegador mediante WebGPU. Los pesos se distribuyen en dos ficheros de rangos de bytes compartidos por tres grafos de computo (subgrupos de 32, 64 y 128 lanes), con WGSL precompilado y verificacion criptografica por fragmento en el cliente.

La innovacion tecnica destacable es el precomputado del estado correspondiente a un prompt de sistema de 8.500 tokens. Ese prefijo combina una guia de Makie escrita especificamente para el modelo y una referencia de graficos y atributos derivada de las docstrings de Makie. Al precomputar el estado de ese prefijo, se evita recalcularlo en cada peticion, lo que reduce la latencia en el navegador. No se indican detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones del modelo base.

## Capacidades

- Generacion de texto orientada a la asistencia sobre la API de Makie y el ecosistema Julia.
- Generacion de codigo de visualizacion: construccion de graficos, seleccion de atributos y ajuste de plots a partir de lenguaje natural.
- Consulta de referencia integrada: el prefijo precomputado incluye una cheatsheet de Makie y una referencia de atributos generada desde docstrings.
- Inferencia en navegador mediante WebGPU, sin backend de servidor.
- Verificacion de integridad de pesos por SHA-256 en el cliente.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de visualizacion en el navegador: el modelo genera codigo Makie a partir de descripciones en lenguaje natural dentro de Makie Lab, apoyandose en el prefijo de 8.500 tokens con la referencia de la API para reducir errores de nombres de funciones y atributos.
- Exploracion interactiva de datos en Julia: un investigador puede pedir transformaciones de un grafico existente (cambiar escalas, anadir capas, ajustar ejes) y recibir codigo listo para ejecutar en el cuaderno.
- Educacion y onboarding de Makie: el modelo actua como tutor integrado que responde dudas sobre plots y atributos usando la referencia generada desde docstrings, sin salir del entorno.
- Prototipado rapido de figuras para publicacion: generacion de plantillas de graficos con estilos consistentes que el usuario ajusta despues manualmente.
- Despliegue sin infraestructura: equipos que necesitan asistencia de codigo en entornos sin GPU de servidor pueden usar la inferencia WebGPU en el cliente, con los pesos descargados bajo demanda.
- Integracion en herramientas de documentacion: el prefijo precomputado permite reutilizar el mismo estado para responder consultas repetidas sobre la API sin recalcular el contexto completo en cada peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,0 GB y los pesos estan cuantizados en Q4_K, lo que sugiere un consumo en el orden de pocos GB, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el diseno apunta a ejecucion en navegador mediante WebGPU, por lo que depende de la GPU del cliente y del soporte de WebGPU del navegador; no se detallan modelos concretos.
- Opciones de despliegue: WebGPU en navegador a traves de Makie Lab y Whisk.jl; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica indicacion es que el estado del prompt de sistema de 8.500 tokens esta precomputado para evitar recalculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SimSimDanDan/qwen3.5-4b-makie-lab | no disponible (nombre indica 4B) | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Exportacion Q4_K para WebGPU con prompt de sistema precomputado |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) | Modelo original sin adaptacion a Makie Lab |
| Otras alternativas de 4B para generacion de codigo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks ni especificaciones de alternativas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta orientado a Makie Lab y su prefijo de sistema contiene una referencia concreta de Makie; su utilidad fuera de ese dominio no esta documentada.
- Sin validacion externa: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en produccion ni evaluaciones publicadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en generacion de codigo de API, el riesgo de inventar funciones o atributos de Makie es relevante y debe verificarse la salida.
- Idiomas: no se especifican los idiomas soportados, por lo que no se garantiza un comportamiento correcto en castellano.
- Dependencia de WebGPU: la inferencia en navegador requiere soporte de WebGPU en el cliente, lo que excluye navegadores y dispositivos sin esa capacidad.
- Licencia: los pesos son Apache-2.0, pero la referencia generada desde docstrings de Makie esta cubierta por la licencia MIT incluida; conviene revisar ambas al redistribuir.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos conocidos del modelo base ni de esta exportacion.
- Formato no estandar: los pesos se distribuyen como paquetes de rangos de bytes, no como safetensors o GGUF, lo que limita su uso fuera del pipeline de Makie Lab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimSimDanDan/qwen3.5-4b-makie-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Makie Lab (Whisk.jl): https://simondanisch.github.io/Whisk.jl/makie-lab/
- Ejemplos y cheatsheet de Makie en Whisk.jl: https://github.com/SimonDanisch/Whisk.jl/tree/main/examples/makie-lab
