# WaveCut/Neutrino-2-NInfer-all

## Resumen

Neutrino-2-NInfer-all es un artefacto cuantizado de Neutrino-2, el modelo publicado por Fermion Research que, a su vez, es una cuantización de Inkling 2 Mini de Thinking Machines. Lo distribuye WaveCut como un unico fichero `.ninfer` de 5.921.088.000 bytes pensado para NInfer-all, el fork del motor de inferencia NInfer mantenido por el propio autor; no funciona con el NInfer original.

La relevancia del artefacto esta en el compromiso memoria-contexto: segun la model card, una GPU de 8 GB de VRAM ejecuta el modelo completo con una ventana de 32.768 tokens. Eso es posible porque los pesos se almacenan con anchos muy agresivos: expertos enrutados con codigos trellis de 1 a 2 bits por peso, proyecciones de atencion en coma flotante normal de 4 a 5 bits y tablas de tokens en NF4, NF3, trellis y BF16.

Arquitectonicamente es un transformer en bucle (looped transformer) con mezcla de expertos: 24 capas almacenadas que se ejecutan como 48 visitas, con las capas centrales recorridas tres veces compartiendo pesos pero manteniendo claves, valores e historiales de convolucion propios en cada visita. Ademas del modelo principal, el fichero empaqueta la torre de vision de Inkling 2 Mini, un borrador DSpark y una cabeza de borrador eagle3 para decodificacion especulativa, lo que habilita tanto entrada de imagen como generacion acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle con mezcla de expertos (24 capas almacenadas, 48 visitas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (128 expertos enrutados por capa, 8 activos por token) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Expertos: trellis de 1, 1,25, 1,5, 1,75 y 2 bits por peso con escala FP16 por fila; atencion: 4-5 bits; tablas de tokens: NF4, NF3, trellis y BF16; vision y drafter DSpark: Q8_0; cabezas y controladores: FP32 |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn |
| Licencia | Fermion Community License 1.1 (pesos); Apache 2.0 para la torre de vision y el drafter de Inkling 2 Mini |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v4), fichero unico de 5.921.088.000 bytes |

## Arquitectura y entrenamiento

El diseno principal es un transformer en bucle: 24 capas en disco se recorren en 48 visitas, reutilizando los mismos pesos centrales tres veces. Cada visita mantiene su propio estado de claves, valores y convoluciones, de modo que el modelo efectivamente "reutiliza" capacidad de parametros mientras conserva distinta memoria por pasada. Es un esquema de mezcla de expertos: 128 expertos por capa con 8 activos por token, y cada experto con su propio ancho de cuantizacion (de 1 a 2 bits).

El empaquetado es tambien parte de la arquitectura efectiva. Las matrices atencionales se codifican en 4 o 5 bits con escalas FP16 cada 64 o 128 pesos, algunas con productos de bajo rango en FP32. Los routers, convoluciones, tablas de distancia, normas, escalas y controladores de bucle se guardan en FP32. Se aplica una rotacion a la entrada de cada matriz (signos, bloques Walsh-Hadamard y mezcla) en FP32. Las tablas de tokens y la cabeza tienen 200.058 filas cada una, repartidas entre NF4, NF3, trellis y BF16.

Ademas del cuerpo, el artefacto incluye la torre de vision (matrices Q8_0, proyeccion de parches BF16), un drafter DSpark (Q8_0) y una cabeza de borrador eagle3 en NF4 con escalas FP16, lo que permite decodificacion especulativa. No se informa sobre el corpus de entrenamiento, numero de tokens, uso de RLHF/DPO ni datos de preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento en modo ampliado.
- Generacion de codigo y resolucion de tareas tecnicas.
- Entrada multimodal imagen-texto gracias a la torre de vision incluida.
- Tool calling y function calling.
- Razonamiento en varios pasos y flujos de agente.
- Multilingue en 11 idiomas: ingles, chino, aleman, espanol, frances, japones, ruso, suajili, telugu, tailandes y bengali.
- Decodificacion especulativa con drafter DSpark y cabeza eagle3.
- Modo "thinking" con etiquetas think, segun la model card del modelo base.

## Casos de uso

