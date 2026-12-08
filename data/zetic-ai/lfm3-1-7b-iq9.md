# ZETIC-ai/LFM3-1.7B-IQ9

## Resumen

LFM3-1.7B-IQ9 es un paquete de inferencia del modelo de lenguaje LFM3-1.7B de Liquid AI, preparado por ZETIC para ejecutarse sobre la NPU Hexagon del SoC Qualcomm Dragonwing IQ9 (QCS9075). No es un modelo nuevo: es una derivada cuantizada del checkpoint original de Liquid AI, empaquetada en el formato propietario `.ztc` y distribuida junto con el SDK ixian Hexagon de ZETIC, que actua como runtime. El objetivo es claro: llevar un modelo de chat de 1.700 millones de parametros a un dispositivo de borde con aceleracion NPU, sin depender de llama.cpp.

La relevancia practica esta en el rendimiento medido: segun la model card, sobre la misma placa Dragonwing IQ9 el paquete de ZETIC alcanza 74 tok/s en generacion frente a 41 tok/s de la configuracion mas rapida de llama.cpp probada sobre las NPU Hexagon, y reduce el tiempo hasta el primer token con un prompt de 2.000 tokens de 1,00 s a 0,66 s. Son cifras de un unico dispositivo y una unica medicion, pero ilustran el tipo de ganancia que se busca al compilar el modelo especificamente para el acelerador.

