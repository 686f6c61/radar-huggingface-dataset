# runmyai/Ling-3.0-Flash-TokenWing

## Resumen

Ling 3.0 Flash TokenWing es una redistribucion del modelo Ling 3.0 Flash de inclusionAI (Ant Group), preparada por runmyai para su motor de inferencia TokenWing. Se trata de un modelo de mezcla de expertos (MoE) de 124.000 millones de parametros totales con 5.100 millones activos por token, disenado para generacion de texto y conversacion con una ventana de contexto de hasta 262.144 tokens. La innovacion principal de esta variante no esta en los pesos (que conservan la cuantizacion MXFP4 original), sino en su disposicion: los expertos se organizan para leerse directamente desde un SSD NVMe, de modo que el modelo puede ejecutarse en equipos con 24 GB de RAM y una GPU de 6 a 8 GB mediante streaming de expertos bajo demanda.

Esta ficha resulta relevante para desarrolladores que quieren ejecutar modelos de gran tamano en hardware de consumo o estaciones de trabajo modestas sin depender de la nube. El autor reporta unas 50 tokens por segundo de generacion y unas 1.000 tokens por segundo de lectura de prompt en un portatil con GPU de 12 GB y 32 GB de RAM. La licencia es MIT, heredada del modelo original, lo que facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer |
| Parametros totales | 124B (127.486.405.600 segun metadatos del Hub) |
| Parametros activos | 5,1B |
| Longitud de contexto | Hasta 262.144 tokens (262k) |
| Tipos de cuantizacion | MXFP4 (cuantizacion original preservada, reorganizada para lectura desde SSD); KV cache en q8_0 segun el ejemplo de uso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF con extension y datos de TokenWing (archivo MXFP4_MOE.tokenwing.gguf) |

## Arquitectura y entrenamiento

Ling 3.0 Flash emplea una arquitectura de mezcla de expertos compuesta por muchos expertos pequenos, de los cuales solo se activan unos pocos por token (5,1B de 124B activos). La variante TokenWing modifica el layout del archivo GGUF para que los expertos puedan leerse de forma secuencial directamente desde el almacenamiento, y anade los datos necesarios para que el motor TokenWing planifique que expertos se van a activar en los siguientes tokens y los transmita del SSD a memoria justo antes de usarlos. Segun el autor, ningun experto se omite: el streaming afecta al momento de carga, no a la combinacion de expertos.

La cuantizacion MXFP4 se mantiene sin cambios respecto al modelo original. No se ha publicado informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones de atencion ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional de prompt unico o multi-turno.
- Razonamiento y generacion de codigo: capacidades habituales en modelos base de esta familia, aunque no se documentan resultados especificos en la model card.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o historiales conversacionales prolongados.
- Compatibilidad con API estilo OpenAI a traves del servidor llama-server de TokenWing.
- Ejecucion local y offline, sin conexion a servicios externos.
- No se especifica soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a los 262.144 tokens de contexto, en despliegues locales con una GPU de 6 a 8 GB y 24 GB de RAM.
- Procesamiento de documentos largos en estaciones de trabajo: analisis de contratos, informes o manuales completos en un solo prompt, sin fragmentacion, usando la ventana de 262k tokens y el streaming de expertos desde NVMe.
- Prototipado de aplicaciones OpenAI-compatibles: el servidor llama-server expone una API compatible con OpenAI, por lo que se pueden cambiar endpoints en aplicaciones existentes sin refactorizar.
- Ejecucion en portatiles con GPU de consumo: con 12 GB de VRAM y 32 GB de RAM se obtienen aproximadamente 50 tokens por segundo de generacion y 1.000 tokens por segundo de lectura de prompt, suficiente para asistentes personales.
- Despliegue en entornos sin GPU: con `--device none` el modelo puede ejecutarse íntegramente en CPU, habilitando pruebas en servidores o portatiles sin acelerador, a menor velocidad.
- Desarrollo respetuoso con la privacidad: al funcionar offline, es adecuado para entornos con datos sensibles que no pueden salir de la red corporativa.
- Investigacion sobre tecnicas de streaming de expertos: permite medir el impacto del streaming MoE desde SSD en latencia, throughput y consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece cifras de rendimiento operativo en hardware concreto: aproximadamente 50 tokens por segundo de generacion y 1.000 tokens por segundo de lectura de prompt en un portatil con GPU de 12 GB y 32 GB de RAM.