- Asistencia en equipos con GPUs de gama media: con 8 GB de VRAM se puede ejecutar el modelo completo con 32.768 tokens de contexto, util para prototipos de agentes conversacionales en una RTX 3060 o RTX 4070.
- Analisis de documentos con imagen: la torre de vision permite extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos en un solo pipeline.
- Atencion al cliente multilingue: con 11 idiomas y contexto largo, un solo modelo cubre conversaciones multi-turno y escalados entre idiomas europeos, asiaticos y africanos.
- Helpdesk de codigo: el soporte de tool calling y la capacidad de codigo permiten conectarlo a un repositorio o a un runner de tests para responder dudas tecnicas y sugerir parches.
- Generacion asistida en produccion con presupuesto de memoria: NInfer-all caba en GPUs limitadas y evita el coste de servir un modelo mayor; la decodificacion especulativa con drafter reduce la latencia de salida.
- Investigacion academica y docencia: la licencia permite uso privado, investigacion y docencia sin coste, lo que lo convierte en banco de pruebas para experimentos de transformers en bucle y cuantizacion trellis.
- Clasificacion y extraccion de datos de imagenes en lotes: con 8 GB de VRAM por instancia se puede desplegar un pool de workers en GPUs modestas para tareas de vision-lenguaje de bajo presupuesto.
- Evaluacion comparativa de motores de inferencia: al ser un artefacto especifico de NInfer v4, sirve para medir rendimiento de cuantizaciones agresivas y el efecto de los controladores de bucle en la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: la model card afirma que 8 GB son suficientes para el modelo completo con 32.768 tokens de contexto; al no haber parametros publicados, no se puede desglosar la VRAM base frente a la de KV cache.
- GPU recomendadas: no se publican modelos concretos, pero 8 GB apuntan a tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 y RTX 3080/4070 Ti; tambien deberia caber en GPUs profesionales de 16-80 GB sin problema.
- Consumidores: si, segun la model card, cabe en GPU consumer de 8 GB.
- Despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), version `2026-12-28.2` o posterior, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). No es compatible con NInfer original, ni se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DSpark y eagle3 deberia reducir el coste por token frente a inferencia autoregresiva vanilla, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Cuantizacion / memoria | Contexto | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| Neutrino-2-NInfer-all | Trellis 1-2 bits y FP16/NF4, ~5,9 GB en disco, 8 GB VRAM | 32.768 | Fermion Community 1.1 | Solo NInfer-all | Incluye vision y drafter |
| FermionResearch/Neutrino-2 | Modelo base sin esta cuantizacion de terceros | No disponible | Fermion Community 1.1 | NInfer original | El modelo de partida |
| thinkingmachines/Inkling-2-Mini | Vision tower y drafter Apache 2.0; pesos base no cuantizados en este artefacto | No disponible | Apache 2.0 para componentes | No disponible | Fuente de la torre de vision y del DSpark |

No hay datos publicados de rendimiento para comparar por calidad; la comparativa se limita a formato, licencia y requisitos de integracion.

## Limitaciones y advertencias

- Licencia restrictiva para empresa: el uso comercial de empresas con mas de 1 millon de dolares de ingresos o financiacion requiere una licencia comercial de Fermion Research; las menores deben registrarse.
- Prohibido destilar: la licencia no permite usar el modelo ni sus salidas para entrenar otro modelo de lenguaje.
- Dependencia de un motor no estandar: solo funciona con NInfer-all, fork de un unico autor, por lo que el riesgo de mantenimiento y la portabilidad son altos.
- No se publican cifras de benchmarks ni parametros totales, lo que dificulta estimar calidad frente a competidores.
- La cuantizacion por debajo de 2 bits en expertos puede degradar tareas de razonamiento y matematicas; no hay evaluaciones que lo cuantifiquen.
- Riesgo de alusion normal en modelos de lenguaje; no se documenta mitigacion.
- Contexto limitado a 32.768 tokens; tareas que requieran ventanas de 128K o mayores quedan fuera.
- Cobertura de idiomas nitidamente desigual: 11 idiomas anunciados, pero sin evaluaciones por idioma, lo que hace previsible un rendimiento menor en suajili, telugu, tailandes y bengali.
- El proyecto depende de financiacion externa (solicita patrocinadores en la model card), lo que supone incertidumbre sobre continuidad de releases.
- No es compatible con NInfer original: no se puede asumir portabilidad de pesos a otros formatos (GGUF, safetensors) dentro de este repo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Neutrino-2-NInfer-all
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cabeza de borrador Neutrino-2-Draft: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- NInfer-all (repositorio): https://github.com/iamwavecut/ninfer-all
- NInfer-all (releases): https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer original: https://github.com/Neroued/ninfer
- Registro comercial de la licencia: https://fermionresearch.com/phonon/register
- Contacto de patrocinio: https://selit.ski/#contact
