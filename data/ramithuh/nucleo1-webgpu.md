# ramithuh/nucleo1-webgpu

## Resumen

Nucleo1-webgpu es un paquete de pesos cuantizados para inferencia en navegador mediante WebGPU del modelo Nucleo (variante `nucleo_post_casp`, version `v1.0.3`), desarrollado originalmente por Stanford University, Howard Hughes Medical Institute y NVIDIA sobre el backbone Protenix v1.0.0 de ByteDance. El modelo resuelve el problema de prediccion de estructura de RNA, incluyendo co-plegamiento de complejos RNA-proteina, RNA-DNA y RNA-ligando.

Este repositorio, publicado por el usuario `ramithuh`, no contiene el modelo original sino una conversion a cuantizacion `int5-g32` asimetrica dividida en 8 shards (264,4 MiB en total, 0,3 GB de repositorio) pensada para ejecutarse en el navegador a traves de localfold / colabfold-js y denovo.run. Su relevancia radica en que permite ejecutar un modelo de plegamiento estructural de RNA en un entorno WebGPU sin servidor, algo poco habitual en biologia estructural.

El paquete incluye 361 tensores en el manifiesto (225 tensores `int5-g32` y 136 tensores `float32` para normas, sesgos y embeddings de Fourier), con un maximo de 40,5 MiB por shard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Protenix v1.0.0 (backbone de prediccion estructural; `c_s=384, c_z=128, c_m=64`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5-g32 asimetrica (pesos) + float32 (normas, sesgos, embeddings de Fourier) |
| Idiomas soportados | no disponible (modelo de biologia estructural, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | 8 shards binarios `.int5.bin` + `manifest.json` (formato propietario del bundle WebGPU) |

## Arquitectura y entrenamiento

El modelo subyacente es Nucleo (`nucleo_post_casp.pt`, version v1.0.3), construido sobre el backbone Protenix v1.0.0 con dimensiones de canal `c_s=384`, `c_z=128` y `c_m=64`. Protenix es una arquitectura de prediccion de estructura basada en atencion por pares y triangulos, en la linea de AlphaFold3, adaptada aqui al plegamiento de RNA y complejos RNA-proteina, RNA-DNA y RNA-ligando. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio concreto no es arquitectonica sino de despliegue: los pesos se han cuantizado a `int5-g32` asimetrico (grupos de 32 con 5 bits) y se han dividido en 8 shards para inferencia en navegador con WebGPU. El bundle es el nucleo sin condicionamiento (`empty_returns_zero=True`) y omite modulos opcionales diferidos: `RnaTemplateEmbedder`, `ContactMapModule` y `ChemicalMappingHead`.

## Capacidades

- Prediccion de estructura de RNA (plegamiento individual).
- Co-plegamiento de complejos RNA-proteina.
- Co-plegamiento de complejos RNA-DNA.
- Co-plegamiento de complejos RNA-ligando.
- Inferencia en navegador mediante WebGPU (sin backend servidor).
- Integracion con localfold / colabfold-js y denovo.run.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Modulos opcionales (plantillas de RNA, mapa de contactos, head de mapeo quimico): no incluidos en este bundle.

## Casos de uso

- Prediccion de estructura de RNA en el navegador: un investigador puede cargar el bundle WebGPU en localfold o colabfold-js y obtener una prediccion estructural de una secuencia de RNA sin instalar CUDA ni enviar datos a un servidor, gracias a los 264,4 MiB de pesos cuantizados.
- Analisis de complejos RNA-proteina en entornos docentes: al ejecutarse en WebGPU, el modelo permite demostraciones interactivas de co-plegamiento en un portatil con GPU integrada, sin infraestructura de cluster.
- Prototipado rapido de pipelines de biologia estructural: el bundle sirve como primer filtro estructural antes de lanzar predicciones de mayor precision con el modelo completo `RNA-Structure-AI-HHMI/nucleo`, reduciendo el coste computacional.
- Integracion en aplicaciones web cientificas (denovo.run): el formato de shards y el manifiesto con digests permiten servir el modelo como activos estaticos y ejecutar inferencia en el cliente.
- Validacion de secuencias de RNA disenadas: en flujos de diseno de RNA, el modelo puede comprobar si una secuencia candidata adopta la conformacion esperada antes de sintetizarla.
- Reproducibilidad y auditoria: el manifiesto con 361 registros y digests por shard facilita verificar la integridad de los pesos en entornos de investigacion reproducibles.
- Educacion en WebGPU y modelos cientificos: el bundle es un ejemplo practico de cuantizacion int5 y despliegue de un modelo de plegamiento en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el bundle ocupa 264,4 MiB en disco y, al cargarse en memoria para WebGPU, el consumo sera del orden de varios cientos de MiB, aunque no se especifica.
- GPU recomendadas: no disponible; al ser WebGPU, requiere un navegador con soporte WebGPU (Chrome, Edge, Firefox reciente) y una GPU compatible.
- Cabe en GPU consumer: si, siempre que la GPU y el navegador soporten WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: localfold / colabfold-js (rama `feat/nucleo1`), denovo.run; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nucleo1-webgpu (este) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, bundle WebGPU |
| RNA-Structure-AI-HHMI/nucleo (v1.0.3) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| Protenix v1.0.0 (backbone) | no disponible | no disponible | no disponible | Apache 2.0 | Repositorio ByteDance |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas como AlphaFold3 o RoseTTAFold; la informacion proporcionada no incluye esos datos.

## Limitaciones y advertencias

- Es un bundle cuantizado a int5-g32: la cuantizacion puede degradar la precision estructural frente a los pesos originales en float32/float16 del modelo `RNA-Structure-AI-HHMI/nucleo`.
- Bundle de nucleo sin condicionamiento (`empty_returns_zero=True`): no incluye `RnaTemplateEmbedder`, `ContactMapModule` ni `ChemicalMappingHead`, por lo que no soporta condicionamiento por plantillas, mapas de contactos ni mapeo quimico.
- Riesgo de alucinacion estructural: como todo modelo de plegamiento, puede producir conformaciones plausibles pero incorrectas; no debe usarse como unica fuente en decisiones experimentales.
- Licencia Apache 2.0 con atribuciones obligatorias a Stanford University, HHMI, NVIDIA y ByteDance; es necesario conservar los avisos de copyright.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion comunitaria ni de mantenimiento continuado.
- No se especifican idiomas, contexto ni parametros; el modelo no es linguistico y no aplica tool calling ni agentes.
- Depende de soporte WebGPU en el navegador y de la integracion con localfold / colabfold-js; no se documentan requisitos minimos de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/ramithuh/nucleo1-webgpu
- Modelo base: https://huggingface.co/RNA-Structure-AI-HHMI/nucleo
- Repositorio localfold / colabfold-js (rama nucleo1): https://github.com/ruhspark/colabfold-js/tree/feat/nucleo1
- Aplicacion denovo.run: https://denovo.run