## Requisitos de hardware

- Minimo recomendado por el autor: 24 GB de RAM y GPU de 6 a 8 GB, mas un SSD NVMe sobre PCIe 3.0 o superior.
- Almacenamiento: unos 70 GB de disco (tamano del repositorio: 70,4 GB).
- Sistema operativo: Windows o Linux.
- VRAM estimada: 6 a 8 GB minimo; con 12 GB mejora la velocidad.
- GPU recomendadas: el autor no publica una lista; la referencia de rendimiento usa una GPU de 12 GB sin especificar modelo. No se indican resultados con A100, H100 ni RTX 4090.
- Opcion sin GPU: se puede ejecutar con `--device none`, aunque el autor no documenta velocidades en CPU.
- Motor de despliegue: TokenWing (fork de llama-server de llama.cpp con soporte de streaming de expertos), o la aplicacion Run My AI. Compatible con clientes que hablen API OpenAI.
- Comando de referencia: `./llama-server -m Ling-3.0-flash-MXFP4_MOE.tokenwing.gguf -c 65536 -ctk q8_0 -ctv q8_0 --moe-stream model --moe-stream-elastic 1`.
- Latencia y throughput: aproximadamente 50 tok/s de generacion y 1.000 tok/s de prefill en GPU de 12 GB con 32 GB de RAM.

## Comparativa con modelos similares

No se dispone de datos verificados de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia de la misma familia, la comparacion relevante es con el modelo base original:

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Requisito de RAM | Licencia |
|---|---|---|---|---|---|---|
| Ling 3.0 Flash (inclusionAI) | 124B | 5,1B | 262k | Original (MXFP4 disponible) | Requiere cargar el modelo en memoria | MIT |
| Ling 3.0 Flash TokenWing (esta ficha) | 124B | 5,1B | 262k | MXFP4 reorganizado para streaming | 24 GB de RAM + 6-8 GB VRAM | MIT |

No se han encontrado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No se ha documentado la lista de idiomas soportados; no se puede asumir cobertura multilingue completa ni calidad concreta en castellano.
- Los sesgos del modelo original no se documentan; se heredan los del modelo base de inclusionAI.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de tareas factuales.
- Requiere almacenamiento NVMe sobre PCIe 3.0 o superior; con discos mas lentos el streaming de expertos degradara la latencia de forma significativa.
- El uso de streaming de expertos implica depender de un motor especifico (TokenWing) y de un layout de archivo no estandar, lo que reduce la portabilidad frente a GGUF convencional.
- El autor solo ha probado explicitamente el modelo con su motor y su aplicacion; no se documenta compatibilidad con vLLM, TGI, Ollama u otros backends.
- No se especifican capacidades de tool calling ni de agentes; cualquier flujo que dependa de ellas debe validarse antes de llevarlo a produccion.
- La licencia MIT permite uso comercial, pero el credito a inclusionAI debe mantenerse segun indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/runmyai/Ling-3.0-Flash-TokenWing
- Modelo base: inclusionAI/Ling-3.0-flash (referenciado en los metadatos del Hub)
- TokenWing (motor): https://github.com/runmyai/tokenwing
- Releases de TokenWing: https://github.com/runmyai/tokenwing/releases/latest
- Documentacion de inicio: https://github.com/runmyai/tokenwing/blob/main/docs/getting-started.md
- Aplicacion Run My AI: https://runmyai.org/download
- Repositorio Run My AI: https://github.com/runmyai/run-my-ai
- Web del proyecto: https://runmyai.org
- Explicacion tecnica del streaming: https://runmyai.org/developers
- Terminos de uso: https://runmyai.org/terms
- Testimonios: https://runmyai.org/what-people-say
- Discord: https://runmyai.org/discord