El paquete es cerrado en cuanto a portabilidad: solo funciona en el Dragonwing IQ9 con Linux de Qualcomm (linux-arm64), requiere el SDK ixian Hexagon 0.4.0 o superior y los ficheros `.ztc` no se pueden leer con versiones anteriores. Para cualquier otro hardware, el punto de partida debe ser el modelo base de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la model card del paquete no detalla la arquitectura interna) |
| Parametros totales | 1.700 millones (1,7B, heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 posiciones por defecto; hasta 131.072 con `LFM3-1.7B.ztc` (ambas NSP) y hasta 4.096 con `LFM3-1.7B-1nsp.ztc` (una NSP), configurable via `LLMOptions::max_context` / `--ctx` |
| Tipos de cuantizacion | pesos de generacion cuantizados en bloques a 4 bits; pesos de la ruta de prompt (prefill) a 8 bits |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | LFM Open License v1.0 (Liquid AI); el SDK se distribuye aparte con su propia licencia |
| Formato de pesos | `.ztc` (paquete propietario de ZETIC que incluye pesos, tokenizador, configuracion y sumas de verificacion); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La model card del paquete no describe la arquitectura del modelo subyacente ni los datos de entrenamiento: se limita a indicar que LFM3-1.7B es el modelo de texto de 1,7B parametros de Liquid AI para chat y seguimiento de instrucciones, y que el paquete es una "derivada convertida" del checkpoint original, no los pesos originales. Cualquier detalle sobre atencion, composicion del dataset, numero de tokens o fases de alineacion (RLHF/DPO) debe consultarse en la model card del modelo base.

Lo que si documenta el paquete es la estrategia de cuantizacion y despliegue: los pesos usados en la generacion token a token se cuantizan a 4 bits en bloques, mientras que la ruta de prefill (procesamiento del prompt) mantiene pesos de 8 bits, un reparto habitual para preservar calidad en la fase que mas condiciona la salida. El artefacto `.ztc` es autocontenido (pesos, tokenizador, configuraciones y checksums) y el SDK lo lee en su sitio, sin descompresion previa. Hay dos variantes segun el uso de las dos NSP del SoC: la version de ambas NSP permite contextos mucho mayores a costa de memoria (aproximadamente 0,4 GB adicionales a 32.768 posiciones), mientras que la version de una sola NSP libera la otra para otras cargas.

## Capacidades

- Generacion de texto y conversacion multi-turno: la model card valida chat con turnos encadenados y reutilizacion de cache del primer turno.
- Seguimiento de instrucciones y formato de chat, heredado del modelo base de Liquid AI.
- Contexto largo configurable, hasta 131.072 posiciones en la variante de dos NSP y hasta 4.096 en la de una NSP.
- Ejecucion completamente en dispositivo sobre la NPU Hexagon, sin llamadas a servicios externos.
- API C++ (`zetic_llm.h`) con objetos `LLM` y `Message`, y CLI (`zetic_lfm3_cli`) con subcomandos `info`, `chat` e `-i` para modo interactivo.
- Verificacion de integridad del paquete mediante `info --verify`, que comprueba cada fichero contra su sha256, el target y la version del SDK.
- Tool calling, function calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el paquete permite mantener un chat multi-turno local en el Dragonwing IQ9 con 74 tok/s de generacion, adecuado para interfaces de voz o texto en equipos sin conectividad garantizada.
- Procesamiento de documentos con contexto medio: con la variante de dos NSP se pueden cargar prompts de decenas de miles de tokens (hasta 131.072) para resumir o extraer datos de manuales tecnicos en campo, pagando el coste de memoria adicional documentado.
- Clasificacion y enrutado de texto en tiempo real: la latencia de primer token de 0,66 s con prompts de 2.000 tokens encaja en flujos de atencion donde la respuesta debe empezar casi de inmediato.
- Preprocesado y normalizacion de datos en el propio dispositivo: por ejemplo, limpiar y estructurar registros de sensores o formularios antes de enviarlos a un backend, reduciendo ancho de banda.
- Asistencia embebida en equipos industriales o sanitarios: al ejecutarse sobre la NPU con una API C++, se integra en aplicaciones nativas del dispositivo sin pila Python.
- Reparto de recursos entre dos cargas: la variante de una NSP ocupa una sola unidad de computo y deja la otra libre para otro modelo o tarea, util en equipos que deben atender varios flujos simultaneos.
- Prototipado y validacion de despliegues en borde: el comando `info --verify` y las comprobaciones de checksum facilitan la validacion de paquetes antes de flashear un dispositivo en produccion.

## Benchmarks y rendimiento

Rendimiento publicado en la model card, medido en la misma placa Dragonwing IQ9 frente a la configuracion mas rapida de llama.cpp probada sobre sus NPU Hexagon:

| Carga de trabajo | llama.cpp | ZETIC | Aceleracion |
|---|---:|---:|---:|
| Generacion | 41 tok/s | 74 tok/s | 1,8x |
| Primer token, prompt de 2K tokens | 1,00 s | 0,66 s | 1,5x |
| Generacion con contexto de 64K | 20,9 tok/s | 26,6 tok/s | 1,3x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Qualcomm Dragonwing IQ9 (QCS9075) con NPU Hexagon, sobre Qualcomm Linux (linux-arm64). No hay soporte para otras plataformas.
- Software obligatorio: SDK ixian Hexagon 0.4.0 o superior, distribuido por separado en GitHub; versiones anteriores no pueden leer los ficheros `.ztc`.
- Almacenamiento: 2,73 GB para `LFM3-1.7B.ztc` (ambas NSP) y 1,99 GB para `LFM3-1.7B-1nsp.ztc` (una NSP); el repositorio completo ocupa 8,2 GB.
- Memoria: el contexto por defecto es de 2.048 posiciones; ampliarlo a 32.768 supone aproximadamente 0,4 GB adicionales.
- GPU de escritorio (A100, H100, RTX 4090) o GPU de consumo: no aplicable, el paquete no se ejecuta en CUDA ni en CPU convencional.
- Opciones de despliegue: exclusivamente el runtime de ZETIC (CLI `zetic_lfm3_cli` o API C++ `zetic_llm.h`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con estos ficheros.
- Rendimiento observado: 74 tok/s de generacion, 0,66 s hasta el primer token con 2.000 tokens de prompt y 26,6 tok/s con contexto de 64K, segun la medicion de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZETIC-ai/LFM3-1.7B-IQ9 (este) | 1,7B | 2.048 por defecto; hasta 131.072 | `.ztc` sobre SDK ixian Hexagon; solo Dragonwing IQ9 | LFM Open License v1.0 | Hugging Face, requiere SDK aparte |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible en la informacion proporcionada | Pesos originales; runtime generico | LFM Open License v1.0 | Hugging Face |
| llama.cpp sobre NPU Hexagon del IQ9 (referencia de la propia model card) | 1,7B (mismo modelo) | no disponible | Runtime generico | segun el modelo cargado | Publico |

La comparacion con modelos de otros fabricantes y mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: el paquete solo funciona en el Dragonwing IQ9 con el SDK ixian Hexagon 0.4.0 o superior; no es utilizable en servidores, GPU de consumo ni otras NPU.
- Dependencia de un SDK propietario distribuido fuera del repositorio, con su propia licencia y su propio ciclo de versiones; una actualizacion incompatible puede invalidar los ficheros `.ztc`.
- Los pesos son una derivada cuantizada (4 bits en generacion, 8 bits en prefill), no el checkpoint original; puede haber degradacion de calidad respecto al modelo base, aunque la model card no publica comparativas de calidad.
- La model card no enumera idiomas soportados ni sesgos conocidos; no hay datos sobre alucinacion ni evaluaciones de seguridad.
- El contexto por defecto es de solo 2.048 posiciones; ampliarlo exige configuracion explicita y consume memoria adicional.
- La licencia LFM Open License v1.0 impone condiciones que deben revisarse antes de uso comercial o redistribucion; no es una licencia permisiva tipo Apache o MIT.
- Las cifras de rendimiento provienen de una unica medicion en un unico dispositivo y una unica configuracion de llama.cpp; no deben extrapolarse a otras placas ni cargas.
- El repositorio tiene muy poca traccion (52 descargas, 0 likes) y la validacion documentada se limita a comprobaciones de integridad y a un par de turnos de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZETIC-ai/LFM3-1.7B-IQ9
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision concreta del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/40ebe0aa6662c9d40389c2f5d565b6a2c6aebacd
- SDK ixian Hexagon para Dragonwing IQ9: https://github.com/zetic-ai/IxianHexagon
- Sitio de ZETIC: https://zetic.ai
- Benchmarks de ixian: https://ixian.zetic.ai
- Contacto: contact@zetic.ai
