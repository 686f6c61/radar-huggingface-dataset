# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash-GGUF es la version cuantizada en formato GGUF (Q8_0) del modelo inclusionAI/LingSante-3.1-flash, un Mixture-of-Experts (MoE) hibrido de 560.000 millones de parametros totales y 25.000 millones activos por token, con una ventana de contexto de 1 millon de tokens. El modelo original lo desarrolla inclusionAI y esta especializado en razonamiento medico complejo, comunicacion profesional sanitaria, investigacion basada en evidencia y tareas medicas de largo horizonte. La cuantizacion la publica Xylolabs en noviembre de 2026 y ocupa 608,3 GB repartidos en 31 ficheros.

La relevancia de esta ficha radica en que permite ejecutar un modelo medico de escala frontera en infraestructura local mediante llama.cpp, con soporte del nuevo tipo de arquitectura `bailingmoe3`. El modelo base parte de Ling-3.1-flash y anade entrenamiento mixto nativo con datos medicos, ajuste supervisado, RL especifico de tareas y destilacion on-policy multi-profesor. Su licencia MIT facilita el uso comercial, aunque el coste en memoria (768 GB para Q8_0 a 32K de contexto) limita el despliegue a servidores de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (63 capas KDA + 9 Gated MLA, ratio 7:1; 4 capas densas) |
| Parametros totales | 560B (572.120.680.768 segun metadatos del Hub) |
| Parametros activos | 25B por token (8 expertos enrutados activos de 512, mas 1 experto compartido) |
| Longitud de contexto | 1M tokens en el modelo original; la cuantizacion Q8_0 se documenta a 32K |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (31 shards, 608,33 GB) |

Otros datos de arquitectura: 64 cabezas de atencion, hidden size 4096, tamano intermedio de experto 1280, tamano intermedio denso 10240 y vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida lineal que combina 63 capas KDA (kernelized linear attention) con 9 capas Gated MLA en proporcion 7:1, mas 4 capas densas. El enrutamiento activa 8 de los 512 expertos enrutados por token, con un experto compartido adicional. Esta combinacion de atencion lineal y MLA reduce el coste de atencion a contextos muy largos (hasta 1M tokens), lo que explica la viabilidad de ventanas de contexto de un millon de tokens con solo 25B de parametros activos.

El entrenamiento del modelo original integra datos generales y medicos de forma conjunta durante pretraining, mid-training y ajuste supervisado, de modo que los datos medicos aportan conocimiento de dominio y los generales preservan capacidades de razonamiento, codigo, busqueda y uso de herramientas. En post-entrenamiento se aplica RL especifico para razonamiento medico, uso de herramientas, busqueda y comportamiento profesional. La cuantizacion de Xylolabs convierte el checkpoint FP8 original a Q8_0 GGUF para llama.cpp.

## Capacidades

- Razonamiento medico complejo: identificacion de factores clave en decisiones clinicas, validacion de evidencia y resolucion de conflictos entre fuentes.
- Tareas medicas de largo horizonte: ejecucion de flujos multi-etapa con coordinacion de herramientas e informacion en un mismo workflow.
- Alineacion de comportamiento profesional sanitario: respuestas contextualizadas y accionables ante informacion incompleta.
- Investigacion profunda basada en evidencia (deep research) con verificacion entre escenarios.
- Uso de herramientas y function calling en entornos interactivos.
- Capacidades generales heredadas de Ling-3.1-flash: razonamiento, codigo, busqueda.
- Generacion de texto conversacional multi-turno.
- Capacidades multilingues: no disponible.

## Casos de uso

- Triaje clinico asistido: el modelo puede procesar historiales extensos (hasta 1M tokens en el original) y cruzar sintomas, antecedentes y pruebas para proponer hipotesis diferenciales con evidencia citada.
- Revision de literatura medica: con contexto de 1M tokens, ingestaria articulos completos y guias clinicas para sintetizar recomendaciones basadas en evidencia.
- Automatizacion de flujos administrativos sanitarios: uso de herramientas para consultar sistemas de historia clinica, agendar o derivar, coordinando sub-tareas en un workflow.
- Soporte a profesionales en comunicacion con pacientes: redaccion de informes y explicaciones adaptadas al nivel del paciente gracias a la alineacion de comportamiento profesional.
- Sistemas de alerta y verificacion de evidencia: comprobar consistencia de decisiones clinicas frente a guias, detectando conflictos entre fuentes.
- Investigacion academica en salud: generacion de resumenes estructurados y extraccion de datos de ensayos clinicos en lotes largos.
- Despliegue on-premise en entornos hospitalarios con requisitos de privacidad: al ser GGUF y MIT, puede ejecutarse en infraestructura propia sin salida de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card del modelo original menciona que LingSante-3.1-flash obtiene "el mejor rendimiento entre modelos open source en tareas de razonamiento medico complejo" y "segundo puesto global en benchmarks de comportamiento profesional medico, solo por detras de GPT-6 Astra", pero no se proporcionan cifras concretas en la informacion disponible. El repo de cuantizacion enlaza a BENCHMARKS.md y accuracy-by-size.csv, cuyos contenidos no se han incluido.

## Requisitos de hardware

- VRAM/RAM estimada: 768 GB para Q8_0 con contexto de 32K segun la tabla de hardware de la model card.
- Offload: con 24 GB de memoria se puede hacer offload parcial (sin contexto definido, "n/a" en la tabla).
- GPU recomendadas: no se especifican modelos concretos; por el volumen de memoria, requiere nodos multi-GPU de clase H100/H200 o A100 80GB en configuracion agregada de 768 GB.
- GPU de consumo: no cabe en RTX 4090 ni similares; solo con offload parcial a CPU/SSD, con latencia muy elevada.
- Opciones de despliegue: llama.cpp con soporte `bailingmoe3` (commit `cd959bae` o posterior), llama-server con `--jinja -ngl 99 --cpu-moe --fit off --spec-type none -fa on -c 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE medico de gran escala) con parametros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: inherente a modelos de lenguaje; en dominio medico el riesgo es critico y requiere supervision humana.
- Limitaciones de contexto: la cuantizacion Q8_0 se documenta a 32K tokens, muy por debajo del 1M del modelo original; usar contextos mayores no esta validado en esta ficha.
- Idiomas: no disponible; no se confirma soporte multilingue.
- Licencia MIT: permite uso comercial sin restricciones, pero no exime de responsabilidad clinica ni regulatoria (MDR, FDA, etc.).
- Caveat de produccion: requiere una version concreta de llama.cpp con soporte `bailingmoe3`; versiones anteriores no cargaran el modelo.
- El modelo esta especializado en dominio medico; su comportamiento en tareas generales puede degradarse respecto al modelo base Ling-3.1-flash.
- Tamano del repo (608,3 GB) implica costes de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Model card del base (commit): https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/README.md
- Ling-3.1-flash: https://huggingface.co/inclusionAI/Ling-3.1-flash
- llama.cpp (commit con soporte bailingmoe3): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
