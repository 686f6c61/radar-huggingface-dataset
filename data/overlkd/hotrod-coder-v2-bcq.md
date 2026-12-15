# overlkd/HOTROD-CODER-v2-BCQ

## Resumen

HOTROD-CODER-v2-BCQ es una cuantizacion de aproximadamente 3 bits del modelo Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token. La desarrolla OVERLKD Studio, un estudio independiente de videojuegos, dentro de su proyecto OVERLKD HOT ROD, orientado a ejecutar un asistente de programacion en local sobre una placa AMD BC-250 (antigua placa de mineria de criptomonedas) con 16 GB de GDDR6 compartida entre CPU y GPU, por unos 233 euros.

El modelo ocupa 12,009 GiB de pesos residentes, el mismo tamano que su version anterior (v1), y se distribuye en el formato BCQ, compatible con el motor propio HOT ROD y con el ecosistema de cuantizaciones BCQ de Qwen4-35B-A3B. La novedad de v2 es metodologica: corrige un fallo en la medicion de sensibilidad por capa y experto que sesgaba la asignacion de bits hacia las capas iniciales, y reasigna el presupuesto de bits con una metrica calculada solo sobre posiciones de respuesta (assistant). El resultado es una asignacion mas plana (2,52-2,79 bits por peso de experto en las 40 capas, media de 2,678 bits) y una divergencia KL menor frente al original en BF16.

Es relevante porque demuestra que un MoE de 35B puede ejecutarse de forma usable en hardware de consumo muy economico (RDNA2 con Vulkan, 16 GB de memoria unificada) manteniendo una calidad cercana al modelo original en tareas de codigo, con velocidades de decodificacion de 164-176 tokens por segundo y prefill de ~976 tokens por segundo en prompts de 8K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | ~35.000 millones (modelo base) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | Hasta 128K en el perfil "everyday" del motor HOT ROD v1.1.0; 64K en el perfil usado para las mediciones de prefill |
| Tipos de cuantizacion | BCQ ~3 bits (codecs pv2, pv25 y nf4b); media de 2,678 bits por peso de experto |
| Idiomas soportados | Ingles (en) y aleman (de), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (894 tensores, mismo layout que v1 y que Trecto/Qwen4-35B-A3B-BCQ) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B, un MoE con 40 capas y 20.480 matrices de expertos (gate_up y down). La cuantizacion se realizo en el formato BCQ con un presupuesto medio de 2,678 bits por peso de experto, repartido entre tres codecs: 8.241 matrices en `pv2`, 8.646 en `pv25` y 3.593 en `nf4b`. El conjunto de calibracion se amplio respecto a v1 a 192 secuencias de 2.048 tokens (393.216 tokens en total), cubriendo codigo fuente, sesiones de agente con herramientas, function calling, matematicas, Wikipedia, chat de asistente de codigo y chat de razonamiento.

La innovacion tecnica principal de v2 es la correccion de la metrica de sensibilidad. En v1, la divergencia KL se promediaba sobre todas las posiciones de token de las secuencias, lo que en secuencias de chat y herramientas hacia que el 88-95 % de la KL medida recayera sobre posiciones no generadas por el modelo (system prompt, esquemas de herramientas, texto de usuario y resultados de herramientas). Esto sesgaba la asignacion de bits hacia capas tempranas (3,05 bits por peso en la capa 0 frente a ~2,4 en las capas 30-39). En v2, la KL y la tasa de acuerdo top-1 se miden solo en posiciones de respuesta, y se anade una tasa de inversion top-1 en posiciones donde el original es confiado (p > 0,9), con incertidumbre estimada por bootstrap sobre secuencias. La asignacion resultante es mucho mas plana: 2,52-2,79 bits por peso de experto en las 40 capas. No se indica en la informacion disponible si el modelo base recibio RLHF o DPO ni el numero de tokens de preentrenamiento.

## Capacidades

- Generacion de texto y codigo, con foco declarado en tareas de programacion y correccion de codigo de videojuegos.
- Razonamiento con modo de pensamiento (thinking) opcional: la model card reporta resultados con thinking off y thinking on.
- Soporte de function calling y sesiones de agente con herramientas (tool calling), evaluado en el conjunto de calibracion y en la prueba interna.
- Razonamiento multi-paso y matematicas, presentes en el conjunto de calibracion.
- Capacidades multilingues limitadas a ingles y aleman segun la model card.
- Ejecucion local en GPU AMD RDNA2 mediante Vulkan (Mesa RADV) en el motor HOT ROD.
- No se mencionan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de programacion local para estudios pequenos: el modelo escribe y corrige codigo de juego directamente sobre una estacion de trabajo con una BC-250, sin coste por token ni dependencia de la nube, gracias a su tamano de 12,009 GiB y a su velocidad de 164 t/s en decodificacion.
- Integracion en pipelines de CI/CD con function calling: el soporte de tool calling y sesiones de agente permite invocar herramientas de compilacion, pruebas o control de versiones desde un flujo automatizado.
- Generacion de codigo en produccion con contexto largo: el perfil de 128K tokens del motor permite pasar repositorios o archivos grandes como contexto para tareas de refactorizacion o revision.
- Chat de asistente de codigo en ingles y aleman: el conjunto de calibracion incluye chat de asistente de codigo y chat de razonamiento, lo que lo hace adecuado para conversaciones tecnicas multi-turno en esos idiomas.
- Prototipado de agentes autonomos en hardware de bajo coste: las sesiones de agente con herramientas forman parte del entrenamiento de calibracion, y el modelo puede ejecutarse en una placa de 233 euros para validar flujos de agente antes de escalar.
- Despliegue en entornos sin conexion o con requisitos de privacidad: al ejecutarse integramente en local con Vulkan, el codigo y los datos no salen de la maquina, lo que encaja en estudios con propiedad intelectual sensible.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para medir el impacto de la cuantizacion BCQ frente a BF16 en tareas de codigo, con metricas de KL y tasa de acierto publicadas.

