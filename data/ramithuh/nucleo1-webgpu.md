# ramithuh/nucleo1-webgpu

## Resumen

Nucleo1-webgpu es un conjunto de pesos cuantizados para inferencia en navegador mediante WebGPU del modelo Nucleo (`nucleo_post_casp`, `RNA-Structure-AI-HHMI/nucleo` v1.0.3), un sistema de prediccion de estructura de RNA y co-plegado de complejos RNA-proteina, RNA-DNA y RNA-ligando. Lo publica el usuario ramithuh sobre el modelo base desarrollado por Stanford University, HHMI y NVIDIA.

La publicacion no es un modelo nuevo, sino un empaquetado de los pesos de Nucleo en formato `int5-g32` asimetrico, divididos en shards de binarios y acompanados de un `manifest.json` con la tabla de tensores y los digests. Se ofrecen dos variantes: un bundle nucleo sin condicionamiento y un bundle ampliado con modulo de mapa de contactos (estructura secundaria en notacion dot-bracket) y un embedder de plantillas estructurales de `C1'`.

Su relevancia radica en que permite ejecutar predicciones de estructura de RNA en el cliente (navegador) sin GPU de servidor, dentro de proyectos como localfold/colabfold-js y denovo.run. El modelo base es un transformer con backbone Protenix v1.0.0 (`c_s=384`, `c_z=128`, `c_m=64`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Protenix v1.0.0; `c_s=384`, `c_z=128`, `c_m=64`) con modulos de condicionamiento (`ContactMapModule`, `RnaTemplateEmbedder`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `int5-g32` asimetrico (294 tensores en el bundle con condicionamiento, 225 en el nucleo); normas, sesgos e embeddings de Fourier en `float32` |
| Idiomas soportados | no disponible (modelo de biologia estructural, sin entrada/salida de texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios WebGPU `.int5.bin` en shards (max 40.5 MiB por shard) + `manifest.json` |

## Arquitectura y entrenamiento

El modelo base `RNA-Structure-AI-HHMI/nucleo` v1.0.3 (fichero `nucleo_post_casp.pt`) emplea el backbone de Protenix v1.0.0, con dimensiones de embebido `c_s=384`, `c_z=128` y `c_m=64`. Sobre ese backbone se anaden dos modulos de condicionamiento opcionales en la variante ampliada: `ContactMapModule`, que acepta mapas de contacto derivados de estructuras secundarias en notacion dot-bracket, y `RnaTemplateEmbedder`, que incorpora plantillas estructurales basadas en coordenadas `C1'` del RNA. En llamadas sin condicionamiento, el modelo devuelve valores exactamente nulos como entrada no condicionada (`empty_returns_zero=True`).

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, procesos de RLHF o DPO) ni innovaciones tecnicas adicionales mas alla de la cuantizacion asimetrica int5-g32 para WebGPU y la division en shards de menos de 40.5 MiB. El tamano total de los pesos cuantizados es de 278.0 MiB (16 shards) en el bundle con condicionamiento y de 264.4 MiB (8 shards) en el bundle nucleo.

## Capacidades

- Prediccion de estructura de RNA sin condicionamiento.
- Co-plegado de complejos RNA-proteina.
- Co-plegado de complejos RNA-DNA.
- Co-plegado de complejos RNA-ligando.
- Condicionamiento por estructura secundaria en notacion dot-bracket (`ContactMapModule`).
- Condicionamiento por plantilla estructural `C1'` del RNA (`RnaTemplateEmbedder`).
- Ejecucion de inferencia en el navegador del cliente mediante WebGPU.
- Compatibilidad con localfold / colabfold-js (rama `feat/nucleo1-conditioning`) y denovo.run.
- No soporta generacion de texto, razonamiento en lenguaje natural ni tool calling: es un modelo especifico de biologia estructural.

## Casos de uso

- Prediccion estructural de RNA en navegador: el investigador puede cargar una secuencia de RNA y obtener un modelo estructural sin enviar datos a un servidor, gracias a los shards WebGPU de 278 Mib y la ejecucion local en WebGPU.
- Validacion de estructuras secundarias propuestas: usando `ContactMapModule`, se puede introducir un mapa de contactos en dot-bracket y comprobar si el modelo produce modelos 3D coherentes con esa restriccion.
- Cribado inicial de complejos RNA-proteina: co-plegado de cadenas RNA y proteina para identificar regiones de contacto y descartar combinaciones antes de pasar a simulaciones costosas.
- Diseño de RNA con plantillas experimentales: mediante `RnaTemplateEmbedder` se pueden incorporar coordenadas `C1'` ya conocidas (por ejemplo, de cryo-EM) como plantilla y evaluar conformaciones alternativas.
- Demostraciones educativas y de divulgacion: la ejecucion en colabfold-js o denovo.run permite a estudiantes explorar la estructura de RNA en el navegador sin infraestructura GPU.
- Integracion en flujos de anotacion de ARNs no codificantes: para procesar lotes de secuencias candidatas en un entorno de calculo ligero y comparar los modelos generados con predicciones secundarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos cuantizados: 278.0 MiB (bundle con condicionamiento, 16 shards) y 264.4 MiB (bundle nucleo, 8 shards); con `manifest.json` y demas metadatos el repo ocupa 0.5 GB.
- VRAM estimada: no disponible de forma explicita; por el tamano de pesos y overhead de ejecucion WebGPU, es viable en GPU de consumo modernas con 4-8 GB de memoria de video compartida.
- GPU recomendadas: no disponibles en la informacion; el modelo esta disenado para WebGPU en el navegador, por lo que depende del soporte WebGPU del navegador y de la GPU local del usuario.
- Cabe en tarjetas de consumo: si, en la practica cualquier GPU compatible con WebGPU (por ejemplo, integradas recientes y dedicadas de gama media), dado el tamano de los shards.
- Opciones de despliegue: localfold / colabfold-js, denovo.run; los binarios `.int5.bin` requieren un cargador WebGPU especifico, no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| ramithuh/nucleo1-webgpu | no disponible | no disponible | Apache 2.0 | `.int5.bin` + `manifest.json`, WebGPU |
| RNA-Structure-AI-HHMI/nucleo (modelo base) | no disponible | no disponible | Apache 2.0 | PyTorch (`nucleo_post_casp.pt`) |
| Otros modelos de plegado de RNA | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables adicionales; la comparativa mas directa es con el propio modelo base sin cuantizar, del que este repositorio solo se diferencia por la cuantizacion int5-g32 y el empaquetado orientado a WebGPU.

## Limitaciones y advertencias

- El repositorio no publica explicitamente los sesgos del modelo, eaposibilidad de alucinacion estructural (confianza alta en modelos incorrectos) no se documenta; tratese con cautela en predicciones de biologia estructural.
- La cuantizacion `int5-g32` asimetrica introduce error numerico frente a los pesos originales en `float32`; no se ha cuantificado su impacto en la calidad de los modelos estructurales.
- Los pesos no son directamente compatibles con frameworks de inferencia estandar (vLLM, llama.cpp, TGI); requieren el cargador WebGPU del proyecto localfold/colabfold-js.
- La ejecucion en WebGPU depende del navegador y de la GPU del cliente; puede haber restricciones de memoria y de tiempo en dispositivos moviles o integradas antiguas.
- El repositorio no especifica idiomas ni soporte de texto natural; no usar fuera de su dominio de biologia estructural.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la atribucion a Stanford University, HHMI, NVIDIA, ByteDance (Protenix) y al autor del empaquetado.
- El estado `empty_returns_zero=True` en el bundle nucleo implica comportamiento nulo en llamadas no condicionadas, algo a tener en cuenta al integrar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ramithuh/nucleo1-webgpu
- Modelo base: https://huggingface.co/RNA-Structure-AI-HHMI/nucleo
- Proyecto localfold / colabfold-js: https://github.com/ruhspark/colabfold-js/tree/feat/nucleo1-conditioning
- Demo denovo.run: https://denovo.run
- Repositorio Protenix (backbone): https://github.com/bytedance/protenix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
