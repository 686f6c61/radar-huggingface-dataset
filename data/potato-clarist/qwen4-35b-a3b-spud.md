# Potato-ClariST/Qwen4-35B-A3B-Spud

## Resumen

Qwen4-35B-A3B-Spud es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B (Qwen) publicado por el usuario Potato-ClariST, empaquetado en el formato propietario Spud para ejecutar inferencia local en Windows sobre GPUs AMD. No se trata de un modelo nuevo: el autor no modifica los pesos, solo los recodifica en una disposición de tensores optimizada para su motor Spud, y los acompaña de una tabla PLE (lookup table) separada en cuantizacion Q8_0.

La relevancia practica es acotada pero concreta: los paquetes evitan la conversion a GGUF y el runtime Spud (distribuido por separado en GitHub) actua como motor de inferencia alternativo sobre hardware AMD con soporte HIP 7, con resultados de velocidad publicados en una Radeon RX 9070 XT. De los datos de la model card se deduce que el modelo base es un MoE de 35.000 millones de parametros totales y 3.000 millones activos, con decodificacion a 101-103 tokens/s en la citada GPU.

El repositorio ocupa 67,1 GB y ofrece dos variantes cuantizadas: UD-IQ4_XS (42,36 GB de descarga total) y UD-Q4_K_XL (46,56 GB). El modelo esta estrictamente orientado a texto y no es cargable con loaders GGUF ni con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (tipo exacto no disponible en la informacion proporcionada) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (MoE, segun nombre del modelo base) |
| Longitud de contexto | No disponible en la model card; el autor publica mediciones a 8.185 y 32.731 tokens de entrada |
| Tipos de cuantizacion | UD-IQ4_XS (20,51 GB pesos + 21,85 GB PLE) y UD-Q4_K_XL (24,72 GB pesos + 21,85 GB PLE); tabla PLE en Q8_0 en ambas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Spud propietario: `.spud` (grafo, tokenizer y pesos principales) + `.spudple` (tabla PLE Q8) |

## Arquitectura y entrenamiento

El repositorio es un artefacto de cuantizacion y empaquetado, no un modelo entrenado desde cero. El modelo base Qwen4-35B-A3B es una mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. No se dispone de informacion sobre la composicion del dataset de entrenamiento original, el numero de tokens, ni sobre fases de RLHF o DPO.

La particularidad tecnica del paquete Spud es el almacenamiento separado de una tabla PLE (probablemente lookup table de embeddings por capa, segun la nomenclatura del autor) en un archivo `.spudple` independiente cuantizado en Q8_0, mientras que los pesos principales se cuantizan en UD-IQ4_XS o UD-Q4_K_XL. El archivo `.spud` incluye grafo del modelo, tokenizer y pesos, y registra el digest SHA-256 de la tabla PLE para detectar corrupcion. La conversion conserva los pesos codificados y anade checksums verificables con la herramienta `spud-pack.exe verify`. El formato no es compatible con Loaders GGUF ni con Transformers.

## Capacidades

- Generacion de texto en un modelo base de tipo MoE con 3B de parametros activos.
- Razonamiento de codigo: el autor publica una prueba de depuracion de un bug en un scheduler escrito en Rust.
- Soporte de tool calling: la prueba de velocidad incluye 29 definiciones de herramientas en el prompt, con llamadas previas en el historial.
- Uso en flujos de agente con contexto largo, con mediciones uncached a 8.185 y 32.731 tokens de entrada.
- Capacidad de chat multi-turno via GUI de escritorio o interfaz web del runtime Spud.
- Sin capacidad de vision por defecto: los paquetes son solo texto y la funcion de imagen opcional requiere una conversion aparte con el proyector correspondiente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Windows sobre GPU AMD: cargas el `.spud` y el `.spudple` en el directorio `./models`, arrancas Spud-GUI.exe y usas el modelo con contexto de hasta 32K tokens, con soporte de tool calling y una latencia de primer token de 7,78 s tras el modelo cargado en un prompt de 32.731 tokens.
- Depuracion de codigo con historial de herramientas: el modelo mantiene 29 definiciones de herramientas y una llamada previa en contexto para resolver bugs en codigo real, como el caso de scheduler en Rust publicado por el autor.
- Automatizacion de agentes multi-paso en entornos sin acceso a la nube: el patron de prefill de 3.168-4.215 tokens/s y decodificacion en torno a 102 tokens/s en Spud permite bucles de razonamiento con multiples llamadas a herramientas en local.
- Evaluacion de motores de inferencia alternativos a llama.cpp: sirve para comparar Spud, Strata y llama.cpp sobre el mismo modelo, con los datos publicados en el repositorio.
- Contexto de codigo de proyectos medianos: con 32K tokens de entrada se pueden incluir varios archivos y documentacion junto a las instrucciones de sistema en una unica sesion.
- Despliegue en estaciones de trabajo con Radeon RX 9070 XT: es el caso mas directo y el unico con datos medidos, con requisitos de CPU AVX2, GPU AMD gfx1201 y driver HIP 7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad de inferencia en una AMD Radeon RX 9070 XT con la variante UD-IQ4_XS + Q8_0 PLE:

