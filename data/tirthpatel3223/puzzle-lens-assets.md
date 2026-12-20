# TirthPatel3223/puzzle-lens-assets

## Resumen

`TirthPatel3223/puzzle-lens-assets` es un repositorio de artefactos (assets) para la web Puzzle Lens, no un modelo de lenguaje generativo. Contiene las redes neuronales en formato ONNX que el sitio web descarga cuando un visitante pulsa el botón "Download the networks" en la página de un puzle: por un lado, las redes del escáner (`locator.onnx`, `reader.onnx` y su versión cuantizada a 8 bits `reader.int8.onnx`); por otro, las tablas exactas de cada solver (`solver.json`, `solver.bin`) y sus Q-networks en ONNX, tanto en coma flotante como en 8 bits.

El repositorio pertenece al usuario TirthPatel3223, tiene un tamaño aproximado de 0,3 GB, licencia `other` y etiqueta `onnx`. El código fuente del proyecto está en el repositorio GitHub `github.com/TirthPatel3223/puzzle-lens`, y el sitio fija un commit concreto de este repositorio de assets en `web/assets.json`, donde se listan tamaños y hashes SHA-256 de cada fichero para garantizar integridad.

Por su naturaleza, no se trata de un modelo con arquitectura de transformer ni con parámetros o contexto en el sentido habitual de los LLM: es un paquete de pesos y tablas para tareas de visión (localización y lectura de puzles) y de resolución de puzles mediante Q-networks. La información pública disponible es muy escasa y no detalla arquitecturas, tamaños de parámetros ni métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (redes ONNX para localización, lectura y Q-networks; no se especifica el tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | 8 bits (ficheros `reader.int8.onnx` y Q-networks en 8 bits) y coma flotante (versiones float de las Q-networks) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | ONNX (`.onnx`), más tablas en JSON y binario (`solver.json`, `solver.bin`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de las redes: la model card solo indica que el repositorio contiene las redes del escáner (`locator.onnx`, `reader.onnx`, `reader.int8.onnx`) y las Q-networks de cada solver (en float y 8 bits), junto con las tablas exactas del solver. No se especifica si son CNN, redes fully-connected, redes con atención u otra familia, ni el número de capas o parámetros.

Tampoco hay datos sobre el entrenamiento: ni número de tokens o muestras, ni composición del dataset, ni si se empleó refuerzo, destilación o cuantización posterior al entrenamiento (aunque la existencia de variantes `int8` sugiere un paso de cuantización a 8 bits). La presencia de Q-networks apunta a un esquema de aprendizaje por refuerzo o de aproximación de funciones de valor para resolver puzles, pero no se detalla el algoritmo ni el entorno de entrenamiento.

## Capacidades

- Localización de puzles en imágenes mediante la red `locator.onnx`.
- Lectura de la información del puzle mediante `reader.onnx` (y su variante cuantizada `reader.int8.onnx`).
- Resolución de puzles mediante Q-networks por cada identificador de puzle (`solver/<puzzle id>/`).
- Ejecución de inferencia en el navegador o en cliente mediante ONNX, dado el formato de los ficheros.
- Verificación de integridad de los assets por SHA-256 a través de `web/assets.json`.
- No hay evidencia de soporte de generación de texto, tool calling, agentes, capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Aplicación web de resolución de puzles: el sitio Puzzle Lens descarga bajo demanda las redes y tablas del puzle seleccionado, de modo que el usuario puede escanear una imagen del puzle y obtener la solución en el navegador. La cuantización a 8 bits reduce el tamaño de descarga (el repo completo ocupa 0,3 GB).
- Escaneo de puzles desde cámara o galería: `locator.onnx` localiza la cuadrícula del puzle en la imagen y `reader.onnx` extrae las pistas o el estado inicial; es adecuado porque separa detección y lectura en dos etapas ONNX independientes.
- Ejecución offline en cliente: al ser ficheros ONNX, pueden cargarse con ONNX Runtime Web o en escritorio sin depender de un servidor de inferencia.
- Distribución reproducible de assets: el pin de commit y los hashes SHA-256 en `web/assets.json` permiten auditar qué versión exacta de cada red y tabla se sirve a los usuarios.
- Solver de puzles con política aprendida: las Q-networks por puzle permiten seleccionar acciones de resolución sin búsqueda exhaustiva, útil para puzles con espacios de estado grandes.
- Integración en pipelines de verificación de integridad: un sistema de build puede comprobar los hashes de `solver.json`, `solver.bin` y los `.onnx` antes de desplegar el sitio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamaño de cada red ONNX, que no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; el tamaño total del repositorio (0,3 GB) sugiere que las redes individuales son pequeñas, pero no hay confirmación.
- Opciones de despliegue: ONNX Runtime (web y nativo); no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y el repositorio no es un modelo de lenguaje sino un paquete de assets ONNX para una aplicación concreta de puzles.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, generación de texto ni contexto conversacional.
- La licencia es `other`, sin texto de licencia en la model card; es necesario consultar el repositorio GitHub para conocer las condiciones exactas de uso comercial o redistribución.
- La información pública es mínima: no hay detalles de arquitectura, parámetros, entrenamiento ni evaluación, lo que dificulta valorar calidad o robustez.
- Las redes están especializadas por puzle (`solver/<puzzle id>/`): no generalizan a puzles no incluidos en el repositorio.
- El repositorio se actualiza (creado y actualizado el 2026-12-20) y el sitio fija un commit concreto; usar una versión distinta a la fijada puede romper la compatibilidad con el frontend.
- No se especifican sesgos ni riesgos de alucinación porque no hay componente generativo de texto; el riesgo principal es de precisión en la localización y lectura de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TirthPatel3223/puzzle-lens-assets
- Sitio web: https://puzzle-lens.vercel.app
- Código fuente: https://github.com/TirthPatel3223/puzzle-lens
