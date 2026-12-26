# RogueWeights/loom-cartridges-qwen4-q4

## Resumen

`RogueWeights/loom-cartridges-qwen4-q4` es un repositorio de "cartuchos" de conocimiento y habilidades para el framework Loom, publicado por RogueWeights bajo licencia Apache 2.0. No es un modelo base entrenado desde cero, sino un paquete de pesos MoE podados y empaquetados en formato Q4 safetensors que actuan como modulos de conocimiento insertables sobre modelos anfitriones mediante un mecanismo de gating nativo del framework Loom.

El repositorio contiene diez cartuchos de 906 MB cada uno (18,1 GB totales), con `k=512` enrutadores activos y el 94,4 % de los expertos enrutados del modelo donante eliminados. Segun la model card, el sistema permite intercambiar un cartucho en 145 ms en frio, combinar varios cartuchos de forma asociativa sin promediar pesos y transportar los modulos entre familias distintas de modelos (`OLMo-2-1B`, `Gemma-3-1B`, `SmolLM3-3B`).

Su relevancia practica radica en la idea de desacoplar conocimiento especializado del modelo base en Apple Silicon, evitando reentrenar el modelo anfitrion y reduciendo la huella de almacenamiento por modulo a menos de 1 GB en Q4. El repo se publico el 26 de diciembre de 2026 y no presenta descargas ni likes en el momento de redactar esta ficha, por lo que conviene tratarlo como material experimental y verificable por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE podada sobre modelo donante (formato "knowledge cartridge" del framework Loom); arquitectura base del donante no disponible |
| Parametros totales | No disponible por cartucho; `k=512` enrutadores activos y 94,4 % de expertos enrutados eliminados |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (formato `safetensors`); no se detallan variantes adicionales |
| Idiomas soportados | No disponible (el catalogo lista cartuchos de lenguas como suajili, fines, coreano, japones, pero no declara un conjunto de idiomas del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizado Q4, gestionado por la libreria `mlx` |

## Arquitectura y entrenamiento

Cada cartucho es una porcion de red de expertos MoE derivada de un modelo donante (`qwen4` en el identificador del repo, aunque la model card cita `OLMo-2-1B`, `Gemma-3-1B` y `SmolLM3-3B` como modelos anfitriones compatibles). El proceso de construccion, segun el autor, no emplea destilacion ni ajuste fino (fine-tuning) del modelo anfitrion: se extraen y reempaquetan expertos enrutados, eliminando el 94,4 % de ellos y manteniendo un nucleo `k=512`. El gating nativo de Loom aplica el cartucho mediante enmascarado en cero ("Zero-Masked"), lo que permite carga y descarga en tiempo de ejecucion.

La model card afirma un tiempo de intercambio en frio de 145 ms, apilamiento asociativo (union de subconjuntos `A ∪ B ∪ ...` sin promedio de pesos) y portabilidad entre familias de modelos sin recolectar de nuevo los expertos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO; para modelos base como los anfitriones citados, esta informacion tampoco esta disponible en la ficha.

## Capacidades

- Generacion de texto condicionada por el cartucho cargado: el conocimiento o la habilidad cambia segun el modulo activo.
- Habilidades cubiertas por el catalogo de cartuchos: vocabulario multilingue (suajili, fines, hangul coreano, kanji japones), programacion (Rust de sistemas, patrones SQL, CLI de Python y Unix), teoria musical y matematicas (hexadecimal/binario, multiplicacion 2x2 de dificultad alta).
- Apilamiento de varios cartuchos para combinar dominios sin reentrenar el modelo anfitrion.
- Intercambio dinamico de cartuchos en caliente con 145 ms declarados.
- Soporte de controles aleatorios disjuntos (`.ctrl`) para falsificar resultados en vivo.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Asistencia multilingue en moviles Apple Silicon: cargar el cartucho de suajili o fines sobre un modelo de 1B eleva la precision declarada del 4,2 % y 12,5 % al 87,5 % y 91,7 % respectivamente, con 906 MB por cartucho, lo que permite desplegar lenguas poco representadas sin reentrenar el modelo base.
- Generacion de codigo Rust en entornos de desarrollo locales: el cartucho `rust_systems` sube la metrica declarada del 25 % al 66,7 % como cartucho unico y al 87,5 % apilado, util en pipelines de CI o asistentes de IDE ejecutados en portatiles.
- Automatizacion de shell y CLI de Python: `python_unix_cli` alcanza el 95,8 % (tanto individual como apilado) frente al 83,3 % sin cartucho, adecuado para agentes de terminal y generacion de scripts con validacion rapida.
- Aprendizaje y asistencia de SQL: `sql_patterns` mejora del 50 % al 87,5 % apilado, util para autocompletado y revision de consultas en herramientas de BI o editores locales.
- Educacion en teoria musical y cursos interactivos: `music_theory` pasa del 16,7 % al 83,3 % apilado, apropiado para tutores offline de armonia y ejercicios de armonia tonal.
- Evaluacion y falsificacion rapida de afirmaciones: cada cartucho viene emparejado con un control aleatorio disjunto (`.ctrl`) cuyos resultados son 0 % en la mayoria de las filas, lo que permite a un investigador comprobar en minutos si la mejora proviene de la habilidad cargada o de artefactos de evaluacion.
- Sustitucion de componentes en produccion: el intercambio en 145 ms permite rotar capacidades especializadas en un mismo host sin reiniciar el servicio ni mantener cargados varios pesos del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor con `OLMo-2-1B` + `LoomCore v1.1 Lite` (35B descargados en cero) y cartuchos Q4 de 906 MB:

| Cartucho | Categoria | Sin cartucho (1B) | +Loom individual | +Loom apilado | Control aleatorio disjunto |
|---|---|---:|---:|---:|---:|
| `swahili_vocab` | Idioma | 4,2 % | 87,5 % | 79,2 % | 0,0 % |
| `finnish_vocab` | Idioma | 12,5 % | 91,7 % | 83,3 % | 0,0 % |
| `korean_hangul` | Idioma | 29,2 % | 91,7 % | 91,7 % | 0,0 % |
| `japanese_kanji` | Idioma | 66,7 % | 87,5 % | 91,7 % | 37,5 % |
| `rust_systems` | Codigo | 25,0 % | 66,7 % | 87,5 % | 4,2 % |
| `music_theory` | Artes | 16,7 % | 75,0 % | 83,3 % | 0,0 % |
| `hex_binary_math` | STEM | 20,8 % | 79,2 % | 79,2 % | 16,7 % |
| `sql_patterns` | Codigo | 50,0 % | 70,8 % | 87,5 % | 12,5 % |
| `python_unix_cli` | Codigo | 83,3 % | 95,8 % | 95,8 % | 4,2 % |
| `hard_mult_2x2` | STEM | 58,3 % | 100,0 % | 100,0 % | 25,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que las metricas verificadas y los prompts estan en `catalog.json`.

## Requisitos de hardware

- VRAM/unified memory por cartucho: 906 MB en Q4 segun el autor; el repo completo ocupa 18,1 GB, por lo que cargar los diez cartuchos a la vez requiere al menos unos 18 GB de memoria libre ademas del modelo anfitrion.
- Plataforma: libreria `mlx`, orientada a Apple Silicon (chips M1 en adelante). No se documenta soporte CUDA.
- GPU/equipos recomendados: no disponible en la informacion proporcionada. El modelo anfitrion citado (`OLMo-2-1B`) sugiere que puede ejecutarse en Mac con 16 GB de memoria unificada o mas, pero el autor no da cifras minimas.
- Cabe en GPU de consumo: compatible con macOS/Apple Silicon por construccion; no se indica compatibilidad con GPUs NVIDIA o AMD.
- Opciones de despliegue: `pip install "rogueweights-loom[mlx] @ git+https://github.com/rogueweights/loom.git"`, `loom pull --bundle chimera`, `loom console --demo`; vLLM, llama.cpp, Ollama o TGI no estan documentados.
- Latencia y throughput: 145 ms de intercambio de cartucho en frio declarado; throughput de tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RogueWeights/loom-cartridges-qwen4-q4` | 906 MB Q4 por cartucho, `k=512`, 94,4 % de expertos eliminados | No disponible | Metricas internas por cartucho (tabla superior) | Apache 2.0 | Hugging Face + repo `rogueweights/loom` |
| LoRA de rango bajo sobre el mismo anfitrion | Decenas de MB por adaptador | Igual que el modelo base | No disponible | Depende del anfitrion | Estandar en PEFT |
| Modelo base `OLMo-2-1B` | 1B | No disponible | Referencia sin cartucho en la tabla superior | Apache 2.0 | Hugging Face |
| Modelo base `SmolLM3-3B` | 3B | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoria no puede completarse con datos publicados: el autor no reporta cabeceras frente a LoRA, adaptadores MoE o modelos especializados como Whisper/Codestral-like de codigo. Las cifras de la tabla de benchmarks son del propio autor y no cuentan con replicacion independiente.

## Limitaciones y advertencias

- No hay resultados de benchmarks independientes ni pares revisados; las cifras provienen exclusivamente de la model card del autor.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha y se creo el 26 de diciembre de 2026, por lo que la madurez y el mantenimiento son inciertos.
- La card menciona el identificador `qwen4` pero cita `OLMo-2-1B`, `Gemma-3-1B` y `SmolLM3-3B` como anfitriones; no queda claro que modelo actua como donante de los expertos en cada cartucho, lo que complica validar la reproducibilidad.
- La portabilidad declarada entre familias ("sin re-harvesting") no se acompana de trazas de evaluacion por familia; solo se muestra la tabla sobre `OLMo-2-1B`.
- El apilamiento puede degradar resultados respecto al cartucho individual en varios casos (por ejemplo, `swahili_vocab` 87,5 % individual frente a 79,2 % apilado; `finnish_vocab` 91,7 % frente a 83,3 %), de modo que el apilamiento no es monotonico.
- Los controles aleatorios no son nulos en todos los casos, `japanese_kanji` marca 37,5 % y `hard_mult_2x2` un 25 %, por lo que las mejoras deben interpretarse con cautela en esas filas.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al tratarse de modulos de conocimiento extraidos de un donante, es esperable heredar los sesgos del modelo original, pero no hay documentacion al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el framework Loom y el modelo anfitrion tienen sus propias condiciones que deben revisarse antes de produccion.
- Entorno de ejecucion limitado: la libreria es `mlx` y las etiquetas apuntan a Apple Silicon, lo que excluye temporalmente despliegues en CUDA sin trabajo adicional.
- El contexto maximo, el prompt recomendado y las limitaciones por idioma del modelo base no estan documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RogueWeights/loom-cartridges-qwen4-q4
- Repo del framework Loom: https://github.com/rogueweights/loom
- Paquete PyPI/instalacion citado: `rogueweights-loom[mlx] @ git+https://github.com/rogueweights/loom.git`
- `catalog.json` referenciado en la model card para metadatos, prompts y metricas verificadas (ruta dentro del repo, no se proporciona URL directa)
- No se proporcionan enlaces a papers, blogs, demos ni a la coleccion `chimera` citada por el autor.