| Motor (8K) | Prefill (tokens/s) | Decode (tokens/s) |
|---|---:|---:|
| Spud | 3.168,41 | 101,81 |
| Strata | 1.609,14 | 106,84 |
| llama.cpp | 1.475,54 | 54,73 |

| Motor (32K) | Prefill (tokens/s) | Decode (tokens/s) |
|---|---:|---:|
| Spud | 4.214,95 | 103,19 |
| Strata | 1.638,25 | 105,51 |
| llama.cpp | 1.931,70 | 48,78 |

Mediciones con una ejecucion sin cache por motor, 8.185 y 32.731 tokens de entrada, y con Strata calibrado con su herramienta `--calibrate`.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la model card; el autor indica que depende de la longitud de contexto y de como Spud distribuye los pesos. En disco, 42,36 GB (UD-IQ4_XS) o 46,56 GB (UD-Q4_K_XL) en GB decimales.
- GPU recomendada: AMD Radeon RX 9070 XT (gfx1201), la unica con mediciones publicadas.
- Requisitos confirmados: build portable para Windows 11 x64, CPU con AVX2, GPU AMD gfx1201 y driver compatible con HIP 7. El runtime Spud Portable se distribuye por separado.
- GPUs en las que cabe: no disponible mas alla de la RX 9070 XT; la documentacion menciona solo hardware AMD con soporte HIP 7.
- Opciones de despliegue: motor Spud (GUI de escritorio `Spud-GUI.exe` o version web `Spud.cmd`). No compatible con vLLM, llama.cpp, Ollama ni TGI mientras no se haga una conversion a otro formato.
- Latencia y throughput: 7,78 s hasta el primer token tras cargar el modelo, sobre un prompt de 32.731 tokens con 29 definiciones de herramientas. Prefill de 3.168-4.215 tokens/s y decodificacion de 101-103 tokens/s en la RX 9070 XT.

## Comparativa con modelos similares

No hay datos publicados que permitan comparar rendimiento frente a otros modelos. La comparativa disponible se limita a los motores de inferencia para el mismo paquete y al modelo base no cuantizado.

| Modelo / motor | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Spud (UD-IQ4_XS) | 35B (3B activos) | No disponible (medido a 32K) | No disponible | Repositorio HF, 0 descargas |
| Qwen4-35B-A3B (base, sin cuantizar) | 35B (3B activos) | No disponible | No disponible | En Qwen/Qwen4-35B-A3B |
| Spud vs Strata vs llama.cpp sobre el mismo paquete | Mismo modelo | 8K y 32K | No aplica | Publicado en docs/agent-comparison.md |

## Limitaciones y advertencias

- La licencia no esta indicada en el repositorio; no se puede asumir uso comercial sin consultar la licencia del modelo base Qwen4-35B-A3B.
- Los idiomas soportados no estan documentados; el runtime tiene interfaz en ingles y en chino tradicional (Hong Kong), pero eso no describe las capacidades linguisticas del modelo.
- El formato no funciona con Transformers, llama.cpp ni Ollama; el modelo solo se ejecuta con el motor Spud, que se distribuye separadamente desde GitHub.
- Es necesario descargar los dos archivos de una variante (`.spud` y `.spudple`) y mantenerlos en el mismo directorio con nombres coincidentes; si falta el companion, la carga falla.
- La verificacion de integridad es manual (check `spud-pack.exe verify`); el `.spud` registra el SHA-256 del `.spudple` pero no hay garantia de que todos los consumidores lo comprueben.
- Paquetes solo texto: no hay vision sin una conversion aparte con el proyector correspondiente.
- El repo tiene 0 descargas y 1 like; no hay evidencia de uso en produccion ni revision comunitaria, y el autor es un usuario individual, no el equipo de Qwen.
- Los datos de rendimiento provienen del propio autor, en una sola GPU AMD y con una sola ejecucion sin cache por motor; no hay corroboracion independiente.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Potato-ClariST/Qwen4-35B-A3B-Spud
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Spud (GitHub): https://github.com/Potato-ClariST/Spud
- Guia de compilacion y configuracion en Windows: https://github.com/Potato-ClariST/Spud#before-you-start
- Guia de la interfaz de escritorio: https://github.com/Potato-ClariST/Spud/tree/main/tools/spud-gui
- Metodo y resultados de la comparativa de motores: https://github.com/Potato-ClariST/Spud/blob/main/docs/agent-comparison.md
- Documentacion de la funcion de imagen: https://github.com/Potato-ClariST/Spud/blob/main/docs/vision.md