## Benchmarks y rendimiento

| Metrica | HOTROD-CODER v2 | HOTROD-CODER v1 | GSQ-RCO Q2_K_XL |
|---|---:|---:|---:|
| Prueba interna de 72 tareas de codigo (BC-250, thinking off, greedy) | 64/72 | 56/72 | 63/72 |
| Misma prueba con thinking on | 65/72 | no disponible | 67/72 |
| KL en tokens de respuesta, solo expertos | 0,0521 | 0,0595 | no disponible |
| KL en tokens de respuesta, modelo completo | 0,0527 | 0,0612 | no disponible |
| Decodificacion de codigo nuevo (t/s, mediana) | 164 (rango 157-173) | no disponible | no disponible |
| Prefill en prompts de ~8K tokens (t/s, perfil 64K) | 976 | no disponible | no disponible |
| Decodificacion con perfil 128K, prompts cortos de codigo nuevo (t/s) | 176,6 | no disponible | no disponible |

La diferencia entre v2 y v1 en la prueba de 72 tareas es de 9 tareas ganadas y 1 perdida (sign test p = 0,021). Frente a GSQ-RCO Q2_K_XL la diferencia queda dentro del ruido estadistico. Las mediciones de KL se hicieron con teacher forcing contra BF16 sobre un conjunto de retencion de 42 secuencias de 1.024 tokens de 11 dominios, solo en posiciones de respuesta; la model card advierte que los numeros de codigo deben leerse como optimistas porque el conjunto de retencion comparte fuentes con el de calibracion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12,009 GiB de pesos residentes; en la BC-250 se probo con reparto de 8 GB de VRAM y 8 GB de RAM del sistema (BIOS P2.00), 6 GiB de GTT y el parametro de kernel `ttm.pages_limit=1572864`. La tabla de n-gramas de 10,9 GB se lee desde disco NVMe.
- GPU recomendadas: AMD BC-250 con RDNA2 (`gfx1013`) y 40 unidades de computo desbloqueadas, via Vulkan con Mesa RADV. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en la BC-250 con 16 GB de GDDR6 compartida; no se indica compatibilidad con otras GPU de consumo.
- Opciones de despliegue: motor HOT ROD (v1.1.0 para el perfil de 128K); el formato BCQ es el mismo que el de Trecto/Qwen4-35B-A3B-BCQ, por lo que deberia cargar en los motores que soporten ese formato. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 164 t/s de decodificacion (mediana, 157-173) y ~976 t/s de prefill en prompts de ~8K tokens con el perfil de 64K; 176,6 t/s en prompts cortos de codigo nuevo con el perfil de 128K. La frecuencia de la GPU se fijo a 1.850-2.000 MHz en cada ventana de medicion; el servicio diario usa el rango del gobernador 1.850-2.000 MHz bajo carga y baja a 500-1.700 MHz en reposo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en prueba de codigo (72 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HOTROD-CODER-v2-BCQ | ~35B totales, ~3B activos | 64K-128K | 64/72 (thinking off), 65/72 (thinking on) | Apache 2.0 | Hugging Face |
| HOTROD-CODER-v1-BCQ | ~35B totales, ~3B activos | no disponible | 56/72 (thinking off) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B GSQ-RCO Q2_K_XL | ~35B totales, ~3B activos | no disponible | 63/72 (thinking off), 67/72 (thinking on) | no disponible | Hugging Face (ISTA-DASLab) |
| Trecto/Qwen4-35B-A3B-BCQ | ~35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos cuantizados comparten el mismo modelo base (Qwen4-35B-A3B) y, en el caso de BCQ, el mismo formato de 894 tensores. La comparativa de rendimiento solo esta disponible para la prueba interna de 72 tareas de codigo en la BC-250; no hay datos de benchmarks estandar para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; al ser una cuantizacion de ~3 bits, la divergencia KL frente al BF16 es de 0,0527 en el modelo completo, lo que implica una degradacion medible respecto al original.
- Limitaciones de contexto e idioma: solo se declaran ingles y aleman; el contexto maximo probado es de 128K en el perfil "everyday", y las mediciones de prefill se hicieron con el perfil de 64K.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del formato BCQ.
- Caveats para produccion: los numeros de KL y de la prueba de codigo provienen de un conjunto de retencion que comparte fuentes con el de calibracion, por lo que los resultados en codigo son optimistas; las mediciones de velocidad dependen de una configuracion concreta de BIOS, parametros de kernel y frecuencias de GPU fijadas; el modelo requiere un motor que soporte el formato BCQ y una tabla de n-gramas de 10,9 GB en disco; la model card no documenta el proceso de entrenamiento del modelo base ni si hubo RLHF o DPO.
- El modelo se distribuye con 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/overlkd/HOTROD-CODER-v2-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior: https://huggingface.co/overlkd/HOTROD-CODER-v1-BCQ
- Cuantizacion BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Perfil del estudio: https://store.steampowered.com/publisher/overlkd
- Caja imprimible HOT ROD V5: https://www.printables.com/model/1958450-overlkd-250-hot-rod-v5-amd-bc-250-case-for-tower-c
- Proyecto PreonStar (mencionado en la model card): no disponible como enlace directo
- ISTA-DASLab (autor de GSQ-RCO Q2_K_XL): no disponible como enlace directo
