# omko-ai/Qwen4-35B-A3B-PTL-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y 3.000 millones activos por token. Este repositorio concreto, publicado por omko-ai, no contiene los pesos del modelo: es un paquete de distribucion que incluye un runtime de llama.cpp parcheado y un wheel de Python para ejecutar un fichero GGUF cuantizado a 2 bits del modelo base sobre la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake).

El objetivo del proyecto es acelerar la inferencia en hardware Intel integrado mediante decodificacion especulativa con la propia cabeza de borrador del modelo, integrada en llama.cpp con parches propios. Segun la model card, el runtime alcanza entre 1,4 y 1,5 veces la velocidad de llama.cpp estandar sobre el mismo driver Vulkan, con valores de 42,41 frente a 27,89 tok/s en Ubuntu 24.04 con Mesa 26.3.1.

Es relevante porque demuestra que un MoE de 35.000 millones de parametros puede ejecutarse de forma interactiva en un portatil con GPU integrada y 32 GB de memoria, sin GPU dedicada, usando cuantizacion agresiva a 2 bits y optimizaciones especificas para el backend Vulkan de Intel. La licencia es OOML (propia del autor), lo que limita su uso comercial sin revision adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 16.384 tokens en la configuracion de referencia del runtime (27,3 GB de memoria en uso) |
| Tipos de cuantizacion | IQ2_XS (2 bits), fichero de 24,5 GB |
| Idiomas soportados | No disponible |
| Licencia | OOML (license_name: ooml, license_link: LICENSE) |
| Formato de pesos | GGUF (el repo no aloja pesos; incluye wheel `omko_llama-0.2.0-py3-none-manylinux_2_39_x86_64.whl`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional por token generado a costa de mantener una huella de memoria elevada. La model card de este repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, no incluida en la informacion disponible.

La innovacion tecnica de este repositorio es el runtime: un llama.cpp parcheado que utiliza la propia cabeza de borrador (draft head) del modelo para decodificacion especulativa, ejecutandose sobre el backend Vulkan en Linux. El paquete incluye un wheel de Python (`omko_llama`) que gestiona la descarga del GGUF, la instalacion del driver Mesa 26.3.1 en Ubuntu 24.04 (sin privilegios de administrador) y comandos de chat, servidor compatible con OpenAI, benchmark y diagnostico (`doctor`). En Ubuntu 26.04 se usa el driver Intel propio del sistema.

## Capacidades

- Generacion de texto en modo chat multi-turno mediante `omko-llama chat`.
- Servidor compatible con la API de OpenAI (`omko-llama serve`) en `http://127.0.0.1:8080`, lo que permite integrarlo con clientes y SDK existentes.
- Decodificacion especulativa activada por defecto usando la cabeza de borrador del propio modelo.
- Entrada de texto; la model card indica que la entrada de imagen no se probo con esta build, por lo que la capacidad multimodal del modelo base no esta verificada aqui.
- Benchmark integrado de velocidad de decodificacion (`omko-llama bench`).
- Diagnostico del entorno (`omko-llama doctor`): comprueba driver, limite de potencia del procesador y memoria disponible.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible para esta build concreta.

## Casos de uso

- Inferencia local en portatiles Intel Panther Lake: ejecutar un MoE de 35.000 millones de parametros en la GPU integrada Arc B390 con 32 GB de memoria, sin GPU dedicada, a velocidades de 27 a 44 tok/s segun build y contexto.
- Asistente de chat offline: el comando `omko-llama chat` permite conversaciones multi-turno con hasta 16.384 tokens de contexto, adecuado para entornos sin conectividad o con requisitos de privacidad de datos.
- Backend local compatible con OpenAI: `omko-llama serve` expone una API en el puerto 8080 que se puede conectar a herramientas que ya hablan el protocolo de OpenAI, util para prototipado de aplicaciones sin coste de API en la nube.
- Evaluacion de hardware Intel antes de desplegar: `omko-llama doctor` verifica driver, potencia y memoria, lo que sirve para decidir si una maquina concreta es apta para servir el modelo.
- Benchmarking de rendimiento en Vulkan: medir tok/s a distintos tamanos de contexto con `omko-llama bench` para comparar configuraciones de potencia (110 W frente a 55 W) y versiones de driver.
- Pruebas de cuantizacion extrema: el fichero IQ2_XS de 24,5 GB permite estudiar la degradacion de calidad de un MoE a 2 bits en tareas de generacion de texto, comparando con cuantizaciones mayores del mismo modelo base.

## Benchmarks y rendimiento

Los datos publicados son de velocidad de decodificacion (tok/s), no de calidad. Medidos sobre un Core Ultra X7 358H con 32 GB de memoria, Linux con Vulkan y limite de potencia de 110 W, con 128 tokens generados por punto:

| Build | Inicio de chat (tok/s) | 8.192 tokens de contexto (tok/s) | Media 256-16.384 tokens (tok/s) |
|---|---|---|---|
| llama.cpp estandar, Ubuntu 24.04 + Mesa 26.3.1 | 29,65 | 26,64 | 27,89 |
| llama.cpp con parches, Ubuntu 24.04 + Mesa 26.3.1 | 44,37 | 40,21 | 42,41 |
| llama.cpp estandar, Ubuntu 26.04 + driver propio | 27,95 | 25,51 | 26,50 |
| llama.cpp con parches, Ubuntu 26.04 + driver propio | 39,52 | 36,01 | 37,29 |

A un limite de potencia de 55 W, la build parcheada rinde aproximadamente 31 tok/s. La model card indica que la precision del fichero GGUF esta documentada en la pagina del GGUF original, medida sin estos parches. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: 27,3 GB en uso con el modelo cargado a 16.384 tokens de contexto, dejando 3,5 GB libres sobre una maquina de 32 GB.
- GPU: Intel Arc B390 integrada en procesadores Intel Core Ultra serie 3 (Panther Lake); el proyecto esta orientado a este hardware.
- No requiere GPU dedicada; no se documenta soporte para A100, H100 o RTX 4090 en esta build.
- Sistema operativo: Ubuntu 26.04 recomendado (driver Intel propio); Ubuntu 24.04 requiere Mesa 26.3.1, que el runtime instala por usuario sin privilegios de administrador.
- Dependencias del sistema: `pipx`, `libgomp1`, `libvulkan1` y la CLI de Hugging Face.
- Despliegue: runtime propio `omko-llama` (chat, serve, bench, doctor) construido sobre llama.cpp con Vulkan; no se documenta integracion con vLLM, TGI, Ollama ni llama.cpp estandar.
- Rendimiento: 27,89 a 42,41 tok/s de decodificacion segun build y contexto en Ubuntu 24.04; 26,50 a 37,29 tok/s en Ubuntu 26.04; aproximadamente 31 tok/s con limite de potencia de 55 W.
- El limite de potencia del procesador afecta directamente a la velocidad y varia entre instalaciones de la misma maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35.000 M | 3.000 M | No disponible en esta informacion | No disponible en esta informacion | Hugging Face (Qwen/Qwen4-35B-A3B) |
| omko-ai/Qwen4-35B-A3B-PTL-GGUF | 35.000 M | 3.000 M | 16.384 tokens (configuracion del runtime) | OOML | Hugging Face, runtime propio para Intel Panther Lake |
| omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF | 35.000 M | 3.000 M | No disponible | No disponible | Hugging Face; GGUF IQ2_XS de 24,5 GB |

No se dispone de datos de benchmarks de calidad ni de modelos alternativos comparables en la informacion proporcionada, por lo que no es posible una comparativa de rendimiento frente a otras opciones.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo un wheel de runtime y la documentacion; los pesos se descargan desde el GGUF del mismo autor (24,5 GB).
- La cuantizacion a 2 bits (IQ2_XS) implica una perdida de calidad frente a precisiones mayores; la model card no publica metricas de calidad para esta build.
- La licencia OOML es propia del autor y distinta de la del modelo base; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El soporte esta limitado a GPU Intel Arc B390 de Panther Lake sobre Linux con Vulkan; no se documenta funcionamiento en otras GPU ni en Windows o macOS.
- El rendimiento depende del limite de potencia del procesador (110 W frente a 55 W), con variaciones de aproximadamente el 30 por ciento entre configuraciones.
- La entrada de imagen no se probo en esta build, por lo que las capacidades multimodales del modelo base no estan garantizadas.
- No se documentan sesgos, comportamiento multilingue ni tasas de alucinacion para esta build.
- El proyecto tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica un grado de validacion por la comunidad muy bajo.
- La instalacion en Ubuntu 24.04 modifica el entorno del usuario instalando Mesa 26.3.1; conviene conocer el comando `omko-llama gpu-runtime remove` para revertirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-PTL-GGUF
- GGUF de referencia: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
